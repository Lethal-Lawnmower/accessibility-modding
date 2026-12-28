# Unity

Used in several of Lawnmower's mods and heard by players. First: `GameAssembly.dll` present means **IL2CPP**, `Managed/Assembly-CSharp.dll` means **Mono**. Look; don't assume.

"We can only mod it if it's Unity" is a myth, and so is "Unity is easy". The loader gets you in; the digging is the same.

| | Mono | IL2CPP |
|---|---|---|
| Way in | The game's own mod loader if it has one, else BepInEx 5 | MelonLoader, or a BepInEx 6 test build |
| Read the code | ILSpy: nearly the original | Cpp2IL gives names, not the insides; those are in `GameAssembly.dll`, for Ghidra |
| First start | normal | slow, while it creates its files. Check for the log, not for the window |

## The usual order

1. Loader alone, then a mod that says its version. In one mod the first menu lines were heard after 18 minutes.
2. **Find the one method every selection passes through.** The public "selection changed" event missed the first row of a new menu and the mouse; a private method behind it caught all routes. Test with keyboard, controller, mouse, and when the menu opens.
3. Read label, value, state and position from the selected object and its parent. Only that row: collecting every text under a parent mixed two places together and sent a player to the wrong one.
4. **Other text** (dialogue, pop-ups): hook the TextMeshPro text setter, or look at visible text about ten times a second. Wait until it stops changing for 0.2 seconds, group by panel, title first.
5. Is it visible? Check the object, its canvas, transparency and clipping, not only "active".

## Traps

- **Harmony:** the first parameter must be called `__instance`. A failed patch can stand quietly in the loader's log. Count the patches at start and speak a warning if some are missing.
- **"Refresh" isn't "selected".** It can run for every row.
- **Rebuild against the exact game version.** Demo and full game differed in the kind of one number, and health was wrong.
- **Your own sounds:** a game that uses FMOD may have Unity's sound switched off. Check before you plan cues.
- Labels can be keys such as `ITEM_NAME_01`. Send them through the game's own translation function.
- **Settings windows of the loader** drawn with IMGUI have no objects, so nothing can read them. The settings are also in text files in `BepInEx/config`.
- Muting repeated text can hide real news. New wording is never noise.
- Prism on old Unity: call its C functions; a true/false value must be passed as one byte.
- Starting everything while the engine itself starts can hang the game. Wait for the first real screen.
