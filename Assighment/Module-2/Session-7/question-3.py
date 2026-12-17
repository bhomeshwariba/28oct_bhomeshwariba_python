
feedback = """
The college fest was amazing and full of energy.
I enjoyed the music dance and colorful decorations.
The food stalls offered tasty snacks and fresh drinks.
The volunteers were friendly and helped every visitor.
The games and cultural shows made the evening memorable.
The college fest was amazing and full of energy.
The music was amazing and the food was tasty.
"""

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

for word, count in word_freq.items():
    if count >= 2:
        print(word, ":", count)

stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

top_word = ""
highest_count = 0

for word, count in word_freq.items():
    if word not in stop_words:
        if count > highest_count:
            highest_count = count
            top_word = word

print("Top word:", top_word, "-", highest_count)
