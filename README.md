\# Python Amazon Stock Checker



This is a simple Python script to monitor the availability of a product on Amazon. If the product comes in stock (or matches a target availability string), the script will send an email notification.



\## 🚀 Features



\* Monitors a specific Amazon product page for stock status.

\* Sends an email notification via Gmail when the product is available.

\* Uses `schedule` to run checks at defined intervals (e.g., every hour).

\* Uses `requests` and `lxml` for web scraping.



\## ⚠️ IMPORTANT WARNINGS



1\.  \*\*Amazon \& Web Scraping\*\*: Amazon actively tries to block scrapers. If you run this script too frequently (e.g., every minute), Amazon will likely block your IP address (you will receive HTTP 503 errors). It is recommended to run this \*\*once per hour\*\* or less.

2\.  \*\*Gmail \& App Passwords\*\*: As of 2022, Google no longer supports "Less Secure Apps". To send emails, you \*\*must\*\* enable 2-Step Verification on your Google Account and then generate a 16-digit \*\*"App Password"\*\*. You will use this App Password in the `main.py` script, not your regular account password.

3\.  \*\*XPath Fragility\*\*: This script relies on finding an HTML element with `id="availability"`. Amazon can (and does) change its website layout. If the script stops working, it is likely because the XPath is outdated and needs to be updated in `main.py`.



\## 📦 Installation



1\.  Clone or download this repository.

2\.  Navigate to the project directory:

&nbsp;   ```bash

&nbsp;   cd /path/to/amazon-stock-checker

&nbsp;   ```

3\.  Install the required Python libraries:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



\## ⚙️ Usage



1\.  Open `main.py` in a text editor.

2\.  Modify the variables in the `--- USER SETTINGS ---` section:

&nbsp;   \* `ASIN`: Set the Amazon ASIN for the product you want to track.

&nbsp;   \* `PRODUCT\_URL`: Make sure the Amazon domain (e.g., `.com`, `.co.uk`, `.com.tr`) is correct for your region.

&nbsp;   \* `IN\_STOCK\_STRINGS`: Modify this list with the exact text Amazon uses when your item is in stock (e.g., "In Stock.", "Only 2 left in stock.").

3\.  Modify the variables in the `--- EMAIL SETTINGS ---` section:

&nbsp;   \* `RECEIVER\_EMAIL\_ID`: The email address that will \*receive\* the notification.

&nbsp;   \* `GMAIL\_USERNAME`: The Gmail address that will \*send\* the notification.

&nbsp;   \* `GMAIL\_PASSWORD`: The 16-digit \*\*App Password\*\* you generated.

4\.  (Optional) Change the check frequency by modifying the `schedule.every(1).hour.do(job)` line.

5\.  Run the script from your terminal:

&nbsp;   ```bash

&nbsp;   python main.py

&nbsp;   ```



The script will now run in the background, checking the product at your specified interval until you stop it (e.g., with `Ctrl+C`).

