"""Prepare mounted volume, drop privileges, then run one Gunicorn worker."""
import os
from pathlib import Path
root = Path("/data")
if os.environ.get("RAILWAY_VOLUME_MOUNT_PATH") != "/data" or not root.is_dir():
    raise RuntimeError("Research requires its dedicated Railway volume at /data")
os.umask(0o077)
if os.getuid() == 0:
    os.chown(root, 10001, 10001)
    os.chmod(root, 0o700)
    os.setgroups([])
    os.setgid(10001)
    os.setuid(10001)
os.execvp("gunicorn", ["gunicorn", "--bind", "0.0.0.0:" + os.environ.get("PORT","8080"),
    "--workers","1","--threads","4","--timeout","120","--access-logfile","-","cloud_research:app"])
