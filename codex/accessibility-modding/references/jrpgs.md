# JRPGs and other role-playing games

A JRPG is mostly menus and text, so much of it can speak. It is also long: a player needs battles, shops, equipment, story **and** a way through towns and dungeons before the game is really playable.

How we know: menus, dialogue and parts of battles were heard in several such games. No JRPG was finished from start to end with our own mods. Points marked *(script)* were seen in the running game, played by a script, not by a person.

**buu420's way, from the first menu to the last dungeon:** [read it](buu420-jrpgs.md) before you plan a JRPG. Start with a complete walkthrough, and at every silence ask what the game is waiting for.

## Order of work

1. Title, new game, load. Try the load screen on its own; it may belong to a separate program file.
2. Dialogue and its choices. This is most of the game.
3. The main menu with everything in it.
4. Battle: commands, targets, results.
5. Shops, inn, saving.
6. Finding the way: [navigation](navigation.md).

**Choose a first test the player can reach in one minute.** One project built its first test on a choice that comes an hour into the game. It was never tried.

## Look for the shared parent

Menus in these games are often built from one kind of list window. In one game a single parent class stood behind 28 screens: items, equipment, shops, quests, books. One hook read the cursor, the columns and the rows of all of them. Look for that first. Then list the screens that go their own way.

To know you have them all, ask the code: which functions read the direction buttons? In that game there were 157 in one part alone. The cursor sound is a good lead too, but many menus never play it.

## Dialogue

- Find the function that shows page N of a conversation: speaker, line, style. Hook that, and the whole line comes at once. Waiting for the letters to stop is slow and drops short or repeated lines.
- Names, numbers and colour codes are filled in late. Resolve them first. A text that types itself out may count only visible letters.
- Order: speaker, line, then the question's answers. A question must be heard before its first answer.
- Voiced lines: ask the player whether they want them read too.

## Menus

- Item: "Potion. Restores 50 HP. Quantity 7. 1 of 4." This was heard and worked well.
- When a page turns to another party member, say whose page it is first.
- Equipment: name, what changes compared with now, who can wear it, whether it is already worn.
- Shops: price, how many you own, your money. After buying, say the state the game has really saved, not the preview.
- Say what a screen shows and not only its list: gold, experience, comparisons, help line. A good check is to list every field the game draws and compare it with what is spoken *(script)*.
- **Test with uneven values.** Current and maximum HP were swapped in one mod, and nobody noticed while everyone was healthy.

## Battle

| Moment | Say |
|---|---|
| A turn begins | Who, then the command |
| Choosing a skill | Name, effect, cost, enough MP or not |
| Choosing a target | Name, HP if the game shows it, status, position |
| An action happens | Who did what to whom, and the result |
| Victory | Experience, money, items, level up |

- Choices interrupt. **Results wait their turn** and aren't cut off.
- Put the whole party's state on a key. Don't repeat it every turn.
- Count what can be chosen. One mod said "1 of 3" for three monsters that were two groups.
- Two enemies with one name need a letter or number, as the game shows it.
- **Never ask the game a question that changes something.** One mod called a function to learn the target's name. It also picked a new target, and rewards were lost. It took two days to find.
- Damage may be drawn as pictures, but the function that draws it gets a plain number.
- Battles that don't wait: speak less, shorten, and look whether the game has a "wait" setting. We have little experience here.
- The player fights. The mod doesn't choose commands. If the game has its own auto-battle, make its switch speak.

**From buu420:** summons and other long attacks have several moments, each with its own start: [story 3](buu420-stories.md). For something that must be pressed now, explain it beforehand and give a short cue at the moment. HP, MP, buffs and debuffs go on hotkeys for each party member; buu420 only speaks what is on the screen. Looking up another member must not move the battle's own target. While HP is still counting, say that it is changing, not every number between. The keys from two real mods, and a test to try: [battles](buu420-battles.md).

## Who is speaking now?

Windows overlap in these games. Decide by **which window takes the buttons**, not by which one is open.

- A lesson can lie on top of a menu. Then the lesson speaks and the menu waits.
- Windows can be prepared, measured and hidden long before they appear. Read the window's own state: opening, open, closing, closed.
- One owner per line. "Fight" followed by "Fight button" means two readers are at work.

## Several parts or volumes of one game

They are often built from the same source. Work one out fully, then find the matching function in the next and compare them side by side. Positions inside objects move, and **not all by the same amount**, so check each one. Keep the numbers in one table per volume. If the game's file isn't the one you know, leave the mod's readers off, write it to the log, and tell the player once.

## Towns, dungeons and world maps

From buu420's mods, more on [the page](buu420-jrpgs.md):

- Categories: Story, people, objects, exits. Doors say where they lead.
- A chosen target stays chosen through map changes and battles.
- Vehicles: where can I land, can I walk to the entrance from there, and can I find the vehicle again?
- The beacon's beeps get faster **only** with the distance left, never because the player runs: [story 4](buu420-stories.md).
