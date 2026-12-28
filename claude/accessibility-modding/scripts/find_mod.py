#!/usr/bin/env python3
"""Look a game up in two community lists of games that blind people can play.

Usage: python find_mod.py "Name of the game"
       python find_mod.py --playable [word]    games listed as fully accessible

It downloads both lists and searches them on this computer, so the game's name
isn't sent to anyone. No list has every mod: "not listed" is not "no mod".
"""
import html
import re
import sys
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor

LISTS = {
    "Blind-Accessible Games List": (
        "https://raw.githubusercontent.com/ChristendomStrategist/blind-accessible-games-list/main/README.md",
        "https://christendomstrategist.github.io/blind-accessible-games-list/"),
    "Accessible Gaming Wiki": (
        "https://accessiblegaming.wiki/Blind_accessible_games",
        "https://accessiblegaming.wiki/Blind_accessible_games"),
}
MIN_BYTES = 5000  # Anything shorter is an error page, not a list.
SMALL_WORDS = {"the", "a", "an", "of", "and"}
ROMAN = {"ii": "2", "iii": "3", "iv": "4", "v": "5", "vi": "6", "vii": "7", "viii": "8", "ix": "9",
         "xi": "11", "xii": "12", "xiii": "13", "xiv": "14", "xv": "15", "xvi": "16"}  # Not "x": Mega Man X.


def words(text):
    """Lower-case words without accents, apostrophes or small words; "II" becomes "2"."""
    text = unicodedata.normalize("NFKD", re.sub("[\u2122\u00ae\u00a9]", "", text.lower()))
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"['\u2019]", "", text)
    return [ROMAN.get(w, w) for w in re.findall(r"\w+", text) if w not in SMALL_WORDS]


def matches(wanted, game):
    """All typed words are in the name, or it is the same name with other spaces."""
    listed, joined = words(game), "".join(wanted)
    if not wanted or set(wanted) <= set(listed):
        return bool(wanted)
    # Whole words only, so that "Final Fantasy 1" doesn't find "Final Fantasy 13".
    spans = ("".join(listed[i:j]) for i in range(len(listed)) for j in range(i + 1, len(listed) + 1))
    return len(joined) >= 6 and joined in spans


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (accessibility mod lookup)"})
    error = "no answer"
    for _ in range(3):
        try:
            with urllib.request.urlopen(request, timeout=15) as reply:
                body = reply.read().decode("utf-8", "replace")
            if len(body) >= MIN_BYTES:
                return body, None
            error = "the page was too short to be the list"
        except OSError as problem:
            error = str(problem)
    return "", error


def plain(cell):
    """Turn HTML into text, keeping the addresses of links."""
    cell = re.sub(r'(?s)<a [^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>', r"\2 (\1)", cell)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", cell)).split())


def entries(body):
    """Yield (game name, whole entry) for either list."""
    for line in body.splitlines():
        found = re.match(r"\s*[-*] \[?([^\]\n]+?)(?:\]|,|$)", line)
        if found:
            yield found.group(1), line.strip(" -*")
    for row in re.findall(r"(?s)<tr[^>]*>(.*?)</tr>", body):
        cells = [plain(c) for c in re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)]
        if len(cells) >= 3:
            labels = ("", "Platform: ", "Mod: ", "Rating: ", "Sale: ", "Notes: ")
            yield cells[0].split(" (http")[0], "; ".join(a + c for a, c in zip(labels, cells) if c)


def playable(word):
    """Name the games that the first list calls fully accessible."""
    name, (url, page) = next(iter(LISTS.items()))
    body, error = download(url)
    games = [(game, text) for game, text in entries(body) if "fully accessible" in text.lower()
             and not game.lower().startswith("fully accessible")]  # That line explains the term.
    if error or not games:
        print(f"COULD NOT READ the {name}: {error or 'its layout has changed'}. Open {page} by hand.")
        return
    hits = [(game, text) for game, text in games if word.lower() in text.lower()]
    print(f"{len(hits)} games called fully accessible in the {name}, {page}")
    for game, text in hits:
        print(f"- {game}{' (needs a mod)' if re.search(r'(?i)with .*mod', text) else ''}")
    print("This is the list's judgment. Look the chosen game up by name for its links before advising.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # Windows consoles can't show every letter.
    if sys.argv[1:2] == ["--playable"]:
        return playable(" ".join(sys.argv[2:]))
    wanted = words(" ".join(sys.argv[1:]))
    if not wanted:
        sys.exit('Usage: python find_mod.py "Name of the game"')
    with ThreadPoolExecutor() as pool:
        pages = dict(zip(LISTS, pool.map(lambda entry: download(entry[0]), LISTS.values())))
    for name, (body, error) in pages.items():
        print(f"{name}, {LISTS[name][1]}")
        listed = list(entries(body))
        if error or not listed:
            print(f"  COULD NOT READ: {error or 'its layout has changed'}. Open it by hand.")
            continue
        hits = [text for game, text in listed if matches(wanted, game)]
        print("\n".join(f"  {hit}" for hit in hits[:10]) if hits else f"  Not listed, among {len(listed)} entries.")
    print("No list has every mod. Look at the other places in existing-mods.md too, and check each mod's own page.")


if __name__ == "__main__":
    main()
