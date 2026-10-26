#!/bin/sh
set -eu
cp /solution/rebuilder.py /app/rebuilder.py
chmod 644 /app/rebuilder.py
python -I /app/rebuilder.py /app/data/example.json /app/data/reference-check.json
