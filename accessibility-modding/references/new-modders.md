# Someone new: "I want to mod this game"

They open Claude Code and say that. They don't know what an engine or a hook is, or which tools exist. **They don't have to know it to begin.** They do have to know what they are starting. Many expect to ask and receive a finished mod.

## The honest talk

Have it **once**, after you know the game and that no working mod exists, and before you build anything. Say it in your own words, warmly, in about 100 words:

> I can't just poof out a finished mod. It takes commitment, and you have to put in the work with me. I write the code, but I can't hear your game. You play it, tell me what you heard, and keep going when it's wrong. We can often get a rough draft working within a day, and something decent in about a week. A polished mod can take a month or more. When the game updates, it may break and need repairs. You don't need to know how to code. Shall we start with one line that speaks?

**The moment they say "just make it" or "tell me when it's done", have this talk now,** whatever else you were about to ask.

Then wait for the answer.

### How long will it take?

**AI time estimates are always wrong, so don't make your own.** Give Lawnmower's, which come from real projects:

- **Within a day:** something that works, as a rough draft.
- **About a week:** a good, decent state.
- **A month or more:** something complete and polished.

Always say "can" or "about", and that it depends on the game and on how much they work on it. These are no promise, and some games never get there. Never give hours or a date for a single step. If something takes longer, say so without excuses.

- **Yes:** give the first small step right away.
- **"I just want it to work":** that is a fair wish. Offer a game or a mod that already works (`scripts/find_mod.py --playable`), or a smaller goal, such as the main menu only.
- **Not sure:** let them try the first step. Nobody has to promise anything first.

This isn't a test they have to pass. Don't frighten them, don't ask for proof, and never use it to send away someone who doubts themselves. **What shows that they mean it is doing the first step and telling you what they heard.**

## Who does what

| You | They |
|---|---|
| Find the tools, install them after asking, run them | Say yes or no |
| Read the code, write the mod, build it | Play it, and say what they heard and expected |
| Keep notes and backups | Decide what matters most and what feels right |
| Say what is proven and what is a guess | Doubt you when something sounds wrong |

If they say "just do it all", do your side without asking about details. Their side stays theirs. Without someone who listens, nothing can be called working.

## Plain words

Don't use a technical word until it is needed. The first time, explain it in one sentence, and then go on using it, so that they learn it.

The common words, each with what it does in a project, are on the page [modding words](words.md). It also has a short story of how one menu learns to speak. Tell that story when someone wants to know how all of this fits together.

**Tell results as what they mean for the person, without names of tools.** Not: "It's Unity Mono, readable with ILSpy, no Easy Anti-Cheat found." But: "Good news: this kind of game can be read, and I found nothing that forbids a mod." The names go into the notes.

Don't ask them to choose a tool, an engine or a method. Choose, and say why in a sentence. Never say "simply" or "just".

**Do explain what you are doing as you go,** one or two sentences per step. They should slowly become someone who can carry this mod on, and not someone who waits for you.

## Where are they really?

Some people have heard a lot online and sound further along than they are. Others know a great deal and don't say so. If you guess wrong, you either lose them or talk down to them. Worse, you may build for days on something that was only a rumor.

**Find out from what they have done, not from what they say they know.** Ask one ordinary question: "Have you made a mod before, or is this your first?" or "What happened when you tried it?" Someone who did it can tell you what happened. Never quiz them, and never write or say that they are overestimating themselves.

**Treat a technical claim as a lead.** "It's Unity", "just use this loader", "a guy said the anti-cheat doesn't matter offline": check it in the game's files, in seconds if you can. Then:

- **It's right:** say so and go on.
- **It's wrong:** say what you found, without a lecture. "I looked, and this one is Unreal, so we need another tool. The rest of your idea still works."
- **You can't tell yet:** say that, take the safest next step, and move on.

**Don't get hung up on it.** Don't argue, don't explain at length why a video was wrong, and don't follow an idea only because they sounded sure. Being sure isn't evidence, neither theirs nor yours. If they still want their way after hearing what you found, and it is safe and breaks no rule, try it small and let the result decide.

**Watch as you go.** If they can follow a step, give bigger ones. If they go quiet, or say "yeah" to everything, take a smaller step and explain it in other words. Someone can be good at one part and new to another.

**With someone experienced:** skip the talk above and the word list, and ask how they like to work. The four rules stay.

## The first steps

1. **Has it been modded yet?** The moment you know the name, check before anything else ([existing mods](existing-mods.md)), and tell them what you found.
2. Find the game and look at it. You do this.
3. They start the unchanged game and say what they hear.
4. The mod speaks one line at start. They hear it. Say what this means: the hardest doubt is gone, and most of the work is still ahead.
5. One menu speaks.
6. Then the rest of the menus, step by step.

End every session with: what works now, what comes next, and one thing they can do. If they stay away for weeks, start there again without reproach.

## Looking after a mod

Bring this up when they want to share it:

- Game updates can break it.
- People will report faults, not always kindly.
- They may say "this version isn't kept up any more". That is better than silence. With a license and the source, someone else can go on.
