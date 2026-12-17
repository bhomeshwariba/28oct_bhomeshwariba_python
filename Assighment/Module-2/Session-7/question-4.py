def analyse(text):

    clean_text = text

    clean_text = clean_text.replace(".", "")
    clean_text = clean_text.replace(",", "")
    clean_text = clean_text.replace("!", "")
    clean_text = clean_text.replace("?", "")

    words = clean_text.lower().split()

    if len(words) == 0:
        print("No words found")
        return

    word_freq = {}

    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1

    total_words = len(words)
    unique_words = len(word_freq)

    top_word = ""
    highest_count = 0

    for word, count in word_freq.items():
        if count > highest_count:
            highest_count = count
            top_word = word

    print("Total words:", total_words)
    print("Unique words:", unique_words)
    print("Top word:", top_word, "-", highest_count, "times")

text = input("Enter your feedback: ")

analyse(text)


