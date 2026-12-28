# Publishing

Nothing goes online without the person's clear yes, each time. An unclear "yeah" isn't one: say exactly what will be public, and ask.

## Is it ready?

- The person has played the exact package an ordinary player will download, on a clean copy of the game.
- Someone else has tried it, at least one person who can't see the screen.
- What wasn't tested is written down. "Navigation: tested in one town only" is honest and brings help.
- It can be removed completely.

Not ready? Then wait, or call it a test version. Don't announce a mod before the ground is firm.

## A license

Without one, others may read the code but have no permission to change or continue it. The mod can die when its maker stops. Don't ask for a license name. Ask: **"What should others be allowed to do?"**

| The person wants | Look at |
|---|---|
| Anyone may do anything, just keep my name | MIT |
| Anyone may use it, but changed versions must stay open | GPL-3.0 |

For a mod that runs inside a closed game, GPL raises questions. Lawnmower's own mods add an exception for that. [choosealicense.com](https://choosealicense.com) explains more. This isn't legal advice, and the person chooses.

Everything by others keeps its own license: Prism, loaders, sounds. List each with its source.

## Give credit

Before publishing, go through the project and list everyone whose work is in it or behind it: code, sounds, tools, file formats, translations, testers.

- **Code you used:** the license says what must be in the package, often the full notice. A thank-you doesn't replace it.
- **An idea you took:** no license needed, but name the mod it came from. One line is enough.
- **Someone else's mod you built on:** say so near the top of the readme, not at the end.
- **No license on it?** Ask before using their code. Learning from it is fine.
- **Testers and helpers:** ask whether and by which name they want to be listed.
- Say honestly that AI helped, if it did.

## No game files

Never upload the game's files, sounds, pictures, text, extracted data, ROMs, saves or decompiled code. **A private repository is an upload too.**

Run before every push and release:

```
python scripts/check_files.py PROJECT_FOLDER --game GAME_FOLDER
```

It compares every file with the game, looks through the whole Git history, and flags typical game files, decompiled code, passwords and personal paths. It says "nothing found", never "safe": a converted sound can't be recognised. Read what is new yourself too.

Already pushed something? Make the repository private at once, tell the person, then clean the history. If it was a password, change it first.

## The package

- Only the mod's own files, laid out as they belong in the game's folder.
- Separate packages where Windows and Linux differ.
- The version in the file name and spoken at start.
- Settings aren't in the package, so an update keeps the player's choices.
- The same speech system throughout, without leftovers from others.

**Readme, in this order:** what it does, what it needs, install, controls, known gaps, how to remove it, license and thanks. Plain headings, no pictures needed to follow it. Don't write personal things about the person, such as their sight, without asking.

## Where

- **GitHub** for source and releases. Explain each word when it first comes up: commit, push, release.
- **[Accessibility Mod Manager](https://github.com/RealAmethyst/AccessibilityModManager)** makes installing simple for players. Lawnmower contributes to it and publishes through it. Use its own current instructions for authors, and preview with `--dry-run` first.
- Keep manual instructions for people who don't use a manager.
- Places where players look: see [existing mods](existing-mods.md).

## Afterwards

- Reports from players, low vision and braille: see [players](players.md). A broken release: see [crashes](crashes.md).
- Ask for reports in this form: version, what they did, what they expected, what they heard. Logs privately, and never with names or chat in them.
- A game update can break hooks. The mod should notice, stay silent, and say once that it needs an update.
- **Taking a release down is allowed.** One mod was withdrawn because it worked only for its maker. That was care for the players.
- Don't repair for days without rest. Mark it as broken, tell people, sleep, then look for the cause.

**From buu420:** ask a stuck player what they did just before, what they heard, what they tried next, and whether they got through another way. Someone finished the game? Ask where it went quiet: [story 5](buu420-stories.md).
