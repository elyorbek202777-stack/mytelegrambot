# Telegram Bot (Heroku Deploy)

## Sozlash
1. Ushbu repozitoriyani GitHub'ga yuklang.
2. Heroku'da yangi app yarating va GitHub'dan deploy qiling.
3. Settings → Config Vars ichiga `BOT_TOKEN` qo'shing (BotFather bergan token).
4. Resources bo'limida worker'ni yoqing: `python bot.py`.

## Fayllar
- bot.py — Bot kodi
- requirements.txt — Kutubxonalar
- Procfile — Heroku ishga tushirish fayli
