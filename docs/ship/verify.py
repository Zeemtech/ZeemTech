"""Check this guide and the profile README using a local Git checkout."""
from pathlib import Path
import subprocess
import sys

base = sys.argv[1] if len(sys.argv) > 1 else '6d1cbae29aa3b1fa5a8556a72d1f6ff3263388e5'
if len(base) != 40 or any(c not in '0123456789abcdef' for c in base):
    sys.exit('Provide the full base commit SHA.')
guide = Path(__file__).with_name('README.md').read_text(encoding='utf8')
for term in ('$zeemtech-ship', 'OWNER/REPO', 'dry run', 'draft pull request', '## Recovery'):
    if term not in guide:
        sys.exit('Missing guide text: ' + term)
original = subprocess.run(['git', 'show', base + ':README.md'], capture_output=True)
if original.returncode:
    sys.exit('Run from a checkout with the base commit available.')
if Path('README.md').read_bytes() != original.stdout:
    sys.exit('The profile README differs from the base commit.')
print('Guide checks passed. Profile README unchanged.')
