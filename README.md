# 📘 LEXIVOICE DICTIONARY

### Video Demo URL: https://youtu.be/JvtMjCGp4oc?si=e51SY2e0ZQmUjp5c

## 🧩 Project Description

This is a **Python Command Line Dictionary Application** that helps users find **word meanings, synonyms, antonyms, and pronunciations** easily.  
It uses the **Free Dictionary API** for real-time data and the **edge-tts** library for pronunciation audio.  
The project also saves your searched words in a **history.txt** file so you can revisit them anytime.

---

## 🧠 Features

- 🔍 Search for any English word  
- 📘 Get multiple definitions 
- 🔁 See synonyms and antonyms  
- 🔊 Listen to pronunciation (text-to-speech)  
- 💾 Automatically saves search history  
- 🕘 View all previously searched words  
- 🚫 Handles missing or invalid words gracefully  

---

## 🧱 Project Structure

📦 Dictionary_Project 

┣📜 project.py              # Main Python program 
┣📜 history.txt            # Stores search history
┣📜 test_project.py        # Contains pytest test cases 
┣📜 requirements.txt       # Required dependencies 
┣📜 README.md              # Project documentation

---

## ⚙️ Installation & Setup

1️⃣ Clone the repository to your local machine

2️⃣ Ensure you have python installed 

3️⃣ Install required dependencies

pip install -r requirements.txt

4️⃣ Run the program:
python project.py


---

💡 How to Use
1️⃣ Run the program using the command:
    python project.py

2️⃣ You will be asked to enter a word:
    🔠 Enter a word: happy

3️⃣ The program will display:
    📘 Definition(s)
    🔁 Synonyms
    🚫 Antonyms
    🔊 Pronunciation 

4️⃣ Hear the prounciation(Audio)
if the API gives an audio URL
  : The program downloads the audio
  : pygame mixer plays the sound automatically

you dont't need to press anything -- pronounciation plays instantly

🔔 NOTE: Pronounciation Works only on Desktop VS Code
   ✔️Works on: Your local desktop VS Code
   ❌Does Not work on:GitHub Codespaces,online IDEs, or replit

if you run the project in Codespaces or another cloud platform, the program will still work "without audio",but pronounciation will be skipped.

5️⃣Saves the word into *history.txt*
    After each search, you can:
    Type “yes” to see the history
    You can open it anytime to see the list of words you’ve searched.

6️⃣ Continue or Exit

After each word, the program asks:
Do you want to execute more? (yes/no):

if you type:
yes: Program repeats from the beginning
no: Program displays *Thank you for using my program.... *
Then it exits

---

🧪 Example Output

🔠 Enter a word: beautiful
📘 Definition: pleasing the senses or mind aesthetically.
🔁 Synonyms: lovely, pretty, charming
🚫 Antonyms: ugly, unpleasant
🔊 Pronunciation played!

Do you want to search another word? (yes/no): no

🕘 Search History:
- happy
- bright
- beautiful


---


📜 requirements.txt

requests
edge-tts
playsound
pygame
pytest




🚀 Future Enhancements

🖼️ GUI version using Tkinter
🧠 Spell correction suggestions
🌍 Multi-language support




---

⭐ This project demonstrates API integration, file handling, and text-to-speech in Python CLI applications. ⭐

---

