# Five stories from buu420's mods

This page is by buu420. **buu420's voice isn't part of it:** nobody may use or imitate it.

"I" on this page is buu420. For the AI: open this for the method, not for the game. The second line of each story says which game it is. Each one ends with how it is known; keep those marks when you retell it.

| If this happens | Story |
|---|---|
| The mod goes silent and buttons do odd things | 1 |
| A sound is heard and nobody knows what happened | 2 |
| Speech or a description comes too early, or its beginning is missing | 3 |
| The beacon gets confusing when running | 4 |
| Someone finished the game: what is still missing? | 5 |

## 1. The buttons worked. They were changing his name.

Final Fantasy IX · Echos of Gaia

### 1. What the player needed

You light a candle near the start of the game. Next you’re supposed to name Zidane. The mod went quiet right at the point where the buttons changed what they did.

### 2. What we checked first

The report raised a question about the screen reader. We knew menu requests had gone to NVDA earlier and a different voice was handling speech by the first battle. It made sense to check where the speech was going.

### 3. What that didn’t explain

There was another clue in the log. By the time the game got to the next part, the hero had a name that looked like somebody had been pressing gameplay keys.

We ran the opening in a copy of the game and counted how many announcements came from the naming screen. Zero. Switching voices couldn’t have helped with those.

### 4. What was happening

When the box opens, the game selects the whole default name. Pressing X or C can replace it immediately. You can be doing your best to advance the dialogue and end up naming the main character instead.

### 5. What changed my mind

When I first passed this along, I wasn’t even sure we could help with it. The part that mattered was finding out what happened to those button presses. The game had responded to them.

### 6. Where we put the speech

We worked in the game’s naming screen through Memoria, the C# project Echos of Gaia builds on. Once the screen is visible, read the current name and tell me I’m editing it. Read changes, the blank-name warning and the option to restore the default.

There are two confirmations. On the keyboard, the first Enter finishes editing. The next accepts the name. I need to know which one I just did.

### 7. What would have caught it sooner

Start a new game. Change the name, erase it, trigger the warning, restore it and accept it. Follow the next line of dialogue far enough to find out which name you kept.

### 8. How we know

**Read.** The naming screen selects the default name and handles editing and acceptance separately.

**Seen running.** The old and new versions both reached the next dialogue. The old version logged zero naming announcements. The new one logged eleven across the whole editing test. Those weren’t eleven lines on entry.

**Tested outside.** Menu tests covered edits, the warning, reset and both confirmations.

**Still open.** We couldn’t establish exactly what the original player pressed or why the voice changed. The output meter moved during a later NVDA check. Nobody verified the words by ear in that check.

## 2. I could hear the thump

Final Fantasy VII · Blind Soldier

### 1. What I needed

On the train, Barret’s talking and there’s a heavy impact. Did he hit the man he was talking to? Did he hit something next to him? I could tell something happened. I couldn’t tell what.

### 2. Where we started

We already had descriptions for a lot of the silent actions. If I only checked that the dialogue was reading and the parts in between had descriptions, this conversation would have sounded pretty complete.

### 3. What I kept hearing

There’d be a conversation, a sound like somebody getting hit, and then more dialogue. I was still trying to work out what the sound meant.

### 4. What was missing

In this case Barret strikes the wall above the seated man. The man jumps. Barret then aims his gun-arm at him. If I assume the man took the punch, I’ve come away with a different idea of what happened.

That moment had no matching description in our list. I could hear a pattern in what we were missing. We didn’t establish that there was a rule in the code to skip every action with a sound.

### 5. What I said at the time

“I just noticed that if it has a sound, it doesn't seem to describe it.”

### 6. How we timed it

The same sound could be used somewhere else. What we wanted was the particular time the game told that sound to play on the train.

In VII the scene is running from a script. Blind Soldier can tell which room we’re in, which character’s script is running and which instruction it’s reached. We tied the description to the sound instruction at that spot. The very thing that left me guessing gave us the timing for the line.

### 7. What I’d try earlier

Listen to the scene without the new narration and say what you think just happened. Have that checked against the action on screen. If two different things could have made that noise and it matters which one happened, there’s your description.

### 8. How we know

**Played.** I heard the impact and couldn’t identify the action.

**Read.** The mod’s scene list and the code that matches it show the description tied to this particular sound instruction. I don’t have a listening check for the finished line in this scene.

## 3. The summon sounded great. Where was the beginning?

Final Fantasy VII · Blind Soldier

### 1. What I wanted

Some Limit Breaks are over pretty quickly. Some summons go on long enough that you could describe several things. First you see the character casting. Then something appears, does an attack and you see the result. I want to follow that in the same order everybody else does.

### 2. The first try

The game already knew which attack was starting. We used that to pick a short description and played it when the action started.

### 3. What went wrong twice

The description could tell me what the summon did before it had even appeared. Then there’d be a long stretch of action with very little description.

We split that up and timed the lines to the animation. I liked it. Then I realized there was a whole little animation up front where the character calls the summon and the game shows the attack name.

We added a line for that, checked the build and I tried it again. I heard the other descriptions. The opening still didn’t play.

### 4. What we’d missed

Starting a cast and starting the summon’s own scene are two different events. Once we got the main scene right, the opening needed its own timing.

Our first check for the attack name expected the game to mark it as visible a certain way. During my cast the name was on screen, but the value we were checking didn’t look the way we expected. The usual place we looked for the text was empty, too.

### 5. What I told the AI

“sadly the summoning opening didn't play, just the descriptions.”

That narrowed it down. There was no reason to redo the recordings I’d just heard.

### 6. How we fixed it

I cast Shiva and left the game open. We captured what the game was doing during that cast and made a test that could play those events back to the reader.

We used the moment the attack name appears to time the opening. The screen reader gets the name first. The short casting description can start once the reader is clear, provided the character is still casting. The main lines follow the summon’s own animation. Pausing the battle pauses the narration.

The opening also has its own entry in the description history. Hearing the rest of the summon shouldn’t cost me the bit that never played.

### 7. What would have caught it sooner

Start the test before selecting the command. Check the name, the casting effect, the appearance and the attack separately. Try a second cast, then reset descriptions and try again. A test that starts when the creature appears will always miss this bug.

### 8. How we know

**Played.** I heard the early version, the improved main descriptions and the missing opening.

**Seen running.** We captured the attack-name display during a real cast.

**Tested outside.** The repair passed a replay of that cast. **Read.** The mod and its tests cover the two timings, pausing and separate history. I don’t have a final listening check for the repaired opening.

## 4. I said the beacon couldn’t keep up with me

Final Fantasy Resonance · Visions of Grandshelt

### 1. What I needed

I wanted a sound I could follow while I moved. I’d tried spoken directions, and waiting for the screen reader to finish could actually slow me down. With a beacon I could hear which way to go. The faster it beeped, the closer I was getting.

### 2. Why we tried faster beeps

It worked a lot better walking than running. When I ran, the sound seemed to move all over the place. I asked for it to keep up.

If you’re moving fast, you can pass a turn between two beeps. The first fix put the beeps closer together when you ran. A sharp turn could speed them up too.

### 3. Why I brought it up again

Navigation still felt weird. Just going from a walk to a run could give me the same information I’d been using to tell how close I was to my destination.

### 4. What had got mixed up

How often the mod checks where I am and how often it plays the sound are two different things. It needs to keep track of where I am the whole time, even between beeps.

### 5. How I put it

“The beacon rate is only supposed to speed up the closer you get to your target.”

### 6. What we changed

We used the game’s live position and the route we were following to keep the direction up to date. In the part of the mod that plays the sound, we used the distance left on the route to set the time between beeps.

Take a corner and the sound can move to the other side. If you still have the same distance to go, you get the same spacing.

### 7. A test I’d do first now

Start in exactly the same place. Walk to a pickup. Go back and run to it. Compare the beeps where the distance left is the same. Then go the wrong way on purpose and come back. Keep going until the game actually offers to let you pick the item up.

### 8. How we know

**Played.** I reported what the beacon sounded like at both speeds.

**Read.** The two versions of the sound code show the running and turn adjustments and their removal.

**Seen running.** In a muted copy, at about 32.4 metres remaining, the interval was 1,047 milliseconds both walking and running. Both trips reached the pickup prompt. That verified the timing and the route. I’d still want someone to listen to the turn at a run.

## 5. They beat the game and still had a report for me

Final Fantasy IX · Echos of Gaia

This story mentions two late areas. It leaves the ending itself out.

### 1. What the player needed

The player had finished the game. On the way there, they’d hit a spot where there was nothing useful to pick in navigation. Near the end there were also two movies with no descriptions.

### 2. What we already had

In most rooms you could pick an exit and get a route to it. We also had a list of movies with recordings timed to each one. So we had two pretty specific things to check. What exit could you pick in that room? Which movies had actually played?

### 3. Where that fell apart

In the Origin there was no ordinary door to select. A little farther along, in the Crystal World, we could find an exit and still get told there was no route. We tried it from the position where the player had trouble and got the same result.

At the end, two separate sequences at the same location were both missing from the movie list.

### 4. What the game was waiting for

The Origin was waiting for you to move the character through a scripted section. You could sit there waiting for the next line of dialogue a long time.

In the Crystal World our route finder thought a narrow stretch was too tight. The game let you walk through it.

The movie player could play both ending sequences. We’d never given the mod descriptions for either of them.

### 5. Why I kept going

The first thing I mentioned when I brought in the report was that they’d beaten the game. That’s useful to know. It tells me somebody got through. I still want to know how they got through the part where my mod went quiet.

### 6. What we did

In the Origin we added a direction under Story and Exits. Holding Up took the character to the next bit of dialogue. In the Crystal World we corrected the space the route finder allowed for that particular passage and tried the same starting position again.

For the two movies we got timed scripts from ViddyScribe, checked them against the scenes and made eleven recordings. Echos of Gaia uses the movie that’s actually being shown and its playback position to choose when to play each line. We ran both movies through the game’s player.

### 7. What I’d put on the checklist

Any time the game hands control back, find out what the player has to do next, even if all they have to do is hold one direction.

For the ending, make a list of what the game played and compare it with the descriptions. You can check every recording you’ve made and still miss a whole movie.

### 8. How we know

**Played.** A player finished the game and reported the gaps.

**Read.** The route and movie checks are in the mod and project notes.

**Seen running.** In a copied game, moving through the Origin reached dialogue, the revised route crossed into the next room and all eleven recordings reached playback. Those checks didn’t tell us how the ending sounded to the player.
