import random

word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
    ("keyboard", "The cat's favourite place when you're trying to work"),
    ("computer", "An electronic device with flying ambitions."),
    ("password", "Something you forget five seconds after changing it."),
    ("update", "A process that takes five minutes... or the rest of your life"),
    ("developer", "Someone who fixes one bug and accidentally creates three."),
    ("bug", "A feature that wasn't invited but showed up anyway."),
    ("wifi"," Works perfectly until someone needs it."),
    ("camelcase", "JavaScript naming convention that lives in the Sahara."),
    ("hacker", "Someone who knows more about your computer than you would like"),
    ("automation", "An efficient form of laziness."),
    ("cookie", "An annoying thing you can't eat."),
    ("algorithm", "A fancy way of telling your computer what to do."),
    ("reboot", "The IT-equivalent of 'Have you tried to turn it off and on again?'"),
    ("cache", "the reason clearing your browser sometimes magically fixes everything."),
    ("database", "A place where information lives forever."),
]

print("=" * 43)
print()
print("  Welcome To A Tech-Themed Word-Srambler  ")
print()
print("=" * 43)

GAME_LOOP = 5
round_number = 1
score = 0
used =[]

while round_number <= GAME_LOOP:


    word, hint = random.choice(word_bank)
    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))


    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print(f"Round {round_number} of {GAME_LOOP}")
    print()
    print(f"Scrambled: {scrambled_word}")
    print()

    players_guess = input("Guess a word (or type 'hint' / 'skip' / 'quit') :").strip().lower()

    if players_guess == "hint":
        print()
        print(f"Hint: {hint}")
        print()
        players_guess = input("Take a guess or 'skip' / 'quit':").strip().lower()

    if players_guess == "quit":
        print("Thank you for playing!")
        break

    if players_guess == "skip":
        print(f"Skipped! The word was: {word}")
    elif players_guess == word:
        score += 1
        print("✅ Correct!")
    else:
        print(f"❌ Sorry, the word was: {word}")

    round_number += 1
print()
print("=" * 43)
print()
print(f"You got {score} out of {GAME_LOOP}")
print()
if score == 5:
    print("Flawless! All tests passing, zero bugs.")
elif score == 4:
    print("Near perfect, only one failing test!")
elif score == 3:
    print("Good effort! The code runs, and that's what counts.")
else:
    print("Have you tried turning it off and on again?!")

print()
print("=" * 43)





