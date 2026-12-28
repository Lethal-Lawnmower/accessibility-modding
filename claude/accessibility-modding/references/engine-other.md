# RE Engine, the studio's own engine, and engines we haven't tried

## RE Engine

Used in one of Lawnmower's mods, and played. Way in: REFramework with a C++ plug-in.

- The interface has its own types under `via.gui`. Read the game's text by its ids; a first reader that guessed from what was visible was replaced the same day.
- Take the row's *meaning*, not its number: in one options list "On" came first, and the switch did the opposite.
- Start logos and warnings are pictures. The engine says which one is showing. See [pictures](pictures.md).
- Never hold a lock while calling the game, and fetch enemies and objects fresh each frame. One stale enemy froze the game.
- The engine reuses its option lists. After adding a page, read back what it really shows.

## The studio's own engine

"Not recognised" is common, and several of Lawnmower's finished mods are for such games.

1. **Look for a mod community and a framework on the first day.** One project found its framework on day 27.
2. **Look at the libraries beside the program.** They name the menu system, the sound system and sometimes the script language. Menu files often hold scripts: read the script before deciding what to hook.
3. Way in: a stand-in DLL that the game loads by itself (`winmm`, `version`, `dinput8` and others). It must pass every function on to the real one. MinHook for the hooks.
4. Ghidra: start from words the player sees, or from the function that draws text.
5. Do symbol names exist somewhere, for example in a version for another system? They are worth a lot. Only from a public, clean source.
6. Find the game's own list of visible controls. It is better than any position on the screen.

Traps:

- Check that an address lies in code. Three of seven "functions" in one project were only their names as text.
- Dump all inputs of a function once, without a filter. A filter once threw away exactly the line that was wanted.
- Drawing code runs for every row in every frame. Speak only the selected one, only on change.
- 32-bit games are common here. See the drawback in [speech](speech.md).
- A virus scanner may distrust a stand-in DLL. Publish the source; don't tell people to switch the scanner off.

## Not tried by us

GameMaker, RPG Maker, Ren'Py, Source, Java games and others. **Say that to the person,** then:

1. Search for the community's usual loader and for an open accessibility mod for the same engine. For Ren'Py and RPG Maker check first what the engine can already speak.
2. Read that mod's way in, within its license.
3. Go on as always: empty loader, one spoken line, map the interface, then hook.
4. Write what you learned into the project's notes, marked as seen or guessed.
