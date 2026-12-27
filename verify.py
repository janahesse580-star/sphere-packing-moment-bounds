"""Check the published bytes, rerun the accompanying examples, and optionally rebuild PDFs."""
from __future__ import annotations
import argparse
import difflib
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent


def integrity():
    lines = (BASE / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    seen = set()
    for line in lines:
        digest, name = line.split('  ', 1)
        src = (BASE / name).resolve()
        if (BASE not in src.parents or name in seen or
                not re.fullmatch('[0-9a-f]{64}', digest)):
            raise ValueError('Invalid manifest entry ' + name)
        if hashlib.sha256(src.read_bytes()).hexdigest() != digest:
            raise ValueError('Digest mismatch ' + name)
        seen.add(name)
    print(f'Checked {len(seen)} file digests.')
    return seen


def examples(names, allow_differences):
    scripts = sorted(name for name in names if name.startswith('code/') and name.endswith('.py'))
    if not scripts:
        raise RuntimeError('Missing test programs.')
    for name in scripts:
        path = BASE / name
        log = BASE / 'results' / path.relative_to(BASE / 'code').with_suffix('.txt')
        print('Running', name, flush=True)
        run = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(path)],
                             cwd=path.parent, capture_output=True, text=True, encoding='utf-8')
        if run.stderr:
            sys.stderr.write(run.stderr)
        if run.returncode:
            sys.stderr.write(run.stdout)
            raise RuntimeError(f'{name} exited with status {run.returncode}')
        ref = log.read_text(encoding='utf-8').rstrip().splitlines()
        got = run.stdout.rstrip().splitlines()
        if ref != got:
            print('\n'.join(difflib.unified_diff(ref, got, 'release', 'local', lineterm='')))
            if not allow_differences:
                raise ValueError('Output changed. Inspect the differences above.')
            print('Assertions passed, output differs from the reference log.')
        else:
            print('Passed. Output matches the reference log.')


def typeset(names):
    tool = shutil.which('tectonic')
    if not tool:
        raise RuntimeError('Install Tectonic or omit --pdf.')
    papers = sorted(name for name in names if name.startswith('paper/') and name.endswith('.tex'))
    if not papers:
        raise RuntimeError('Missing paper source.')
    for name in papers:
        with tempfile.TemporaryDirectory(dir=BASE) as directory:
            src = Path(directory) / Path(name).name
            shutil.copyfile(BASE / name, src)
            subprocess.run([tool, '-X', 'compile', '--untrusted', '--keep-logs', src.name],
                           cwd=directory, check=True)
            log = src.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
            warnings = [s for s in log.splitlines()
                        if re.search(r'Overfull|[Mm]issing character|undefined references|'
                                     r'multiply defined|Rerun to get|LaTeX Warning:', s)]
            if warnings:
                raise ValueError('\n'.join(warnings))
            data = src.with_suffix('.pdf').read_bytes()
            if not data.startswith(b'%PDF-') or b'%%EOF' not in data[-1024:]:
                raise RuntimeError('Invalid PDF output.')
            print('Compiled', name, f'({len(data)} PDF bytes).')


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--pdf', action='store_true', help='test the TeX build in a temporary directory')
    args.add_argument('--skip-examples', action='store_true', help='skip the Python examples')
    args.add_argument('--allow-output-differences', action='store_true',
                      help='display output differences and require only successful script exits')
    opts = args.parse_args()
    names = integrity()
    if not opts.skip_examples:
        examples(names, opts.allow_output_differences)
    if opts.pdf:
        typeset(names)
    print('Completed all requested checks.')


if __name__ == '__main__':
    main()
