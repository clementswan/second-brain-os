"""Read an optional private configuration. No credentials belong here."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

config_path = os.getenv("SECOND_BRAIN_CONFIG")
CONFIG = json.loads(Path(config_path).read_text(encoding="utf-8-sig")) if config_path else {}
VAULT = Path(CONFIG.get("vault_path", ".")).expanduser().resolve()
OPERATOR = CONFIG.get("operator", "Vault Keeper")
REVIEWER = CONFIG.get("reviewer", "owner")


def today():
    zone = CONFIG.get("timezone")
    if zone == "UTC":
        return datetime.now(timezone.utc).date()
    return datetime.now(ZoneInfo(zone) if zone else None).date()
