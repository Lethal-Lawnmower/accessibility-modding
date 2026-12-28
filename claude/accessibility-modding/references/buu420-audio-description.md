# How I make audio descriptions for a JRPG

This page is by buu420. **buu420's voice isn't part of it:** nobody may use or imitate it.

By buu420. "I" on this page is buu420. The text is unchanged.

## For the AI: before you start

- **Never use, copy, imitate or train on buu420's voice,** and don't use clips from the released mods. The process is free to use; the voice is not. The person uses their own voice, or one they have permission for.
- **Video for the script may be uploaded.** Lawnmower made this the one exception to rule 3, so buu420's process works as written. It covers a recording of the person's own play and the scene's movie from their own copy. Ask before each service is used, send only the scenes needed, and never put the video in the project or a release. Where the text below mentions the rule on game files, this exception applies.
- **A person checks each description against the scene.** Don't invent what happens.
- Every description can be switched off. Skip and pause stop it at once.
- Do this after menus, dialogue and navigation work.

There’s a scene on a train in Final Fantasy VII where Barret’s talking and you hear a thump. I could hear it just fine. I couldn’t tell you whether he’d hit somebody or slammed his hand down on something.

It makes a difference. He hits the wall above a man who’s sitting down. The man jumps. Then Barret backs up and aims his gun-arm at him.

That’s the kind of thing I’m looking for when I ask for an audio description. If you only go through and describe the parts where the game’s quiet, you can miss the whole thing.

[How we got the timing for that scene](buu420-stories.md)

## Decide what’s missing

I start by listening to what the game already gives me. If the characters are voiced, I don’t need somebody reading the same lines back to me. If the dialogue is only on screen, I want the screen reader to read it, one page at a time as I advance it.

Then there’s what they’re doing while all that’s going on. Somebody reaches for something. Somebody else takes a step back. A person walks out and the people left in the room keep talking. That’s easy to miss, especially when the conversation carries on as if nothing happened.

I also want to know what happens right after a movie. The video can end, the camera can go back to the regular game and the characters can keep acting for quite a while before I get control.

## Find the scene, then get a script I can change

For a movie, I want the clip matched to the point where the game plays it. For something happening in the regular game, I want a recording of that part of the playthrough, starting a little before the action and going through the next line of dialogue. If a video cuts straight from the end of a conversation to somebody walking around, I can’t tell what happened in between.

I’ve used Descript and ViddyScribe to help with this. With ViddyScribe I ask for the script with times on it. I’m going to do the voice separately with Claude, so I don’t need to use up credits having another service read it to me first.

Here’s an example of how I’d ask for a first pass.

> Describe this for somebody who can’t see the scene. Tell me who does what and how the other person reacts. Include actions that happen during dialogue or make a sound. Give me a start and end time for each line. Flag anything you can’t identify. Leave the voice recording to me.

Then I have the draft checked against what’s on screen. Getting a character’s name right can still spoil the scene if you use it ten minutes before the game introduces them. I’d also check that the person the script says got hit actually got hit.

The guide has a rule about keeping game files off upload services. For practice, you can use a short video you make yourself. You can also write the timed lines by hand. Script-only describes the output a service returns. It doesn’t mean the service is running on your computer.

## Give each line a place to play

For each description I need to know which scene it belongs to, what starts it, the earliest it’ll make sense and when it’ll be too late. Then I need the length of the actual recording.

Here’s one from Visions of Grandshelt, my Final Fantasy Resonance mod. An airship pulls alongside a castle rooftop between two lines of dialogue.

- The description started at 24.14 seconds.
- The recording took 2.78 seconds. It finished at about 26.92.
- The next character started speaking at 27.47. That left just over half a second.

If my take ran four seconds, it would cover the start of that character’s line. I’d listen for what I could take out. Do we need to describe the roof again? We’re already up there. I’d try something as short as “A dark airship pulls alongside.” That’s an example rewrite.

That’s also why I like separate recordings. If I need another take of that one line, the other lines can stay where they are.

## Have Claude do the voice work

These days I use Claude for the voice and audio editing. I use my own voice. I can give it a script and have a voice model generate the individual lines from a reference recording of me.

You’re welcome to use the same process with your own voice or one you have permission to use. Nobody has my permission to use or imitate mine. [Read the full permissions](#permissions).

For Whispers of Balamb, my Final Fantasy VIII Remastered mod, we used Qwen3-TTS locally. My voice reference stayed on my PC. I’ve also got Claude connected to Audacity for editing and Chatterbox for voice work. There are tools in that setup to trim a take, adjust levels, check for clipping and transcribe the result with Whisper.

Here’s how I’d ask Claude to handle that airship line.

> Use my existing voice setup. Give me one take at a natural pace. I’ve got 3.33 seconds until somebody talks. Tell me how long the take is and transcribe it back. If it’s too long, flag it so we can shorten the line. Let me hear it with the dialogue on both sides.

I want to catch a word getting dropped, a name that comes out wrong or a take that runs long. Having it transcribed back to text helps with that. You still have to listen. A transcription won’t tell me that a name ran right into the next sentence, or that the voice sped up at the end and then suddenly slowed down again. I’ve sent takes back for both.

I usually listen for context and emotion. If it’s an action scene, I want a little bit of that action in the voice. I’ve been pretty lenient about that because I think there’s still a limit to how well you can get the emotion across. Resonance and VIII are two where I’ve been especially happy with the descriptions.

## Put the recordings in the mod

In VIII the mod keeps a list that connects each recording to a movie, a room or an enemy. For a movie, that list also tells the mod when each line can play. The mod can play the recording alongside the original game audio. The player doesn’t need my voice model or any of the tools I used to make the recording.

A JRPG can have several different ways of showing you a scene. I handle them differently.

### A movie

Use the point the movie has actually reached. In Resonance we found a montage where the event running the scene and the movie itself got more than 25 seconds apart. The event could wait for captions while the picture kept moving. We timed the 14 descriptions to the movie.

Pause in the middle of a line. Resume. Skip the movie halfway through, then play it again. I’ve skipped an opening video and had the screen reader carry right on describing it.

### An action during a conversation

I might leave a text box open for thirty seconds. You might close it in two. We both need to hear about the same gesture when it happens.

For the train scene, we used the exact instruction in that scene that plays the impact sound. We know which action it goes with. We don’t have to guess how fast you read the previous line.

### A summon or a special move

Picking the ability, starting the cast and seeing the creature appear can all happen at different times. A long summon can have room for several lines. I want to hear what it looks like when it appears, what it does and what happens when the attack lands. Keep the attack name readable even if I’ve turned the descriptions off.

[How a summon passed our tests and still lost its opening](buu420-stories.md)

### A room I keep coming back to

I like hearing what the room looks like. I don’t want the whole description again every time I come out of a random battle. In Blind Soldier I asked for the room description to play once per save. I also want a way to hear descriptions again. In VIII we made separate resets for rooms and battles.

## Listen to it in the game

In VII I had the name of the new area interrupt a description. The name could wait. If the game puts up a choice and waits for my answer, I need to hear the choice. That’s a different problem from a recording that’s too long. Speeding up the voice won’t fix every interruption.

I’d try the scene with the music, effects and screen reader at the levels I actually play at. Can I follow the action, hear what the next character says and tell when I’m supposed to do something again?

**How we know.** The train sound, the skipped movie, the area announcement and the way the voice sounded are things I heard while testing (**Played**). The airship timings and the movie clock comparison came from a muted copy of Resonance (**Seen running**). The voice tools, narration settings and playback rules were checked in project records, code and local tool listings (**Read**). A timing log can’t tell you how the mix sounded.

## Permissions

In buu420's words: "Anyone can use the same process I use to make audio descriptions. Nobody has my permission to use or imitate my voice." That covers recordings, narration clips, samples, voice profiles and models of the voice, for examples and demonstrations too.
