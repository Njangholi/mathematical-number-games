# 🎯 Mathematical Number Games

An interactive **Streamlit-based web app** that explores fascinating mathematical number properties — from Happy and Perfect numbers to Kaprekar, Disarium, Evil, and more.  
Designed as both an educational and analytical tool, it offers a clean, engaging dashboard for users to test and visualize various number properties in real time.

> Developed as part of an advanced personal engineering portfolio — focusing on clean code, algorithmic design, and UI/UX precision.



## 🌐 Live Demo

> You can try the app directly here:  
<a href="https://Number-games-njangholi.streamlit.app/" target="_blank">👉 Live on Streamlit Cloud</a>



## 🌟 Overview
This app allows users to select from a variety of mathematical number properties and test whether a given integer satisfies those properties. The app features a sleek Streamlit interface with glassmorphism design elements, providing an engaging user experience.

## ✨ Features

- 🧮 **12 mathematical number property tests** — including Happy, Kaprekar, Smith, Palindrome numbers and more.  
- ⚡ **Instant results** using optimized Python algorithms.  
- 💎 **Streamlit glassmorphism UI** — modern, interactive, and responsive.  
- 🧠 **Extensive in-app hints & examples** for educational clarity.  
- 🧰 Modular architecture — clean separation between game logic (`games.py`) and UI (`dashboard.py`).  
- ✅ **Fully tested** with Pytest & integrated CI (GitHub Actions).  



## 🖼️ Screenshots
![App Screenshot](images/overview.jpg)

![App Screenshot](images/games.jpg)



## 🧠 Tech Stack

| Layer | Technology |
|-------|-------------|
| Frontend / UI | [Streamlit](https://streamlit.io) |
| Backend Logic | Python 3.10+ |
| Testing | Pytest |
| Linting | Pylint |
| CI / Automation | GitHub Actions |
| Styling | Custom CSS (Glassmorphism + Cyberpunk Neon) |



## ⚙️ Installation

1. Clone the repository:

   [open it on GitHub](https://github.com/Njangholi/mathematical-number-games.git)

2. Navigate to the project directory:

   ```bash
   cd mathematical-number-games
   ```
3. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux use .\venv\Scripts\activate  # On Windows use
    ```
4. Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
## ▶️ Run the App
### Web Interface
Run the Streamlit app:

```bash
streamlit run app.py
```
Then open your web browser and navigate to `http://localhost:8501` to access the app.
### Command Line Interface (CLI)
Run the app using the command line:

```bash
python src/games.py
```
Then you can select a number game and input numbers directly in the terminal to test their properties.

Example:
```bash
$ python src/games.py

🎯 Welcome to Mathematical Number Games!

Select a number type to test:

  1. Happy Number
  2. Perfect Number
  3. Harshad Number
  4. Automorphic Number
  5. Kaprekar Number
  6. Disarium Number
  7. Evil Number
  8. Duck Number
  9. Smith Number
 10. Abundant Number
 11. Deficient Number
 12. Palindrome Number
  0. Exit

Enter the game number (0-12): 1

🎮 You selected: Happy Number

Enter a number to test for 'Happy Number': 19

⏳ Checking...

✅ 19 IS a Happy Number!

Do you want to test another number for this game? (y/n): y
Enter a number to test for 'Happy Number': 2

⏳ Checking...

❌ 2 is NOT a Happy Number.

Do you want to test another number for this game? (y/n): n

Do you want to choose another game? (y/n): n

👋 Thanks for playing! See you next time!
```



## 🧪 Testing
Run the test suite using Pytest:
```bash
python -m pytest -v tests/
```

Requirements for testing are included in `requirements.txt`.


## 🧩 Project Structure
```
mathematical-number-games/
├── src/
│   ├── games.py             # Core app launcher 
│   └── dashboard.py         # Streamlit UI
├── styles/main.css          # Custom styles
├── tests/
│   └── test_games.py        # Tests for games.py
├── .streamlit/config.toml   # Streamlit configuration
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── .github/workflows/ci.yml # CI configuration

```


## 🚀 Future Improvements / Roadmap

| Feature                      | Description                                      | Status           |
| ---------------------------- | ------------------------------------------------ | ---------------- |
| 📊 Advanced visual analytics | Show number relationships & patterns graphically | ⏳ Planned        |
| 🔢 Batch analysis mode       | Allow users to test a range of numbers at once   | ⏳ Planned        |
| 💡 AI explanation layer      | Provide reasoning or proof hints for results     | 🧠 Concept phase |
| 🌐 Multilingual UI           | Add Persian & Portuguese versions                | ⏳ Planned        |
| 🧩 Modular plugin system     | Let users add custom number checks dynamically   | ⚙️ Design phase  |
 


## 🤝 Contributing
Contributions are welcome! Please fork the repository and submit a pull request with your improvements.
## 📞 Contact
For any inquiries or feedback, please reach out to [jangholi83@gmail.com](mailto:jangholi83@gmail.com).

## 👩‍💻 Developed by
**Narges Jangholi**

AI & Computational Neuroscience Engineer | Machine Learning & Applied Math Enthusiast
[GitHub](https://github.com/Njangholi) |
[LinkedIn](https://www.linkedin.com/in/narges-jangholi/)

## 🙏 Acknowledgements
Thanks to the open-source community for the tools and libraries that made this project possible!
> “Mathematics reveals its secrets only to those who approach it with pure love.” – Archimedes
