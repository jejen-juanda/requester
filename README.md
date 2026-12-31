# Requester

Bot Telegram dan TeamTalk untuk menerima permintaan akun pengguna dan channel, lalu meneruskannya ke panel admin untuk ditinjau.

## Konfigurasi aman

Salin contoh konfigurasi menjadi file lokal yang tidak masuk Git:

```bash
cp config.example.json config.json
chmod 600 config.json
```

Isi `config.json` dengan token Telegram, daftar `admin_ids`, kunci Fernet baru, dan pengaturan TeamTalk. Jangan menulis token, password, atau kunci enkripsi langsung di kode dan jangan mengirimnya melalui chat.

Kunci Fernet baru dapat dibuat di komputer atau VPS sendiri:

```bash
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Simpan hasil perintah itu hanya di `config.json`. Kunci lama yang pernah terpublikasi di repositori harus dianggap terekspos dan tidak dipakai lagi untuk data baru. File request lama yang dienkripsi dengan kunci lama memerlukan migrasi terpisah sebelum kunci diganti di production.

Environment berikut dapat dipakai sebagai alternatif:

- `REQUESTER_CONFIG` untuk jalur file JSON khusus
- `TELEGRAM_BOT_TOKEN` untuk token Telegram
- `REQUESTER_FERNET_KEY` untuk kunci Fernet

## Menjalankan

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 request-bot.py
```

Dependensi proyek masih memakai versi lama, termasuk `python-telegram-bot` 13.11. Uji upgrade dependensi di lingkungan terpisah sebelum menerapkannya ke production.

## Pengujian

```bash
python3 -m unittest discover -s tests -v
```
