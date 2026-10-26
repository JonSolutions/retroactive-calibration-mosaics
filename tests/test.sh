#!/bin/sh
set -u
mkdir -p /logs/verifier
rm -f /logs/verifier/ctrf.json /logs/verifier/junit.xml
printf '0\n' > /logs/verifier/reward.txt
if python -m pytest --help 2>/dev/null | grep -q -- '--ctrf'; then
    python -m pytest -q /tests/test_cases.py --ctrf /logs/verifier/ctrf.json
    outcome=$?
else
    # Local, offline compatibility path. The verifier Dockerfile always pins the real plugin.
    python -m pytest -q /tests/test_cases.py --junitxml=/logs/verifier/junit.xml
    outcome=$?
    python /tests/ctrf_fallback.py /logs/verifier/junit.xml /logs/verifier/ctrf.json || true
fi
if [ ! -s /logs/verifier/ctrf.json ]; then
    printf '{"results":{"tool":{"name":"pytest"},"summary":{"tests":1,"passed":0,"failed":1,"skipped":0,"pending":0,"other":0,"start":0,"stop":0},"tests":[{"name":"pytest startup","status":"failed","duration":0}]}}\n' > /logs/verifier/ctrf.json
fi
if [ "$outcome" -eq 0 ]; then
    printf '1\n' > /logs/verifier/reward.txt
fi
exit 0
