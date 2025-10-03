# 🍪 Cookie Clicker Bot

A simple Python bot that automates the [Cookie Clicker](https://orteil.dashnet.org/experiments/cookie/) web game using Selenium. This bot continuously clicks the cookie and buys the most expensive affordable upgrades every 5 seconds — all for 5 minutes straight!

> Developed by **Muhammad Hammad Ashraf**, The developer of **coreXmanzoid**

---

## 🧰 Features

- 👆 Automatically clicks the giant cookie.
- 💰 Buys the most expensive affordable upgrade every 5 seconds.
- ⏱️ Runs for a total of 5 minutes.
- 📈 Prints cookies per second (CPS) after completion.

---

## 📸 Screenshot


![Unavailable](./screenshot.png)

---

## 🚀 Getting Started

### Prerequisites

- Python 3.6+
- Google Chrome (latest version recommended)
- [ChromeDriver](https://sites.google.com/chromium.org/driver/) installed and added to system PATH
- Python packages:
  - `selenium`

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/Cookie-Clicker-Bot.git
cd Cookie-Clicker-Bot
```

2. **Install dependencies**

```bash
pip install selenium
```

3. **Run the bot**

```bash
python Cookie_Clicker_Bot.py
```

---

## 🛠 How It Works

- Opens the Cookie Clicker game in Chrome.
- Starts clicking the cookie continuously.
- Every 5 seconds:
  - Scans available items in the store.
  - Buys the **most expensive** upgrade that is not grayed out.
- After 5 minutes:
  - Prints the cookies per second (CPS).
  - Quits the browser.

---

## 🗂 File Structure

```
cookie-clicker-bot/
│
├── main.py    # Main script
└── README.md
```

---

## ⚠️ Notes

- Make sure your **ChromeDriver version** matches your **Chrome browser version**.
- The script uses `driver.quit()` at the end to close the browser. You can remove it if you want to inspect the final game state.

---

## 👤 Developed By

**Muhammad Hammad Ashraf**  
Owner of [coreXmanzoid](https://coreXmanzoid.com)  
Email: coreXmanzoid@gmail.com

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

