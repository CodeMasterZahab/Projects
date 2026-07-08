# 🎮 2048 Game in Python

A simple command-line implementation of the classic **2048 Game** built using **Python**. The objective is to combine matching numbered tiles until you create the **2048** tile.

---

## 📌 Features

* 🎲 Random tile generation
* ⬅️➡️⬆️⬇️ Move tiles in all four directions
* 🔄 Automatic tile merging
* 🏆 Win detection (2048 tile)
* ❌ Game Over detection
* 🖥️ Simple terminal-based interface
* 📚 Clean and modular code structure

---

## 📂 Project Structure

```
2048-Game/
│
├── 2048.py          # Main driver program
├── logic.py         # Game logic functions
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

* Python 3.x

Check your Python version:

```bash
python --version
```

---

## ▶️ Run the Game

Clone this repository:

```bash
git clone https://github.com/your-username/2048-Game.git
```

Navigate into the project folder:

```bash
cd 2048-Game
```

Run the game:

```bash
python 2048.py
```

---

## 🎮 Controls

| Key | Action     |
| --- | ---------- |
| W   | Move Up    |
| A   | Move Left  |
| S   | Move Down  |
| D   | Move Right |

---

## 🧠 How the Game Works

* The game starts with a **4×4 grid**.
* Two random tiles are generated at the beginning.
* Every move shifts all tiles in the chosen direction.
* Tiles with the same value merge into one.
* After every valid move, a new tile is generated.
* Reach **2048** to win.
* The game ends when no more valid moves are possible.

---

## 🛠️ Technologies Used

* Python
* Random Module

---

## 📖 Learning Objectives

This project helped in understanding:

* Python functions
* Lists (2D arrays)
* Matrix manipulation
* Game logic implementation
* Conditional statements
* Loops
* Modular programming

---

## 📷 Sample Gameplay

```
[0, 0, 2, 0]
[0, 2, 0, 0]
[0, 0, 0, 0]
[2, 0, 0, 0]

Press the command: D

[0, 0, 0, 2]
[0, 0, 0, 2]
[0, 0, 0, 0]
[0, 0, 0, 2]
```

---

## 🌟 Future Improvements

* Graphical User Interface (Tkinter/Pygame)
* Score tracking
* High score saving
* Undo feature
* Different board sizes
* Sound effects
* Animations

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## 🙌 Acknowledgements

Inspired by the classic **2048** puzzle game and implemented as a Python learning project using standard game mechanics.

⭐ If you found this project helpful, consider giving it a **star** on GitHub!
