"""Setup installer for the Omni-Neo llama.cpp add-on.

    llama_addon_omni_neo.exe              # double-click: install, then wait for Enter
    llama_addon_omni_neo.exe --install    # write the model-folder list and the skill
    llama_addon_omni_neo.exe --check
    llama_addon_omni_neo.exe --remove     # remove the skill; config, bats, and GGUFs stay

The llama.cpp builds and the GGUF files stay where they already are. This exe
does not download models. Omni-Neo's Llama config window edits the folders,
the bats, and starts each server.
"""
import json
import os
import shutil
import sys
from pathlib import Path

BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
HOME = Path(os.environ.get("OMNI_NEO_HOME") or Path.home() / ".omni-neo")
LLAMA = HOME / "llama"
SKILL = HOME / "skills" / "llama"
PATHS = LLAMA / "pathsModels.txt"


def version() -> str:
    return json.loads((BASE / "addon.json").read_text(encoding="utf-8"))["version"]


def install() -> int:
    LLAMA.mkdir(parents=True, exist_ok=True)
    SKILL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BASE / "skill" / "SKILL.md", SKILL / "SKILL.md")
    src = BASE / "pathsModels.txt"
    if src.exists() and not PATHS.exists():
        shutil.copy2(src, PATHS)
    print(f"Llama add-on {version()} installed.")
    print(f"  model folders -> {PATHS}")
    print(f"  skill -> {SKILL}")
    print("Open Omni-Neo, then the provider menu, then Llama config.")
    print("Put each llama-server.exe in its own folder (llama-dory, llama.cpp, …) under the app's addons directory.")
    return 0


def remove() -> int:
    shutil.rmtree(SKILL, ignore_errors=True)
    print(f"Llama skill removed. Config and bats in {LLAMA} were kept.")
    return 0


def check() -> int:
    rows = [
        ("model folder list", PATHS.exists(), f"run --install (writes {PATHS})"),
        ("skill", (SKILL / "SKILL.md").exists(), "run --install"),
    ]
    for name, ok, hint in rows:
        print(f"{'OK  ' if ok else 'MISS'} {name}" + ("" if ok else f"\n     {hint}"))
    print(f"version {version()}")
    return 0 if all(ok for _, ok, _ in rows) else 1


def main() -> int:
    args = sys.argv[1:]
    if not args and sys.stdin is not None and sys.stdin.isatty():
        code = install()
        try:
            input("Press Enter to close.")
        except EOFError:
            pass
        return code
    if not args or args[0] == "--install":
        return install()
    if args[0] == "--remove":
        return remove()
    if args[0] == "--check":
        return check()
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
