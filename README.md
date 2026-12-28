# Accessibility modding

Hi, and welcome! Is there a game you'd love to play, but it doesn't talk? This is a skill for Claude Code and Codex that helps you make a mod for it, so blind and low vision people can play. You don't need to have modded before.

If you've ever thought "I'm too stupid for this": you aren't. A lot of this knowledge just never gets shared. So here's mine: what worked, what failed, and why.

## Why it's useful

You could ask an AI to mod a game without this. The trouble is that it often starts by guessing, and you can lose days to an idea that was never going to work. This skill gives it a better place to start:

- **It looks before you build.** Maybe somebody already made a mod for your game, and you can just go play.
- **It steers you away from dead ends,** like reading the screen with OCR or guessing the selection from colors. It looks for what the game itself knows.
- **It explains things in plain words.** Ask "what does that mean?" or "why do we need that?" as often as you like.
- **You don't need sight for this work.** You play and say what you heard. The AI reads the code and the logs.
- **You're not stuck alone.** It can write a report, so someone you trust can see what was tried and help you.

## What to expect

**This isn't a catch-all solution, but it should get you off the ground.** My goal is a fair and equal footing, so that people can at least attempt this.

It's also not a "make me a mod" button. You choose the game, play it, and say what you heard. The AI does the digging and writes the code. Expect a rough draft within a day, something decent in about a week, and a polished mod in a month or more. Things will go wrong on the way, and that's normal.

What it should also do is train your brain and exercise it: asking why something works, checking instead of guessing, and testing what you built. That should be good for your mod's long-term health, too.

## What it can help with

- Finding out what the game is built with, and how a mod can get in.
- Menus, dialogue, battles, shops, shooters, fighting games, finding your way, audio descriptions and more.
- Crashes, and mods that suddenly go silent.
- Sharing your mod: it looks for game files and passwords first, and helps you pick a license.

Already a modder or a game developer? You're welcome here too. Tell it so, and it won't treat you like a beginner.

## Four rules it doesn't break

1. It never gets around copy protection or anti-cheat.
2. It works with official copies only.
3. It never uploads game files. There's one exception: with your okay, a video of a scene can go to a service that writes audio description scripts.
4. It never plays the game for you. Walking or driving to a place you chose is fine.

## What you need

- A Windows or Linux computer with the game on it
- [Claude Code](https://claude.com/claude-code) with a paid Claude plan, **or** [Codex](https://developers.openai.com/codex/) with a ChatGPT plan that includes it
- Python 3 for the helper scripts

**Ready? Pick yours:**

- [Install it for Claude](claude/INSTALL.md)
- [Install it for Codex](codex/INSTALL.md)

Both have the same modding advice and scripts. Then just say what you want, like "I want to make a game accessible."

## This is an early version

- The scripts pass their automatic tests on Linux. I haven't tried the whole skill on Windows or in the Claude app.
- The Codex version is newer and hasn't been tried in Codex yet.
- No complete beginner has made a mod with it from start to finish yet.
- Some pages say "not tested" where something hasn't been tried. Believe them.

This is written by AI, for the AI that helps you, and you're welcome to read all of it. Something wrong or missing? Please open an issue. Leave out passwords, private things and game files.

## Thanks

- [buu420](https://github.com/buu420) wrote the pages on JRPGs, battles, audio descriptions and narration timing, plus five stories. The Codex version builds on the one buu420 made, and several fixes in the scripts come from buu420 too.
- TheBlindOni let me use their .hack//G.U. mod as an example.

**buu420's voice isn't part of this.** In buu420's words: "Anyone can use the same process I use to make audio descriptions. Nobody has my permission to use or imitate my voice."

## License

[GNU General Public License, version 3](LICENSE). You may use, change and share this. If you share a changed version, it has to stay under the same license, with its source. The mods you make with it can have any license you like, unless you copy code from here into them.

Games named here belong to their owners. No game files are included.

Lethal Lawnmower
