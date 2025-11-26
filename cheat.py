import os
import requests
import re
from pyfiglet import figlet_format

filename = "valid-wordle-words.txt"
if not os.path.exists(filename):
    url = "https://gist.githubusercontent.com/dracos/dd0668f281e685bad51479e5acaadb93/raw/6bfa15d263d6d5b63840a8e5b64e04b382fdb079/valid-wordle-words.txt"
    print("[*] Downloading wordlist")
    content = requests.get(url).text
    with open(filename, mode="w") as file:
        file.write(content)

with open(filename, mode="r") as file:
    words = [_.strip() for _ in file.readlines()]


# print(jaro("bunty", "nubyt"))

# word_pos = {
#         "green": [("o", 1), ("s", 2)],
#         "yellow": "abcde",
#         "grey": "abcde"
#         }


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_letter_index(letter, word):
    indices = [match.start() for match in re.finditer(letter, word)]
    return indices


def eliminate_words(word_list: list[str], word_pos: dict):
    bad_words = set()

    # Eliminate all words with grey letters
    for i in word_pos["grey"]:
        for word in word_list:
            if i in word:
                bad_words.add(word)

    for i in bad_words:
        if i in word_list:
            word_list.remove(i)

    bad_words = set()

    for i in word_pos["yellow"]:
        for word in word_list:
            if i not in word:
                bad_words.add(word)

    for i in bad_words:
        if i in word_list:
            word_list.remove(i)

    bad_words = set()

    for letter, position in word_pos["green"]:
        for word in word_list:
            letter_positions = get_letter_index(letter, word)
            if position not in letter_positions:
                bad_words.add(word)

    for i in bad_words:
        if i in word_list:
            word_list.remove(i)

    bad_words = set()

    return word_list


def main():
    global words
    i = 0
    while True:
        print(figlet_format("Wordle Cheater", font="slant"))
        if i != 0:
            print(words)
        grey = input("Grey letters (no spaces): ")
        yellow = input("Yellow letters (no spaces): ")
        green_count = input("Number of green letters: ")
        if not green_count:
            green_count = 0
        else:
            green_count = int(green_count)
        green_pos = []
        for i in range(green_count):
            letter = input("Letter: ")[0]
            index = int(input("Position (starts from 1): "))
            green_pos.append([letter, index - 1])
        word_pos = {"green": green_pos, "yellow": yellow, "grey": grey}
        new_words = eliminate_words(words, word_pos)
        words = new_words
        print(f"Potential Matches\n{words}")
        input("Press any key to continue... ")
        i += 1
        clear_screen()


if __name__ == "__main__":
    main()
