# PC ports: decompilations and recompilations

A port is an old console game turned into a program for the PC. You have its source, so there is no loader and nothing to hook from outside. **You can build access into the game itself.**

Known from Lawnmower's own work on several ports: some played by people, some only checked with scripts. Points marked *(script)* were not confirmed by a person.

## Two ways to do it

| | Built into the port | A script that runs inside the port |
|---|---|---|
| How | Speech is called from the port's own code, where a menu moves or a text is drawn | One script, often made for an emulator, reads the game's memory from the side |
| Good at | Knows which window is really open. Also reaches the port's own menus and settings. Can catch a text at the moment it is drawn | Very fast start. Easy to change without building. The same script can serve an emulator and the port |
| Weak at | Must be built each time. Must be merged when the port is updated | Works with addresses, which change between builds. Often meets old text left in memory. Doesn't run while the port's own menu pauses the game |

**Recommend the first.** It is Lawnmower's preference, so say that it is one. Two modders made the same game speak in these two ways, and both ways led to a mod that talks. The script had better navigation; that came from the work put into it, not from being a script. If a good script exists already, helping with it can be the better choice.

**They can follow each other.** In one port an existing script was running inside the game and speaking after 14 minutes *(script)*. Use that as proof that speech works. Then move each part into the port's code, starting with the menus. Take over someone's script only if its license or its maker allows it, and name them.

## Building it in

1. **Build the port unchanged and start it.** Write down the exact version and commands.
2. **Is it decompiled or recompiled?** Decompiled code has functions people have named, though names can be wrong, so check what a function does. Recompiled code is made by a program and mostly nameless. **Don't edit generated files;** the next build overwrites them. Put your part in the port's own runtime code around them.
3. **One small speech file of your own,** which passes text to Prism. Everything else calls it. With access switched off, the game must behave exactly as before.
4. **Find the shared places:** where text is drawn, where a menu's row changes, where a window opens and closes.
5. **Take the text when it is drawn,** with its window and row. Many old games write it into a scratch space and reuse that a moment later. Reading memory afterwards gives nothing, or the item before.
6. **Ask who owns the screen now.** Most wrong speech in ports was text from a window already closed. Speak only for the window that takes the buttons.
7. **Reading must never write.** Give your code read-only access where you can.
8. **The port's own menus too.** Settings, key setup, save states and the pause menu belong to the port, not to the old game. A blind player needs them first.
9. **Compare what is drawn with what is spoken.** List every field the drawing code shows. This found missing prices, comparisons and MP *(script)*.

## Testing

You have what other modders don't: you can start the game at a certain place, with a copied save, and press buttons by script.

- Compare speech with the game's real state: gold, items, HP. A test that expects the same mistake as the code passes.
- After loading a test save, first check that it shows the state you wanted.
- Copies of saves only.
- **Then a person plays, early.** One of these projects passed 80 scripted checks in eight days, and nobody had listened to it. It was set aside. Don't repeat that: ask for a listen after every finished screen.

## Living with the port's updates

- Keep your code in your own files, with short calls from the port's files. Then merging stays small.
- One branch per change, each on the plain port. A fix the port has made itself can then be dropped.
- An automatic updater can overwrite your work without a word. Check for one.
- Offer the work to the port's makers if the person wants that. Built-in access that everyone gets is the best result.
- Ask the port's makers about their rules and check its license before publishing a changed version.

## What must stay private

The player brings their own copy of the game. **Never share** the ROM, files taken from it, or a finished program that was built from it: it can contain the game's code even when the ROM isn't inside. Share your source or a patch, and let players build it from their own copy, the way the port does.
