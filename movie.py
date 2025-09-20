
import requests
from bs4 import BeautifulSoup
import pandas as pd
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.chrome.options import Options
import csv

url = "https://www.imdb.com/chart/top"

#setting path and options
service = Service(executable_path="chromedriver.exe") 
options = Options()
options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})

#create a driver and scrape data
driver = webdriver.Chrome(service=service, options=options)
driver.get(url)
time.sleep(10) #wait long enough to load the page
html = driver.page_source
driver.quit()


soup = BeautifulSoup(html, "html.parser")

#store all movie names 
data = soup.find_all("li", class_="ipc-metadata-list-summary-item")
movie_names = [] 
for content in data:
    name = content.h3.text.split(". ", 1)[1]
    movie_names.append(name)

#store all ratings
ratings = soup.find_all("span", class_= "ipc-rating-star--rating")
movie_ratings = []
for content in ratings:
    rating = content.text
    movie_ratings.append(rating)

#store all years using data soup above
movie_years = []
for content in data:
    metadata = content.find("div", class_="cli-title-metadata")
    year = metadata.find("span")
    movie_years.append(year.text)
    

     


movie_data = {  "Movie Name" : movie_names, 
        "Movie Rating": movie_ratings, 
        "Movie Years" : movie_years 
        }


df = pd.DataFrame.from_dict(movie_data, orient='index')
df = df.transpose()
df.to_csv("moviedata.csv", index=False)

    

#gets you a random movie to watch
random_number = random.randrange(249)
print (movie_names[random_number], [movie_ratings[random_number], [movie_years[random_number]]])








