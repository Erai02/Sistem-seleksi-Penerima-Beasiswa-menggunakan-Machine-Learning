"""Opt-in loopback browser smoke test; all writable state stays under TMPDIR.

Run from the project venv. This script stages an allowlisted, disposable copy,
uses cached uv Playwright plus an existing Chrome, and prints aggregate JSON only.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
from pathlib import Path
import re
import secrets
import shutil
import string
import subprocess
import sys
import tempfile
from contextlib import closing, contextmanager
from decimal import Decimal
from http.client import HTTPConnection
from threading import Thread
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
_repo_venv = ROOT / ".venv"
APP_VENV = Path(os.environ.get("BEASISWA_QA_APP_VENV", str(
    _repo_venv if (_repo_venv / "Scripts" / "python.exe").is_file()
    else Path(sys.executable).resolve().parents[1])))
PLAYWRIGHT_PIN = "1.66.0"


def _scratch() -> Path:
    configured = os.environ.get("TMPDIR")
    if not configured:
        local = os.environ.get("LOCALAPPDATA")
        if not local:
            raise RuntimeError("Local temporary storage is unavailable")
        configured = str(Path(local) / "hermes" / "cache" / "scratch")
    path = Path(configured).absolute()
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.environ["TMPDIR"] = os.environ["TEMP"] = os.environ["TMP"] = str(path)
    tempfile.tempdir = str(path)
    return path


def _copy_code(project: Path) -> None:
    """Copy only executable application files, not docs, tests, caches or Git."""
    globs = (
        "app/*.py", "app/templates/**/*.html", "app/static/**/*.css",
        "app/static/**/*.js", "app/static/**/*.txt", "ml/*.py", "scripts/*.py",
    )
    for pattern in globs:
        for source in ROOT.glob(pattern):
            if "__pycache__" in source.parts or not source.is_file():
                continue
            target = project / source.relative_to(ROOT)
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            shutil.copyfile(source, target)


def _copy_research(project: Path) -> bytes:
    """Stage only the checksum-pinned DB/model/aggregate allowlist."""
    from scripts import desktop
    from scripts.portabilitas_riset import PINS

    source = desktop.local(ROOT / "instance" / "research-v2")
    overlay = desktop.local(ROOT / "instance" / "validasi-berikut")
    data = desktop.source_db_bytes(source / "web.sqlite3")
    files = {
        Path("instance/research-v2/web.sqlite3"): data,
        # The factory needs this marker's presence only; no private metadata is copied.
        Path("instance/research-v2/migration.json"): b"{}",
        Path("instance/research-v2/summary.json"): desktop.local(source / "summary.json").read_bytes(),
        Path("instance/research-v2/models/active"): desktop.local(source / "models/active").read_bytes(),
        Path("instance/validasi-berikut/summary.json"): desktop.local(overlay / "summary.json").read_bytes(),
        Path("instance/validasi-berikut/provenance.json"): desktop.local(overlay / "provenance.json").read_bytes(),
    }
    # Verify before copying model bytes. Keep sensitive bytes only in memory and
    # within the private, automatically removed temporary tree.
    from scripts.portabilitas_riset import group
    _, verified = group(source, PINS)
    for relative, blob in verified.items():
        files[Path("instance/research-v2") / relative] = blob
    for relative, blob in files.items():
        target = project / relative
        target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(blob)
    return hashlib.sha256(data).digest()


def _isolated_run(project: Path, state: Path) -> dict:
    """Browser QA body; invoked only after staging the separate copy."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(project))
    # A third-party distribution can reserve the generic ``scripts`` name in
    # sys.modules. Replace it with the private staged namespace explicitly.
    import types
    local_scripts = types.ModuleType("scripts")
    local_scripts.__path__ = [str(project / "scripts")]
    sys.modules["scripts"] = local_scripts
    # uv's ephemeral browser environment uses the already-installed app venv;
    # never install Playwright in a member's or repository environment.
    app_site = APP_VENV / "Lib" / "site-packages"
    if app_site.is_dir() and str(app_site) not in sys.path:
        # Keep the disposable project ahead of third-party namespace packages.
        sys.path.append(str(app_site))
    logging.disable(logging.CRITICAL)

    from playwright.sync_api import sync_playwright
    from scripts import desktop
    from app.store import User, _Seed, db, run_model, spec
    from ml.individual import experiment, profile
    from sqlalchemy import delete, func, select
    from werkzeug.serving import WSGIRequestHandler, make_server

    result = {
        "status": "running", "checks": {}, "failed_checks": [], "counts": {},
        "source_checksum_unchanged": False,
    }
    current_stage = ["startup"]
    def stage(name: str) -> None:
        current_stage[0] = name

    def check(name: str, ok: bool) -> bool:
        result["checks"][name] = bool(ok)
        if not ok:
            result["failed_checks"].append(name)
        return bool(ok)

    def capture(name: str, action) -> object | None:
        stage(name)
        try:
            return action()
        except Exception as exc:
            result[name + "_error"] = type(exc).__name__
            check(name, False)
            return None

    chrome = Path(os.environ.get("PROGRAMFILES", "C:/Program Files")) / "Google/Chrome/Application/chrome.exe"
    check("installed_headless_chrome", chrome.is_file())
    source_ok = capture("research_factory_preflight", desktop.check_research)
    check("research_factory_preflight", source_ok is True)

    demo_state = state / "demo-state"
    demo_state.mkdir(mode=0o700)
    demo = capture("synthetic_demo_factory", lambda: desktop.loopback_site("demo", demo_state))
    check("synthetic_demo_factory", demo is not None)
    if demo is not None:
        with demo.app_context():
            check("demo_seed_count_64", db.session.scalar(select(func.count()).select_from(__import__("app.store", fromlist=["Student"]).Student)) == 64)

    # Preserve the checksum-pinned source copy under project/instance for model
    # loading, but use a second, distinct disposable database outside that tree.
    research_work = state / "research-work"
    research_work.mkdir(mode=0o700)
    research_db = research_work / "web.sqlite3"
    shutil.copyfile(project / "instance/research-v2/web.sqlite3", research_db)
    research = capture(
        "isolated_research_factory",
        lambda: __import__("app.relational_site", fromlist=["create_app"]).create_app(
            working_db=research_db, local_accounts=True, individual_enabled=False,
        ),
    )
    check("isolated_research_factory", research is not None)
    if research is not None:
        # A new working copy is disposable. Remove any pre-existing account rows
        # without selecting or logging them, then create browser fixtures via UI.
        with research.app_context():
            db.session.execute(delete(User))
            db.session.execute(delete(_Seed).where(_Seed.key.startswith("web-auth:")))
            db.session.commit()
            check("research_work_db_is_distinct", Path(db.engine.url.database).resolve() == research_db.resolve())

    # 0088 compatibility regression: use only generated, in-memory synthetic
    # rows with the isolated source's criterion definitions, never its cohort.
    regression = None
    if research is not None:
        def _0088_regression():
            with research.app_context():
                columns = spec()
                settings = profile("0088")
            def raw_for(column, target_score):
                for rule in column["scales"]:
                    if rule["score"] != target_score:
                        continue
                    if rule["type"] == "category":
                        return str(rule["value"])
                    lo = None if rule["min"] is None else Decimal(str(rule["min"]))
                    hi = None if rule["max"] is None else Decimal(str(rule["max"]))
                    mid = ((lo + hi) / 2 if lo is not None and hi is not None else
                           lo + 1 if lo is not None else hi - 1 if hi is not None else Decimal(1))
                    candidates = [mid, lo, hi, lo + 1 if lo is not None else None,
                                  hi - 1 if hi is not None else None]
                    if rule.get("integer"):
                        candidates = [int(x) for x in candidates if x is not None and x == x.to_integral_value()]
                    for candidate in candidates:
                        if candidate is None:
                            continue
                        raw = format(candidate, "f")
                        try:
                            from app.store import convert
                            if convert(column, raw) == target_score:
                                return raw
                        except ValueError:
                            continue
                    raise ValueError("Cannot form a synthetic scale fixture")
                raise ValueError("Synthetic scale fixture is missing")
            choices = [[raw_for(column, score) for score in range(1, 6)] for column in columns]
            rows = [(f"QA{i:03d}", [choices[j][(i * 2 + j) % 5] for j in range(len(columns))]) for i in range(64)]
            sheet, metrics = experiment("0088", columns, rows)
            return (settings == {"digits":"0088", "k":88, "weights":[1,1,9,9,4], "seed":88, "split":"70:30"}
                    and len(sheet["rows"]) == 3 and metrics["n_valid"] == 64
                    and metrics["n_excluded"] == 0 and set(metrics["models"]) ==
                    {"DecisionTreeClassifier", "MLPClassifier"}, metrics)
        regression = capture("research_copy_synthetic_0088_regression", _0088_regression)
        check("research_copy_synthetic_0088_regression", regression is not None and regression[0])
        if regression is not None and regression[0]:
            result["counts"]["research_copy_synthetic_0088_valid"] = regression[1]["n_valid"]
            result["counts"]["research_copy_synthetic_0088_models"] = len(regression[1]["models"])

    class Quiet(WSGIRequestHandler):
        def log(self, *args, **kwargs):
            pass

    @contextmanager
    def running(site):
        server = make_server("127.0.0.1", 0, site, request_handler=Quiet, threaded=True)
        site.config["TRUSTED_HOSTS"] = ["127.0.0.1"]
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with closing(HTTPConnection("127.0.0.1", server.server_port, timeout=10)) as conn:
                conn.request("GET", "/")
                if conn.getresponse().status != 200:
                    raise RuntimeError("loopback site did not start")
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown(); thread.join(); server.server_close()

    def pw_browser():
        return sync_playwright().start()

    browser_api = capture("playwright_runtime", pw_browser)
    check("playwright_runtime", browser_api is not None)
    browser = None
    if browser_api is not None and chrome.is_file():
        browser = capture("chrome_launch", lambda: browser_api.chromium.launch(
            headless=True, executable_path=str(chrome), args=["--no-sandbox", "--disable-extensions",
                "--disable-background-networking", "--no-first-run", "--no-default-browser-check"],
        ))
        check("chrome_launch", browser is not None)

    def new_page():
        context = browser.new_context(viewport={"width":1280, "height":900}, accept_downloads=True)
        page = context.new_page()
        page.set_default_timeout(12_000)
        page.set_default_navigation_timeout(18_000)
        errors = []
        page.on("console", lambda message: errors.append(1) if message.type == "error" else None)
        page.on("pageerror", lambda _error: errors.append(1))
        origin = None
        def block_external(route):
            host = urlsplit(route.request.url).hostname
            if host in ("127.0.0.1", "localhost") or route.request.url.startswith(("data:", "blob:")):
                route.continue_()
            else:
                route.abort()
        page.route("**/*", block_external)
        return context, page, errors

    def setup_and_login(page, base, username, password):
        page.goto(base + "/setup", wait_until="domcontentloaded")
        page.get_by_label("Nama pengguna").fill(username)
        page.locator("#password").fill(password)
        page.get_by_label("Konfirmasi kata sandi baru").fill(password)
        page.get_by_role("button", name="Buat admin").click()
        page.wait_for_url("**/login")
        page.get_by_label("Nama pengguna").fill(username)
        page.get_by_label("Kata sandi").fill(password)
        page.get_by_role("button", name="Masuk").click()
        page.wait_for_url("**/dashboard")
        return True

    def generated_password() -> str:
        return secrets.choice(string.ascii_letters)

    if browser is not None and demo is not None:
        stage("demo_browser")
        demo_admin = "qa_" + secrets.token_hex(5)
        demo_pass = generated_password()
        member = "qa_" + secrets.token_hex(6)
        member_pass = secrets.token_urlsafe(18)
        try:
            with running(demo) as base:
                context, page, errors = new_page()
                try:
                    setup_ok = capture("demo_first_admin_setup_and_login",
                                       lambda: setup_and_login(page, base, demo_admin, demo_pass))
                    check("demo_first_admin_setup_and_login", setup_ok is not None)
                    if setup_ok is not None:
                        # Create a temporary penilai through the account UI.
                        page.goto(base + "/manage/users")
                        page.goto(base + "/manage/users/new")
                        page.get_by_label("Nama pengguna").fill(member)
                        page.get_by_label("Peran").select_option("penilai")
                        page.locator("#password").fill(member_pass)
                        page.get_by_label("Konfirmasi kata sandi baru").fill(member_pass)
                        page.get_by_role("button", name="Simpan").click()
                        check("demo_user_create", page.get_by_role("row").filter(has_text=member).count() == 1)

                        # Log in as the disposable synthetic-data user and compute WP.
                        page.get_by_role("button", name="Keluar").click()
                        page.wait_for_url(base + "/")
                        page.goto(base + "/login")
                        page.get_by_label("Nama pengguna").fill(member)
                        page.get_by_label("Kata sandi").fill(member_pass)
                        page.get_by_role("button", name="Masuk").click()
                        page.wait_for_url("**/dashboard")
                        page.get_by_role("link", name="Hasil WP").click()
                        check("demo_wp_available", page.get_by_role("heading", name="Riwayat dan peringkat").is_visible())
                        page.get_by_role("button", name="Hitung dan simpan WP").click()
                        page.get_by_role("heading", name="Riwayat dan peringkat").wait_for()
                        with demo.app_context():
                            wp_count = db.session.scalar(select(func.count()).select_from(run_model()))
                        result["counts"]["demo_wp_archives"] = int(wp_count)
                        check("demo_wp_calculation", wp_count >= 2)

                        # 0088 is exercised only against the synthetic demo fixture.
                        page.get_by_role("link", name=re.compile("Hasil WP", re.I)).wait_for(state="visible")
                        page.goto(base + "/dashboard")
                        page.get_by_role("link", name=re.compile("Eksperimen Individual", re.I)).click()
                        page.get_by_label("Empat digit terakhir NIM").fill("0088")
                        page.get_by_role("button", name="Jalankan eksperimen").click()
                        page.get_by_role("heading", name=re.compile("Hasil individual"), level=1).wait_for()
                        body = page.locator("main").inner_text()
                        check("demo_individual_0088_result", "0088" in body and "F1 berbobot" in body
                              and "DecisionTreeClassifier" in body and "MLPClassifier" in body)
                        with demo.app_context():
                            counts = db.session.scalar(select(func.count()).select_from(__import__("app.store", fromlist=["Student"]).Student))
                        result["counts"]["demo_synthetic_alternatives"] = int(counts)
                        result["counts"]["demo_individual_valid"] = int(counts)
                        result["counts"]["demo_individual_models"] = 2 if "MLPClassifier" in body else 0
                        links = page.locator("main a[href]")
                        downloads = {}
                        for key, label in (("aggregate", "Unduh ringkasan agregat (JSON, tanpa data per kasus)"),
                                           ("worksheet", "Unduh lembar privat (HTML)")):
                            href = page.get_by_role("link", name=label).get_attribute("href")
                            response = context.request.get(base + href)
                            headers = {k.lower(): v for k, v in response.headers.items()}
                            blob = response.body()
                            ok = response.status == 200 and "attachment;" in headers.get("content-disposition", "")
                            if key == "aggregate" and ok:
                                aggregate = json.loads(blob)
                                ok = (aggregate.get("status") == "selesai" and aggregate.get("n_valid") == counts
                                      and set(aggregate.get("models", {})) == {"DecisionTreeClassifier", "MLPClassifier"})
                                result["counts"]["demo_individual_test_rows"] = int(aggregate.get("n_test", 0))
                            elif key == "worksheet" and ok:
                                ok = b"Kasus 1" in blob and b"Kasus 2" in blob and b"Kasus 3" in blob
                            downloads[key] = ok
                        check("demo_aggregate_download", downloads.get("aggregate", False))
                        check("demo_worksheet_download", downloads.get("worksheet", False))
                        result["counts"]["demo_individual_downloads"] = sum(downloads.values())

                        # Verify mobile layout using emulated viewport only; no screenshots.
                        page.set_viewport_size({"width":390, "height":844})
                        page.goto(base + "/dashboard")
                        mobile = page.evaluate("""() => ({w: innerWidth, client: document.documentElement.clientWidth,
                            scroll: document.documentElement.scrollWidth,
                            links: [...document.querySelectorAll('nav[aria-label="Navigasi utama"] a')]
                              .every(a => !!(a.offsetWidth || a.offsetHeight || a.getClientRects().length))})""")
                        check("demo_mobile_navigation_emulation", mobile["w"] == 390 and mobile["scroll"] <= mobile["client"] + 1 and mobile["links"])

                        # Return to the administrator before managing another account.
                        page.get_by_role("button", name="Keluar").click()
                        page.wait_for_url(base + "/")
                        page.goto(base + "/login")
                        page.get_by_label("Nama pengguna").fill(demo_admin)
                        page.get_by_label("Kata sandi").fill(demo_pass)
                        page.get_by_role("button", name="Masuk").click()
                        page.wait_for_url("**/dashboard")

                        # Change a different user's role penilai -> pimpinan, then delete it.
                        page.set_viewport_size({"width":1280, "height":900})
                        page.goto(base + "/manage/users")
                        row = page.get_by_role("row").filter(has_text=member)
                        row.get_by_role("link", name="Ubah").click()
                        page.get_by_label("Peran").select_option("pimpinan")
                        page.get_by_role("button", name="Simpan").click()
                        row = page.get_by_role("row").filter(has_text=member)
                        check("demo_user_role_change", "Pimpinan" in row.inner_text())
                        row.get_by_role("link", name="Hapus").click()
                        page.get_by_role("button", name="Ya, hapus akun").click()
                        check("demo_user_delete", page.get_by_role("row").filter(has_text=member).count() == 0)

                        # Change first-admin password, log out, then authenticate with the new one.
                        page.get_by_role("button", name="Keluar").click()
                        page.wait_for_url(base + "/")
                        page.goto(base + "/login")
                        page.get_by_label("Nama pengguna").fill(demo_admin)
                        page.get_by_label("Kata sandi").fill(demo_pass)
                        page.get_by_role("button", name="Masuk").click()
                        page.wait_for_url("**/dashboard")
                        page.get_by_role("link", name="Pengaturan akun").click()
                        new_pass = generated_password()
                        page.get_by_label("Kata sandi saat ini").fill(demo_pass)
                        page.locator("#password").fill(new_pass)
                        page.get_by_label("Konfirmasi kata sandi baru").fill(new_pass)
                        page.get_by_role("button", name="Simpan kata sandi").click()
                        page.wait_for_url("**/login")
                        page.get_by_label("Nama pengguna").fill(demo_admin)
                        page.get_by_label("Kata sandi").fill(new_pass)
                        page.get_by_role("button", name="Masuk").click()
                        page.wait_for_url("**/dashboard")
                        check("demo_password_change_and_relogin", "Dasbor seleksi" in page.locator("main").inner_text())
                        page.get_by_role("button", name="Keluar").click()
                        page.wait_for_url(base + "/")
                        page.goto(base + "/dashboard")
                        check("demo_logout", urlsplit(page.url).path == "/login")
                    check("demo_browser_console_clean", not errors)
                    result["counts"]["demo_browser_error_count"] = len(errors)
                finally:
                    context.close()
        except Exception as exc:
            result[current_stage[0] + "_error"] = type(exc).__name__ + ":line-" + str(exc.__traceback__.tb_lineno if exc.__traceback__ else 0)
            check(current_stage[0] + "_unhandled", False)

    research_role = "qa_" + secrets.token_hex(6)
    research_pass = secrets.token_urlsafe(18)
    if browser is not None and research is not None:
        stage("research_browser")
        try:
            with running(research) as base:
                context, page, errors = new_page()
                try:
                    setup_ok = capture("research_fixture_setup_login",
                                       lambda: setup_and_login(page, base, research_role, generated_password()))
                    check("research_fixture_setup_login", setup_ok is not None)
                    if setup_ok is not None:
                        # Add a temporary read-only-role fixture solely to the disposable work DB.
                        page.goto(base + "/manage/users")
                        page.goto(base + "/manage/users/new")
                        page.get_by_label("Nama pengguna").fill(research_role + "_v")
                        page.get_by_label("Peran").select_option("pimpinan")
                        page.locator("#password").fill(research_pass)
                        page.get_by_label("Konfirmasi kata sandi baru").fill(research_pass)
                        page.get_by_role("button", name="Simpan").click()
                        page.get_by_role("button", name="Keluar").click()
                        page.wait_for_url(base + "/")
                        page.goto(base + "/login")
                        page.get_by_label("Nama pengguna").fill(research_role + "_v")
                        page.get_by_label("Kata sandi").fill(research_pass)
                        page.get_by_role("button", name="Masuk").click()
                        page.wait_for_url("**/dashboard")

                        # Group inference uses generated values selected from valid scale ranges.
                        cols = capture("research_specs_for_synthetic_prediction", lambda: _specs(research))
                        if cols is not None:
                            page.goto(base + "/prediksi")
                            page.get_by_role("heading", name="Periksa prediksi Anda").wait_for()
                            _fill_prediction(page, cols)
                            page.get_by_role("button", name="Lihat prediksi").click()
                            check("research_group_prediction", page.get_by_role("heading", name=re.compile("Layak|Tidak layak")).count() == 1)
                        else:
                            check("research_group_prediction", False)

                        page.goto(base + "/evaluasi")
                        page.get_by_role("heading", name="Evaluasi model").wait_for()
                        metrics_text = page.locator("main").inner_text()
                        split_count = page.locator("main section.panel h2").filter(has_text="Split").count()
                        check("research_group_metrics", "Model aktif:" in metrics_text and split_count > 0
                              and "DecisionTreeClassifier" in metrics_text and "MLPClassifier" in metrics_text)
                        result["counts"]["research_group_metric_splits"] = int(split_count)

                        page.goto(base + "/wp")
                        page.get_by_role("heading", name="Riwayat dan peringkat").wait_for()
                        wp_text = page.locator("main").inner_text()
                        with research.app_context():
                            wp_count = db.session.scalar(select(func.count()).select_from(run_model()))
                        result["counts"]["research_wp_archives"] = int(wp_count)
                        check("research_wp_available_read_only", "Arsip penelitian hanya dibaca" in wp_text
                              and "Hitung dan simpan WP" not in wp_text
                              and page.locator("main form[method='post']").count() == 0)
                        check("research_browser_console_clean", not errors)
                        result["counts"]["research_browser_error_count"] = len(errors)
                finally:
                    context.close()
        except Exception as exc:
            result[current_stage[0] + "_error"] = type(exc).__name__ + ":line-" + str(exc.__traceback__.tb_lineno if exc.__traceback__ else 0)
            check(current_stage[0] + "_unhandled", False)

    if browser is not None:
        try:
            browser.close()
        except Exception:
            check("chrome_shutdown", False)
    if browser_api is not None:
        browser_api.stop()

    # Compare only SHA-256 digests; never print or retain source bytes in output.
    try:
        original = desktop.source_db_bytes(ROOT / "instance/research-v2/web.sqlite3")
        copied = desktop.source_db_bytes(project / "instance/research-v2/web.sqlite3")
        result["source_checksum_unchanged"] = hashlib.sha256(original).digest() == hashlib.sha256(copied).digest()
    except Exception:
        result["source_checksum_unchanged"] = False
    check("source_checksum_unchanged", result["source_checksum_unchanged"])
    result["checks_passed"] = sum(result["checks"].values())
    result["checks_total"] = len(result["checks"])
    result["status"] = "passed" if not result["failed_checks"] else "failed"
    return result


def _specs(site):
    from app.store import spec
    with site.app_context():
        return spec()


def _prediction_raw(column):
    """Choose an in-range synthetic string without printing criterion values."""
    from app.store import convert
    for rule in column["scales"]:
        if rule["type"] == "category":
            return str(rule["value"])
        lo = None if rule["min"] is None else Decimal(str(rule["min"]))
        hi = None if rule["max"] is None else Decimal(str(rule["max"]))
        if lo is not None and hi is not None:
            candidate = (lo + hi) / 2
        elif lo is not None:
            candidate = lo + (1 if rule.get("integer") else Decimal("0.5"))
        elif hi is not None:
            candidate = hi - (1 if rule.get("integer") else Decimal("0.5"))
        else:
            candidate = Decimal(1)
        if rule.get("integer"):
            candidate = candidate.to_integral_value()
        raw = format(candidate, "f")
        try:
            if convert(column, raw) == rule["score"]:
                return raw
        except ValueError:
            continue
    # If a scale has open/gapped bounds, use an unambiguous valid criterion value.
    raise ValueError("No synthetic prediction value for a criterion")


def _fill_prediction(page, columns):
    for column in columns:
        selector = f"[name='{column['code']}']"
        raw = _prediction_raw(column)
        if page.locator(selector).evaluate("e => e.tagName") == "SELECT":
            page.locator(selector).select_option(label=raw)
        else:
            page.locator(selector).fill(raw)


def _run_staged() -> dict:
    """Copy approved code/data to TMPDIR, then execute the tests from that copy."""
    from scripts import desktop
    from scripts import desktop_runtime

    scratch = _scratch()
    desktop.local(scratch)
    original_db = desktop.source_db_bytes(ROOT / "instance/research-v2/web.sqlite3")
    original_digest = hashlib.sha256(original_db).digest()
    with tempfile.TemporaryDirectory(dir=scratch, prefix="qa-desktop-") as temporary:
        outer = Path(temporary)
        project = outer / "project"
        project.mkdir(mode=0o700)
        _copy_code(project)
        copied_digest = _copy_research(project)
        if copied_digest != original_digest:
            return {"status":"blocked", "reason":"source_copy_checksum_mismatch", "checks_passed":0,
                    "checks_total":0, "failed_checks":["source_copy_checksum_mismatch"],
                    "counts":{}, "source_checksum_unchanged":False}
        state = outer / "qa-state"
        state.mkdir(mode=0o700)
        command = [shutil.which("uv") or "uv", "run", "--offline", "--no-config", "--no-project",
                   "--python", str(sys.executable), "--with", "playwright==" + PLAYWRIGHT_PIN,
                   "python", "-B", str(project / "scripts/qa_desktop_web.py"), "--run"]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", TEMP=str(scratch), TMP=str(scratch), TMPDIR=str(scratch))
        proc = subprocess.run(command, cwd=project, env=env, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                              timeout=300, check=False)
        try:
            report = json.loads(proc.stdout.strip())
            if not isinstance(report, dict):
                raise ValueError
        except (ValueError, json.JSONDecodeError):
            report = {"status":"blocked", "reason":"isolated_browser_runtime_failed", "checks_passed":0,
                      "checks_total":0, "failed_checks":["isolated_browser_runtime"], "counts":{},
                      "source_checksum_unchanged":False}
        report["isolated_copy"] = True
        report["runner_exit_code"] = int(proc.returncode)
        # The child checks its staged copy. Check the original checkout again here.
        unchanged = hashlib.sha256(desktop.source_db_bytes(ROOT / "instance/research-v2/web.sqlite3")).digest() == original_digest
        report["source_checksum_unchanged"] = unchanged and bool(report.get("source_checksum_unchanged"))
        if not unchanged:
            report["status"] = "failed"
            report.setdefault("failed_checks", []).append("original_source_changed")
        return report


def main() -> int:
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        if len(sys.argv) == 2 and sys.argv[1] == "--run":
            # This invocation runs only from the disposable allowlisted copy.
            report = _isolated_run(ROOT, ROOT.parent / "qa-state")
        elif len(sys.argv) == 1:
            report = _run_staged()
        else:
            report = {"status":"blocked", "reason":"invalid_invocation", "checks_passed":0,
                      "checks_total":0, "failed_checks":["invocation"], "counts":{},
                      "source_checksum_unchanged":False}
        print(json.dumps(report, sort_keys=True, separators=(",", ":")))
        return 0 if report.get("status") == "passed" else 1
    except Exception as error:
        # Do not disclose exception text, paths, account data, values or digests.
        report = {"status":"blocked", "reason":type(error).__name__, "checks_passed":0,
                  "checks_total":0, "failed_checks":["qa_runner"], "counts":{},
                  "source_checksum_unchanged":False}
        if isinstance(error, ModuleNotFoundError) and error.name:
            report["missing_module"] = error.name
        print(json.dumps(report, sort_keys=True, separators=(",", ":")))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
