"""Use preserved packages after the desktop app retires a bundled Python runtime.

Invoke with a currently installed Python 3.12 executable. Does not edit either venv.
Example: <python> scripts/run_preserved_env.py --env cpu -m unittest discover -s tests -v
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--env', choices=('cpu','video'), required=True)
    args, command = parser.parse_known_args()
    if not command: parser.error('Supply a Python command, for example -m unittest')
    if sys.version_info[:2] != (3,12): parser.error('Preserved binary packages require Python 3.12')
    packages = ROOT / ('.venv-'+args.env) / 'Lib/site-packages'
    if not (packages/'sklearn').is_dir(): parser.error('Preserved packages are missing')
    env = os.environ.copy()
    # Child processes (including web-demo inference) inherit these paths too.
    env['PYTHONPATH'] = os.pathsep.join((str(packages),str(ROOT)))
    env['PYTHONNOUSERSITE'] = '1'
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    return subprocess.call([sys.executable,'-s',*command],env=env)

if __name__ == '__main__': sys.exit(main())
