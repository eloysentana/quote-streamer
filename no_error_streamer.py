# def GetQuote():

from selenium import webdriver
from pathlib import Path
from time import sleep
from datetime import datetime
import csv
from colorama import Fore, init

PATH = Path('D:\Python_eloy\moshcourse\prizewinner\Recursos\chromedriver.exe')
option = webdriver.ChromeOptions()
option.add_argument("--incognito")
browser = webdriver.Chrome(PATH, chrome_options=option)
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
    try:
        quote = browser.find_element_by_xpath('//*[@id="anchor-page-1"]/div/div[3]/div[1]/div/div/div/div[1]')
        quote = quote.text
        if quote != prev_quote:
            printing_quote = quote.split('\n')
            display_quote = str(printing_quote[0]+ '\t'+ printing_quote[2]+ '\t'+ str(datetime.now()))
            # file.write(display_quote+'\n')
            if (last_quote-float(printing_quote[0]))>0:
                print(Fore.RED + '-', display_quote)
            if (last_quote-float(printing_quote[0]))<0:
                print(Fore.GREEN + '+', display_quote)
            last_quote = float(printing_quote[0])
    except:
        pass
    prev_quote = quote
# GetQuote()