# Spec 001: Monorepo Structure & Packaging (`/merge-repos`)

- **Status:** Approved
- **Branch:** `feat/monorepo-structure` (from `master` @ `c001b77`)
- **Workflow:** `/merge-repos`
- **Scope:** Reorganize merged repositories into the layered monorepo layout (`src/bot`, `src/services`, `src/repositories`, `infra/*`, `alembic`, `tests`) without rewriting business logic or migrating JSON storage to PostgreSQL/Redis yet.

---

## 1. Current Repository Audit

### 1.1 Git Branch State
- `master` is at `c001b77` (`Merge pull request #1 from Freeman7732/feat/merge-cogs`), containing all merged files from both repositories.
- Restructuring runs in dedicated branch `feat/monorepo-structure` branched directly from `master`.

### 1.2 File Inventory (on `feat/merge-cogs`)
| Current Path | Lines / Size | Audit Notes |
| --- | ---: | --- |
| `discordbot.py` | 209 lines | Bot entrypoint; uses relative `'all_data.json'`, `os.listdir('./cogs')`, `cogs.<ext>`, and hardcoded placeholder `client.run('input-token-here')` at module top level. |
| `all_data.json` | 104 lines | Legacy per-guild JSON state read/written across entrypoint and cogs. |
| `main_banner1.png` | 143 KB | Static image asset in root. |
| `main_banner2.png` | 425 KB | Static image asset opened via `Image.open(r'main_banner2.png')` in `cogs/useful.py`. |
| `requirements.txt` | 1 line | Lists only unpinned `discord.py`; omits `Pillow`, `requests`, `googletrans`, `youtube_dl`. |
| `Procfile` | 1 line | Legacy Heroku worker file (`worker: python discordbot.py`). |
| `runtime.txt` | 1 line | Legacy Heroku Python pin (`python-3.8.2`). |
| `cogs/README.md` | 2 lines | Legacy placeholder (`# Cogs`). |
| `cogs/automod.py` | 59 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/customization.py` | 1,299 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/dj.py` | 353 lines | Cog (`def setup`), imports `youtube_dl`, uses `all_data.json`, `os.listdir('./')`, and has invalid escape `\/` on line 238. |
| `cogs/economy.py` | 1,184 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/games.py` | 391 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/giveaways.py` | 2,060 lines | Cog (`def setup`), imports `requests`, `youtube_dl`, uses `all_data.json`. **Has a `SyntaxError` on line 24** (`non-default argument follows default argument` in `async def рулетка`). |
| `cogs/help_command.py` | 123 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/logs.py` | 152 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/lvl.py` | 205 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/moderation.py` | 3,647 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/private.py` | 117 lines | Cog (`def setup`), defines `filename = 'all_data.json'`. |
| `cogs/promo.py` | 66 lines | Cog (`def setup`), uses `all_data.json`. |
| `cogs/useful.py` | 1,195 lines | Cog (`def setup`), imports `PIL`, `requests`, `googletrans`, uses `all_data.json`, `main_banner2.png`, `bahnschrift.ttf`. |
| `cogs/testbot.py` | 26 lines | **Not a Cog!** No `Cog` class and no `setup()`; instantiates a standalone `commands.Bot` and calls `client.run(os.getenv("DISCORD_TOKEN"))` on import. Must **not** stay inside `src/bot/cogs/`. |

---

## 2. Target Directory Skeleton

```text
discord-bot/
├── alembic/
│   └── versions/
│       └── .gitkeep
├── data/
│   └── all_data.json                # Temporary legacy JSON store until /db-migration
├── infra/
│   ├── ansible/
│   │   └── .gitkeep
│   ├── docker/
│   │   └── .gitkeep
│   ├── helm/
│   │   └── .gitkeep
│   ├── jenkins/
│   │   └── .gitkeep
│   └── terraform/
│       └── .gitkeep
├── specs/
│   └── 001-monorepo-structure.md
├── src/
│   ├── __init__.py
│   ├── bot/
│   │   ├── __init__.py
│   │   ├── __main__.py              # Enables `python -m src.bot`
│   │   ├── main.py                  # Moved from discordbot.py
│   │   ├── paths.py                 # CWD-independent Path constants (COGS_DIR, ASSETS_DIR, LEGACY_DATA_FILE)
│   │   ├── assets/
│   │   │   ├── main_banner1.png
│   │   │   └── main_banner2.png
│   │   └── cogs/
│   │       ├── __init__.py
│   │       ├── automod.py
│   │       ├── customization.py
│   │       ├── dj.py
│   │       ├── economy.py
│   │       ├── games.py
│   │       ├── giveaways.py
│   │       ├── help_command.py
│   │       ├── logs.py
│   │       ├── lvl.py
│   │       ├── moderation.py
│   │       ├── private.py
│   │       ├── promo.py
│   │       └── useful.py
│   ├── services/
│   │   └── __init__.py
│   └── repositories/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_structure.py            # Minimal package/layout smoke check
├── .env.example
├── .gitignore
└── pyproject.toml
```

---

## 3. Exact File-Move & Cleanup Mapping

All moves will use `git mv` so file history (`git log --follow`) remains intact:

| Action | Old Path | New Path | Reason |
| --- | --- | --- | --- |
| `git mv` | `discordbot.py` | `src/bot/main.py` | Bot entrypoint & Discord client setup |
| `git mv` | `cogs/automod.py` | `src/bot/cogs/automod.py` | Cog extension |
| `git mv` | `cogs/customization.py` | `src/bot/cogs/customization.py` | Cog extension |
| `git mv` | `cogs/dj.py` | `src/bot/cogs/dj.py` | Cog extension |
| `git mv` | `cogs/economy.py` | `src/bot/cogs/economy.py` | Cog extension |
| `git mv` | `cogs/games.py` | `src/bot/cogs/games.py` | Cog extension |
| `git mv` | `cogs/giveaways.py` | `src/bot/cogs/giveaways.py` | Cog extension |
| `git mv` | `cogs/help_command.py` | `src/bot/cogs/help_command.py` | Cog extension |
| `git mv` | `cogs/logs.py` | `src/bot/cogs/logs.py` | Cog extension |
| `git mv` | `cogs/lvl.py` | `src/bot/cogs/lvl.py` | Cog extension |
| `git mv` | `cogs/moderation.py` | `src/bot/cogs/moderation.py` | Cog extension |
| `git mv` | `cogs/private.py` | `src/bot/cogs/private.py` | Cog extension |
| `git mv` | `cogs/promo.py` | `src/bot/cogs/promo.py` | Cog extension |
| `git mv` | `cogs/useful.py` | `src/bot/cogs/useful.py` | Cog extension |
| `git rm` | `cogs/testbot.py` | *(removed)* | Standalone test bot script (not a Cog; calls `client.run()` on import) |
| `git mv` | `main_banner1.png` | `src/bot/assets/main_banner1.png` | Bot static image asset |
| `git mv` | `main_banner2.png` | `src/bot/assets/main_banner2.png` | Bot static image asset used by `useful.py` |
| `git mv` | `all_data.json` | `data/all_data.json` | Temporary legacy JSON state until `/db-migration` |
| `git rm` | `requirements.txt` | *(removed)* | Replaced by unified `pyproject.toml` |
| `git rm` | `Procfile` | *(removed)* | Obsolete Heroku config (replaced by `infra/docker` & `pyproject.toml`) |
| `git rm` | `runtime.txt` | *(removed)* | Obsolete Heroku Python 3.8 pin |
| `git rm` | `cogs/README.md` | *(removed)* | 2-line placeholder from imported `Cogs` repo |

---

## 4. Unified `pyproject.toml` Specification

- **Build backend:** `setuptools>=68` (`setuptools.build_meta`)
- **Python version:** `requires-python = ">=3.11"` (supports local Python 3.13 and modern slim Docker runtime images)
- **Package discovery:** `where = ["."]` including `src*` so `from src.bot...`, `from src.services...`, and `from src.repositories...` resolve identically everywhere, plus console script `discord-bot = "src.bot.main:main"`.

### 4.1 Runtime Dependencies (`[project.dependencies]`)
- `discord.py[voice]>=2.4.0,<3.0.0` — Discord Gateway/API + `PyNaCl` voice support
- `asyncpg>=0.30.0,<1.0.0` — Async PostgreSQL driver
- `sqlalchemy[asyncio]>=2.0.36,<3.0.0` — Async ORM / SQL toolkit
- `alembic>=1.14.0,<2.0.0` — Schema migrations
- `redis>=5.2.0,<6.0.0` — `redis.asyncio` client
- `python-dotenv>=1.0.1,<2.0.0` — Environment variable loading from `.env` in local dev
- `Pillow>=11.0.0,<12.0.0` — Image rendering in `src/bot/cogs/useful.py`
- `requests>=2.32.0,<3.0.0` — Legacy HTTP calls in `useful.py` / `giveaways.py` (to be replaced with async I/O during cog migrations)
- `googletrans>=4.0.2,<5.0.0` — Translation command in `useful.py`
- `youtube-dl>=2021.12.17` — Legacy import in `dj.py` / `giveaways.py`

### 4.2 Dev Dependencies (`[project.optional-dependencies].dev`)
- `ruff>=0.8.0`
- `pytest>=8.3.0`
- `pytest-asyncio>=0.24.0`

### 4.3 Tooling Configuration in `pyproject.toml`
- **`[tool.pytest.ini_options]`**: `asyncio_mode = "auto"`, `testpaths = ["tests"]`, `pythonpath = ["."]`.
- **`[tool.ruff]`**: `target-version = "py311"`, `line-length = 100`, strict lint rules (`E`, `F`, `I`, `B`, `UP`, `ASYNC`) enforced on `src/services`, `src/repositories`, `src/bot/paths.py`, and `tests`, with targeted `[tool.ruff.lint.per-file-ignores]` on legacy unmigrated files (`src/bot/main.py`, `src/bot/cogs/*.py`) so `ruff check src tests` catches real syntax/import bugs without forcing a premature 9,800-line rewrite before `/db-migration`.

---

## 5. Import Paths, Cog Extensions & Path Resolution Changes

### 5.1 New `src/bot/paths.py`
Defines CWD-independent paths via `pathlib.Path(__file__).resolve()`:
- `BOT_DIR = Path(__file__).resolve().parent` (`.../src/bot`)
- `PROJECT_ROOT = BOT_DIR.parents[1]`
- `COGS_DIR = BOT_DIR / "cogs"`
- `ASSETS_DIR = BOT_DIR / "assets"`
- `LEGACY_DATA_FILE = PROJECT_ROOT / "data" / "all_data.json"`

### 5.2 Cog Extension Loading & Commands (`src/bot/main.py`)
| Location in `discordbot.py` | Old Code | New Code in `src/bot/main.py` |
| --- | --- | --- |
| `load` command (L78) | `commands.Bot.load_extension(client, name=f'cogs.{extensions}')` | `commands.Bot.load_extension(client, name=f'src.bot.cogs.{extensions}')` |
| `unload` command (L89) | `commands.Bot.unload_extension(client, name=f'cogs.{extensions}')` | `commands.Bot.unload_extension(client, name=f'src.bot.cogs.{extensions}')` |
| `reloading` command (L100) | `commands.Bot.reload_extension(client, name=f'cogs.{extensions}')` | `commands.Bot.reload_extension(client, name=f'src.bot.cogs.{extensions}')` |
| Dynamic cog discovery (L206–208) | `for file in os.listdir('./cogs'): if file.endswith('.py'): ... 'cogs.{file[:-3]}'` | Iterate `sorted(COGS_DIR.glob("*.py"))`, skip files starting with `_` (such as `__init__.py`), and load `f"src.bot.cogs.{path.stem}"` inside `load_all_cogs()`. |
| Startup & secret handling (L209) | `client.run('input-token-here')` at import time | Move cog loading + `client.run(token)` into `def main():`, load `DISCORD_TOKEN` from `os.environ` (via `load_dotenv()`), raise a clear `RuntimeError` if missing, and invoke via `if __name__ == "__main__": main()` and `src/bot/__main__.py`. |

### 5.3 Legacy Data & Asset File Paths (Behavior-Preserving)
- **`src/bot/main.py` and all 13 cogs (`src/bot/cogs/*.py`):**
  Replace `filename = 'all_data.json'` with:
  ```python
  from src.bot.paths import LEGACY_DATA_FILE

  filename = str(LEGACY_DATA_FILE)
  ```
- **`src/bot/cogs/useful.py` (lines 1119 & 1142):**
  Replace `Image.open(r'main_banner2.png')` with `Image.open(ASSETS_DIR / "main_banner2.png")` (`from src.bot.paths import ASSETS_DIR, LEGACY_DATA_FILE`).

### 5.4 Minimal Compile-Unblocking Fixes (No Business Logic Changes)
1. **`src/bot/cogs/giveaways.py` line 24 (`SyntaxError`):**
   - Old (invalid Python syntax):
     `async def рулетка(self,ctx,timename=None,winners:int,name=None,channel:discord.TextChannel,role:discord.Role):`
   - New (valid Python syntax, identical parameter order):
     `async def рулетка(self, ctx, timename=None, winners: int = None, name=None, channel: discord.TextChannel = None, role: discord.Role = None):`
2. **`src/bot/cogs/dj.py` line 238 (`SyntaxWarning`):**
   - Prefix regex literal containing `\/` with raw string `r'...'` so `python -m compileall src` emits zero warnings.

---

## 6. `.gitignore` & `.env.example`

- **`.gitignore`:** Ignore `.env`, `.env.*` (`!.env.example`), `.venv/`, `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.ruff_cache/`, `.mypy_cache/`, `build/`, `dist/`, `*.egg-info/`, `*.tfstate`, `*.tfstate.*`, `.terraform/`, `*.tfvars` (`!*.tfvars.example`), and local DB/Redis volume directories (`postgres-data/`, `redis-data/`).
- **`.env.example`:** Commit placeholder-only template (`DISCORD_TOKEN`, `POSTGRES_*`, `DATABASE_URL`, `REDIS_URL`).

---

## 7. Out-of-Scope Follow-Ups (Deferred to Subsequent Specs)

1. **JSON -> PostgreSQL + Redis Migration (`/db-migration`):** `data/all_data.json` and synchronous `open()` calls remain untouched in behavior during `/merge-repos` and will be replaced cog-by-cog via Alembic + async repositories/services.
2. **`discord.py` 1.x -> 2.x Runtime API Upgrade:** Legacy cogs still use `discord.py` 1.x APIs (`def setup` vs `async def setup`, missing `discord.Intents`, `.avatar_url` -> `.display_avatar.url`, unfinished variables `chan_id`/`role0` in `giveaways.py`). Migrating runtime Discord API calls should be tracked in a dedicated spec so restructuring commit history stays pure.

---

## 8. Verification Plan (Step 5)

After executing Steps 2–4, run and report actual exit-0 terminal outputs:
1. `python -m compileall src`
2. `ruff check src tests`
3. `pytest`
4. `git status --short`
