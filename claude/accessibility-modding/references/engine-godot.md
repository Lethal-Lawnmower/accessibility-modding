# Godot

Used in several of Lawnmower's first mods; menus and dialogue were heard and played.

GDRE Tools turns the game's package back into nearly the original scripts, also without a window. That makes reading easy. **It also makes the biggest mistake easy: those scripts are the game's code.** Lawnmower's first mod had them in a public repository, and in another one they stayed for eleven weeks. Publish only your own scripts and a patcher that changes the player's own copy.

## The usual order

1. Copy the untouched game. Find the exact Godot version (3 and 4 differ a lot).
2. Extract, and read how the menus set focus.
3. **Prove the way in:** let a changed script write one line to the log. Nothing else yet.
4. One script of your own that loads with the game and holds all speech. Small calls to it from the game's scripts.
5. Speech: Prism's add-on needs Godot 4.5 or later. For an older game a small extension of your own is needed. Godot's built-in speech uses a system voice, not the player's screen reader. In Godot 4 it is also off until the project setting `audio/general/text_to_speech` is on; it can serve as a test.
6. The patcher builds the changed package on the player's computer. Try it on a clean install.

## Traps

- **A package beside the program is ignored if the program has one inside.** The start option `--main-pack` helped.
- **A wrong start option is ignored without a message.** `--pack` doesn't exist.
- `override.cfg` beside the program can change engine settings without touching the game.
- Edited scripts do nothing until they are packed into the game.
- Announcements tied to the mouse stay silent for keyboard players. Use focus signals too.
- Connecting `focus_entered` in `_ready()` missed some buttons that were made later.
- **One speaker per event.** The button said "Fight" and its menu said "Fight button". Let the parent speak and the child stay silent.
- Names such as `ITEM_TAPE_NAME` must go through the game's translation function.
- **Updates replace the changed package.** Reapply the patch, and test again.
- The patcher failed when it expected the package at a fixed place in the program. Search for it.
- The Godot editor was hard to use for Lawnmower. Everything here works with files and commands.
- New Godot versions can talk to screen readers by themselves. Check what already works.
