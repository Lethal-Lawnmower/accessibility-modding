# Unreal Engine 4 and 5

**Lawnmower's advice: your own C++ mod through Reloaded-II, not UE4SS.** UE4SS lists names of hooks but doesn't show where they are drawn or handled. It also failed to start in one game whose new engine version it didn't know; months and one game update later, Lawnmower's own mod in the same game was speaking within two launches. For looking up names it is still useful. Other modders do well with it, so don't tell someone to throw a working mod away.

## The usual order

1. Reloaded-II with an empty mod, then one spoken line. Start the game through Reloaded-II.
2. Find the engine version. It may be stored as UTF-16, so search for both kinds of text.
3. Find the engine's list of objects and names by byte patterns, not fixed addresses. Check at start that they fit; otherwise read nothing, and tell the player once.
4. Map the interface by class: which widgets exist, which hold text, who owns them.
5. **Follow the game's own selection.** Log what has focus for keyboard, controller and mouse. Often it is an invisible button; the objects around it tell which row it belongs to.
6. Read label, value, position and total from the game's list. Rows on screen are fewer than rows in the list, so take the game's own number.

Games often use Unreal's CommonUI, or a menu system of their own on top. Look before you hook standard functions: in one game 31 hooks registered and none ever fired.

## Traps

- **"Registered" isn't "fires".** Count the calls.
- A Blueprint child that replaces a function never calls your hook on the parent.
- Hidden rows call themselves visible; only their owner says hidden. Check the whole chain of owners.
- Template text ("Text Block", ON and OFF together) lies in hidden parts.
- The cursor may move before the new label is written. Reading at once gives the old one.
- Some text is written into a hidden field only to measure its width. Ignore fields that don't belong to the page.
- **Text has several roads:** plain, rich, input fields, digits as pictures. One hook doesn't catch all.
- Dialogue: catch the full line before it is revealed letter by letter.
- Read and call only on the game's own thread, and not while a map loads.
- Asking for a property that doesn't exist can crash the game, and a script guard won't stop it.
- Searching every widget many times a second makes the controller lag. Use the button's own event.
- In Lua, one block holds at most 200 local variables. After that the whole mod doesn't load.
- A newer game may have narration of its own. Try it first and find out what is missing.
