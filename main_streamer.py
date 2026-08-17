# def GetQuote():

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from datetime import datetime
import csv
from colorama import Fore, init

option = webdriver.ChromeOptions()
option.add_argument("--incognito")
browser = webdriver.Chrome(options=option)
browser.get('https://www.tradingview.com/symbols/SPX/')
browser.maximize_window()
# browser.implicitly_wait(3)
prev_quote = 0
last_quote = 0
# with open('data.csv', 'w', encoding='UTF8') as f:
    # writer = csv.writer(f)
init()
# file = open('germanio.txt', 'w')
while True:
    quote = browser.find_element(By.CSS_SELECTOR, 'span.js-symbol-last').text
    if quote and quote != prev_quote:
        price = float(quote.replace(',', ''))
        display_quote = str(quote + '\t' + str(datetime.now()))
        if last_quote and price < last_quote:
            print(Fore.RED + '-', display_quote)
        if last_quote and price > last_quote:
            print(Fore.GREEN + '+', display_quote)
        last_quote = price
        prev_quote = quote
    sleep(1)