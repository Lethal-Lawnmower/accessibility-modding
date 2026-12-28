# Where to use this skill, and how to install it

Checked against Claude Code's documentation on 2026-12-25. The terminal way was tried on Linux; the app was not.

**It needs Claude Code on your own computer.** Modding means reading the game's folder, running programs and starting the game. A normal chat can't do that. You need a paid Claude plan; the $20 plan includes Claude Code.

## The Claude app

1. Install Claude for Windows from [claude.com/download](https://claude.com/download), and sign in.
2. Open the **Code** tab at the top of the sidebar. **Not Chat, and not Cowork.**
3. Under the prompt box, set where Claude runs to **Local**, not Cloud. A cloud session runs on another computer and can't see your game.
4. Choose your mod's project folder. Make an empty one if you are starting. Don't choose the game's own folder.

On Linux the app is a beta for Ubuntu and Debian. On others, such as Arch, CachyOS, Fedora and SteamOS, use the terminal.

## The terminal

1. Install Claude Code:
   - Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`
   - Linux: `curl -fsSL https://claude.ai/install.sh | bash`
2. Go to your project folder and start it. With a screen reader: `claude --ax-screen-reader`. This mode prints plain text without boxes and moving parts.

Claude can switch that mode on for good: ask it to add `"axScreenReader": true` to your user settings.

**Which one with a screen reader?** The terminal has a documented screen reader mode. For the app's Code tab we found no such page, and we haven't tested it. If the app reads badly, use the terminal.

## Install the skill

Copy the folder `accessibility-modding` to:

- Windows: `%USERPROFILE%\.claude\skills\`
- Linux: `~/.claude/skills/`

The file must then be at `.claude/skills/accessibility-modding/SKILL.md`. **The app's local sessions and the terminal both read this place,** so you install it once. Start a new session afterwards.

To use it, say what you want: "I want to make a game accessible." Or type `/accessibility-modding`.

**Use Opus, not Haiku or Sonnet.** Modding has hard parts, and the smaller models get lost in them more easily. In the terminal, type `/model opus` once. In the app, choose Opus in the model picker under the prompt box. The skill also sets your mod's project to Opus.

## If it helps you, or if it doesn't

**If this is helping you, please spread the word.** The more people know that they can do this, the more games open up.

**If it isn't working out for you, that doesn't mean you can't do it.** I put in as many safeguards as I could, but nothing can cover everything, and Claude can't make the whole mod without you. Your part is choosing, playing and saying what you heard. I trust that you can do that, at your own pace. Need it slower, simpler or explained again? Tell Claude. That is a normal thing to ask for.

Lawnmower
