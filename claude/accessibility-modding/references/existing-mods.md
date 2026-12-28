# Does a mod already exist?

Do this **before** anything else, also when the person only asks "is this game playable for me?" It takes minutes and can save weeks.

## Where to look

Look in all of these, for the game's name and its series:

1. **[Blind-Accessible Games List](https://christendomstrategist.github.io/blind-accessible-games-list/)**, known as Molitvan's list. Games that are playable as they are, and with mods.
2. **[Can I Play That?](https://caniplaythat.com)**: reviews and news on accessibility in games, sometimes on mods. It covers all disabilities, so read whether a review speaks about blind players.
3. **[Accessible Gaming Wiki](https://accessiblegaming.wiki/Blind_accessible_games)**: a table that says whether a mod is needed.
4. **[AudioGames.net forum](https://forum.audiogames.net)**: many modders announce their mods here first. The site often refuses automatic reading. Then use a web search with `site:forum.audiogames.net` and the game's name, or ask the person to search there.
5. **Accessibility Mod Manager**, [accessibilitymods.com](https://accessibilitymods.com), and [ModioGames](https://modiogames.net).
6. **A general web search:** the game's name with "screen reader", "accessibility mod" or "blind". Also GitHub and Nexus Mods.

**No list has every mod.** Some are only on a forum, in a Discord server or on someone's GitHub page. So never say "there is no mod". Say: "I looked in these places and found none. There may still be one."

**Run `scripts/find_mod.py "Name of the game"` first.** It reads lists 1 and 3 in seconds. Try the series name too. If you can't run it, open those two pages yourself. A web search alone isn't enough: in our test it found one mod for a game and missed the one the list calls fully accessible. If several mods exist, name them all. If you couldn't read a list, say so.

**Link only to the maker's own page:** the real `github.com`, Nexus Mods, the mod's own site or its forum post. Search results also show copies of GitHub under other addresses. Never give those to anyone; a download there may be changed.

Entries can be old. Check the mod's own page: does it work with today's version of the game, and when was it last changed?

**Nothing found doesn't mean they can't play it.** Never say "this game isn't playable for you". Say what you looked at and what you didn't.

**They only want something to play?** `scripts/find_mod.py --playable` names games the first list calls fully accessible, and whether each needs a mod. Offer three that differ, matched to what they like. Then help them install one. Add a word to filter: `--playable android`.

## What you found decides what comes next

| Found | Then |
|---|---|
| The game has good speech of its own | Help the person switch it on. No mod needed |
| A mod that works | Help them install and play. That may be all they wanted |
| A mod with gaps | Suggest reporting them or offering help to its maker. Contacting anyone is the person's choice |
| An old or abandoned mod | Check its license before using any of its code. Without one, only the idea can be learned from |
| Nothing | Go on with [starting](starting.md) |

They may still want to make their own, to learn or because they want something different. That is fine. Tell them what exists and let them decide.

Write down where you looked and when, so the next session doesn't repeat it.
