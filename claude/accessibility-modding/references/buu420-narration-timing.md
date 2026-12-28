# Check narration timing and playback

This page is by buu420. **buu420's voice isn't part of it:** nobody may use or imitate it.

From buu420's version of this skill, prepared with Codex.

Start with [buu420’s audio-description guide](buu420-audio-description.md) for the complete workflow. Use this checklist to check a movie, scripted gesture, room, summon or interrupted line. See [the JRPG guide](buu420-jrpgs.md) for the rest of the playthrough.

## Before using a service

- Work locally by default. A CSV timing check needs no recording, upload or voice model. A hosted service returning only a script still receives the input video.
- The only footage exception in this skill is for a timed description script. Use a permitted recording of the player’s own game or a permitted scene from their own copy. Leave protected files untouched. Use ordinary capture if allowed.
- Identify the exact scene, destination, privacy and retention settings and any cost. Confirm authorization for that transfer before sending anything. Keep the job private. If permission or the service’s handling is unclear, stay local.
- Trim to the minimum needed. Exclude unrelated audio, personal overlays, chats, identifying information, other narration and voice references. Keep footage outside the project and any release. Review the returned lines against the scene. Permission to prepare a script does not authorize publication or voice synthesis.

## Find what the sound leaves out

Listen through the scene. Separate what the dialogue already says, unvoiced text the screen reader needs to cover, and visible actions the audio leaves ambiguous. A thump can mean a punch landed or a fist struck the wall beside someone. Describe the action and reaction. Don’t repeat voiced text by default. Respect a player who wants captions read.

Inventory what actually plays, including separate movies during the ending and the return to player control. Compare that list against the descriptions. A check of existing recordings alone can never find an omitted movie.

## Write and record one line at a time

1. Identify the scene and version. Work from authorized local evidence. Review a little before and after the action. Never infer motives, name characters before their introduction, or turn an AI guess into a fact.
2. Write a short present-tense line. Mark its earliest useful start, last acceptable end and intervening game dialogue. Use the same clock for all times within that scene.
3. For script assistance, ask for visible actions, reactions, times and explicit uncertainties. Descript and ViddyScribe are examples from previous work. Check the draft by hand. For a demonstration use original practice material you can share.
4. Record with a permitted narrator or use local synthesis with an authorized voice. In one FFVIII workflow, Claude assisted with local Qwen3-TTS rendering. Audacity can trim and check levels. Whisper can help spot missing words. Codex can use the project’s existing tools without requiring another assistant. **buu420 permits the process only. Never use, copy or imitate buu420’s voice, samples, profiles or existing mod narration.**
5. Measure each take. Listen with dialogue on both sides. Shorten or rerecord if rushed. Aim for a delivery that fits the action and emotion. Recheck pronunciation, clipping and intelligibility over effects. Ship only authorized output, never references, models or source footage. Keep a separate narration volume and off switch.

## Check the available gap

Create a UTF-8 CSV outside the game directory. Use decimal seconds. A description row gives the intended start, latest end and measured recording length. A dialogue row gives the occupied interval and leaves duration blank. Assign a separate scene ID to each distinct clock or alternate branch. IDs must be unique within that scene.

~~~csv
scene,id,kind,start,end,duration
rooftop,ship,description,24.14,27.47,2.78
rooftop,reply,dialogue,27.47,29.00,
~~~

Run `python scripts/check_cues.py timing.csv --gap 0.20` from the skill root, substituting the sheet’s full path. The gap is optional. Zero allows touching boundaries. Exit 0 means no timing conflict in the supplied data, 1 means overlaps, too little separation or an overrun, 2 means bad input.

The ship timing is rounded from a muted Resonance replay. Its line ends at 26.92, leaving 0.55 seconds. The dialogue end above is illustrative. Try a four-second take. It overruns by 0.67 seconds. Run the check on the actual take lengths. The tool cannot determine if anyone heard a line or whether the script matches the picture.

## Match playback to the game

- **Movies.** Follow the frame or playback position actually being presented. Loading and the event script can be seconds apart. Check the movie identity and playback instance. A late callback from a previous run must not stop or restart the current one.
- **Conversations.** Use the matching visible action within that scene. A player can leave a text box open indefinitely. Avoid a timer from the previous line or a generic sound effect that many scenes share.
- **Summons.** Separate the cast, visible attack title, appearance and impact. Give the title time. Discard a late casting line that would collide with the next action. Keep the title readable with narration off.
- **Rooms.** Prevent battle returns from repeating the whole description. Choose the history scope explicitly. Keep room and battle resets independent. A failed or interrupted line remains eligible for a later replay.

Pause and resume with the game. Stop on skip, load, exit or change of scene. Don’t start an old line after its window closes. Delay routine area names. Give an active choice precedence. If speech interrupts narration, identify the competing event before speeding anything up.

## Proof

Try going slowly through dialogue, advancing quickly, skipping, pausing mid-line, resuming, reloading and repeating. Record cue ID, intended window, actual start and stop, reason for any drop and whether control returned. Avoid dialogue dumps. Ask a listener what happened and whether the next spoken line or prompt was clear. A script check, a device accepting a clip and a listener understanding it are separate results.
