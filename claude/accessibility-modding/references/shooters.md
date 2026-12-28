# First and third person shooters

Lawnmower's recommendation: **real 3D sound through Steam Audio, a pitch system for aiming, and sticky aim that doesn't completely hold your hand.** The player still finds the enemy, aims and shoots.

How we know: Lawnmower played one third person shooter with enemy sounds and sticky aim, and got from the start to deep in the second building. In a wave shooter an older, stronger aim help worked too. Lawnmower has some usable sight. **We have no proof yet that a player without any sight can get through a level this way.** Say so, and test with someone who can't see the screen.

## Order

1. **Menus, settings, weapon and ammunition.** "Ammo, 10, 0 in reserve" when it appears, then only the new number.
2. **Finding the way.** The largest part: [the data a pathfinder needs](navigation-data.md).
3. **Where are the enemies?** 3D sound.
4. **Am I on target?** Pitch, or a tone.
5. **Sticky aim,** last and adjustable.

Aim help without step 3 is nearly useless. A console game's own aim assist was switched on in one game, and "don't think it works" was the verdict: **it helps a player who already sees the enemy. It doesn't search.**

## 3D sound with Steam Audio

[Steam Audio](https://github.com/ValveSoftware/steam-audio) places a sound around the player's head: left, right, behind, above. It needs headphones; say that in the readme.

- **Give it a rich sound,** with overtones and a little noise. A pure tone gives the ear nothing to place.
- **Test the direction in the game,** one side at a time. A sound can be rendered perfectly and still get left and right, or front and back, wrong.
- Ears where the camera is, if the right stick turns the camera.
- Its own volume, apart from the game's. Check first how the game makes its sound: in a game with FMOD only, engine sounds of your own may stay silent.
- License: Apache-2.0. Check it against yours: a ready-made file contained a part that doesn't fit the GPL without an exception. It was no problem for private use.

**Enemies, as built and played in one mod:**

- Weapon down: the nearest enemy sounds, about every 0.6 seconds when close and 1.5 seconds when far.
- Weapon raised: the enemy nearest to the sights, faster as the sights come closer. Route and item sounds pause.
- Only enemies that were in view or very close, with no wall between. It keeps sounding about 4 seconds after they are hidden. **No enemies through walls:** a sighted player doesn't get that.
- Dead means silent at once. An enemy lying down that still lives keeps its sound; that can be switched off.
- Few sounds at a time. The game's own steps and growls are information too.

## Pitch for aiming

Left and right are easy to hear, up and down aren't. So let the pitch carry the height: higher when you must aim higher, or the other way round if the player prefers.

Outside the game, one player shot at six moving targets:

| Height told by | Misses |
|---|---|
| nothing | 10 |
| pitch as vibration in the hands | 6 |
| pitch of a hum in the headphones | 4 |
| the same hum in 3D | 1 |

The same six targets each time, so practice helped too. It is a hint, not proof.

- A steady hum isn't for everyone. Lawnmower turned one down in the game: "I think the humming gets in the way." Offer short pulses, and an off switch.
- A clear sign for "on target" is worth more than a fine scale. Check it with the same ray the shot takes.
- Head, body or legs as three tones was built once, and never confirmed by ear.

## Sticky aim, not auto-aim

**Sticky aim slows the stick when the sights pass over an enemy. It never turns the camera.** The player finds the target and pulls the trigger. That fits rule 4: the mod doesn't aim or choose.

- Start weak. Lawnmower called the first version good but "too sticky" and wanted 75 percent less.
- A strength setting from off to strong.
- Slow the *real* input. In one game only the picture turned and the shots went elsewhere; in another the mouse went round the slowdown.
- Only for the player. In one build bots may have got the help too.
- Look for the game's own help first. If the game offers aim assist or lock-on to everyone, read that option aloud; using it is the player's choice.

**Snapping, locking on and firing by itself** are what Lawnmower moved away from. Some of the early projects had them. "What I'm trying to do here is stray away from the conventional accessibility mods... Auto walk, auto aim, auto fire... Accessibility isn't a lazy tool either." If someone asks for it, explain that, and offer better sound and stronger sticky aim.

**Missing shots may be a missing fact.** Out of ammunition, out of range, a wall between, wrong weapon: say it before you make the aim stronger.

## Touch

A strong pulse on target, a different one for a hit taken. Some players have too much in their ears already. See Haptic Vision at the end of the main page.

## Only offline

No help of any kind in online matches with strangers, and never near anti-cheat. See [starting](starting.md).

## Test

- Practice first, outside the fight: one still target, then one that moves.
- For testing the *way*, a mode with full health and ammunition helps, clearly named and off by default. Don't judge aiming in it.
- Log every shot: where the sights were, where the enemy was, hit or not. In one test 79 shots gave 22 hits, and the log showed why: the stick was used in full flicks for a target 1 to 2 degrees wide.
- Then ask what they heard, and which sound was too much.
