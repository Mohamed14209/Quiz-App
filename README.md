# 🧠 Quiz App (CLI)

An interactive multi-topic quiz game built with pure Python — pick a topic, pick a difficulty, and test your knowledge across 4 categories.

لعبة كويز تفاعلية: تختار موضوع، تختار مستوى الصعوبة، وتجاوب على 10 أسئلة عشان تعرف رانكك في الآخر.

---

## ✨ Features

- 4 topics to choose from: **Programming**, **Mathematics**, **Animals**, **Anime**
- 3 difficulty levels for each topic: Easy, Medium, Hard
- 10 multiple-choice questions per topic/difficulty combo (each with 4 choices)
- Instant feedback after every answer (Correct / Wrong + the right answer)
- Final score out of 10 with a rank at the end:
  - 10/10 → Expert 🏆
  - 7+ → Advanced 🏆
  - 4+ → Intermediate 🏆
  - 1+ → Beginner 🏆
- Option to exit gracefully if you're not ready to play

## 🚀 How to Run

```bash
git clone https://github.com/Mohamed14209/Quiz-App.git
cd Quiz-App
python "Quiz App.py"
```

## 🎮 Example

```
Enter Your Nema: Mohamed
Hello, Mohamed! Let's start the quiz.
##################################################
Please choose a topic (1-4):
1. Programming
2. Mathematics
3. Animals
4. Anime
5. I'm not ready right now.
Enter your choice (1-5): 4

Please choose a difficulty level (1-3):
1. Easy
2. Medium
3. Hard
Enter your choice (1-3): 3

Q1: Who is the first user of the Death Note shown in the anime?
  a) A) Light Yagami
  b) B) Misa Amane
  c) C) Ryuk
  d) D) Sidoh
Your answer (a/b/c/d): c
Correct!
```

## 🧠 What I Learned

- Structuring a large nested dictionary as a question bank (topic → difficulty → questions)
- Multi-level input validation with nested `while`/`try` loops
- Iterating over dictionaries with `enumerate()` and `.items()`
- Building a scoring system with tiered rank feedback

## 📌 Notes

Part of my beginner Python practice projects — built while going through Phase 1 of my learning roadmap.

---

### 🔗 Connect with me — Sumrayn Code

- GitHub: [Mohamed14209](https://github.com/Mohamed14209)
- LinkedIn: [Mohamed Hesham](https://www.linkedin.com/in/mohamed-hesham-063a3725a)
- Instagram: [@mhf_1420](https://instagram.com/mhf_1420)
- TikTok: [@mohamed.hesham0863](https://www.tiktok.com/@mohamed.hesham0863)
