
print("====================================")
print("          AI TEXT ANALYZER")
print("====================================")

# Get text from user
text = input("Enter a sentence: ")

# Check whether input is empty
if len(text.strip()) == 0:
    print("Please enter some text!")

else:

    print("========== TEXT ANALYSIS ==========")

    # Character count
    print("Total Characters:", len(text))

    # String methods
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())
    print("Title Case:", text.title())

    # Word count
    words = text.split()
    print("Total Words:", len(words))

    # Indexing
    print("First Character:", text[0])
    print("Last Character:", text[-1])

    # Slicing
    print("First 5 Characters:", text[:5])
    print("Last 5 Characters:", text[-5:])
    print("Reversed Text:", text[::-1])

    # First and last words
    print("First Word:", words[0])
    print("Last Word:", words[-1])

    # Word search
    search_word = input("Enter a word to search: ")

    if search_word.lower() in text.lower():
        print("Word found in the sentence!")
    else:
        print("Word not found in the sentence.")

    print("========== ANALYSIS COMPLETED ==========")
