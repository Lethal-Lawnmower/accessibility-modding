# The data a pathfinder needs, and why

Read this before you promise or plan navigation in a 3D game. Then go to [finding the way](navigation.md) for the design.

## Tell the person first: this takes hours

**You won't get a pathfinder in 10, 15 or 20 minutes.** Lawnmower's figure: 5 to 12 hours of work, maybe longer. The two examples here, GTA San Andreas and Resident Evil 2, each took about 11 hours of active work over three to four days, going by their chat records. That includes menus and sound. Neither is finished, and Resident Evil 2 already built on lessons from earlier projects.

Say something like: "The beacon itself is the small part. Before it can lead you anywhere, I have to dig out how the whole world is built: walls, doors, floors, and what the story is waiting for. That takes hours, and you'll test it several times."

A beacon that points straight at a target *can* be made quickly. **Don't offer it as a pathfinder.** In San Andreas it led up the steep bank of a storm drain, and the player's bike crawled there for two minutes.

## Why so much?

A sighted player looks at the screen and sees at once: that's a wall, that's a door, it's locked, the way is up there. A pathfinder sees nothing. **Every one of those things must be read from the game, or the pathfinder is wrong about it and says so with full confidence.** A gap in the data becomes a player walking against a wall.

So reverse engineer all you may need *before* building: files, running game and code. "Because foot data can only get you so far," as Lawnmower put it: you need the world, its physics, movement and geometry.

## The list

Go through all of it. Write for each point in the project: **found, where, checked how**, or "this game doesn't have it". Never leave one out silently.

### 1. Player, camera and axes

**What:** position, facing, camera direction, speed, on foot or in a vehicle, in control or moved by a scene.
**Why:** the beacon is placed relative to the ears. If left and right are swapped, everything else can be right and the player still walks away from the goal. In Resident Evil 2 "+x is right" was assumed and wrong; 401 of 414 recorded steps proved the opposite before anyone heard it. In another game the beacon came from the opposite side for the whole walk.

### 2. The shape of the world: collision

**What:** every solid floor, wall, object, stair and slope. What *stops the body*, not what is drawn. Also the flags: some shapes only stop bullets or the camera, some are there and not solid.
**Why:** it is the only thing that says where walking is possible.
- **San Andreas:** 43,797 placed objects, about 2.5 million triangles. Checked against the running game: ground height right at 392 of 392 points, walls at 127 of 128 test lines.
- **Resident Evil 2:** 2,015 collision files, about 1.3 million triangles. 3,312 of 3,724 measured directions agreed within 5 cm; most of the others were things that move.
- **What happens with gaps:** another game's first map lacked three quarters of its walls and still looked plausible.

### 3. The walkable ground

**What:** the game's navigation mesh, its path points, or a map you make from collision.
**Why:** collision tells you what is solid; this tells you what is *connected*. Know what each one leaves out:
- **Resident Evil 2** has a mesh for its enemies. Nobody could assume that it fits the player, so it was compared with a real walk: 2,876 of 2,899 places lay on it, the rest at most 5 cm beside it. That was the first area only. Some layers were for single enemies that climb walls.
- **San Andreas** has a network of 68,237 path points with 143,622 links for traffic and pedestrians. It carries the long routes. **But it knows no walls.** The first leg, from the player to the nearest point, is a straight line. One test stopped at a wall 50 m short. That is still unsolved.
- 3,770 links had to be added between footpaths and roads, or a walker couldn't change from one to the other.

### 4. What the body can do

**What:** width, height, step, jump, climb, steepest slope, fall damage, swimming, each vehicle.
**Why:** the same map gives different ways for different bodies. Measure it with a script in the running game; don't guess.
- **San Andreas:** steps up to about half a metre, jump 0.82 m, climbs ledges up to 3.41 m, slopes to about 63 degrees, no damage from falls up to 8 m, death from 26 m. Without the climbing height the mod can't know which wall is an obstacle and which is the way.
- **Resident Evil 2:** the game's own links between places go both ways, also at drops. Taken literally, the route would send the player *up* a drop.

### 5. Height and floors

**What:** height at every point, which floor or room, stairs, ladders, lifts and where the lift is now.
**Why:** the same spot one floor up isn't near. In San Andreas the player circled 75 seconds under a target that was 3 to 4 m above, because nothing had said "up". After height and a climb sound were added, the whole mission was passed.

### 6. Doors, gates and barriers

**What, for each:** place, open or closed, locked, **from which side**, what opens it, which places it joins. Also shutters, breakable walls, and things a scene moves.
**Why:** a closed door is a wall today and a way tomorrow. With wrong data the route goes through it, or never finds the only way.
- **Resident Evil 2:** two doors shared one place and the hidden one was locked, so the player was sent to the wrong one. Far doors called themselves unlocked while that part of the building slept, and the route led in a circle. Now "locked" always counts, "unlocked" only close by or by story flag.
- **The key must be reachable without the door it opens.** So it needs an order: first the key, then the door.
- "Door in the way" isn't enough. Say what opens it, or the player is stuck.

### 7. Story: event flags, triggers and mission state

**What:** the game's list of story variables, who sets each and who asks for it; trigger areas; the current mission step; what a scene changes.
**Why:** this is what most people leave out, and **it decides both where the player should go and which ways exist right now.** Geometry gives you a way to anywhere. Only the story says where "there" is.
- **Resident Evil 2:** 4,080 named flags in 142 lists, 609 state machines for doors, levers and story steps. Decoding them told which key, lever or scene opens what. Compared with a real play: 11 of 11 triggers and 8 of 8 conditions matched. "Arrived" was then said within 10 ms of the game's own trigger.
- **What went wrong without enough of it:**
  - An objective changed its wording; the mod knew only the first one and went silent.
  - The player had to look at something first, and the mod started a 256 m walk instead.
  - A floor had fallen in during a scene and was still on the map: "blocked", six times.
  - The mod led to a spot just as it was about to explode. It knew the place and not the timing.
  - "Has the item" meant "carries it now", not "picked it up once".
- **San Andreas:** each mission can use another kind of marker. The beacon ignored one kind, so the whole ride home in the first play was silent. Missions with a chase or with someone to follow need rules of their own; one chase was lost, partly because of the mod.

A list of names isn't enough. For each flag you use: what sets it, what reads it, and what does it look like in a save at the start, in the middle and at the end?

### 8. The goal's real place

**What:** what kind of marker it is, which person, car or door it belongs to, the area that counts as arrival.
**Why:** a marker isn't always where you must go.
- **San Andreas:** interiors lie in a space of their own. The barber's marker used the inside position, and outdoors the route led the player out of the city. The fix was to read which *door* belongs to the marker. The game has 376 such entrances and exits.
- **Resident Evil 2:** an item lay on a shelf. The nearest floor was a small strip nobody can reach. The beacon also stopped 1 m short, while the game's own reach is 0.7 m.

### 9. Things and people that move

**What:** items, levers, enemies, passers-by, traffic, companions; what can be used now; whether each still exists.
**Why:** they block, they are goals, and they vanish. Asking an enemy that no longer existed froze Resident Evil 2. Plan the route without people, or one in a doorway cuts it. A moving goal isn't a new goal each second.

### 10. Areas, loading and saves

**What:** which parts are loaded when, how coordinates join, which version of a place each character or run uses.
**Why:** many games answer only for what is near. If the mod forgets the rest, the route flips. Joining parts that are never loaded together once filled a tunnel with rock.

### 11. When to be quiet

**What:** menu, scene, dialogue, fight, puzzle, loading.
**Why:** a beacon over a scene hides the words. And after it ends, guidance must come back: once a solved lock still counted as "in use" and everything stayed dead.

### 12. The play log

**What:** 10 to 20 times a second position, camera, sticks, goal, next point, beacon; on change: doors, flags, objective, prompts; everything spoken; "stuck"; and **why there is no goal** when there is none.
**Why:** the player says "it led me the wrong way". Only the log shows whether the map, the goal, the door or the sound was wrong. In both games nearly every fix came from it. Build it first. It holds game data and spoilers: private.

## How to get it

1. **Files first.** Find the archive format and look for open tools that read it; mind their licenses. Look for navigation, collision, scene, script and flag files. Check that a file is read to its last byte.
2. **Then the code,** for what the files don't explain: who reads this list, what does this number mean?
3. **Then the running game,** for the present state. Files say which doors exist, memory says which one is open.
4. **Then a real walk by the person,** ten minutes, with the log on. Compare map and walk: floor under every step, no wall crossed.

Files, code, game and walk must agree. When two disagree, stop and find out why. A map that looks right, a green test and a working play are three different things.

**All of it is game data.** Make it on the player's own computer from their own copy. Never publish the maps, lists or dumps. Protection stays untouched.

## Tests that lie

- "Every goal can be reached" was wrong in Resident Evil 2: the test walked through shut shutters. With real barriers about 150 missing steps came up.
- A simulated walker that follows only the beacon found faults nobody had thought of. It arrived in 688 of 688 walks, and real play still showed new ones.
- San Andreas: 11 of 12 and 10 of 12 scripted routes arrived, with traffic switched off. That says nothing about traffic.
- **What a person reached counts.** San Andreas: four missions passed with guidance. Resident Evil 2: from the start to deep in the second building, once about 800 m on foot with every step right. The player was Lawnmower, who has some usable sight, so it isn't proof that it is enough without any.

## Planning the hours

| Step | You have at the end |
|---|---|
| 1. Player, camera, play log | A walk you can replay |
| 2. World shape and walkable ground | A map that agrees with that walk |
| 3. Doors, flags, objectives | A list of what opens what, and today's goal |
| 4. Route and beacon, simulated | Walks that arrive, with doors shut too |
| 5. First play in **one** area | A log full of faults. That is success |
| 6. Fix, replay the log, play again | Repeats many times |

Write the state down after each step; it will be more than one session. On a small plan, spread it over days. Keep to one area until a person has walked it. A small 2D game with a tile map needs less: walls, doors, exits and flags are still needed, the rest shrinks.

**Pressed for time?** Then agree on something smaller and honest: a list of nearby things with direction and distance, called that. It isn't a pathfinder.
