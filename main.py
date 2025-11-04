from lxml import html
import requests
from time import sleep
import time
import smtplib
import schedule # type: ignore

#EMAIL SETTING

RECEIVER_EMAIL_ID = "YOUR_RECEIVER_EMAIL@gmail.com"

GMAIL_USERNAME = "YOUR_SENDER_EMAIL@gmail.com" 
GMAIL_PASSWORD = "YOUR_16_DIGIT_APP_PASSWORD" 

ASIN = "B0CSVGHJ5D" 
PRODUCT_URL = f"https://www.amazon.com.tr/Funko-Deluxe-Y%C4%B1ld%C4%B1z-Sava%C5%9Flar%C4%B1-Darkside/dp/{ASIN}"

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

IN_STOCK_STRINGS = [
    'In Stock.',
    'Only 1 left in stock.',
    'Only 2 left in stock.',
    'Only 3 left in stock.',
    'Available from these sellers.'
]


def send_email(product_url, availability_status):
    try:
        s = smtplib.SMTP("smtp.gmail.com", 587)
        s.starttls()

        s.login(GMAIL_USERNAME, GMAIL_PASSWORD)

        subject = f"Amazon Product IN STOCK!"
        body = (
            f"Hello,\n\nThe product you are tracking is now available!\n\n"
            f"Product: {product_url}\n"
            f"Status: {availability_status}\n\n"
            f"Buy it now!"
        )

        msg = f"From: {GMAIL_USERNAME}\nTo: {RECEIVER_EMAIL_ID}\nSubject: {subject}\n\n{body}"

        s.sendmail(GMAIL_USERNAME, RECEIVER_EMAIL_ID, msg.encode("utf-8"))
        print(f"Success: Email notification sent for status: '{availability_status}'")

        s.quit()

    except Exception as e:
        print(f"ERROR: Failed to send email. Error: {e}")

def check_availability(url):

    print(f"Checking: {url}")
    page = None 

    try:
        page = requests.get(url, headers=HEADERS)
        page.raise_for_status()  
    
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Could not reach the page. Error: {e}")
        return False 

    if not page or not page.content:
        print("ERROR: Page object is empty or page content is missing.")
        return False

    try:
        sleep(2)  
        doc = html.fromstring(page.content)

        XPATH_AVAILABILITY = '//div[@id="availability"]//text()'
        raw_availability = doc.xpath(XPATH_AVAILABILITY)
        availability = ''.join(raw_availability).strip() if raw_availability else None

        if not availability:
            XPATH_AVAILABILITY_ALT = '//span[contains(@class, "availability")]//text()'
            raw_availability_alt = doc.xpath(XPATH_AVAILABILITY_ALT)
            availability = ''.join(raw_availability_alt).strip() if raw_availability_alt else None

        print(f"Found Status: {availability}")

        if availability:
            if any(stock_string.lower() in availability.lower() for stock_string in IN_STOCK_STRINGS):
                print(">>> Product IS IN STOCK! Sending notification...")
                send_email(url, availability)
                return True 
            else:
                print(">>> Product is not in stock or status is not targeted.")
        else:
            print(">>> Availability information could not be found (XPath might be outdated).")

    except Exception as e:
        print(f"ERROR: Failed to parse HTML content. Error: {e}")
        
    return False

def job():
    print(f"\n--- Starting New Check ({time.strftime('%Y-%m-%d %H:%M:%S')}) ---")
    check_availability(PRODUCT_URL)


schedule.every(1).hour.do(job)

print("Amazon Stock Checker Script Started.")
print(f"Tracking Product: {PRODUCT_URL}")
print(f"Check Frequency: Every 1 hour.")

job()

while True:
    schedule.run_pending()
    time.sleep(1)