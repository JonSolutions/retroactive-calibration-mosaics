"""Sealed behavioral verification. The submitting code runs as nobody, not as the grader."""
import json
import os
import pathlib
import resource
import signal
import stat
import subprocess
import sys
import tempfile

import pytest

from generator import cases
from ground import grade_case


SOURCE = pathlib.Path('/app/rebuilder.py')
CASES = cases()


def _unprivileged():
    os.setgroups([])
    os.setgid(65534)
    os.setuid(65534)
    resource.setrlimit(resource.RLIMIT_CPU, (7, 7))
    resource.setrlimit(resource.RLIMIT_AS, (384 * 1024 * 1024, 384 * 1024 * 1024))
    os.setsid()


@pytest.mark.parametrize('case', CASES, ids=[x['case_id'] for x in CASES])
def test_scientific_reduction(case):
    assert SOURCE.exists(), 'collected source absent'
    info = SOURCE.lstat()
    assert stat.S_ISREG(info.st_mode), 'only a regular source file may be collected'
    assert info.st_size < 1048576, 'source must be smaller than 1 MiB'
    expected = grade_case(case)
    working = pathlib.Path(tempfile.mkdtemp(prefix='mosaic-case-', dir='/tmp'))
    try:
        # The grader owns the sealed modules and uses the child account only for the input/output folder.
        os.chown(working, 65534, 65534)
        os.chmod(working, 0o700)
        input_file = working / 'input.json'
        output_file = working / 'output.json'
        input_file.write_text(json.dumps(case, separators=(',', ':')), encoding='utf8')
        os.chmod(input_file, 0o644)
        run = subprocess.run([sys.executable, '-I', str(SOURCE), str(input_file), str(output_file)],
                             cwd=str(working), env={'PATH': '/usr/local/bin:/usr/bin:/bin',
                                                    'PYTHONHASHSEED': '0', 'HOME': '/nonexistent'},
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8,
                             preexec_fn=_unprivileged, check=False)
        assert run.returncode == 0, ('candidate execution failed: '
                                     + run.stderr.decode('utf8', errors='replace')[-1600:])
        assert output_file.exists(), 'missing output JSON'
        metadata = output_file.lstat()
        assert stat.S_ISREG(metadata.st_mode), 'output is not a regular file'
        assert metadata.st_size < 1048576, 'output exceeds 1 MiB'
        result = json.loads(output_file.read_text(encoding='utf8'))
        assert result == expected, 'exact historical mosaics, accepted scan IDs, or interactions disagree'
    finally:
        for entry in working.iterdir():
            if entry.is_file() or entry.is_symlink():
                entry.unlink(missing_ok=True)
        working.rmdir()
