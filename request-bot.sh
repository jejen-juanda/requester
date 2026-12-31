#!/bin/sh

PROGNAME=request-bot.py
PROGDIR=$(dirname "$(readlink -f "$0")")
LD_LIBRARY_PATH=$PROGDIR:$LD_LIBRARY_PATH
export LD_LIBRARY_PATH
# Kode masih memakai API python-telegram-bot v13; abaikan paket user-site
# yang lebih baru agar versi sistem yang kompatibel yang digunakan.
PYTHONNOUSERSITE=1
export PYTHONNOUSERSITE
python3 "$PROGDIR/$PROGNAME" "$@"

