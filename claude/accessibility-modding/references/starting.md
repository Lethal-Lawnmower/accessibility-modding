# Starting a mod

Goal of this page: the person hears one line from their own mod, and the project has a safe home. Do the steps yourself where you can, and tell the person what you found in one or two sentences each time.

## 1. Talk first

Ask over the first messages, **one at a time** and only what you don't know:

- Which game, from which store? Which version or edition?
- What do you want to be able to do in it?
- For you, or for others too?
- Have you worked on this game before? Is another project still open?

Agree on what "finished" means. "All menus speak" is a complete mod if it says so.

## 2. Look for what exists

Go through [existing mods](existing-mods.md), and look in the person's own folders. An existing mod may be better helped than repeated. If a mod is closed or has no license, don't take it apart and don't copy it.

## 3. First look at the folder

Run `scripts/first_look.py` with the game's folder. It only reads. It needs Python 3; without it, check the table by hand.

| You find | Engine |
|---|---|
| `Managed/Assembly-CSharp.dll` | Unity Mono |
| `GameAssembly.dll`, `global-metadata.dat` | Unity IL2CPP |
| `Content/Paks/*.pak` | Unreal 4 or 5 |
| `.pck` that begins with `GDPC`, or a program that ends with it | Godot |
| `re_chunk_000.pak` | RE Engine |
| `data.win` | GameMaker |
| `rpg_core.js`, `rmmz_core.js` | RPG Maker MV or MZ |
| `renpy` folder | Ren'Py |
| None of these | The studio's own engine, or an older one |

"Not recognised" is common and is no verdict. Many of Lawnmower's finished mods are for such games. The script says "not found", never "not there".

## 4. Protection: decide before you invest

Check the script's result, the store page, and the developer's rules on mods.

- **Anti-cheat present:** stop, unless the game itself offers an official way to play without it. Use only that way, only offline.
- **The game refuses to run with a loader:** stop. Don't hide the loader.
- **Steam's wrapper or Denuvo:** never remove, unpack or crack it. A mod may still load beside it; test that with an empty loader. If the parts you need can't be read because of it, tell the person and stop there.
- **Online game:** don't test-start it with a mod. Accounts are at risk.

If it stops here, say so kindly and early. Offer to write to the developer, or to choose another game.

## 5. Baseline

1. Copy the person's saves somewhere safe.
2. Start the unchanged game once. Does it run?
3. Can a screen reader already read something? If so, find out what is missing.
4. List the game folder before you add anything, so everything can be undone.

## 6. The way in

| Engine | Way in | Known from |
|---|---|---|
| Unity Mono | BepInEx 5, or the game's own mod loader | used |
| Unity IL2CPP | MelonLoader, or a BepInEx 6 test build | used |
| Unreal 4 or 5 | Reloaded-II with your own C++ mod | used |
| Godot | Changed scripts, delivered as a patch | used |
| RE Engine | REFramework plug-in | used |
| Own engine | A stand-in DLL the game loads by itself, plus MinHook | used |
| Others | Look up the community's usual loader | not tried by us |

Then open that engine's page: [Unity](engine-unity.md), [Unreal](engine-unreal.md), [Godot](engine-godot.md), [RE Engine, own engines and the rest](engine-other.md).

First check whether this game has its own loader or a package made for it. The general one can start too early: the mod loads and stays silent.

Match 32 or 64 bit in the loader, your mod and Prism.

**Start the game with the empty loader before anything else.** If that fails, no analysis will help.

## 7. One spoken line

Make the mod say its name and version at start: "My mod, version 0.1, loaded." Then ask: **"What did you hear?"**

If nothing was heard, check in this order:

1. Did the mod load? Its log says so.
2. Is it the new build? Compare the version.
3. Which speech route did Prism choose?
4. Was the line cut off by something else?

On Linux with Proton, first prove speech alone in the same prefix, then with the game.

Keep the start line as long as the mod is young. It is the quickest test there is.

## 8. A home for the project

Outside the game folder:

- `STATUS.md`: what works, how to build and start it, the exact next step. One page.
- `docs/`: one file per topic, and a list of what was tried and why it failed.
- `src/`: only their own code.
- `private/`: decompiled code and anything from the game. Listed in `.gitignore`.
- Git from now on. A local commit uploads nothing.

Then go on with [hooks](hooks.md) and [speech](speech.md).
