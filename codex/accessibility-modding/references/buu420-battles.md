# What to speak in a JRPG battle

This page is by buu420. **buu420's voice isn't part of it:** nobody may use or imitate it.

From buu420's version of this skill, prepared with Codex. It follows [the JRPG page](buu420-jrpgs.md).

## What comes out right away, and what goes on a key?

**buu420’s answer, lightly edited.** I only speak what you see on the screen. I usually make a hotkey to check buffs and debuffs, and HP and MP for each party member.

Here’s how that works in two of his mods. The controls below are examples from the builds reviewed. Check the bindings in the player’s build before giving instructions.

### Final Fantasy VII · Blind Soldier

When the command menu changes, follow the character and the actual highlighted choice. If a choice is unavailable, include that. Moving down a row should tell the player what they’ve landed on. Holding still should leave them time to hear it.

A player deciding whether to heal can check another party member without changing the battle target.

- Press 1, 2 or 3 to select the party slot for the reader. An empty slot is announced and the last valid selection stays selected.
- H reads current and maximum HP. M does the same for MP.
- S checks buffs. D checks debuffs and harmful conditions. Say when there are none.
- L checks the limit gauge during battle.
- On a controller, hold LT or L2. D-pad Left and Right browse present party members. Up reads HP, MP and limit. Down reads buffs and debuffs.

A status change can have an automatic announcement even though the full list is available on a key. A game may calculate a buff before the animation starts. Wait for the displayed result. If a move drains HP, make it clear who lost health and who gained it when the game shows those changes.

### Final Fantasy VIII Remastered · Whispers of Balamb

With the party panel visible, hold LT or L2 to check HP. Use D-pad Left and Right to select a member, Up to repeat HP and Down for active effects. Battle time continues. The reader has its own selection. Both triggers together retain the game’s flee action.

The two games have different controls. Don’t transfer VII’s MP command to VIII.

## How can speech keep up when the battle keeps moving?

The examples here come from the mods’ implementation and documentation. They show ways to use buu420’s rule.

**Let the numbers settle.** Imagine asking for HP just as a hit lands. VIII can say that HP is changing while the digits roll. It avoids reading every intermediate number or revealing the final value early. A newer request can replace the pending one. Check the character and the panel again before speaking. A real zero is valid. An unreadable effect list is different from an empty one.

**Keep the current decision clear.** VII tracks changes to the active character, menu, slot, command and availability. Repeated frames with the same selection don’t need fresh speech. Two different selections can have the same label. If the player comes back to a choice, let them hear it again.

**Keep a timed input short.** In VIII, a short high tone marks when to press R1 or RB for Squall’s normal gunblade attack. Explain the control beforehand. The player times the press. The cue can be switched off and is silent with automatic trigger enabled. A summon has a different problem. See [story 3 about the missing opening](buu420-stories.md).

## A test to try at normal speed

1. Choose a healing item. Move between two injured characters with different HP. Ask for a third member’s status. Confirm that the item still targets the second character. Cancel and check that the item count is unchanged.
2. Try again while HP is changing. Ask about one member and immediately switch to another. Listen for a late number attributed to the wrong person. Check an empty slot, a character with no effects and an unavailable reading separately.
3. When a new command appears mid-sentence, give the new choice priority over stale cursor speech. Keep a missed result available for review. Test at the player’s normal speech rate with battle sounds on. Can they hear the prompt and act in time?
4. Check held buttons, release, pause, victory and returning to the field. Check that no query confirms a command and that battle-only keys give control back.

**Evidence.** The rule about visible information and per-member hotkeys comes directly from buu420. The examples were checked against the local control guides, the battle readers and their test cases in Blind Soldier and Whispers of Balamb. The exercise is proposed for testing. No fresh gameplay, listening or physical controller result is claimed here.
