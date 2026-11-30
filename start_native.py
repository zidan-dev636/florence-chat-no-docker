"""Native Windows launcher; no Docker or PowerShell needed."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import struct

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

def main():
    if sys.version_info[:2] != (3, 12) or struct.calcsize('P') != 8:
        raise SystemExit('Use 64-bit Python 3.12. Recreate venv-native if necessary.')
    if sys.prefix == sys.base_prefix:
        raise SystemExit('Run start.bat to use the isolated virtual environment.')
    req = ROOT / 'requirements-windows.txt'
    stamp = Path(sys.prefix) / '.florence-requirements'
    digest = hashlib.sha256(req.read_bytes()).hexdigest()
    if not stamp.exists() or stamp.read_text().strip() != digest or '--repair' in sys.argv:
        print('Installing native dependencies...', flush=True)
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'])
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--prefer-binary', '-r', str(req)])
        subprocess.check_call([sys.executable, '-m', 'pip', 'check'])
        stamp.write_text(digest)
    envfile = ROOT / '.env'
    if not envfile.exists():
        shutil.copyfile(ROOT / '.env.example', envfile)
    from dotenv import load_dotenv
    load_dotenv(envfile, encoding='utf-8-sig')
    os.environ.setdefault('ODYSSEUS_ADMIN_USER', 'admin')
    os.environ.setdefault('ODYSSEUS_ADMIN_PASSWORD', 'admin123')
    os.environ.setdefault('FLORENCE_CHROMA_MODE', 'local')
    os.environ.setdefault('AUTH_ENABLED', 'true')
    os.environ.setdefault('LOCALHOST_BYPASS', 'false')
    os.environ.setdefault('SECURE_COOKIES', 'false')
    os.environ.setdefault('ODYSSEUS_SKIP_RUN_HINT', '1')
    # Load configuration before setup imports path/database constants.
    import setup
    setup.create_dirs()
    setup.init_database()
    if setup.create_default_admin() not in ('created', 'exists'):
        raise SystemExit('Admin setup failed; check .env and data folder permissions.')
    port = int(os.getenv('APP_PORT', '7000'))
    if not 1 <= port <= 65535:
        raise SystemExit('APP_PORT must be between 1 and 65535.')
    print(f'Florence: http://localhost:{port} (Ctrl+C to stop)', flush=True)
    return subprocess.call([sys.executable, '-m', 'uvicorn', 'app:app', '--host', '127.0.0.1', '--port', str(port)])

if __name__ == '__main__':
    raise SystemExit(main())
