#!/usr/bin/env bash
# Menjalankan seluruh simulasi dan uji V&V (Mac/Linux), memakai lingkungan virtual .venv.
set -e
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
. .venv/bin/activate
echo "[1/3] Memasang paket..."
python -m pip install -q -r requirements.txt
echo "[2/3] Menjalankan eksperimen semua skenario..."
python src/experiment.py
echo "[3/3] Menjalankan uji V&V..."
python src/vv_tests.py
echo "Selesai. Lihat hasil di folder results."
