# Which model, and how to make the limit last

For people who don't know what to choose. Give them one clear answer, not a comparison. Then leave it to them.

## The short answer

**Model: the newest Opus, or the version just before it.** On 2026-12-25 that is Opus 5.6 or Opus 5.5. Don't recommend older ones.

| Plan | Reasoning level |
|---|---|
| $20 | **Medium** as the normal level. **Low** for simple work |
| $100 | Medium. **High** for a hard problem, then back |
| $200 | As they like. Most people don't need this plan |

Starting out: the $20 plan. Serious about it: the $100 plan. That is Lawnmower's advice. People have made really good mods on $20, with a lot of patience.

## When to change the level

- **Low:** building, copying files, commits, small text changes, running a script.
- **Medium:** nearly everything else.
- **High:** only when medium has really failed, for one question, such as reading a difficult function. First check that a better *method* isn't what is missing. More thinking doesn't fix looking in the wrong place.
- On the $20 plan, avoid the levels above high, Ultracode and helper agents. They can use up a limit very fast.

## How to set it

- **Terminal:** `/model opus`, then `/effort medium`. `/status` shows the model in use.
- **Claude app, Code tab:** the model picker in the row under the prompt box. The level is in the same place, under Effort.

**What happens by itself, and what doesn't:**

- Typing `/accessibility-modding` runs that one message on Opus. The next message is back on the model they chose. If Claude opens the skill by itself, the model stays as it was.
- `"model": "opus"` in the project's `.claude/settings.json` starts new terminal sessions in that folder on Opus. A session that is already open, or resumed, keeps its model.
- `/model opus` switches now and becomes their standard for new sessions.
- In the app, the model picker decides. We haven't tested whether it follows the project's setting, so have them look.

Tell them exactly what to type or open, one step at a time.

## Good to know (checked 2026-12-25)

- `opus` always means the newest Opus. To stay on the one before, use its full name: `/model claude-opus-5-5`.
- Medium is already the standard level for Opus 5.5 and 5.6. A saved level replaces it, so check.
- **The older Opus isn't cheaper.** Both have the same price for developers. Go back one version because the new one works worse for them, not to save.
- Sonnet costs about half as much there. It can do simple, clear tasks when the limit is nearly reached. Say that it may do worse on hard digging.
- Plans have a five-hour limit and a weekly limit, shared by chat and Claude Code. `/usage` shows them.

Names, prices and limits change often. If this page is more than a few months old, look at [Claude's pricing](https://claude.com/pricing) and the [model page](https://code.claude.com/docs/en/model-config) before advising. The rule stays: newest Opus or one before.

## Make the limit last

1. New topic, new chat. Long chats carry everything along.
2. Read the status page first, not the whole project.
3. Search big files. Never read decompiled code whole.
4. Let scripts do repeated work, with a short result.
5. Write the next step down before the limit is reached.
6. When a session goes in circles, stop and change the method. Going on costs the most.

Never save on backups, notes or the test in the game.
