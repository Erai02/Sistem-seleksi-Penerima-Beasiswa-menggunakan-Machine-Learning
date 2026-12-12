"""Factory untuk snapshot v2 terverifikasi atau DB v2 baru yang terpisah."""
import hashlib
import json
import os
from pathlib import Path
from . import create_app as base_factory


def create_app():
    root=(Path(__file__).resolve().parents[1]/'instance').resolve()
    mode=os.environ.get('RELATIONAL_SNAPSHOT','research-v2')
    directory=(root/mode).resolve()
    if directory.parent != root: raise RuntimeError('Lokasi bukan subfolder langsung di instance/.')
    training=directory == (root/'latihan-v2').resolve()
    final=directory == (root/'research-v2').resolve()
    if training:
        directory.mkdir(parents=True, exist_ok=True)
        uri=os.environ.get('RELATIONAL_DATABASE_URL') or 'sqlite:///'+(directory/'web.sqlite3').as_posix()
    else:
        if not (directory/'migration.json').is_file() or not (directory/'web.sqlite3').is_file():
            raise RuntimeError('Snapshot relasional belum terverifikasi. Lihat README untuk migrasi ke folder baru.')
        uri='sqlite:///'+(directory/'web.sqlite3').as_posix()
    summary = directory/'summary.json' if not training else None
    extra = os.environ.get('VALIDATION_SNAPSHOT') or ('validasi-berikut' if final else None)
    if final and extra != 'validasi-berikut':
        raise RuntimeError('research-v2 hanya memakai validasi-berikut. Lepas VALIDATION_SNAPSHOT yang lama.')
    if summary is not None and extra:
        overlay = (root/extra).resolve()
        if overlay.parent != root or overlay == directory:
            raise RuntimeError('Folder evaluasi lanjutan tidak sesuai.')
        try:
            overlay_summary = overlay/'summary.json'
            provenance_bytes = (overlay/'provenance.json').read_bytes()
            if not overlay_summary.is_file():
                raise ValueError('Ringkasan overlay tidak tersedia.')
            if final:
                from .research_summary import final_summary_for
                baseline_bytes = summary.read_bytes()
                overlay_bytes = overlay_summary.read_bytes()
                active_run = (directory/'models/active').read_text(encoding='ascii').strip()
                if final_summary_for(baseline_bytes, overlay_bytes, active_run, provenance_bytes) is None:
                    raise ValueError('Ringkasan akhir atau model kelompok tidak cocok.')
            else:
                meta = json.loads(provenance_bytes)
                if meta['baseline_summary_sha256'] != hashlib.sha256(summary.read_bytes()).hexdigest():
                    raise ValueError('Baseline tidak cocok.')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise RuntimeError('Evaluasi lanjutan tidak lengkap atau berbeda baseline.') from exc
        summary = overlay_summary
    return base_factory({'SCHEMA_RELATIONAL':True, 'SQLALCHEMY_DATABASE_URI':uri,
                         'MODEL_DIR':str(directory/'models'),
                         'RESEARCH_SUMMARY': summary})
