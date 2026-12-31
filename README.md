# Study Bot — Advanced Package

## What changed
- Existing `bot.py` logic, handlers, menus, database functions and admin features are preserved.
- Only configuration declarations were moved to `config.py`; `AUTO_DELETE_SECONDS` is also read from config.
- `requirements.txt` retains the dependency used by the original bot.

## Setup
1. Upload all files from this folder to the same directory on your host.
2. Install dependencies: `pip install -r requirements.txt`.
3. Set `BOT_TOKEN` and `ADMIN_ID` in your host's environment-variable/settings page.
4. Optionally set `ADMIN_IDS`, `DB_FILE`, `EMOJI_FILE`, `ENABLE_PREMIUM_EMOJI`, `LIFETIME_DAYS`, and `AUTO_DELETE_SECONDS`.
5. Start the bot using `python bot.py`.

Do not upload a real token to GitHub or share it in screenshots. The token previously embedded in the source should be revoked in BotFather and replaced with a newly generated token.

## Important
This package has passed Python syntax compilation. A live Telegram start/payment/course-delivery test was not performed because it requires your new token, host configuration, and Telegram channel permissions. Existing plan approval behaviour is unchanged.
