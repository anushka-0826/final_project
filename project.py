import requests
import random
import os
import sys

print("⭐ Welcome to LEXIVOICE DICTIONARY")

def main(): 
    try:
        import pygame
        pygame.mixer.init()
    except Exception:
        print("Audio not supported")

    while True:
        word = input("🔠Enter a word: ").lower()
        content = get_api(word)
        if content == 'no':
            print("Thank you for using my program.... ")
            break
        elif content == 'yes':
            continue
        else:
            pass   
              
        get_data(content)
        pronunciation_creation(word)
        word_pronunciate()
        save_words_history(word)
        show_history()

        option = input("Do you want to execute more? (yes/no):")
        if option == "yes":
            continue
        else:
            break

def pronunciation_creation(word):
    try:
        import edge_tts
        VOICE = "en-GB-SoniaNeural"
        OUTPUT_FILE = "test.mp3"
        communicate = edge_tts.Communicate(word, VOICE)
        communicate.save_sync(OUTPUT_FILE)
    except Exception:
        print("edge_tts not available")

def word_pronunciate():
    try:
        from playsound import playsound
        sound = input("Do you want a pronunciation of word? (yes/no): ")
        if sound == "yes":
            playsound('test.mp3')
    except Exception:
        print("Could not play audio")

def get_api(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)

    if response.status_code == 200:    #url runs correctly
        content = response.json()
        return content
    else:
        print("❌ Word not found in dictionary")
        # choice to add a new word
        choice = input("Do you want to re-type a new word? (yes/no) ").lower()
        return choice

def get_data(content):
    all_definitions = []
    for meaning in content[0]['meanings']:
        for definition in meaning['definitions']:
            all_definitions.append(definition['definition'])

    selected_definitions = all_definitions  # or [:5]   # to limit the range (optional)
    for define in random.choices(selected_definitions):
        print("📘 Definitions:", define)

    all_syn = []
    all_ant = []

    synonyms = meaning.get('synonyms', [])  # [:5]
    if synonyms:
        random_synonyms = random.sample(synonyms, min(3, len(synonyms)))  # sample remove duplicates
        all_syn.extend(random_synonyms)
        print("🔁 synonyms:", all_syn)
    else:
        print("🔁synonyms not found")

    antonyms = meaning.get('antonyms', [])  # [:5]
    if antonyms:
        random_antonyms = random.sample(antonyms, min(3, len(antonyms)))
        all_ant.extend(random_antonyms)
        print("🚫 antonyms:", all_ant)
    else:
        print("🚫 antonyms not found")


def save_words_history(word):
    with open("history.txt","a") as f:
        f.write(word + "\n")

def show_history():
    if os.path.exists("history.txt"):
        with open("history.txt","r") as fr:
            words = [w.strip() for w in fr.readlines() if w.strip()]
            unique_words = sorted(set(words))
            if len(unique_words) > 1 :
                history = input("Do you want to see searched words?(yes/no) ").lower()
                if history == "yes":
                    for word in unique_words:
                        print("*",word)
            else:
                ...
    else:
       sys.exit("No file found.")

if __name__ == "__main__":
    main()