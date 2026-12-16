"""Restricted cloud research view. Preserve research score matrix and original group model."""
import csv
import hashlib
import io
import os
from pathlib import Path
from statistics import median
import joblib
import sklearn
import numpy
from flask import request, abort, g, redirect, url_for
from werkzeug.security import check_password_hash
from app import create_app
from app.store import db, User, add_records, freeze_run, matrix, signature, spec, convert, run_model
from app.relational import initialize
from app.accounts import account_write, add_account
from app.security import account_hash, retire_sessions
from app.research_summary import validation_for
from ml.engine import rank

ROOT = Path("/data")
ASSETS = Path(__file__).resolve().parent / "research_assets"
RUN = "0870696ed2cf4f8cb0023decaa7ce3fa"
SIG = "21316c1cbbe12ecd4887a4cc102015b9c85b74e906238c5cc54a8f9b30d4b818"
MODEL_SHA = "766d1817fb29c5116e7fd57ef32ed4d61f485297d028a564b28c227bbaa9af6e"
CODES = ["C1","C2","C3","C4","C5"]
# Representatives of each approved conversion category; not original survey values.
REP = [
    ["2.8","3.1","3.4","3.6","3.9"],
    ["500000","1500000","2500000","4000000","6000000"],
    ["1","2","3","4","5"],
    ["Tidak ada","Tingkat Jurusan/Fakultas","Tingkat Regional/Provinsi","Tingkat Nasional","Tingkat Internasional"],
    ["Tidak mengikuti organisasi","Anggota pasif","Anggota aktif","Pengurus / Koordinator Divisi","Pengurus Inti (Ketua / Wakil / Sekretaris / Bendahara)"],
]
def load_scores():
    with (ASSETS / "scores.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = [(r["id_alternatif"], [int(r[k]) for k in CODES]) for r in csv.DictReader(f)]
    rows.sort()
    if len(rows)!=110 or len({k for k,_ in rows})!=110 or any(not all(1<=x<=5 for x in v) for _,v in rows):
        raise RuntimeError("Invalid research score matrix")
    return rows

def make_app():
    key = os.environ.get("SECRET_KEY", "")
    if len(key)<32: raise RuntimeError("Missing strong SECRET_KEY")
    expected = load_scores()
    model_bytes = (ASSETS/"model.joblib").read_bytes()
    if hashlib.sha256(model_bytes).hexdigest()!=MODEL_SHA: raise RuntimeError("Group model checksum mismatch")
    if sklearn.__version__!="1.8.0" or numpy.__version__!="2.5.5": raise RuntimeError("Research model runtime version mismatch")
    bundle = joblib.load(io.BytesIO(model_bytes))
    if (bundle.get("cohort"),bundle.get("run_id"),bundle.get("parameter_signature")) != ("kelompok",RUN,SIG):
        raise RuntimeError("Group model identity mismatch")
    validation=(ASSETS/"validation.json").read_bytes()
    if not validation_for(validation,RUN): raise RuntimeError("Validation summary mismatch")
    site=create_app({
        "SCHEMA_RELATIONAL":True,"SQLALCHEMY_DATABASE_URI":"sqlite:///"+str(ROOT/"research.sqlite3"),
        "SQLALCHEMY_ENGINE_OPTIONS":{"hide_parameters":True},
        "MODEL_DIR":str(ASSETS),"LOCAL_ACCOUNT_MODE":False,"RESEARCH_DESKTOP":True,
        "CLOUD_RESEARCH":True,"INDIVIDUAL_ENABLED":True,"INDIVIDUAL_DIR":str(ROOT/"individual"),
        "RESEARCH_SUMMARY":validation,"PORTABLE_METRICS":(ASSETS/"metrics.json").read_bytes(),
        "SESSION_COOKIE_SECURE":True,"SESSION_COOKIE_NAME":"ruang_beasiswa_research",
    })
    site.extensions["portable_group"]=(RUN,bundle)
    with site.app_context():
        initialize()
        cols=spec()
        if signature(cols)!=SIG or bundle["specs"]!=cols: raise RuntimeError("Criterion configuration mismatch")
        if db.session.scalar(db.select(db.func.count()).select_from(run_model()))==0:
            if db.session.scalar(db.select(db.func.count()).select_from(__import__("app.store",fromlist=["Student"]).Student))!=0:
                raise RuntimeError("Incomplete existing database; no overwrite")
            records=[(code,{k:REP[j][v[j]-1] for j,k in enumerate(CODES)}) for code,v in expected]
            add_records(records)
            db.session.flush()
            codes, scores=matrix(cols)
            if list(zip(codes,scores))!=expected: raise RuntimeError("Score conversion mismatch")
            threshold=median(r["s"] for r in rank(codes,scores,cols))
            db.session.add(freeze_run(signature(cols),dict(specs=cols,rows=rank(codes,scores,cols,threshold),
                threshold=threshold,model_run=None,matrix=dict(zip(codes,scores)),basis="median_seluruh_alternatif")))
            db.session.commit()
        codes,scores=matrix(cols)
        if list(zip(codes,scores))!=expected: raise RuntimeError("Persistent research matrix changed")
        for name,role,var in [("admin","admin","CLOUD_ADMIN_PASSWORD"),("user","penilai","CLOUD_PENILAI_PASSWORD")]:
            pwd=os.environ.get(var,"")
            with account_write():
                u=db.session.scalar(db.select(User).filter_by(username=name))
                if not 16<=len(pwd)<=128 or not pwd.strip():
                    if u is None: raise RuntimeError("Initial staff password must contain 16-128 characters")
                    site.logger.warning("Invalid staff password variable; keeping existing account unchanged")
                elif u is None:
                    add_account(name,role,pwd,pwd)
                elif not check_password_hash(u.password_hash,pwd):
                    u.password_hash=account_hash(pwd,pwd)
                    retire_sessions(u)
        db.session.remove()

    @site.before_request
    def restricted():
        if request.endpoint in ("static","healthz","web.login","web.index"):
            if request.endpoint=="web.login" and request.method=="POST":
                ticket,retry=site.extensions["local_login_budget"].reserve()
                if retry: abort(429,description="Terlalu banyak percobaan masuk.")
                g.cloud_ticket=ticket
            return
        if g.user is None: return redirect(url_for("web.login"))

    @site.after_request
    def login_budget(response):
        if getattr(g,"cloud_ticket",None) is not None and response.status_code in (302,303):
            site.extensions["local_login_budget"].succeeded(g.cloud_ticket)
        return response

    @site.get("/healthz")
    def healthz():
        return {"status":"ok","mode":"restricted-research"}

    return site

app=make_app()
