"""
Ask for a paragraph of text. 
Write functions that count words, count sentences, 
find the 5 most common words (ignore case and punctuation) and 
find the longest word. Print a clean report with f-strings. 
As a bonus, skip filler words like "the" and "a".
"""

user_paragraph = input("Write a paragraph: ")


# 1. Clean the paragraph
def clean_text(paragraph):
    paragraph = paragraph.lower()

    punctuation = [".", ",", "!", "?", ";", ":", "'", '"', "(", ")"]

    for mark in punctuation:
        paragraph = paragraph.replace(mark, "")

    return paragraph


# 2. Count words
def count_words(paragraph):
    clean_paragraph = clean_text(paragraph)
    words_list = clean_paragraph.split()

    return len(words_list)


# 3. Count sentences
def count_sentences(paragraph):
    sentence_count = 0

    for mark in [".", "!", "?"]:
        sentence_count += paragraph.count(mark)

    return sentence_count


# 4. Find five most common words
def common_words(paragraph):
    clean_paragraph = clean_text(paragraph)
    words_list = clean_paragraph.split()

    filler_words = ["the", "a", "an", "is", "are", "and", "of", "to", "in"]

    word_frequency = {}

    for each_word in words_list:

        if each_word in filler_words:
            continue

        if each_word in word_frequency:
            word_frequency[each_word] += 1
        else:
            word_frequency[each_word] = 1

    top_five = sorted(
        word_frequency.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    return top_five


# 5. Find longest word
def longest_word(paragraph):
    clean_paragraph = clean_text(paragraph)
    words_list = clean_paragraph.split()

    if len(words_list) == 0:
        return "No words found."

    longest = words_list[0]

    for word in words_list:
        if len(word) > len(longest):
            longest = word

    return longest


# 6. Print report
print("\n========== PARAGRAPH ANALYSIS ==========")

print(f"Total Words: {count_words(user_paragraph)}")

print(f"Total Sentences: {count_sentences(user_paragraph)}")

print("\nFive Most Common Words:")

for word, frequency in common_words(user_paragraph):
    print(f"{word}: {frequency} times")

print(f"\nLongest Word: {longest_word(user_paragraph)}")

print("========================================")




