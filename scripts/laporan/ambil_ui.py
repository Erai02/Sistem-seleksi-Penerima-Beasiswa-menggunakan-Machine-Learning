"""Ambil dua gambar publik dari aplikasi lokal; tidak login atau mengirim data."""
import argparse
import hashlib
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/03-laporan/gambar'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port', type=int, default=5000)
    p.add_argument('--browser', default='chrome', help='chrome, msedge, atau chromium')
    args = p.parse_args()
    base = f'http://127.0.0.1:{args.port}'
    OUT.mkdir(parents=True, exist_ok=True)
    obs = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=None if args.browser == 'chromium' else args.browser)
        page = browser.new_page(viewport={'width': 1080, 'height': 720}, device_scale_factor=1)
        page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base + '/') and r.request.method == 'GET' else r.abort())
        for name, path, h in [('beranda', '/', 'Pahami penilaian'), ('prediksi', '/prediksi', 'Periksa prediksi Anda')]:
            if path == '/':
                assert page.goto(base + path).ok
            else:
                page.get_by_role('link', name='Buka mode prediksi').click()
                page.wait_for_url(base + path)
                assert page.locator('fieldset:not([disabled])').count() == 1, 'Butuh snapshot dengan model aktif.'
                assert page.locator('[name^="C"]').count() == 5
            assert h in page.locator('h1').inner_text()
            page.screenshot(path=OUT / f'{name}.png', full_page=True, animations='disabled')
            obs.append({'gambar': name + '.png', 'rute': path, 'interaksi': 'GET' if path == '/' else 'Klik tautan mode prediksi; tanpa submit', 'judul': page.locator('h1').inner_text().replace('\n', ' '), 'sha256': hashlib.sha256((OUT / f'{name}.png').read_bytes()).hexdigest()})
        result = {'browser': browser.version, 'viewport_css_px': [1080, 720], 'sumber': 'Flask lokal; halaman publik, tanpa akun dan tanpa data yang diisikan', 'gambar': obs}
        browser.close()
    (OUT / 'observasi.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
