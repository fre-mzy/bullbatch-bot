import os
import random
import string
import time
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

# --- SETTINGS ---
TOKEN = '8625686428:AAEFpJObFiQzBFVYZ2XQClBQRgAozqe34dE'
MY_LINK = 'https://bullbatch.com/reg/OOxipeeell'

def run_automation():
    # Setup Random Data
    rand = lambda l: ''.join(random.choice(string.ascii_lowercase) for _ in range(l))
    data = {"email": f"{rand(8)}@gmail.com", "fn": rand(5).capitalize(), "ln": rand(6).capitalize(), "pw": rand(10)+"1!"}

    # Cloud Chrome Options
    opts = Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.binary_location = "/opt/render/project/.render/chrome/opt/google/chrome/google-chrome"

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    try:
        driver.get(MY_LINK)
        time.sleep(6)
        # Page 1
        driver.find_element(By.XPATH, "//input[@placeholder='Enter Email']").send_keys(data['email'])
        driver.find_element(By.XPATH, "//input[@placeholder='Enter First Name']").send_keys(data['fn'])
        driver.find_element(By.XPATH, "//input[@placeholder='Enter Last Name']").send_keys(data['ln'])
        driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]").click()
        time.sleep(8)
        # Page 2
        select = Select(driver.find_element(By.TAG_NAME, "select"))
        select.select_by_visible_text("Nigeria")
        driver.find_element(By.XPATH, "//input[@placeholder='Create Password']").send_keys(data['pw'])
        driver.find_element(By.XPATH, "//input[@placeholder='Confirm Password']").send_keys(data['pw'])
        driver.find_element(By.XPATH, "//button[contains(text(), 'Sign Up')]").click()
        time.sleep(5)
        return f"✅ Account Created!\nEmail: {data['email']}\nPass: {data['pw']}"
    except Exception as e:
        return f"❌ Error: {str(e)}"
    finally:
        driver.quit()

async def reg(u: Update, c: ContextTypes.DEFAULT_TYPE):
    await u.message.reply_text("🚀 Launching registration bot...")
    await u.message.reply_text(run_automation())

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("reg", reg))
    app.run_polling()
