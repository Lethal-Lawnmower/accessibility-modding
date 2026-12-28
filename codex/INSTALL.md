# How to install this for Codex

Checked against OpenAI's documentation on 2026-12-27. **I haven't tried this version in Codex myself yet.** Do you use Claude? Take the [Claude version](../claude/INSTALL.md).

**It needs Codex on your own computer.** Modding means reading the game's folder, running programs and starting the game. A normal chat can't do that, and neither can a cloud task.

## 1. Get Codex

**The ChatGPT desktop app** has Codex in it. It's made for Windows, macOS and some Linux systems: [get it here](https://developers.openai.com/codex/app/). Open a folder on your computer for your mod's project. **Don't choose Cloud,** because a cloud task can't see your game.

**Or the terminal:**

- Windows PowerShell: `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`
- Linux: `curl -fsSL https://chatgpt.com/codex/install.sh | sh`

Go to your project folder and type `codex`. Make an empty folder if you are starting. Don't use the game's own folder.

**With a screen reader:** we found nothing about screen readers in OpenAI's pages. In the terminal, `codex --no-alt-screen` keeps the text in the normal window, which may read better. Try both the app and the terminal, and keep the one that works for you.

## 2. Install the skill

Copy the folder `accessibility-modding`, the one beside this page, to:

- Windows: `%USERPROFILE%\.agents\skills\`
- Linux: `~/.agents/skills/`

The file must then be at `.agents/skills/accessibility-modding/SKILL.md`. Start a new session afterwards. If the skill doesn't show up, close Codex and open it again.

## 3. Use it

Say what you want: "I want to make a game accessible." You can also call it by name:

- In the terminal: `$accessibility-modding`
- In the app: type `@` and choose it

Codex may ask before it writes outside your project folder or uses the internet. Read what it wants to do, then decide.

**Which model?** Use a strong one for the hard parts. Type `/model` in the terminal to see and change it.

## If it helps you, or if it doesn't

**If this is helping you, please spread the word.** The more people know that they can do this, the more games open up.

**If it isn't working out for you, that doesn't mean you can't do it.** I put in as many safeguards as I could, but nothing can cover everything, and Codex can't make the whole mod without you. Your part is choosing, playing and saying what you heard. I trust that you can do that, at your own pace. Need it slower, simpler or explained again? Tell Codex. That is a normal thing to ask for.

Lawnmower
