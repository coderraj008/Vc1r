"""
Centralized configuration for the VC-to-VC forwarding userbot.

All environment variables are read exactly once, validated, and exposed
as typed module-level constants so every other module can simply do
`import config` and use `config.API_ID`, etc.
"""

import os
import sys

from dotenv import load_dotenv

load_dotenv()


def _require(name: str) -> str:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        sys.exit(f"[config] Missing required environment variable: {name}")
    return value.strip()


def _require_int(name: str) -> int:
    raw = _require(name)
    try:
        return int(raw)
    except ValueError:
        sys.exit(f"[config] Environment variable {name} must be an integer, got: {raw!r}")


# ---- Telegram credentials -------------------------------------------------
API_ID: int = _require_int("30843725")
API_HASH: str = _require("e33ae74e83bc77019712d86cd0bb5bce")
BOT_TOKEN: str = _require("8846470955:AAGb2-kQ3KuPVp64CxlbA-Y3wjBrO6_QXfA")
STRING_SESSION: str = _require("BQHWo00AqgVDMfYKF5EC86y5vkqxLag7BuaCz3reBSek7rQbkw9w3N9wV6ZpBl7NMmflGk0_8LEThrdcGzh9_boPwa_046fFa76rvhiIoSGYIjIZmemS6uwmwSuCbx0KpburjhQZ_vk7LHhIOcWjQxwPthJZYPk-aIrqVx6q7VwOpomtl1I9Y_hOTHAa_8wwG_GTbaxeBAQVaKG6PdCZiWopmHGbyMFWegj9vEeVpUPGZkUiep9YhosR2X9yer0xqydue52bl_usrdBXTSMmd3M5iEPdXwMiTjts-VDE6t4OLcaRt9iFdWsfOlJQclUK8Ij_mMWkLfXFNyhH5HYaLC4fRtjycwAAAAG5Tb1-AA")
OWNER_ID: int = _require_int("8798219147")

# ---- Group configuration ---------------------------------------------------
RECORD_GROUP: int = _require_int("-1003826986862")
LOGGER_GROUP: int = _require_int("-1003826986862")

# ---- Database ---------------------------------------------------------------
MONGO_URI: str = _require("mongodb+srv://patelgyts_db_user:Test%4012345@patel.hf7pz9s.mongodb.net/patel?appName=patel")
DB_NAME: str = _require("patelgyts_db_user")

# ---- Audio bridge -------------------------------------------------------
PULSE_SINK_NAME: str = os.environ.get("PULSE_SINK_NAME", "vcrelay").strip() or "vcrelay"

# ---- Filesystem -------------------------------------------------------------
WORK_DIR: str = os.environ.get("WORK_DIR", "/tmp/vc_forward_bot").strip() or "/tmp/vc_forward_bot"
LOG_DIR: str = os.path.join(WORK_DIR, "logs")
PIPE_DIR: str = os.path.join(WORK_DIR, "pipes")
RECORDINGS_DIR: str = os.path.join(WORK_DIR, "recordings")
SCREEN_SHARE_DEVICE: str = os.environ.get("SCREEN_SHARE_DEVICE", ":1.0")

for _directory in (WORK_DIR, LOG_DIR, PIPE_DIR, RECORDINGS_DIR):
    os.makedirs(_directory, exist_ok=True)

# ---- Audio defaults -----------------------------------------------------
DEFAULT_LEVEL: int = 5   # 1-25
DEFAULT_BASS: int = 0    # 0-15
MIN_LEVEL, MAX_LEVEL = 1, 25
MIN_BASS, MAX_BASS = 0, 15

SESSION_NAME_ASSISTANT = "assistant_session"
SESSION_NAME_BOT = "bot_session"
