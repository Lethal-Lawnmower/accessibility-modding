# When the game crashes, freezes or gets slow

Tell the person first: "This is probably our mod and not you. Your saves are copied." If they aren't copied, do that before anything else.

## First, whose fault is it?

1. **Copy the log now.** The next start overwrites it.
2. **Start the game without the mod.** Still broken? Then it isn't the mod. Slow or stuck input was once caused by the store's controller software, another time by a controller setting on Linux.
3. **Start with the loader alone,** then with the mod but all hooks off.
4. Switch the parts on one by one, or halve them, until it breaks.
5. Do both the good and the bad case twice. A single try once blamed an update that was innocent.

Find out how it ended: vanished, frozen, or closed by the person. "The game closed" isn't always a crash; ask.

## Usual causes, as met in these projects

| You see | Look at |
|---|---|
| Vanishes at once when one screen opens | Wrong inputs or return value of a hook on that screen. The most common one |
| Vanishes seconds later, somewhere else | The same: damaged memory |
| Crash while loading or changing area | The mod asked something that no longer existed. Fresh lookup each time, silence while loading |
| Crash at start | Hooks or speech too early. Wait until the game has a window and a first screen |
| Freeze for good | Waiting for a lock while calling the game; or starting speech inside a loading step |
| Crash when speech begins | Speech from the wrong thread. Give speech one thread of its own, start to end |
| Slow, sticky input | Searching all objects many times a second; writing to the log every frame |
| Fine on Linux, closes on Windows, or the other way | Test on the real system before release |
| Since the last game update | Places moved. See below |
| Everything silent, no error | The mod didn't load, or one script error stopped it all |

**A script's error guard doesn't stop a crash inside the game.** `pcall` or `try` only catches errors of the script itself.

## Rules that prevent most of it

- One new hook per test. Write its name to the log *before* it runs, so the last line shows where to look first. It is a lead, not proof.
- Never list every object on a timer. Find the one you need once, keep it, and check that it is still valid.
- Reading must never change the game. Stop reading while it loads.
- Print the version and the number of working hooks at start. That also shows when an old build is running.
- Check a fingerprint of the game's program. Unknown version: hooks off, and say it once.
- One key that switches the whole mod off.

## If players have it already

Say it openly, take the broken version down or mark it, and name the last good version. Go back to that one, and then search in peace. Test the fix on a clean copy of the game.

Never answer a crash by weakening protection, a virus scanner or the system's security.
