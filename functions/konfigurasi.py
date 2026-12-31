"""Pembaca konfigurasi JSON lokal yang tidak boleh masuk ke Git."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


AKAR_PROYEK = Path(__file__).resolve().parent.parent


def jalur_konfigurasi() -> Path:
    """Ambil jalur config.json atau jalur khusus dari environment."""
    jalur_khusus = os.environ.get("REQUESTER_CONFIG")
    if jalur_khusus:
        return Path(jalur_khusus).expanduser()
    return AKAR_PROYEK / "config.json"


def muat_konfigurasi() -> dict[str, Any]:
    """Muat konfigurasi JSON. File yang belum ada menghasilkan dict kosong."""
    jalur = jalur_konfigurasi()
    if not jalur.is_file():
        return {}
    try:
        isi = json.loads(jalur.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as galat:
        raise RuntimeError(f"Konfigurasi tidak dapat dibaca: {jalur}") from galat
    if not isinstance(isi, dict):
        raise RuntimeError("Isi config.json harus berupa objek JSON")
    return isi


def ambil_bagian(konfigurasi: dict[str, Any], nama: str) -> dict[str, Any]:
    """Ambil satu bagian konfigurasi sebagai dict dengan aman."""
    bagian = konfigurasi.get(nama, {})
    return bagian if isinstance(bagian, dict) else {}
