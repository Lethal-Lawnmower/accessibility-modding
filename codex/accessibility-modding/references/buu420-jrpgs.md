# How I make a JRPG accessible, from the first menu to the last dungeon

This page is by buu420. **buu420's voice isn't part of it:** nobody may use or imitate it.

By buu420, who made the screen reader mods for Final Fantasy VII, VIII Remastered, IX, Resonance and Chrono Trigger. "I" on this page is buu420. The text is unchanged.

## For the AI: what to do with it

1. **Get a complete walkthrough first,** side quests included, and turn it into a list of things to check. It is your list, not something the mod recites: story help is a category the player chooses, and it doesn't give away what is in a chest. Don't copy the walkthrough's text into the project.
2. **Play from a new game and ask at every silence: what is the game waiting for?** A film, a text box, a name, movement? Treat such a silence like a crash.
3. **Try each menu with another character,** a scrolled list, and a cancel.
4. **In lists, the item's name comes first.**
5. **Doors and routes depend on the story.** Test before and after the conversation that opens them, after a battle, after loading, and after changing who is controlled.
6. **Go on after the ending:** last movies, credits, loading again, optional bosses.

**Where this differs from the other pages, tell the person about both:** Lawnmower maps and hooks the whole interface at once. buu420 suggests that a beginner takes one small job and plays it all the way through, such as the first shop. They fit together: the AI maps everything, the person tests one shop.

**Thin here:** what to say on each turn of a battle, and battles that don't wait. Don't present anything on that as buu420's advice.

The first thing I usually look for is a walkthrough. I want one that goes all the way through the game and covers the optional stuff. If I’ve been in a town three times and a side quest opens up on the fourth visit, I want to know about that when I’m making the mod.

Then I want to know what engine the game uses and where its functions are. I want to find out how it handles menus, how it moves you around, how it starts a conversation and what changes when that conversation is over. That makes the rest of the work a lot easier.

## How I use the walkthrough

I’ll give the AI the guide and ask it to go through the whole thing, including the side quests. Otherwise I end up stopping every few rooms to ask why something’s missing.

In Blind Soldier, my Final Fantasy VII mod, one pass through a walkthrough gave us 293 things to check across 43 chapters. That included the optional ones. We still had to find out what the game would actually let you do at each point.

Say the guide tells you to go through a door. You try it and it’s locked. It turns out somebody in the room has to open it for you. What good does it do me to have the mod keep taking me to the door?

That’s where I’d look at the conversation, what changes when you have it, and when the door starts working. I want to try it both before and after talking to that person. Then I want to leave the room and come back.

I use the guide to make that list. I keep the walkthrough help in a category the player can choose. I don’t want the screen reader giving away what’s in a chest just because I looked it up while I was making the mod.

## Start a new game and keep going

I want to be able to launch the game, pick a setting, hear its value change, back out, start a game and follow the first scene. Then I want to know whose turn it is to do something. Is the movie still going? Am I supposed to advance the dialogue? Am I typing a name? Can I walk now?

In Final Fantasy IX, the first few minutes gave us a really good example. Right after you light a candle, the game selects the main character’s entire name for editing. A couple of buttons you’ve been using to play can replace his name. If nothing tells you that, why would you stop pressing them?

I treat a silence like that about as seriously as a crash. The game can keep going just fine while I have no idea what it’s waiting for.

[How we checked the naming screen](buu420-stories.md)

## Prove you’re reading the right thing

For a game compiled to native code, I use Ghidra to help find the functions I need. In Final Fantasy IX we could work in the C# code in Memoria. Either way, I want to find the part of the game that knows which choice is highlighted and what’s being shown for it.

I’ll have the mod log what it thinks is selected while I move down one row, back up, then far enough to scroll the list. When the highlight stays put and the words under it change, does the reader keep up? Open a choice, cancel and check what’s selected when you get back.

One of my tests for an equipment menu is to change characters. In VII I picked Barret and heard Cloud’s equipment. If I’d only tried Cloud, I could have told you the menu read just fine.

I want the character, the slot, what’s in it and what would change if I equipped the new item. If I’m moving down a list, give me the item’s name first. People move pretty fast through those lists. I might be three items down by the time the screen reader finishes telling me about the first one.

I’ll also try to heal somebody. Can I tell who I’m about to use the item on? Can I cancel, pick somebody else and hear the new target? Did the count and their HP actually change? Now I’ve tested quite a bit more than whether the word “Potion” reads.

## Let me go somewhere else

I like having a Story category in navigation. If I come back to a save after a week, I can find out where I was going. I also want to look through people, objects and exits separately. I might want to shop, talk to everybody or go looking for something I missed.

I don’t want a list full of “person,” “person,” “door,” “door.” Give me enough to tell the doors apart. Where do they lead? If the game hasn’t told me who somebody is yet, a description of where they’re standing can help. In Final Fantasy VIII, I asked for a usable draw point to show up under Objects. Let the game reveal the spell.

Depending on the game, I’ve used spoken directions, a directional sound I can follow myself, and optional auto-walk to a destination I choose. With a controller, I’ll try starting guidance while I’m standing next to somebody. If the same button starts a conversation, we’ve got a problem.

There’s a pickup in the Cave of the Gi in VII you can get to by leaving the cave and coming back through a different entrance. I want to be able to select that item once and keep following it through the map changes. At the end I should be close enough to actually pick it up.

[Why I changed the way the beacon works when you run](buu420-stories.md)

## Follow the story through the interruptions

A battle starts halfway to the exit. When it ends, am I still going the right way? Did the fight itself advance the story? Try saving and reloading there. Try it after the game changes who you’re controlling, too.

Then you get a vehicle. I can pick a town from a list and fly right over it. Where can I land? Can I get to the entrance on foot from there? Can I find the airship again when I come back out?

A timed event needs its own test. If the game wants me to press a button now, a spoken instruction can still be halfway through the screen reader’s queue when I miss it. Explain the control before the event and give me a short cue at the moment I need it. I still get to make the attempt.

And don’t stop describing things when people start talking. They’re usually doing something, too. Some of the little things they do during a conversation tell you as much as the dialogue.

[How I make audio descriptions](buu420-audio-description.md)

## Go back after somebody beats it

I like to test on copies of saves from different points in the game. I want to try the route from the entrance the player actually used. A test from the other side of the room might work every time.

When somebody tells me they got stuck, it helps to know what they did just before that, what they heard, what they tried next and whether they got through some other way. That last part matters. They may have found a way around a problem I still need to fix.

Somebody beat Final Fantasy IX and we still had a stretch where the game expected movement and our navigation had nothing to say. We also had two movies missing descriptions right near the end.

I want to check the ending, the credits and what happens when you load up again. In Final Fantasy Resonance I specifically asked for Story to pick back up after the credits and guide me to an optional boss. I went looking for a walkthrough with all that extra stuff in it for a reason.

[What we missed at the end of Final Fantasy IX](buu420-stories.md)

## What I’d add to the guide

Give a beginner one small job they can play all the way through. Take the first shop. Get there from outside, find out what’s for sale and what you can afford, compare two items, cancel a purchase, buy something, equip it, leave and find your way back. A lot of what you learn doing that comes up again in the next town.

**How we know.** The walkthrough count and cave route are from the Blind Soldier project audit (**Read**). I ran into the wrong character’s equipment myself (**Played**). The linked stories separate player reports, game logs and tests. The shop exercise is a suggestion for the guide.
