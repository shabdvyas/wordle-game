#!/usr/bin/env python3
"""
Wordle Game
-----------
A console version of the popular Wordle word-guessing game.
Guess the secret 5-letter word in 6 tries. After each guess:
  [X] = correct letter in the correct place
  (x) = correct letter in the wrong place
   .  = letter not in the word
On terminals that support color, the feedback is also color-coded.

Usage:
    python wordle_game.py
"""

import random
import sys

WORDS = [
    "apple", "brave", "crane", "dance", "eagle", "flame", "grape", "house",
    "igloo", "juice", "koala", "lemon", "mango", "night", "ocean", "piano",
    "queen", "river", "snake", "tiger", "umbra", "vivid", "water", "xenon",
    "youth", "zebra", "about", "above", "actor", "acute", "admit", "adopt",
    "adult", "after", "again", "agent", "agree", "ahead", "alarm", "album",
    "alert", "alike", "alive", "allow", "alone", "along", "aloud", "alpha",
    "altar", "alter", "amber", "ample", "angel", "angle", "angry", "ankle",
    "apart", "apply", "apron", "aptly", "arena", "argue", "arise", "armor",
    "aroma", "array", "arrow", "arson", "aside", "asked", "asset", "atlas",
    "atoll", "atone", "attic", "audio", "audit", "aunt", "aural", "autos",
    "avail", "avert", "avoid", "await", "awake", "award", "aware", "awful",
    "axial", "axiom", "azure", "bacon", "badge", "badly", "bagel", "baggy",
    "bail", "bait", "bake", "baler", "balmy", "banal", "band", "bane",
    "bang", "banjo", "bank", "barb", "bard", "bare", "barge", "bark",
    "barn", "baron", "base", "bash", "basic", "basil", "basin", "basis",
    "bask", "bass", "batch", "bath", "baton", "batty", "bawdy", "bayou",
    "beach", "bead", "beak", "beam", "bean", "bear", "beat", "beau",
    "beaver", "beech", "beef", "beep", "beer", "beet", "befit", "began",
    "begin", "begun", "beige", "being", "belch", "belie", "bell", "belle",
    "belly", "below", "belt", "bench", "bend", "bene", "bent", "beret",
    "berry", "berth", "beset", "besot", "best", "betel", "bets", "bevel",
    "bevy", "beware", "beyond", "bias", "bib", "bicep", "bide", "bidet",
    "bien", "bier", "bigot", "bike", "bile", "bilge", "bilk", "bill",
    "billy", "bin", "bind", "binge", "bingo", "binny", "biome", "biota",
    "biped", "birch", "bird", "birth", "bison", "bit", "bite", "bitsy",
    "bitter", "bitty", "bivvy", "bizarre", "blab", "black", "blade", "blame",
    "bland", "blank", "blare", "blase", "blast", "blaze", "bleak", "bleat",
    "bleb", "bled", "bleed", "bleep", "blend", "bless", "blew", "blimp",
    "blind", "blink", "blip", "bliss", "blitz", "bloat", "blob", "bloc",
    "block", "bloke", "blond", "blood", "bloom", "bloop", "blot", "blotch",
    "blouse", "blow", "blown", "blows", "blowy", "blubber", "bludgeon", "blue",
    "blues", "bluey", "bluff", "bluish", "blunder", "blunt", "blur", "blurb",
    "blurt", "blush", "bluster", "boa", "boar", "board", "boast", "boat",
    "bob", "bobbin", "bobble", "bobby", "bobcat", "bobsled", "bobtail", "bock",
    "bode", "bodice", "bodkin", "bodle", "bodock", "bodoni", "body", "boer",
    "boffo", "bog", "bogey", "boggle", "boggy", "bogie", "bogle", "bogon",
    "bogus", "bogy", "bohemian", "boho", "boil", "boiler", "boiling", "boink",
    "boisterous", "bok", "bola", "bold", "bole", "bolete", "bolide", "bolivar",
    "bolivia", "boll", "bollix", "bollocks", "bolly", "bolna", "bolo", "bolsa",
    "bolt", "bolts", "bolus", "bomb", "bomba", "bombard", "bombast", "bombay",
    "bombed", "bomber", "bombing", "bombo", "bombora", "bombs", "bombshell",
    "bona", "bonafide", "bonanza", "bonaparte", "bonard", "bonardel", "bonart",
    "bonas", "bonatti", "bonaventure", "bonaventura", "bonaventur", "bonavist",
    "crane", "slate", "trace", "crate", "stare", "arise", "raise", "irate",
    "later", "alter", "alert", "heart", "earth", "hater", "tread", "trade",
    "rated", "dare", "read", "dear", "fear", "gear", "hear", "near", "rear",
    "sear", "tear", "wear", "year", "bear", "care", "dare", "fare", "hare",
    "mare", "pare", "rare", "ware", "yare", "bare", "core", "bore", "fore",
    "gore", "lore", "more", "pore", "sore", "tore", "wore", "yore", "cure",
    "pure", "sure", "lure", "mure", "purer", "surer", "curer", "lurer",
    "tiger", "eager", "lager", "pager", "sager", "wager", "cager", "rager",
    "mager", "nager", "pager", "sager", "tager", "vager", "wager", "yager",
    "zager", "bager", "dager", "fager", "gager", "hager", "jager", "kager",
    "world", "would", "wound", "woven", "wowed", "wower", "wowee", "wowie",
    "python", "coding", "coder", "codes", "codec", "codex", "codon", "codas",
    "india", "delhi", "mumbai", "jaipur", "surat", "patna", "indore", "bhopal",
]

# Keep only unique valid 5-letter words
WORD_LIST = sorted({w for w in WORDS if len(w) == 5 and w.isalpha()})
WORD_SET = set(WORD_LIST)

GREEN = "\033[42m\033[30m"
YELLOW = "\033[43m\033[30m"
GRAY = "\033[100m\033[37m"
RESET = "\033[0m"


def feedback(guess: str, answer: str) -> list[str]:
    """Return per-letter marks: 'correct', 'present', or 'absent'."""
    result = ["absent"] * 5
    remaining: dict[str, int] = {}
    for i in range(5):
        if guess[i] == answer[i]:
            result[i] = "correct"
        else:
            remaining[answer[i]] = remaining.get(answer[i], 0) + 1
    for i in range(5):
        if result[i] != "correct" and remaining.get(guess[i], 0) > 0:
            result[i] = "present"
            remaining[guess[i]] -= 1
    return result


def render(guess: str, marks: list[str], use_color: bool) -> str:
    cells = []
    for ch, mark in zip(guess, marks):
        if use_color:
            color = {"correct": GREEN, "present": YELLOW, "absent": GRAY}[mark]
            cells.append(f"{color} {ch.upper()} {RESET}")
        else:
            if mark == "correct":
                cells.append(f"[{ch.upper()}]")
            elif mark == "present":
                cells.append(f"({ch.upper()})")
            else:
                cells.append(f" {ch.lower()} ")
    return " ".join(cells)


def play() -> None:
    answer = random.choice(WORD_LIST)
    use_color = sys.stdout.isatty()
    print("Welcome to Wordle! Guess the 5-letter word in 6 tries.")
    print("Legend: [X] right place, (X) wrong place, x not in word\n")

    for attempt in range(1, 7):
        while True:
            try:
                guess = input(f"Guess {attempt}/6: ").strip().lower()
            except EOFError:
                print(f"\nGame ended. The word was: {answer.upper()}")
                return
            if len(guess) != 5 or not guess.isalpha():
                print("Please enter a 5-letter word.")
                continue
            if guess not in WORD_SET:
                print("Not in word list. Try another word.")
                continue
            break

        marks = feedback(guess, answer)
        print(render(guess, marks, use_color))
        if guess == answer:
            print(f"\nBrilliant! You guessed it in {attempt} "
                  f"{'try' if attempt == 1 else 'tries'}!")
            return

    print(f"\nOut of guesses! The word was: {answer.upper()}")


def main() -> None:
    while True:
        play()
        try:
            again = input("\nPlay again? (y/n): ").strip().lower()
        except EOFError:
            print()
            break
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
