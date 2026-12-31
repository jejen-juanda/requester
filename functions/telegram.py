"""Klien Telegram yang hanya dibuat bila token sudah dikonfigurasi."""

from telegram import Bot

from Globals import token

notifier = Bot(token) if token else None
