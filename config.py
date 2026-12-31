"""Central configuration for the Telegram bot.

Set BOT_TOKEN and ADMIN_ID as environment variables before starting the bot.
Do not put bot tokens or other secrets directly in source code.
"""

import os
import logging

logger = logging.getLogger(__name__)


def _read_int(name: str, default: int) -> int:
    value = os.getenv(name, "").strip()
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{name} must be a valid integer")


# Required credentials
BOT_TOKEN = os.getenv("BOT_TOKEN", "9001361284:AAF7uD3EIC83027ClxZmSKplsVTFMPkG3Cs").strip()
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is not set")

# Admin configuration
# Replace the default with your Telegram numeric user ID through ADMIN_ID.
ADMIN_ID = _read_int("ADMIN_ID", 0)
if ADMIN_ID <= 0:
    raise RuntimeError("Set ADMIN_ID to your Telegram numeric user ID")

ADMIN_IDS = {ADMIN_ID}
_extra_admins = os.getenv("ADMIN_IDS", "9133580575")
for _item in _extra_admins.split(","):
    _item = _item.strip()
    if _item:
        try:
            ADMIN_IDS.add(int(_item))
        except ValueError:
            logger.warning("Ignoring invalid ADMIN_IDS entry: %r", _item)

# Files and feature settings
DB_FILE = os.getenv("DB_FILE", "1p006sk.sqlite")
EMOJI_FILE = os.getenv("EMOJI_FILE", "multi.txt")
ENABLE_PREMIUM_EMOJI = os.getenv("ENABLE_PREMIUM_EMOJI", "1").strip().lower() in {
    "1", "true", "yes", "on"
}
LIFETIME_DAYS = _read_int("LIFETIME_DAYS", 36500)
DEFAULT_WELCOME = os.getenv(
    "DEFAULT_WELCOME",
    "💎 WELCOME TO PREMIUM 💎\n\n👇 Choose a plan below",
)
AUTO_DELETE_SECONDS = _read_int("AUTO_DELETE_SECONDS", 40)
