#!/usr/bin/env python3
"""Collect the facts a helper needs, without private things or game files. Sends nothing.

Usage: python help_report.py PROJECT_FOLDER [--game GAME_FOLDER] [--log LOG_FILE ...]
       python help_report.py PROJECT_FOLDER --zip

The first run writes help/HELP-REPORT.md. Fill in every line that says FILL IN.
The second, with --zip, packs the finished report and the project's own code and notes.
Data and settings files can hold passwords, so they only go in by name: --source config/keys.json
"""
import argparse
import datetime
import getpass
import os
import platform
import re
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_files  # noqa: E402
import first_look  # noqa: E402

SOURCE = set("cs csproj sln c h cc cpp hpp rs py lua js ts java kt gd vb sh bat ps1 cmake md".split())
DATA = set("toml ini cfg json xml yml yaml txt".split())  # Only packed when named.
KEEP_OUT = re.compile(r"(?i)^(private|decomp.*|dump.*|extracted?|unpacked|corpus|cache|bin|obj|build|saves?|roms?|node_modules|help|\.git|\.claude|\.codex|\.agents|.*interop)$")
LOGS = ("BepInEx/LogOutput.log", "MelonLoader/Latest.log", "re2_framework_log.txt", "UE4SS.log")
TROUBLE = re.compile(r"(?i)error|exception|fail|crash|could not|missing|denied")
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
ADDRESS = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b(?!\.\d)")
STORY = """## The story

- Game, store and version: FILL IN
- What the person wants to be able to do: FILL IN
- What works, and who heard or played it: FILL IN
- What goes wrong: FILL IN
- What the person did, what they expected, and what they heard: FILL IN
- Every time, or only sometimes: FILL IN
- What was tried, and what each try showed: FILL IN
- What is proven, and what is only a guess: FILL IN
- Where the AI may have been wrong or gone in circles: FILL IN
- The one question for the helper: FILL IN
- Did the person check this story: FILL IN

"""


def clean(text):
    """Take out names, mail addresses, network addresses, passwords and personal folders."""
    raw = check_files.PERSONAL.sub(lambda m: m.group(0)[:-len(m.group(1))] + b"NAME", text.encode("utf-8", "replace"))
    for _, pattern in check_files.SECRETS:
        raw = pattern.sub(b"[REMOVED]", raw)
    text = MAIL.sub("[MAIL]", raw.decode("utf-8", "replace"))
    text = ADDRESS.sub(lambda m: m.group(0) if m.group(0) == "127.0.0.1" else "[ADDRESS]", text)
    for word in {getpass.getuser(), platform.node(), os.path.basename(os.path.expanduser("~"))}:
        if len(word) > 2 and word.lower() not in ("user", "root", "runner", "localhost"):
            text = re.sub(rf"(?i)(?<![A-Za-z0-9]){re.escape(word)}(?![A-Za-z0-9])", "NAME", text)
    return text


def text_of(path, limit=None):
    """The file's text, or its last part if it is long."""
    with open(path, "rb") as f:
        if limit:
            f.seek(max(0, os.path.getsize(path) - limit))
        raw = f.read()
    return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8", "replace")


def git(folder, *args):
    try:
        return check_files.git(folder, *args).decode("utf-8", "replace").strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def own_files(folder, named=()):
    """Return (sources, left_out): the project's own code, and what isn't packed and why."""
    named = {os.path.normpath(n) for n in named}
    sources, left_out = [], []
    for name, content in sorted(check_files.current_files(folder, check_files.in_repository(folder))):
        parts = name.replace("\\", "/").split("/")
        kind = os.path.splitext(name)[1].lower().lstrip(".")
        closed = next((p for p in parts[:-1] if KEEP_OUT.match(p)), None)
        if closed:
            reason = f"in the folder {closed}"
        elif kind in DATA and os.path.normpath(name) not in named:
            reason = "data or settings, only packed with --source"
        elif kind not in SOURCE | DATA:
            reason = "not source text"
        elif len(content) > 300_000:
            reason = "large"
        else:
            notes = [n for n in check_files.problems(name, content, {}, {}) if "personal folder" not in n]
            reason = "; ".join(notes)
        if reason:
            left_out.append((name, reason))
        else:
            sources.append((name, content))
    return sources, left_out


def fence(text):
    return "~~~~\n" + text.replace("~~~~", "~~~").strip() + "\n~~~~\n"


def report(project, game, logs):
    parts = [f"# Help report\n\nMade {datetime.date.today()}. The facts below were collected by a script. "
             "The AI fills in the story.\n\n", STORY, "## The computer\n",
             "- System: SYSTEM-LINE\n"]
    if game:
        look = first_look.look(game)
        parts += ["\n## The game\n",
                  f"- Engine: {'; '.join(look['engines']) or 'not recognised'}\n",
                  f"- Programs: {'; '.join(f'{p[1]}, {p[2]}' for p in look['programs']) or 'none found'}\n",
                  f"- Loaders: {', '.join(look['loaders']) or 'none found'}\n",
                  f"- Speech files: {', '.join(look['speech']) or 'none found'}\n",
                  f"- Protection signs: {', '.join(look['anticheat'] + look['wrapped']) or 'none found'}\n"]
    else:
        parts.append("\n## The game\n\nNot looked at: no game folder was given.\n")

    parts.append("\n## The project\n\n")
    sources, left_out = own_files(project)
    if check_files.in_repository(project):
        parts.append("Last changes:\n" + fence(git(project, "log", "-15", "--date=short", "--format=%ad %s") or "none"))
        parts.append("Changed since the last commit:\n" + fence(git(project, "status", "--short") or "nothing"))
    else:
        parts.append("Not under Git, so there is no list of changes.\n")
    parts.append(f"Own source files, {len(sources)}:\n" + fence("\n".join(n for n, _ in sources[:120]) or "none"))
    status = next((n for n in ("STATUS.md", "docs/STATUS.md", "docs/status.md", "docs/current-state.md", "README.md")
                   if os.path.isfile(os.path.join(project, n))), None)
    parts.append(f"The status page, {status}:\n" + fence(text_of(os.path.join(project, status))[:6000])
                 if status else "There is no status page.\n")

    if not logs:
        logs = [p for base in filter(None, (game, project)) for n in LOGS if os.path.isfile(p := os.path.join(base, n))]
    parts.append("\n## Logs\n\n" + ("" if logs else "None found. Without a log a helper can only guess.\n"))
    for path in logs:
        lines = text_of(path, 2_000_000).splitlines()
        changed = datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M")
        trouble = list(dict.fromkeys(line[:300] for line in lines if TROUBLE.search(line)))
        parts.append(f"{os.path.basename(path)}, last written {changed}\n\nLines that speak of trouble, {len(trouble)}, first 30:\n"
                     + fence("\n".join(trouble[:30]) or "none") + "The end of the log:\n" + fence("\n".join(x[:300] for x in lines[-60:]) or "empty"))
    try:
        system = platform.freedesktop_os_release().get("PRETTY_NAME", "")
    except (OSError, AttributeError):
        system = platform.system()
    # Added afterwards: a computer is often named after its system, and clean() would take that out.
    return clean("".join(parts)).replace("SYSTEM-LINE", f"{system} {platform.release()}, {platform.machine()}", 1)


def pack(project, folder, path, named):
    text = text_of(path)
    empty = text.count("FILL IN")
    if empty:
        print(f"Not packed: {empty} lines still say FILL IN.")
        return 2
    sources, left_out = own_files(project, named)
    refused = {os.path.normpath(n) for n in named} - {os.path.normpath(n) for n, _ in sources}
    if refused:
        reasons = {os.path.normpath(n): r for n, r in left_out}
        for name in sorted(refused):
            print(f"Not packed, because of {name}: {reasons.get(name, 'not found in the project')}")
        return 2
    target = os.path.join(folder, "help-package.zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as package:
        package.writestr("HELP-REPORT.md", clean(text))
        for name, content in sources:
            package.writestr("source/" + name.replace("\\", "/"), clean(content.decode("utf-8", "replace")))
    print(f"Packed: {target}\nInside: the report and {len(sources)} source files:")
    for name, _ in sources:
        print(f"- {name}")
    print(f"Left out: {len(left_out)}")
    for name, reason in left_out[:20]:
        print(f"- {name}: {reason}")
    print("Nothing was sent. Read the list: the script can't recognise every piece of the game's own code.")
    return 0


def main():
    sys.stdout.reconfigure(errors="replace")  # Windows consoles can't show every letter.
    parser = argparse.ArgumentParser(description="Collect the facts a helper needs. Sends nothing.")
    parser.add_argument("project")
    parser.add_argument("--game", help="the installed game's folder")
    parser.add_argument("--log", action="append", default=[], help="a log file; may be given more than once")
    parser.add_argument("--zip", action="store_true", help="pack the finished report and the own source files")
    parser.add_argument("--source", action="append", default=[], help="with --zip: also pack this data file; path inside the project")
    parser.add_argument("--new", action="store_true", help="start again; the old report is kept beside it")
    args = parser.parse_args()
    for path, right in [(args.project, os.path.isdir), (args.game, os.path.isdir)] + [(p, os.path.isfile) for p in args.log]:
        if path and not right(path):
            print(f"Not found: {path}")
            return 2
    folder = os.path.join(args.project, "help")
    path = os.path.join(folder, "HELP-REPORT.md")
    if args.zip:
        if not os.path.isfile(path):
            print("There is no report yet. Run it without --zip first.")
            return 2
        return pack(args.project, folder, path, args.source)
    if os.path.exists(path):
        if not args.new:
            print(f"There is a report already: {path}\nUse --new to start again. The old one is kept.")
            return 2
        os.rename(path, os.path.join(folder, f"HELP-REPORT-{datetime.datetime.now():%Y%m%d-%H%M%S-%f}.md"))
    text = report(args.project, args.game, args.log)
    os.makedirs(folder, exist_ok=True)
    ignore = os.path.join(folder, ".gitignore")
    if not os.path.exists(ignore):
        with open(ignore, "w", encoding="utf-8") as f:
            f.write("*\n")  # Reports hold logs, so Git leaves this folder out.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Written: {path}\nNow fill in every line that says FILL IN, and read the rest for private things. Nothing was sent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
