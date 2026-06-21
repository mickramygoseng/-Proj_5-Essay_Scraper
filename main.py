import pandas as pd
from constants import *
from modules.fetch_snapshots import FetchSnapShotURL
from modules.scraper import ScrapeEssayList

#-------------------#
#INITIALIZING FUNCTION
#-------------------#
fetch_snapshots = input("Fetch snapshots (y/n): ")
scrape = input("Begin Scraping? (y/n): ")

if fetch_snapshots.lower() == "y":
    container = {
        "website" : [],
        "raw_url" : [],
        "timestamp" : []
    }

    for url in TARGET_URLS:
        print(f'Fetching snapshots of {url[1]} from before {TO_DATE} ...')

        FetchSnapShotURL(
            url[0], 
            url[1], 
            TO_DATE, 
            container
        ).record()

        print(f'Done fetching snapshots for {url[1]}')
    
    df = pd.DataFrame(container)
    df.to_csv(SNAPSHOTS_CSV,index=False, encoding='utf-8-sig')

elif fetch_snapshots.lower() == "n":
    print("snapshot fetching skipped")

if scrape.lower() == "y":
    container = {
        "title" : [],
        "url" : [],
        "essay": []
    }

    df_snapshots = pd.read_csv(SNAPSHOTS_CSV)
    for _, row in df_snapshots.iterrows():
        try:
            ScrapeEssayList(
                row["website"],
                row["raw_url"],
                container
            ).run()
        except:
            pass
   

    df = pd.DataFrame(container)
    df.to_csv(ESSAY_LINKS_CSV,index=False, encoding='utf-8-sig')

elif scrape.lower() == "n":
    print("scraping skipped")






