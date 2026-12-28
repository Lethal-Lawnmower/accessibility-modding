#!/usr/bin/env python3
"""Look for things that must not be published. Reads only.

Usage: python check_files.py PROJECT_FOLDER [--game GAME_FOLDER] [--all]

In a Git repository it checks the files Git would include and every older
version in its history. Elsewhere, or with --all, it checks every file.
Exit code: 0 nothing found, 1 something to look at, 2 the check could not run.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

GAME_TYPES = set("""pak ucas utoc upk assets resource bundle unity3d pck rpa rpgmvp rpgmvo wem bnk bk2 bik usm
gb gbc gba nds 3ds cia nes sfc smc n64 z64 v64 gcm wbfs rvz xci nsp iso chd cue vpk ba2 bsa tfc sav srm state""".split())
MEDIA_TYPES = set("wav ogg mp3 flac m4a opus png jpg jpeg webp bmp dds tga mp4 mkv webm avi ttf otf fbx".split())
PROGRAM_TYPES = set("exe dll so dylib sys".split())
ARCHIVE_TYPES = set("zip 7z rar gz xz bz2 zst tar".split())
DECOMPILED = re.compile(rb"\b(?:FUN|DAT|LAB|PTR|thunk_FUN)_[0-9a-fA-F]{6,16}\b")
IL2CPP_DUMP = re.compile(rb"// RVA: 0x[0-9A-Fa-f]+")
SECRETS = [
    ("a password or key", re.compile(rb"(?i)\bbearer[ \t]+(?=[a-z+/_.~=-]*[0-9])[a-z0-9+/_.~=-]{8,}")),
    ("a password or key", re.compile(rb"(?i)[\"'=:][ \t]*basic[ \t]+[a-z0-9+/]{8,}=*(?=[\"'\s]|$)")),
    ("a password or key", re.compile(rb"(?im)^[ \t]*(?:set-cookie|cookie|authorization|x-api-key)[ \t]*:[ \t]*\S{8,}")),
    ("a private key", re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("a GitHub token", re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,})")),
    ("a password or key", re.compile(rb"(?i)(?:password|passwd|api_?key|secret|token)[\"']?\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']")),
    ("a password or key", re.compile(rb"(?m)^(?:export )?[A-Z0-9_]*(?:PASSWORD|API_?KEY|SECRET|TOKEN)[A-Z0-9_]*=[^\s\"'$<]{12,}")),
]
PERSONAL = re.compile(rb"(?:/home/|/Users/|[A-Za-z]:\\+Users\\+)([A-Za-z0-9._-]+)")
PLACEHOLDERS = {b"name", b"user", b"username", b"you", b"your-name", b"yourname", b"public", b"runner"}
HISTORY = "  [in Git's history]"
STAGED = "  [staged in Git]"
LARGE = 5 * 1024 * 1024
SMALL = 64  # Tiny files match by accident.


def git(folder, *args, data=None):
    return subprocess.run(["git", "-C", folder, *args], input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, check=True).stdout


def in_repository(folder):
    try:
        return git(folder, "rev-parse", "--is-inside-work-tree").strip() == b"true"
    except (OSError, subprocess.CalledProcessError):
        if os.path.exists(os.path.join(folder, ".git")):
            raise  # A repository Git can't read must not pass as an ordinary folder.
        return False


def walk(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in names:
            path = os.path.join(base, name)
            if os.path.isfile(path) and not os.path.islink(path):
                yield path


def read(path):
    with open(path, "rb") as f:
        return f.read()


def current_files(folder, use_git):
    """Yield (name, content) for the files as they are now."""
    if use_git:
        listed = git(folder, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")
        paths = [os.path.join(folder, os.fsdecode(n)) for n in listed if n]
    else:
        paths = walk(folder)
    for path in paths:
        if os.path.isfile(path) and not os.path.islink(path):
            yield os.path.relpath(path, folder), read(path)


def staged_files(folder):
    """Yield (name, content) for what the next commit would hold, also when the file itself is gone."""
    for entry in git(folder, "ls-files", "--stage", "-z").split(b"\0"):
        head, _, name = entry.partition(b"\t")
        if name and not head.startswith(b"160000"):  # That is another repository, not a file.
            yield os.fsdecode(name) + STAGED, git(folder, "cat-file", "blob", head.split()[1].decode())


def old_files(folder):
    """Yield (name, content) for every file version in the Git history."""
    names = {}
    for line in git(folder, "rev-list", "--objects", "--all").splitlines():
        sha, _, name = line.partition(b" ")
        if name:
            names.setdefault(sha, os.fsdecode(name))
    for sha, name in names.items():
        if git(folder, "cat-file", "-t", sha.decode()).strip() == b"blob":
            yield name + HISTORY, git(folder, "cat-file", "blob", sha.decode())
    # Git lists each content under one name only, so look at every name as well.
    if names:
        for name in set(git(folder, "log", "--all", "-m", "--no-renames", "--name-only", "--format=", "-z").split(b"\0")):
            if name.strip():
                yield os.fsdecode(name.strip()) + HISTORY, b""


def problems(name, content, game_sizes, game_hashes):
    kind = os.path.splitext(name.split("  [")[0])[1].lower().lstrip(".")
    if len(content) >= SMALL and len(content) in game_sizes:
        for path in game_sizes[len(content)]:
            if path not in game_hashes:
                game_hashes[path] = hashlib.sha256(read(path)).digest()
            if game_hashes[path] == hashlib.sha256(content).digest():
                yield f"SAME AS A GAME FILE: {os.path.basename(path)}"
                break
    if kind in GAME_TYPES:
        yield f"typical game file or save (.{kind})"
    elif kind in MEDIA_TYPES:
        yield f"sound, picture, video, font or model (.{kind}): is it yours, or licensed and listed?"
    elif kind in PROGRAM_TYPES:
        yield f"program file (.{kind}): did you build it, or may you share it?"
    elif kind in ARCHIVE_TYPES:
        yield f"archive (.{kind}): not opened. Unpack it and check that folder with --all"
    if len(content) > LARGE:
        yield f"large, {len(content) // 1048576} MB"
    if len(set(DECOMPILED.findall(content))) >= 3 or len(IL2CPP_DUMP.findall(content)) >= 3:
        yield "looks like decompiled code"
    for label, pattern in SECRETS:
        if pattern.search(content):
            yield f"may contain {label}"
    if any(user.lower() not in PLACEHOLDERS for user in PERSONAL.findall(content)):
        yield "contains a personal folder path"


def main():
    sys.stdout.reconfigure(errors="replace")  # Windows consoles can't show every letter.
    parser = argparse.ArgumentParser(description="Look for things that must not be published.")
    parser.add_argument("project")
    parser.add_argument("--game", help="the installed game's folder")
    parser.add_argument("--all", action="store_true", help="every file, for a finished package folder")
    args = parser.parse_args()
    for folder in filter(None, (args.project, args.game)):
        if not os.path.isdir(folder):
            print(f"Not a folder: {folder}")
            return 2

    game_sizes = {}
    for path in walk(args.game) if args.game else ():
        game_sizes.setdefault(os.path.getsize(path), []).append(path)

    if args.game and not game_sizes:
        print("The game folder is empty, so the check proves nothing. Is it the right one?")
        return 2

    found, checked, hashes, seen = {}, 0, {}, set()
    try:
        use_git = not args.all and in_repository(args.project)
        sources = [current_files(args.project, use_git)] + ([staged_files(args.project), old_files(args.project)] if use_git else [])
        for source in sources:
            for name, content in source:
                key = (name.split("  [")[0], hashlib.sha256(content).digest())
                if key in seen:
                    continue
                seen.add(key)
                checked += 1
                notes = list(problems(name, content, game_sizes, hashes))
                if notes and name not in found:
                    found[name] = notes
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"The check could not finish, so it proves nothing: {error}")
        return 2

    if not checked:
        print("No files to check, so this proves nothing. Is it the right folder, or does Git ignore it?")
        return 2
    print(f"Checked {checked} files" + (", with Git's history." if use_git else ". No Git history was checked."))
    if not args.game:
        print("NOT compared with the game: give its folder with --game.")
    for name, notes in sorted(found.items()):
        print(f"- {name}: {'; '.join(notes)}")
    print(f"{len(found)} to look at." if found else "Nothing found. That isn't proof: converted files can't be recognised.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
