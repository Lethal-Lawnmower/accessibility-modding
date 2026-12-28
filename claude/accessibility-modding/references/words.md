# Modding words, and what they do in a project

A complete beginner told us that a lot of the terminology goes over their head, and asked what the words mean **and how they are used in a project**. This page answers both. Nobody has to learn it first. People can read it, or ask about one word at a time.

## For the AI: how to explain a word

- **Three short parts:** what it is, what it does in *their* project, and whether they have to do anything about it. "The log is a text file where the mod writes down what it did. Yours shows that the shop opened but no text arrived. You don't have to read it; I do."
- **One or two words at a time.** Never send this page as a list. If they ask for "all the words", tell the story below and ask which part they want more of.
- Use their game as the example, not a comparison from another trade.
- Don't explain a word with another new word.
- Asked again? Explain again, in other words, without "as I said".
- Used three new words in one answer? Rewrite the answer.
- If they like collecting words, keep a `WORDS.md` in their project with the ones that came up.

## The story: how one menu learns to speak

1. You start the **game**. A **loader** starts our **mod** along with it.
2. Earlier, I **decompiled** the game: I turned it back into code I can read. There I found the **function** that runs when you move down in the menu.
3. The mod puts a **hook** on that function. Now it notices each time you move.
4. It reads the name of the selected item from the game's **memory**.
5. It hands the name to **Prism**, and Prism gives it to your **screen reader**. You hear "Options".
6. The mod also writes "Options" into the **log**, so that I can check what happened.
7. You say, "It read the wrong one." That is a **bug**. I change the **source code**, make a new **build**, and you try again.
8. It works, so I save this step with a **commit**.

Nearly all of modding is this circle: find, hook, speak, listen, repair.

## The words you'll meet first

- **Mod:** something added to a game that changes it or adds to it. *In a project:* the thing we are making.
- **Accessibility mod:** a mod that gives a player what they can't get from the screen, usually as speech or sound.
- **Screen reader:** the program that reads the computer aloud, such as NVDA, JAWS or Orca. *In a project:* the mod's words come out in the voice you already use.
- **Prism:** passes the mod's words to the screen reader. *In a project:* it comes along with the mod. You don't hunt for it.
- **Loader:** a helper that starts the mod together with the game. BepInEx, MelonLoader and Reloaded-II are loaders. *In a project:* usually installed once; the mod goes into its folder.
- **Engine:** the ready-made base a game is built on, such as Unity, Unreal or Godot. *In a project:* it decides which tools fit. I find out which one it is.
- **Folder, path:** a path is the address of a file or folder on your computer. *In a project:* the game has its folder, and our project has a separate one.
- **Terminal, command:** a window where you type orders instead of clicking. *In a project:* I run most commands. If you need one, I give you the exact text.
- **Bug:** something that behaves wrongly. *In a project:* what you did, what you expected and what you heard is all I need to start.
- **Log:** a text file where the mod writes down what it did. *In a project:* your ears tell me what went wrong, the log helps me find out why.

## Finding things in the game

- **Code, source code:** the written instructions a program is made from. *In a project:* we have our mod's source. The game's we usually don't.
- **Decompile:** turn the finished game back into code that can be read. It is never quite the original. *In a project:* I search it for menus and text. It stays on your computer and is never shared.
- **Reverse engineering:** finding out how something works by studying the finished thing. Decompiling is one way to do it.
- **Function (also: method):** a named piece of code that does one job, such as "open the shop".
- **Class, object:** a class is the plan, an object is one thing made from it. *In a project:* "menu button" may be a class, and the Options button is one object.
- **Variable, value:** a named place that holds something, and what is in it right now. *In a project:* "selected row" is 3.
- **String:** computer talk for a piece of text, such as "New Game".
- **Memory:** where a running program keeps what it needs right now. *In a project:* your health and the selected item are in there. It is gone when the game closes.
- **Address, pointer, offset:** an address says where something is in memory. A pointer is a place that holds such an address. An offset says how far from a starting point to look. *In a project:* game updates often move these, and that is one reason mods break.
- **Hook:** a place where our mod listens in when the game does something. *In a project:* "I hooked the menu" means the mod now notices when you move in it. **It doesn't yet mean that it speaks correctly.**
- **Inject:** get our code to run inside the game, so that it can ask the game things. *In a project:* the loader does this at start. We don't do it where anti-cheat or copy protection is in the way.
- **Patch:** a change to a program. The word is used for a game's official update *and* for a change made by a mod. Ask which one is meant.
- **State:** what is going on right now, such as "in a menu" or "in a fight". *In a project:* a mod that gets it wrong talks at the wrong moment.
- **Focus, cursor:** the item you are on. *In a project:* finding where the game keeps it is often the main job for menus.
- **UI (user interface):** everything you operate or read: menus, buttons, health display. **HUD** is the part shown while you play.
- **OCR:** a program guesses the text from a picture of the screen. *In a project:* we avoid it and read what the game itself knows. The reasons are on the page [why we do it this way](why.md).

## Making the mod

- **Script:** a small program, often a single text file. *In a project:* it does one job, such as checking for game files.
- **Library, DLL:** ready-made code that other programs use. A DLL is such a file on Windows. *In a project:* our mod is often a DLL itself. **Download DLLs only from the maker's own page.**
- **API:** the agreed way for one program to ask another for something. *In a project:* our mod asks Prism to speak through its API.
- **Compile, build:** turn source code into files the computer can run. "A build" is also the result. *In a project:* "It built" only means there were no mistakes that stopped it. It may still not work.
- **32-bit, 64-bit:** two kinds of programs. *In a project:* the mod's files must be the same kind as the game. I check it.
- **Config, settings file:** a file with choices such as volume or how much is spoken.
- **Dependency:** something the mod needs to run.
- **Version:** a number for each state of the mod, such as 0.4. *In a project:* the mod says it at start, so we both know which one is running.
- **Crash, freeze:** a crash closes the game; in a freeze it stays open and no longer reacts. Tell me which one, because the search differs.

## Finding your way in a 3D game

- **Coordinates:** numbers that say where something is in the game's world.
- **Collision:** the invisible shapes that decide what you can't walk through. *In a project:* without them a route leads you into walls.
- **Pathfinder:** the part that works out a route you can walk. *In a project:* 5 to 12 hours of work, maybe longer.
- **Navmesh:** a map of walkable ground that some games have for their own characters. *In a project:* a good start if it exists.
- **Beacon:** a sound that comes from the direction you should go.
- **3D sound (spatial audio, HRTF):** sound that seems to come from a place around you. It needs headphones.
- **Event flag:** the game's note that something has happened, such as "door opened". *In a project:* it tells the mod which goal is next.

## Saving and sharing

- **Git:** saves the steps of a project so that you can go back.
- **Commit:** one saved step with a short note. It stays on your computer.
- **Repository, repo:** the project folder with its saved history.
- **GitHub:** a website where such projects can be kept and shared. Git works without it.
- **Push:** send your commits to a place like GitHub. *In a project:* only when you say so.
- **Release:** a version packed for other people to use.
- **License:** says what others may do with your work.
- **Open source:** the source is public, under a license that lets others use and change it. **Closed source:** it isn't. We don't decompile other people's closed-source mods.

## Old and console games

- **ROM:** a copy of a game cartridge or disc as a file. *In a project:* it has to be your own copy, and it is never shared.
- **Emulator:** a program that acts like a console, so that its games run on a computer.
- **Port:** a game made to run on another system.
- **Decompilation project, "decomp":** people rewrite an old game's code by hand until it matches the original. **Recompilation, "recomp":** a tool translates the console program so that it runs on a PC. *In a project:* with either, speech can be built right into the game.

## Where we stop

- **DRM, copy protection:** checks that the game was bought. Denuvo is one.
- **Anti-cheat:** watches for changes to the game, mostly in online games.
- *In a project:* we never get around either one.

## Working with an AI

- **Prompt:** what you write to the AI. Bad spelling is fine.
- **Model:** which AI is answering. One company has several; bigger ones are better at hard problems and use up more of the limit.
- **Skill:** a folder of instructions for the AI. This toolbox is one.
- **Token:** a small piece of text. Usage limits depend on how many are read and written.
- **Context:** what the AI has in view right now. A long chat fills it, and details can get lost. *In a project:* that is why we keep notes in files.
- **Hallucination:** the AI says something false and sounds sure. *In a project:* ask "How do you know that?" whenever something seems off.

## A word that isn't here

Look at how it is used in the project, then explain it in the same three parts. If a word means different things to different people, say which meaning is used here. If you aren't sure, look it up; don't make one up.
