from pathlib import Path

BOT_DIR: Path = Path(__file__).resolve().parent
PROJECT_ROOT: Path = BOT_DIR.parents[1]
COGS_DIR: Path = BOT_DIR / "cogs"
ASSETS_DIR: Path = BOT_DIR / "assets"
LEGACY_DATA_FILE: Path = PROJECT_ROOT / "data" / "all_data.json"
