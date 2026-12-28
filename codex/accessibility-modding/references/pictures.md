# "It's just images"

**Treat that sentence as a guess until the files prove it.** It is one of the costliest wrong conclusions in Lawnmower's records.

- **Wrong once, for eight months.** Known text functions stayed silent in a game's menus. Within nine minutes "likely a picture" had become "it is a picture" in the notes, and the menus were given up. Lawnmower didn't believe it. A look into the menu files showed ordinary text fields; the text took a road nobody had watched. Two screens really were pictures, which had made the wrong idea believable.
- **Right once, and solved the same day.** Another game's start logos and health warning really are pictures. The mod asks the engine which picture is showing and speaks what that picture says.

So there are two questions: **is it really a picture?** And if so, **how does the game know which one to show?**

## Is it really a picture?

"My hook stayed silent" doesn't answer it. These do:

1. **Open the menu's own files** and look for text fields. Look for the words in the game's text files, also in UTF-16.
2. **Change the game's language.** Does the word change? Then there is text or one picture per language, and the game chooses between them.
3. **Find the function that draws it,** and see what it is given: letters, a text key, a number, or a picture name.
4. **Letters drawn as pictures are not a picture of a word.** Many games draw each letter as a small image, but the whole word passes one function first. Damage digits can be images while the function gets a plain number.

Check screen by screen. One picture on the title says nothing about the options.

## It is a picture. Now what?

The code still knows **which** one it shows. In this order:

1. **A name in the game's own data** for the same thing: item, character, stage, language. Best, because it follows the game's language.
2. **The picture's file name** or its place in the menu, tied to a label you wrote.
3. **A caption written once** by looking at the picture outside the game. You can look at it yourself; the person needn't. Tie it to that exact file, so a changed picture stays silent instead of saying something wrong.

- Write in the notes that the label is yours and in which language. Don't let it pass as the game's text.
- For the selected row you still need the cursor's number, as in every menu.
- Unknown picture: log its name. Decoration stays silent. If it is something to choose, say once that its label is missing; never guess.
- Keep the pictures out of the project. The label may go in, the art not.

**No text recognition and no colour watching while playing.** Guessing from the screen was tried for one menu. It cost 50 minutes and a crash report; the game's own row number was found later and worked.

## Button symbols and icons

- Button symbols inside a text are often dropped without a word: "Press to jump". Find the game's own symbol table.
- Name the button after the controller that is really connected. One mod said "button South" until it asked the controller.
- Icons carry meaning: locked, equipped, new, poisoned. Say the state, not the look.
- **State shown only by colour:** read the value behind it. "Critical" helps, "red" doesn't.
