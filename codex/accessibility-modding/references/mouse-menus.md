# Games made for the mouse

"It has controller support" doesn't mean that it has a selected row. In some games the controller only moves a mouse pointer.

## Find out which kind you have

Read in code, then let the person press arrow keys, Tab and the controller while you log what changes.

| What you find | What to do |
|---|---|
| Keys or controller move a real selection | Normal menu. See [hooks](hooks.md) |
| Selection exists, but some buttons never get it | Speak them as keys: "Continue: A". One player was stuck on a settings screen because its confirm button only reacted to a key |
| Only a pointer, over real controls | Build your own order through the game's controls, see below |
| Dragging, clicking on people, free placement | The largest job. List every such place before you promise anything |

**Look at the very first screen first.** A setup window or launcher that needs the mouse blocks a blind player before the game begins.

Make the list early: what does a click do that no key does? Inventory by dragging, map points, tips that only appear under the pointer. One project found this list late, and it showed that the job was many times larger than it had seemed.

## Speaking what is under the pointer isn't enough

It gives "a talking mouse": the player must find each button by chance. It can help someone with some sight. Offer it beside real navigation, not in its place.

## Your own navigation

1. **Get the controls from the game,** not from places on the screen. Fixed places break with another resolution, window or language.
2. **Keep an order:** as the game lists them, or by row and column. Say name, kind, value, state and position.
3. **Act through the game's own function** for that button, checkbox, slider or list. One mod first moved a pretend mouse. It worked in full screen and failed in a window. Lawnmower asked: "There's no way we can actually just check the box via the game's code." That was the real fix.
4. **Dragging becomes two steps:** pick up, choose the place, put down. Let the game check whether it is allowed. *(Our suggestion, not yet built by us.)*
5. **A grid** (board, inventory): arrow keys move by one cell; say what is there and where. Speak when the game says that the board is at rest, not while pieces fall. *(Played by Lawnmower and by another player.)*
6. **Don't take keys the game uses.** Read its key list first. In one game four of seven chosen keys were taken.

**Let only one of them speak.** A resting mouse pointer can take over the selection or speak an old row. Rank them: last used wins. Test with the pointer lying on a menu item.

This makes the game reachable and does not play it: the player still chooses every action.
