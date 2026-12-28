# 🧩 PuzzleForge: AI Crossword Generator

[![CI](https://github.com/harshith1432/PuzzleForge/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/PuzzleForge/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

PuzzleForge is a modern, full-stack web application that allows users to create custom crossword puzzles effortlessly. With a premium glassmorphism UI and a powerful placement algorithm, it turns any word list into a professional-grade puzzle ready for sharing or printing.

---

## ✨ Features

### 🎨 Premium UI/UX
- **Glassmorphism Design**: Sleek, semi-transparent interface with background blurs and soft shadows.
- **Dark & Light Mode**: Seamless theme switching for comfortable use in any environment.
- **Dynamic Interactions**: Real-time grid rendering with smooth CSS animations.

### 🧩 Intelligent Generation
- **Automated Placement**: Smart algorithm that maximizes intersections and ensures valid crossword structures.
- **Live Preview**: An "empty" grid view by default, perfect for solving.
- **Solution Toggle**: Switch on "Show Answers" to verify your puzzle's layout.
- **Numbered Clues**: Automatic numbering for Across and Down clues.

### 📄 Professional Exports
- **PDF Export**: Generate high-quality, printable PDF documents.
- **PNG Export**: Save your puzzle as an image for easy sharing on social media or documents.
- **Smart Naming**: Downloads are automatically named correctly for easy organization.

---

## 📸 Screenshots

### 🏠 Homepage (Empty State)
The clean, inviting starting point of the application.
![Empty State](assets/empty_state.png)

### 🌑 Dark Mode Puzzle
Premium dark aesthetic with auto-generated grid.
![Dark Mode](assets/dark_mode_puzzle.png)

### ☀️ Light Mode Puzzle
A crisp, high-contrast view for bright environments.
![Light Mode](assets/light_mode_puzzle.png)

### 💡 Solution View
Toggle answers to check your word placements and intersections.
![Solution View](assets/solution_view.png)

---

## 🛠️ Tech Stack

- **Frontend**: 
  - HTML5 & CSS3
  - **TailwindCSS**: For rapid, modern styling.
  - **JavaScript (Vanilla)**: For dynamic DOM manipulation and API interaction.
  - **Lucide Icons**: For sleek, consistent iconography.
- **Backend**: 
  - **Python Flask**: A lightweight and powerful web framework.
  - **Flask-CORS**: For handling cross-origin requests.
- **Libraries**:
  - **ReportLab**: For professional PDF generation.
  - **Pillow (PIL)**: For image processing and PNG export.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/harshith1432/PuzzleForge.git
   cd PuzzleForge
   ```

2. Install dependencies:
   ```bash
   pip install flask flask-cors reportlab pillow
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to:
   `http://localhost:5000`

---

## 🤝 Contributing
Contributions are welcome! If you have ideas for new features or improvements, feel free to open an issue or submit a pull request.

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).

---
Developed with ❤️ by [Harshith](https://github.com/harshith1432)
