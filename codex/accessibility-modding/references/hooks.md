# Finding hooks

Goal: know where the game keeps what the player sees, and get it at the right moment.

## The idea

If the game shows it, the game knows it. Don't guess from the picture. Find the place the game itself asks.

A loader gets you in. A reader shows you how the game works. **Don't expect the loader to explain the game.** A list of names is a start and not an answer.

**A menu that "is just images"?** That is a guess until the files prove it. Read [pictures](pictures.md) before you write it down.

## Get readable code

Keep all of it in `private/`. Search it; don't read it whole into the chat.

- **Unity Mono:** ILSpy, or its command line version `ilspycmd`. Nearly the original code.
- **Unity IL2CPP:** Cpp2IL and the loader's own wrappers give class and function names. The code itself is in `GameAssembly.dll`, for Ghidra.
- **Godot:** GDRE Tools, which also runs without a window.
- **Unreal and own engines:** Ghidra without its window. See below.
- **Decomps:** the code is there. Start with "where is this drawn?"

### Ghidra from the command line

Ghidra 12 needs a 64-bit JDK. You run it; the person shouldn't have to click through its windows.

```
analyzeHeadless PROJECT_FOLDER NAME -import PROGRAM -scriptPath FULL_PATH_TO_SCRIPTS -postScript WhoUses.java "New Game"
```

It is in Ghidra's `support` folder; on Windows it ends in `.bat`. `scripts/WhoUses.java` finds a text, the functions that use it, and prints their code. It was tested on a small example program, not yet on a real game.

- Paths without spaces, brackets or `%`. The script path must be complete; a dot fails.
- Scripts in Java. Old Python scripts no longer run.
- Read the log. It can fail and still end quietly.
- Big program: import with `-noanalysis` first, then look at chosen parts. Tell the person before a long run.
- Limit memory with `GHIDRA_HEADLESS_MAXMEM`, and leave enough for the computer.
- If the program looks almost empty, it may be packed or protected. Go back to the protection part of [starting](starting.md).

## Map the interface, all of it

1. Start from words the player sees: "New Game", "Options".
2. Texts are often stored by a number or key. Then search for the key, and find the function that turns it into words.
3. Follow the callers up until many screens meet in one place. List all callers, so you know the list is complete.
4. Find how a row becomes selected. Often the game plays a "gain focus" step, or compares each row with one stored number while drawing. That number is the cursor.
5. Write down every screen, its shared parts, and which ones go their own way.

In one game a single parent class stood behind 28 screens. In another, one label function had 680 callers. Look for that place first.

## Before you hook: four questions

1. **Who calls it?** Listed "script" functions can be small wrappers the game itself never uses.
2. **When?** A menu can be built long before it is shown.
3. **What does it carry?** Text fields can hold leftovers from the designers.
4. **Who owns the state?** Which object holds the row, and how long is it valid?

If you can't answer one, look again instead of trying.

## Hook one thing

1. Check the exact inputs, their order and the return value. A wrong one damages memory and crashes later, somewhere else.
2. Find the function by a byte pattern that matches exactly once, or by name. Programs load at a new address each time, and updates move things. No match: leave that hook off, write it to the log, and tell the player once that this part doesn't work.
3. Only write to a log at first. Ask the person to move through one menu.
4. Did it fire? Once per move? With the right text? For the selected row?
5. Look at *all* values the call carries. Looking only at the first one once cost eight months.
6. Then speak, and ask what was heard.

**Hook** when the game calls something at the right moment. **Read a value regularly** when the cursor moves without a call, and act only on change. Often you need both: the hook says which screen is open, reading says which row.

Do as little as possible inside a hook. Copy what you need and let the speech happen elsewhere. Never call a game function that changes something.

## Traps we met

- **Harmony:** the parameter must be called `__instance`. One failing patch can stop all later ones, after the log already said "loaded".
- **UE4SS:** useful for names. It sees what Unreal shows of itself, not ordinary compiled code.
- **Rows spoken one off:** the order in which rows arrive isn't always the order on the screen.
- **Numbers all wrong from the third row on:** the number was read as the wrong kind.
- **Said twice:** the game destroys and rebuilds the window within milliseconds.
- **Virus scanner blocks a stand-in DLL:** common for this kind of file. Publish the source and say so. Don't tell people to turn their scanner off.

## When you are stuck

Don't try the same thing an eighth time. Ask:

- Where did I look, and where didn't I?
- Were all my tries the same method?
- Is there a menu script, a library or a data file I haven't opened?
- What works already that I can compare with?
- What did the person say about it? Did I check that?

Then change the method. Only call something impossible with the method named, and write it down that way, so the next session doesn't take it as fact.

**A real example:** [from colors to the real cursor](story-the-real-cursor.md).
