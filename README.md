# Product Price Scraper

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)

A Python script that uses Selenium to automatically track the price of a product on Amazon.in. If the price drops below a specified target, the script sends an email notification.

---

## About The Project

This project was built to automate the tedious task of checking a product's price daily. It began as a simple web scraping exercise but evolved into a more robust application to overcome real-world challenges posed by modern websites.

The script successfully handles dynamic content loaded with JavaScript and navigates through anti-scraping measures like interstitial pop-ups. It securely manages user credentials using environment variables, making the code safe to share and showcase.

### Key Features
* ✨ **Automated Browser Control:** Uses Selenium to launch and control a headless Chrome browser.
* 🚀 **Robust Scraping:** Intelligently waits for dynamic content to load and handles pop-up interruptions.
* 💡 **Price Drop Alerts:** Automatically sends an email notification via `smtplib` when the price falls below the target.
* 🔐 **Secure Credential Management:** Loads sensitive data (email, password) from a `.env` file, which is kept private and is not committed to version control.

---

### Technologies Used

* **Python**
* **Selenium** (for browser automation and web scraping)
* **smtplib** (for sending email notifications)
* **python-dotenv** (for managing environment variables)

---

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

* Python 3.9 or higher
* pip (Python package installer)
* Google Chrome

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/](https://github.com/)[YourGitHubUsername]/python-amazon-price-scraper.git
    ```
2.  **Navigate into the project directory:**
    ```bash
    cd python-amazon-price-scraper
    ```
3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Set up your environment variables:**
    Create a file named `.env` in the root of the project directory and add your credentials:
    ```
    SENDER_EMAIL="your_email@gmail.com"
    SENDER_PASSWORD="your_16_digit_app_password"
    RECEIVER_EMAIL="receiver_email@example.com"
    ```

---

## Usage

To start the price checker, update the `URL` and `TARGET_PRICE` variables in the script to match your desired product and price.

Then, run the main script from the terminal:
```bash

python scraper.py

```

The script will launch a headless browser, perform the price check, and print the result. If the price is below the target, it will also send an email alert.

# Roadmap
Future improvements planned for this project:

1. Schedule the script to run automatically at set intervals.

2. Store price history in a CSV file or a SQLite database to track trends over time.

3. Add support for tracking multiple products from a list.

4. Refactor the code into a more object-oriented structure (e.g., a Scraper class).

# License
Distributed under the MIT License. See LICENSE.txt for more information.

# Contact
Ashu Singh - ashusingh4122006@gmail.com

Project Link: https://github.com/ashu-s1ngh/Product-price-scraper-Python-
