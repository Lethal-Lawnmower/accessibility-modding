# Finding the way

Goal: the player knows where things are, chooses a goal, and walks there themselves.

How we know: Lawnmower reached goals this way in several 3D games, from single rooms to a long building. Lawnmower has some usable sight and sometimes used it. **This doesn't prove that it is enough without any sight.** Tell the person that, and have a player with no sight test it.

**Read [the data a pathfinder needs](navigation-data.md) first.** A pathfinder isn't made in 10 or 20 minutes. Lawnmower's figure is 5 to 12 hours, maybe longer, and most of that is digging: collision, doors, floors, story flags, goals. Tell the person before you begin.

## Before you build

1. **Write a play log first.** Ten times a second: position, direction, camera, target, next point, beacon. Also every spoken line. Nearly every fix came from it. It is private.
2. **Ask what the game itself uses.** What stops the player? What path do its characters follow? What is the story waiting for? Read that. Don't learn walls by bumping into them.
3. **Compare your map with ground the player really walked.** One map matched 0 of 35 places and was thrown away before anything was built on it. Another looked right with three quarters of its walls missing.
4. **Check left, right, front and back one by one.** Two projects had them reversed. Use one target clearly to one side, in the running game.

## Where can I stand?

In this order:

1. A navigation mesh the game brings along.
2. Ready path points, common in big outdoor worlds. They know no walls, so the first and last piece need care.
3. A map built from the game's collision: small cells, the player's real width and height, steps, slopes.

- **Read all of it.** One mod read 138 pieces of collision; the field had about 1,700. Bridges, altars and gates sat in a second list. Of 35 places the player had stood, 5 were reachable before and all 35 after.
- **A piece can be there and not be solid.** Look for the flag.
- **Near isn't reachable:** other side of a wall, other floor, on a shelf.
- **Doors have a state, a side, and something that opens them.** Not seen yet means "way may be closed". Some doors carry you through and look like a wall.
- Build map data on the player's computer. It belongs to the game, so never publish it.

## What is the goal?

- Take it from the story's own state, not from the nearest marker.
- **A place check is often an area measured from a point.** Use the area. Using the point sent a player back to a place already finished.
- Not every check is a goal. Some turn the player back.
- Done means the game says so.
- A mark on the map can sit on the roof. Find the door.

## The route and the beacon

- Beacon a few metres ahead **on the route**, about 2.5 m on foot. Then it never plays through a wall.
- Real 3D sound for headphones. The direction by where it comes from, the distance by how fast it beeps. Not by volume.
- Update it often: 30 times a second. At 4 it lagged behind when turning.
- When the player strays, plan again from where they are.
- One sound, one meaning. Silent in fights, talks, menus and scenes.
- **No way found? Say so: "No way known on foot."** Never switch quietly to a straight line or a rougher map. In one game the exact route failed 20 times, and each time the fallback led the player back and forth.

## The list

- Hold a button, choose a category, then an item. Nearest first, by walking distance.
- "Lever, 12 metres, ahead right, way closed: Gate. 2 of 5."
- **Looking isn't choosing.** Moving through the list doesn't move the beacon. A separate button starts it.
- Only what a sighted player could know, unless the person wants more. Ask.
- Unknown things get an honest name: "Entrance", "Door".

## Ask the person

There is no right answer to these; our own projects differ: pitch for height, how fast the beeps get, spoken turns, compass or left and right, everything in the list or only what was seen.

Auto-walk is allowed, but it is the player's choice, and any touch of the controls ends it. The mod never plays for them.

## Test

1. Simulate many walks, with doors shut too. Check that the test *can* fail: one called every goal reachable while 150 steps were missing.
2. If the person agrees, run a script in the real game, on backed-up saves. That is no proof for a player.
3. Then one walk by the person, with a short list. They use only the sound and the list; wherever they had to look, the mod has a gap.
4. Read the log, fix, replay the same log, ask again.
5. If worlds or saves differ between players, test many. One mod worked in one town and failed in everyone else's.

## Unsolved for us

The first and last piece of path networks, kerbs and traffic, goals that move, boats and aircraft. Say so when a game needs them.
