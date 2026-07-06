"""
MINI PROJECT: Word Counter & Analyzer
--------------------------------------
Topic     : Python Basics - Variables, Loops, Conditionals, Strings
Author    : Dilip Kumar
Description:
    Takes a paragraph as input from the user and analyzes it to find:
      1. Total number of words
      2. Total number of characters (with and without spaces)
      3. Longest word and its length
      4. Shortest word and its length
      5. Vowel count and consonant count
      6. Number of sentences (based on . ! ?)
      7. Most frequently occurring word
      8. Average word length

Concepts used: variables, for/while loops, if-elif-else conditionals,
string methods (split, lower, strip, isalpha), and basic dictionaries
for frequency counting (no external libraries required).
"""


def get_paragraph():
    """Takes multi-line paragraph input from the user until they type END."""
    print("Enter your paragraph (type 'END' on a new line to finish):\n")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return " ".join(lines)


def clean_words(paragraph):
    """
    Splits the paragraph into words and removes punctuation
    from the start/end of each word using string methods.
    """
    raw_words = paragraph.split()          # splits on whitespace
    cleaned = []
    punctuations = ".,!?;:\"'()[]{}"

    for word in raw_words:
        clean_word = word.strip(punctuations)   # remove surrounding punctuation
        if clean_word != "":                    # ignore empty strings
            cleaned.append(clean_word)

    return cleaned


def count_vowels_consonants(paragraph):
    """Counts vowels and consonants using a loop and conditionals."""
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in paragraph:
        if char.isalpha():                 # only consider alphabet letters
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


def find_longest_shortest(words):
    """Finds the longest and shortest words using a loop."""
    longest = words[0]
    shortest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word
        if len(word) < len(shortest):
            shortest = word

    return longest, shortest


def word_frequency(words):
    """
    Builds a frequency dictionary of words (case-insensitive)
    and returns the most common word.
    """
    freq = {}

    for word in words:
        key = word.lower()
        if key in freq:
            freq[key] += 1
        else:
            freq[key] = 1

    # Find the word with the highest frequency using a loop
    most_common_word = None
    highest_count = 0
    for key in freq:
        if freq[key] > highest_count:
            highest_count = freq[key]
            most_common_word = key

    return most_common_word, highest_count, freq


def count_sentences(paragraph):
    """Counts sentences based on ., !, ? using a loop."""
    sentence_enders = ".!?"
    count = 0
    for char in paragraph:
        if char in sentence_enders:
            count += 1
    return count if count > 0 else 1   # at least 1 sentence assumed


def display_report(paragraph):
    """Runs the full analysis and prints a formatted report."""
    words = clean_words(paragraph)

    if len(words) == 0:
        print("\nNo words detected. Please enter a valid paragraph.")
        return

    total_words = len(words)
    total_chars_with_spaces = len(paragraph)
    total_chars_without_spaces = len(paragraph.replace(" ", ""))
    vowels, consonants = count_vowels_consonants(paragraph)
    longest, shortest = find_longest_shortest(words)
    common_word, common_count, freq_table = word_frequency(words)
    sentence_count = count_sentences(paragraph)
    avg_word_length = round(total_chars_without_spaces / total_words, 2)

    print("\n" + "=" * 45)
    print("        WORD COUNTER & ANALYZER REPORT")
    print("=" * 45)
    print(f"Total Words                : {total_words}")
    print(f"Total Sentences             : {sentence_count}")
    print(f"Total Characters (w/ space) : {total_chars_with_spaces}")
    print(f"Total Characters (no space) : {total_chars_without_spaces}")
    print(f"Longest Word                : '{longest}' ({len(longest)} letters)")
    print(f"Shortest Word               : '{shortest}' ({len(shortest)} letters)")
    print(f"Vowel Count                 : {vowels}")
    print(f"Consonant Count             : {consonants}")
    print(f"Average Word Length         : {avg_word_length}")
    print(f"Most Frequent Word          : '{common_word}' ({common_count} times)")
    print("=" * 45)

    # Optional: show top 5 frequent words
    show_top = input("\nShow top word frequencies? (y/n): ").strip().lower()
    if show_top == "y":
        # sort dictionary by frequency, descending, using sorted()
        sorted_freq = sorted(freq_table.items(), key=lambda item: item[1], reverse=True)
        print("\nTop Word Frequencies:")
        limit = 5 if len(sorted_freq) >= 5 else len(sorted_freq)
        for i in range(limit):
            word, count = sorted_freq[i]
            print(f"  {i + 1}. {word:<15} -> {count}")


def main():
    print("Welcome to the WORD COUNTER & ANALYZER\n")

    while True:
        paragraph = get_paragraph()

        if paragraph.strip() == "":
            print("You entered an empty paragraph. Try again.\n")
            continue

        display_report(paragraph)

        again = input("\nAnalyze another paragraph? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the Word Counter & Analyzer. Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
