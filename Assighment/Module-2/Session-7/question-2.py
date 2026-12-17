feedback = """
The college fest was amazing and full of energy.
I enjoyed the music dance and colorful decorations.
The food stalls offered tasty snacks and fresh drinks.
The volunteers were friendly and helped every visitor.
The games and cultural shows made the evening memorable.
The college fest was amazing and full of energy.
The music was amazing and the food was tasty.
"""
char_freq = {}

for ch in feedback:
    if ch.isalpha():
        ch = ch.lower()

        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1

print("===== LETTER FREQUENCY =====")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])

clean_feedback = feedback

clean_feedback = clean_feedback.replace(".", "")
clean_feedback = clean_feedback.replace(",", "")
clean_feedback = clean_feedback.replace("!", "")
clean_feedback = clean_feedback.replace("?", "")

words = clean_feedback.lower().split()

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("\n===== REPEATED WORDS =====")

for word in sorted(word_freq):
    if word_freq[word] >= 2:
        print(word, ":", word_freq[word])
