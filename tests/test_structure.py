import ast
import re

from src.bot.paths import ASSETS_DIR, BOT_DIR, COGS_DIR, LEGACY_DATA_FILE, PROJECT_ROOT

EXPECTED_COGS = {
    "automod",
    "customization",
    "dj",
    "economy",
    "games",
    "giveaways",
    "help_command",
    "logs",
    "lvl",
    "moderation",
    "private",
    "promo",
    "useful",
}

DISCORD_TOKEN_PATTERN = re.compile(r"[MN][A-Za-z\d]{23,26}\.[\w-]{6}\.[\w-]{27,38}")


def test_monorepo_directories_exist() -> None:
    expected_dirs = [
        PROJECT_ROOT / "src" / "bot" / "cogs",
        PROJECT_ROOT / "src" / "bot" / "assets",
        PROJECT_ROOT / "src" / "services",
        PROJECT_ROOT / "src" / "repositories",
        PROJECT_ROOT / "infra" / "docker",
        PROJECT_ROOT / "infra" / "terraform",
        PROJECT_ROOT / "infra" / "ansible",
        PROJECT_ROOT / "infra" / "helm",
        PROJECT_ROOT / "infra" / "jenkins",
        PROJECT_ROOT / "alembic" / "versions",
        PROJECT_ROOT / "tests",
    ]
    for directory in expected_dirs:
        assert directory.is_dir(), f"Missing directory: {directory}"


def test_paths_and_assets_resolve() -> None:
    assert BOT_DIR == PROJECT_ROOT / "src" / "bot"
    assert LEGACY_DATA_FILE.is_file()
    assert (ASSETS_DIR / "main_banner1.png").is_file()
    assert (ASSETS_DIR / "main_banner2.png").is_file()


def test_cog_discovery_matches_expected_extensions() -> None:
    discovered = {
        path.stem
        for path in COGS_DIR.glob("*.py")
        if not path.name.startswith("_")
    }
    assert discovered == EXPECTED_COGS


def test_all_source_files_compile_and_have_no_hardcoded_tokens() -> None:
    src_root = PROJECT_ROOT / "src"
    py_files = list(src_root.rglob("*.py"))
    assert py_files

    for py_file in py_files:
        source = py_file.read_text(encoding="utf-8")
        ast.parse(source, filename=str(py_file))
        assert "input-token-here" not in source, f"Placeholder token left in {py_file}"
        assert not DISCORD_TOKEN_PATTERN.search(source), f"Possible token in {py_file}"


def test_cogs_define_setup_entrypoint() -> None:
    for path in sorted(COGS_DIR.glob("*.py")):
        if path.name.startswith("_"):
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        has_setup = any(
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == "setup"
            for node in tree.body
        )
        assert has_setup, f"Cog {path.name} is missing setup()"
