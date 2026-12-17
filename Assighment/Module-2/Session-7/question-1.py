feedback = """
The college fest was amazing and full of energy.
I enjoyed the music dance and colorful decorations.
The food stalls offered tasty snacks and fresh drinks.
The volunteers were friendly and helped every visitor.
The games and cultural shows made the evening memorable.
"""

char_freq = {}

for ch in feedback:
    if ch.isalpha():
        ch = ch.lower()

        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1

print("===== FEST FEEDBACK LETTER FREQUENCY =====")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])
