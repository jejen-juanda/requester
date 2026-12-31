"""Enkripsi file request dengan kunci dari konfigurasi lokal."""

from __future__ import annotations

from cryptography.fernet import Fernet, InvalidToken

from Globals import kunci_enkripsi


class Enkripsi:
    """Pembungkus Fernet yang baru membaca kunci saat benar-benar dipakai."""

    def __init__(self, kunci: str | bytes | None = None) -> None:
        self._kunci = kunci
        self._fernet: Fernet | None = None

    def _ambil_fernet(self) -> Fernet:
        if self._fernet is not None:
            return self._fernet
        kunci = self._kunci if self._kunci is not None else kunci_enkripsi
        if not kunci:
            raise RuntimeError(
                "Kunci Fernet belum diisi. Isi enkripsi.kunci_fernet di config.json "
                "atau environment REQUESTER_FERNET_KEY."
            )
        kunci_bytes = kunci.encode("utf-8") if isinstance(kunci, str) else kunci
        try:
            self._fernet = Fernet(kunci_bytes)
        except (TypeError, ValueError) as galat:
            raise RuntimeError("Kunci Fernet di konfigurasi tidak valid") from galat
        return self._fernet

    def encrypt(self, data: bytes) -> bytes:
        """Enkripsi data bytes agar kompatibel dengan pemakaian lama."""
        return self._ambil_fernet().encrypt(data)

    def decrypt(self, data: bytes) -> bytes:
        """Dekripsi data bytes dan beri pesan jelas bila kunci tidak cocok."""
        try:
            return self._ambil_fernet().decrypt(data)
        except InvalidToken as galat:
            raise RuntimeError(
                "Data tidak dapat didekripsi. Kunci mungkin sudah dirotasi atau file rusak."
            ) from galat


# Nama lama dipertahankan agar modul lain tidak perlu diubah sekaligus.
Encryption = Enkripsi()
