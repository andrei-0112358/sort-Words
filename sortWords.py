# Open the file for reading
with open('words.txt', 'r', encoding='utf-8') as file:
    # Read all lines and remove extra spaces and newline characters
    phrases = [line.strip() for line in file.readlines()]

# Remove duplicates by converting the list to a set and back to a list
phrases = list(set(phrases))

# Sort the list of phrases alphabetically
phrases.sort()

# Open the file for writing
with open('phrases_sorted.txt', 'w', encoding='utf-8') as file:
    # Write the sorted phrases to a new file
    for phrase in phrases:
        file.write(phrase + '\n')

print("Phrases have been sorted, duplicates removed, and written to 'phrases_sorted.txt'")