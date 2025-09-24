"""
A web scraper using Selenium to track the price of a product on Amazon.in.

This script controls a headless browser to bypass anti-scraping measures,
handles dynamic content, and extracts the product price from the correct element
by first locating a stable parent container.
"""

import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import smtplib

# --- CONFIGURATION ---
URL = "https://www.amazon.in/Apple-iPhone-15-128-GB/dp/B0CHX2F5QT"
TARGET_PRICE = 70000.00

def send_email(product_url, current_price):
    """
    Configures SMTP settings and sends an email notification.
    """
    # NOTE: It's best practice to store credentials securely (e.g., environment variables).
    SENDER_EMAIL = os.getenv("SENDER_EMAIL") # Sender's email
    SENDER_PASSWORD = os.getenv("SENDER_PASSWORD") # Sender's App password
    RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL") # Reciever's email
    
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587

    try:
        subject = "Price Drop Alert!"
        body = f"The price for your tracked product has dropped to ₹{current_price}!\n\nBuy it now: {product_url}"
        message = f"Subject: {subject}\n\n{body}"

        print("Connecting to email server...")
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        print("Successfully logged into email server.")
        
        # The message must be encoded in 'utf-8' to handle special characters like the Rupee symbol (₹).
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.encode('utf-8'))
        print("Email notification sent!")

    except Exception as e:
        print(f"Failed to send email. Error: {e}")
    
    finally:
        # This safety check ensures the connection is only closed if it was successfully opened.
        if 'server' in locals() and server:
            server.quit()

def check_price_selenium():
    """
    Initializes a headless Selenium WebDriver, navigates to the product page,
    handles dynamic elements, and extracts the price.
    """
    # Configure Chrome to run in headless mode with a realistic User-Agent.
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    print("Launching browser in headless mode...")
    driver = webdriver.Chrome(options=options)
    
    try:
        driver.get(URL)
        
        # Use a nested try-except block to handle the optional "Continue shopping" pop-up.
        try:
            continue_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Continue shopping')]"))
            )
            print("Interstitial button found. Clicking it...")
            continue_button.click()
        except Exception:
            print("No interstitial button found, proceeding...")

        # Wait for the main content container ('centerCol') to be visible. This acts as a stable
        # anchor to ensure the page has loaded before searching for the price.
        print("Waiting for main content to load...")
        center_col = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "centerCol"))
        )

        # Search for the price element only within the main content container
        # to avoid finding duplicate, hidden elements elsewhere on the page.
        print("Finding price element within the main column...")
        price_element = center_col.find_element(By.CLASS_NAME, "a-price-whole")
        
        price_text = price_element.text
        price_cleaned = price_text.replace(",", "").strip()
        current_price = float(price_cleaned)
        
        print(f"Current Price: ₹{current_price}")

        if current_price < TARGET_PRICE:
            print(f"SUCCESS: Price is ₹{current_price}, which is below the target of ₹{TARGET_PRICE}!")
            send_email(URL, current_price)
        else:
            print(f"Price is ₹{current_price}, which is still above the target.")

    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Ensure the browser is always closed to free up system resources.
        print("Closing browser.")
        driver.quit()

# Script entry point.
if __name__ == "__main__":
    check_price_selenium()