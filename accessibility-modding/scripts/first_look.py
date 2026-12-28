#!/usr/bin/env python3
"""First look at a game's folder. Reads only; changes and starts nothing.

Usage: python first_look.py "path to the game's folder"

It names likely engines, 32 or 64 bit, signs of protection, and mod files that
are already there. "Not found" never proves that something is absent.
"""
import os
import struct
import sys

MAX_FILES = 300_000

ANTI_CHEAT = {
    "easyanticheat": "Easy Anti-Cheat",
    "battleye": "BattlEye",
    "gameguard": "nProtect GameGuard",
    "xigncode": "XIGNCODE3",
    "punkbuster": "PunkBuster",
}
# Short names count only at the start, or they turn up inside ordinary words.
ANTI_CHEAT_STARTS = {
    "beservice": "BattlEye",
    "beclient": "BattlEye",
    "equ8": "EQU8",
    "start_protected_game": "Easy Anti-Cheat",
}
LOADERS = {
    "bepinex": "BepInEx",
    "melonloader": "MelonLoader",
    "reframework": "REFramework",
    "ue4ss.dll": "UE4SS",
    "ue4ss-settings.ini": "UE4SS",
}
PROXIES = {"winhttp.dll", "version.dll", "dinput8.dll", "winmm.dll", "dxgi.dll",
           "d3d9.dll", "d3d11.dll", "xinput1_3.dll", "xinput1_4.dll", "xinput9_1_0.dll"}
SPEECH = {"tolk.dll": "Tolk", "prism.dll": "Prism", "libprism.so": "Prism",
          "nvdacontrollerclient.dll": "NVDA client", "nvdacontrollerclient32.dll": "NVDA client",
          "nvdacontrollerclient64.dll": "NVDA client"}
HELPER_WORDS = ("crash", "unins", "setup", "redist", "vc_", "dxsetup", "dotnet", "report", "helper")


def program_info(path):
    """Return (kind, section names) of a Windows program, or None."""
    try:
        with open(path, "rb") as f:
            head = f.read(64)
            if len(head) < 64 or head[:2] != b"MZ":
                return None
            f.seek(struct.unpack_from("<I", head, 60)[0])
            pe = f.read(24)
            if pe[:4] != b"PE\0\0":
                return None
            machine, count = struct.unpack_from("<HH", pe, 4)
            f.seek(struct.unpack_from("<H", pe, 20)[0], 1)
            table = f.read(40 * min(count, 96))
    except (OSError, struct.error):
        return None
    names = [table[i:i + 8].rstrip(b"\0").decode("latin-1") for i in range(0, len(table) - 39, 40)]
    return {0x14C: "32 bit", 0x8664: "64 bit", 0xAA64: "64 bit ARM"}.get(machine, hex(machine)), names


def is_godot(path):
    """True when a pack, or the end of a program, carries Godot's own mark."""
    try:
        with open(path, "rb") as f:
            if f.read(4) == b"GDPC":
                return True
            f.seek(-4, os.SEEK_END)
            return f.read(4) == b"GDPC"
    except OSError:
        return False


def look(root):
    files, truncated, unread = [], False, []
    for folder, dirs, names in os.walk(root, onerror=unread.append):
        dirs.sort()
        rel = os.path.relpath(folder, root).replace(os.sep, "/")
        files += [name if rel == "." else f"{rel}/{name}" for name in sorted(names)]
        if len(files) >= MAX_FILES:
            truncated = True
            break

    low = [f.lower() for f in files]
    base = [f.rsplit("/", 1)[-1] for f in low]
    parts = {p for f in low for p in f.split("/")}
    engines = []

    if "gameassembly.dll" in base or "global-metadata.dat" in base:
        engines.append("Unity IL2CPP. See hooks.md: names from the metadata, code in Ghidra.")
    elif any(("/" + f).endswith("/managed/assembly-csharp.dll") for f in low):
        engines.append("Unity Mono. The game's code can be read with ILSpy.")
    elif "unityplayer.dll" in base:
        engines.append("Unity, kind unclear.")
    if any(f.endswith((".pak", ".utoc")) and "/content/paks/" in "/" + f for f in low):
        engines.append("Unreal Engine 4 or 5.")
    if any(f.lower().endswith((".pck", ".exe", ".x86_64")) and is_godot(os.path.join(root, f)) for f in files):
        engines.append("Godot.")
    if any(b.endswith(".tfc") for b in base) and not any(e.startswith("Unreal") for e in engines):
        engines.append("Probably Unreal Engine 3, often changed by the studio. Treat it like an own engine.")
    if any(b.startswith("re_chunk_") and ".pak" in b for b in base):
        engines.append("RE Engine.")
    if "data.win" in base:
        engines.append("GameMaker.")
    if "rpg_core.js" in base or "rmmz_core.js" in base:
        engines.append("RPG Maker MV or MZ.")
    if "renpy" in parts:
        engines.append("Ren'Py.")

    programs = []
    for name in files:
        if name.lower().endswith(".exe"):
            info = program_info(os.path.join(root, name))
            if info:
                programs.append((os.path.getsize(os.path.join(root, name)), name, *info))
    programs.sort(reverse=True)
    likely = [p for p in programs if not any(w in p[1].lower() for w in HELPER_WORDS)] or programs

    beside = {os.path.dirname(p[1]).lower() for p in likely[:3]}
    proxies = sorted({files[i] for i, f in enumerate(low)
                      if base[i] in PROXIES and ("/" not in f or os.path.dirname(f) in beside)})
    return {
        "files": len(files), "truncated": truncated, "unread": len(unread), "engines": engines, "programs": likely[:4],
        "anticheat": sorted({n for k, n in ANTI_CHEAT.items() if any(k in p for p in parts)}
                            | {n for k, n in ANTI_CHEAT_STARTS.items() if any(p.startswith(k) for p in parts)}),
        "wrapped": [p[1] for p in programs if ".bind" in p[3]],
        "loaders": sorted({n for k, n in LOADERS.items() if k in parts}),
        "proxies": proxies,
        "speech": sorted({n for k, n in SPEECH.items() if k in base}),
    }


def main():
    sys.stdout.reconfigure(errors="replace")  # Windows consoles can't show every letter.
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit('Usage: python first_look.py "path to the game\'s folder"')
    r = look(sys.argv[1])

    def line(label, items, none):
        print(f"{label}: {'; '.join(items) if items else none}")

    print(f"Files looked at: {r['files']}{' (stopped early, folder is very large)' if r['truncated'] else ''}")
    if r["unread"]:
        print(f"Folders that could not be read: {r['unread']}. The answers below may be incomplete.")
    line("Engine", r["engines"], "not recognised. That says nothing about whether a mod is possible.")
    line("Largest programs", [f"{n}, {bits}, {size // 1048576} MB" for size, n, bits, _ in r["programs"]], "no Windows program found")
    line("Anti-cheat files", r["anticheat"], "none found. Check the store page too.")
    line("Wrapped by Steam's copy protection", r["wrapped"], "no sign found. Other protection, such as Denuvo, can't be seen this way.")
    line("Mod loaders already here", r["loaders"], "none found")
    line("Files that may belong to a loader", r["proxies"], "none found")
    line("Speech files already here", r["speech"], "none found")
    if r["anticheat"] or r["wrapped"]:
        print("Next: read the protection part of starting.md before going on.")


if __name__ == "__main__":
    main()
