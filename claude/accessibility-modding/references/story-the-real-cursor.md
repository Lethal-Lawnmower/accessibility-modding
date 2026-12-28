# Story: from colors to the real cursor

TheBlindOni said yes to this story being here.

For the AI: this is a real example of replacing a guess with the game's own cursor. Use it when a mod reads the selection from colors, brightness or drawing order. The method counts, not the game: another game keeps its cursor somewhere else. The mod has no license, so don't copy its code.

Told by Lawnmower. Words in quotation marks were really said.

## What TheBlindOni built

TheBlindOni wanted to play .hack//G.U. Last Recode. It's a JRPG in four volumes, and it doesn't talk. So they started a mod on November 23, 2026. Their own changelog lists 128 changes in ten days: menus, dialogue, battles, mail, 3D sound beacons, routes, and an installer other players can use.

A lot of it was done the way experienced modders do it:

- Every change says why it was made, what the log showed, and what wasn't tested.
- Within the first days they asked to set up decompiling, so the cursors could be "found properly instead of guessed". Several menus already read the game's real cursor.
- They really played it, for hours, and wrote down where they got stuck.

**The mod wasn't perfect, and it still made the game playable for them.** I want that said first.

## Where it went wrong

In a lot of menus, the mod worked out what was selected from the **color of the text**. The AI could see colors in its log, so it used them. It even had a reason: in the code, the selected answer gets a different color.

It worked, until it didn't:

| What the player ran into | Why |
|---|---|
| "Yes" and "No" were swapped, so a language setting never got saved | The color was read backwards |
| The menu said the wrong item; they had to pick "Strategy" to open "Party" | In a scrolling list, the item that just appeared isn't the selected one |
| Items jumped around while fading | A fading color looked like a new one |
| No selection at all in the save shop | Every row was white |
| New Game: normal mode and cheat mode were swapped | There, the selected row is the dark one |

Every fault got its own fix, and every new screen needed another one. Nobody was careless. **A guess that worked once is hard to let go of.**

## How I fixed it

I played it, and New Game was backwards. So I asked my AI: **"how much of this is guessing from colors?"**

After that I said, "no more color guessing. Let's do it exactly how I mod my games. The correct hooks, offsets, all of that."

Here's the idea. **The game never figures out what's selected from a color.** It keeps a number, the cursor, and picks the color from that. Read the number, and the color doesn't matter anymore.

I steer and test, and the AI does the digging. For New Game, the digging went like this:

1. Start with something you know. The help line in the log has a name, so search for that name in the title screen's program.
2. See what uses it. That leads to the function that builds the menu.
3. The help texts sit side by side in one object. That object is the menu.
4. Another function picks one of those texts to show. To pick one it needs a number, and it reads that number from the same object.
5. The code that draws the menu compares each row with the same number, then picks black or gray. Two places agree, so that's the cursor.
6. Hook the function that runs while the menu is open. Write to a log first. Speak later.

Then came the bigger step: **look for the shared parent.** One kind of list window was behind 28 screens. One hook read them all.

Dialogue worked the same way. The mod had been waiting for the letters to stop appearing. But the game has a function that shows page N and knows who's speaking. Hook that, and you get the line right away.

## We got things wrong too

- The first fix for New Game was wrong again. It assumed the selected row is the bright one. The test made the same mistake, so it passed.
- The AI said every menu was covered. Twice. It was wrong both times. Searching for the cursor sound found 47 menu functions. Searching for the direction buttons found 157.
- The word screen stayed silent after it was "fixed". The hooks were on three other screens with almost the same code.
- The load screen was silent. The title is its own program, and nobody had opened it. I only found that by playing.

## Finding the way

The old pathfinder came from walking, bumping into things and saving trails. It read 138 pieces of the ground. The first field really has about 1,700. Bridges and gates were in a second list. When it couldn't find a route, it quietly switched to a rough map or a straight line, right into water or a wall.

The new one reads what the game itself uses to stop you. If there's no way, it says "no way known". I played it through the first field: three altars and on to the temple, and I never got stuck. That took about six minutes from the first objective. It was my second time through, so knowing the field helped.

Then it failed twice. It aimed at the map mark on the temple's roof instead of the door. And in town it couldn't find a way through a door, so I couldn't save that run. **Both are fixed, but nobody has played the fixes yet.**

## Giving it back

TheBlindOni didn't ask me to do any of this. I just offered it to them. It's their mod, so I didn't make my own version of it. "Let's treat this as a gift, a Christmas gift." They got a message, a short guide in plain text, and a draft of the changes to take or leave. "If he's not comfortable with me making those changes, I'll remove everything."

For me the point was to "show the developer how to improve it and learn for future projects".

## What to take from it

1. Ask your AI: **"How much of this is guessing?"**
2. Color, brightness and drawing order show what the game decided. Find where it decides.
3. Get two places in the code that agree. Then hook.
4. If every screen needs its own trick, look for the parent.
5. When a test passes, ask if it has the same mistake as the code.
6. Then play it. Some of the worst faults only showed up that way.
7. Help people with their mod. Don't go around them.

## How we know

- **Played by me:** the reversed menu, the silent load screen, the new route finder in one field, one temple and part of a town.
- **Heard in the game's log, played by a script:** many menus, dialogue, a battle and its result.
- **Checked outside the game only:** the load screen's fix, and volumes 2 to 4.
- **TheBlindOni's own account:** everything about the ten days before.
