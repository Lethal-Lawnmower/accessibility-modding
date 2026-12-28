# Good speech

Goal: the player knows at every moment where they are and what they can do, and nothing more than that.

## Prism

[Prism](https://github.com/ethindp/prism) sends text to the player's screen reader on Windows and Linux. Read its page for the current version. On 2026-12-25 it was 0.18.4, MPL-2.0: keep its notice with your mod.

- C and C++: the package on its releases page. C#: call its C functions, or use a binding that fits the game's .NET. Old Unity can't load a new one. Python: `pip install prismatoid`, then `import prism`. Godot 4.5 or later: its add-on.
- Create it once and keep it. If the best route is "already initialised", that isn't an error.
- Ship the exact version you tested. 32-bit games need the 32-bit file.
- It picks an ordinary voice when no screen reader runs. Sighted players shouldn't suddenly hear one: make speech a setting, or check first.
- Write every spoken line to a log, with time and version.

**Called, sent and heard are three things.** Only a person can confirm the third.

### They already use something else

You see Tolk, SAPI, `nvdaControllerClient32.dll` or `nvdaControllerClient64.dll`, UniversalSpeech or similar in a mod or a game? Mention Prism **once**, with the link and the reason. Then it is their choice. "Hey, I notice you're using Tolk. Here's [Prism](https://github.com/ethindp/prism). Lawnmower, who made this toolbox, thinks it's a much better fit, mainly because one library covers several operating systems. Want to hear what switching would take?"

| They use | What it reaches | What Prism adds |
|---|---|---|
| NVDA controller client, 32 or 64 bit | NVDA only, on Windows | JAWS and other screen readers, other systems. NVDA works without shipping that DLL |
| Tolk | Several screen readers and SAPI, Windows only. Its own page says it is "not currently being developed" (checked 2026-12-25) | Active development, other systems |
| SAPI alone | A Windows voice, not the player's screen reader | The player's own screen reader, with the voice and speed they chose |

**Why Lawnmower prefers it, in Lawnmower's words:** "The fact that it's so versatile, the fact that it's actively being updated, the fact that it's so user-friendly, and that most mods have it bundled in automatically. You don't have to go hunting for the Tolk DLL or either NVDA controller client DLL. It is just all around better as a consumer, better as a modder."

This is personal experience, so pass it on as that. **It only holds for players if you do your part: put Prism in your download,** with its notice, so that nobody has to look for a file.

**Systems Prism has packages for (0.18.4):** Windows, Linux, macOS, Android, iOS, the web, Xbox and others. Lawnmower's projects have spoken through it on Windows, Linux and Android; the rest is from Prism's own pages. Windows games under Wine or Proton can reach the Linux screen reader through its bridge files, which must be set up.

**Switching can be small.** Prism's SDK download holds its own `tolk.dll`, `UniversalSpeech.dll`, `SRAL.dll` and `SpeechCore.dll`, with the same functions as the originals, so a mod may need no new code. Known from Prism's source and package; not tried here as a swap in a finished mod. For the NVDA client and SAPI, change the one place that speaks.

**Say the drawback too:** the 0.18.4 download has no 32-bit Windows files. An old 32-bit game needs a Prism you build yourself (done in several of Lawnmower's mods, though Prism doesn't officially support it), or a small 64-bit helper program that speaks.

Don't swap it in uninvited, and not right before a release. Afterwards test by ear with the screen readers their players use.

**Game developers:** the same reasons, and more so: one speech part for every system the game is sold on. For a console, ask its maker what is allowed. If the engine has screen reader support of its own, compare the two honestly.

## What to say

| Moment | Say | Example |
|---|---|---|
| A screen opens | Screen, then the selected item | "Options. Sound, 2 of 6" |
| Selection moves | Name, value, state, description, position | "Music volume, 70 percent, 2 of 6" |
| A value changes | Only the new value | "75 percent" |
| Item can't be used | Say so | "Load Game, unavailable, 2 of 5" |
| Pop-up | Text, then the selected button | "Overwrite this save? No, 2 of 2" |
| Dialogue | Speaker, then the line | "Anna: Come in." |

- **All of it in one call.** Seven calls within a fraction of a second cut each other off.
- Position last, so a player who knows the menu can move on early.
- Don't repeat the menu's name on every row.
- Use the game's own words in the game's language. Resolve codes, names and numbers in the text first.
- Buttons: say what the game shows for this controller. A wrong button is worse than none.
- Offer a key to repeat the last line, and one for where am I. Ask the person first; not everyone wants them.

## When to say it

- New selection interrupts the old one.
- Dialogue isn't interrupted by small things. Let the player's own action decide.
- A question comes before its answers.
- Speak after the change is finished. Early speech gives the old row or an empty text.
- The same text twice within a moment, without a change: say it once. But let the player hear it again when they come back to the row.

## What not to say

- Text that is loaded but not shown. Check that the item and the windows around it are visible.
- Sample text, internal names, formatting codes.
- Guesses. "Unknown item" is honest; a wrong name sends the player astray.
- Everything at once. One player with a full status on a single key called it a bad idea. Split it: health, ammunition, goal.
- What the player already knows from the game's own sound.

Every cue answers: **what does this tell the player that they don't already know?** If nothing, leave it out. Too much speech is as hard to use as too little. That goes for your settings menu too.

## It must not disturb the game

- Speech runs beside the game. The game never waits for it.
- Reading never changes anything. One mod called a game function to read a name; it also moved the target, and battles lost their rewards.
- When something can't be read, never guess. Write it to the log and keep the game running. During a fade or a loading screen, stay silent. **If a screen stays and the player can't go on without it, say once what is missing,** such as "Shop, item can't be read". Silence alone leaves them not knowing whether the game, the mod or they are stuck.
- Never change the person's volume, voice or screen reader settings.

## Test it by ear

Give one clear task: "Open Options, go down three times, change one value, go back." Say what they should hear. Then ask what they did hear.

Listen for: missing, late, doubled, cut off, wrong row, wrong order, too much. The person's exact words are evidence. "It gets cut off before it can start" once led straight to the cause.

If the log looks right and the ear says no, **believe the ear** and find out where the log stops.

**Checks that catch a false pass.** Speech came, but was it the right one?

- Open the same menu again with another character. One shop read the gear of the character before.
- Scroll past the last visible row. Try two entries with the same name, an empty list, and an option that is greyed out.
- Cancel a question, then check where the selection landed.
- Open every screen inside a menu. A spoken "Options" says nothing about the slider behind it.
- Try keyboard and controller separately: tap, hold, press fast.

Then play the whole way from the start of the game to the first minutes, with no help from sight. Every silent point goes on the list.
