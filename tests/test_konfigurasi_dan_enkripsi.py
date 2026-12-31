import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cryptography.fernet import Fernet

from functions.encryption import Enkripsi
from functions.konfigurasi import ambil_bagian, muat_konfigurasi


class UjiKonfigurasi(unittest.TestCase):
    def test_file_tidak_ada_menghasilkan_dict_kosong(self):
        with tempfile.TemporaryDirectory() as folder:
            jalur = Path(folder) / "tidak-ada.json"
            with patch.dict(os.environ, {"REQUESTER_CONFIG": str(jalur)}):
                self.assertEqual(muat_konfigurasi(), {})

    def test_json_rusak_memberi_error_jelas(self):
        with tempfile.TemporaryDirectory() as folder:
            jalur = Path(folder) / "config.json"
            jalur.write_text("{rusak", encoding="utf-8")
            with patch.dict(os.environ, {"REQUESTER_CONFIG": str(jalur)}):
                with self.assertRaises(RuntimeError):
                    muat_konfigurasi()

    def test_ambil_bagian_yang_bukan_dict(self):
        self.assertEqual(ambil_bagian({"telegram": "salah"}, "telegram"), {})

    def test_config_contoh_valid_dan_tanpa_rahasia(self):
        akar = Path(__file__).resolve().parent.parent
        isi = json.loads((akar / "config.example.json").read_text(encoding="utf-8"))
        self.assertEqual(isi["telegram"]["token"], "")
        self.assertEqual(isi["enkripsi"]["kunci_fernet"], "")


class UjiEnkripsi(unittest.TestCase):
    def test_enkripsi_dan_dekripsi(self):
        enkripsi = Enkripsi(Fernet.generate_key())
        data = "permintaan rahasia".encode("utf-8")
        self.assertEqual(enkripsi.decrypt(enkripsi.encrypt(data)), data)

    def test_kunci_kosong_memberi_error_jelas(self):
        with self.assertRaises(RuntimeError):
            Enkripsi("").encrypt(b"data")

    def test_kunci_salah_tidak_dapat_mendekripsi(self):
        data_terenkripsi = Enkripsi(Fernet.generate_key()).encrypt(b"data")
        with self.assertRaises(RuntimeError):
            Enkripsi(Fernet.generate_key()).decrypt(data_terenkripsi)


if __name__ == "__main__":
    unittest.main()
