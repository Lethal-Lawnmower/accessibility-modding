# Emulator scripts

For an old console game that has no PC version or port: a script runs inside the emulator, reads the game and speaks. First check whether a [port](pc-ports.md) or a finished script exists.

The player brings their own copy of the game. Never say where to get one, and never put it, its text or decompiled code into the project.

## The emulator

Lawnmower's advice: [Amethyst's fork of BizHawk](https://github.com/RealAmethyst/BizHawk). Its menus work with a screen reader, and scripts can speak through Prism: `speech.say(text, interrupt)`, `speech.output` for speech and braille, `speech.stop`. *Read on its page on 2026-12-25; not run by us, so begin with the test below.* It has Windows and 64-bit Linux releases. Link to it; don't bundle it.

## Order of work

1. **Prove that the script runs.** One line in the log, then one spoken line. "No error" doesn't mean it ran. Wrong Lua version features can stop a script silently.
2. **Look for what is known about the game:** a public decompilation or disassembly from a clean source, fan translation tools, documents about its text files. Never leaked source code.
3. **Otherwise read the game's own code** in Ghidra, set to that console's processor.
4. **Text:** find the format of the game's text files or the function that prints. In one project, reading the text files replaced days of memory watching; 2,200 lines of script became 700. "Leagues and miles better."
5. **The cursor is a separate job.** Text isn't focus. Find the number that holds the row, best in the code that draws the menu. Projects that began with text often never solved the cursor.
6. Then dialogue pages as the game shows them, battles, and [finding the way](navigation.md).

**Watching memory for changes** shows that a number changed, not what it means. Use it to check what the code says. When you do search: make sure the menu is really open, and compare *after* the game has moved the cursor.

## Acting when code runs

`event.on_bus_exec(function, address)` calls your script when the game reaches a place in its code. Not every console core supports it, and BizHawk says so in the Lua window. Otherwise read the value once per frame and speak only on change. *Read in BizHawk's documents; the fork wasn't tested.* In another emulator these faults cost days:

- Is the hook called before or after the instruction? One too early or late, and nothing matches.
- Print the raw register values first. All zero once meant `r3` had to be `R3`.
- Adding and removing hooks all the time reset the game. Leave them in and let a condition decide.

## Traps

- **Reading much memory every frame** makes the game crawl. One script copied 128 KB each frame and gave one picture per second. Read few bytes, search only when the screen changes, and remember "not found".
- **Slow? Switch the script off and compare** before blaming the emulator.
- Letters are often numbers of the game's own table. Special letters can cut a text short.
- Text that is still being printed: wait until it stops, or read the full line from the source.
- The same address can mean something else in a battle. Know which screen is open.
- Counting button presses to follow the cursor goes wrong after one missed press.
- Another region or version of the game has other addresses. Check which one is running and say so if it is unknown.
- **Only read.** A script that writes to memory changes the game.
- Print the emulator's real key names first, and compare whole names: a search for "X" once pressed "Touch X".

## Sharing

Only the script, a readme, and which version of the game it needs. Give a checksum, not the file. Your script has a license of its own.
