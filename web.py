from bs4 import BeautifulSoup
from pandas import DataFrame, Series
import pandas as pd

base_link = "module_a_html/competencies/"
with open(base_link + "registry.html", 'rb') as registry_file:
    soup = BeautifulSoup(registry_file, 'html.parser')
    links = soup.select('td > a')
    
    comp_id = []
    comp_name = []
    category = []
    region_leader = []
    short_description = []
    events = []
    status = []
    comment = []

    for link in links:
        card_link = base_link + str(link.get("href"))
        with open(card_link, 'rb') as card:
            card_soup = BeautifulSoup(card, 'html.parser')

            comp_id.append(card_soup.select("body > div > main > section:nth-child(1) > div > div:nth-child(1) > dd")[0].getText())
            comp_name.append(card_soup.select("h1")[0].getText())
            category.append(card_soup.select("body > div > main > section:nth-child(1) > div > div:nth-child(2) > dd")[0].getText())
            region_leader.append(card_soup.select("body > div > main > section:nth-child(1) > div > div:nth-child(3) > dd")[0].getText())
            short_description.append(card_soup.select("body > div > main > section:nth-child(2) > section > div > p")[0].getText())
            for event in card_soup.select("ul > li > a"):
                events.append(event.get("data-event-page"))
            status.append(card_soup.select("body > div > main > section:nth-child(4) > div > div:nth-child(1) > dd")[0].getText())
            comment.append(card_soup.select("body > div > main > section:nth-child(4) > div > div:nth-child(2) > dd")[0].getText())
            
    df = DataFrame({
        "comp_id": comp_id,
        "comp_name": comp_name,
        "category": category,
        "region_leader": region_leader,
        "short_description": short_description,
        "status": status,
        "comment": comment
    }, index=None)

    for event in events
    
    # df.to_csv("test.csv", index=False)
    # df.to_json("test.json", orient="records", force_ascii=False)


    
    # TODO: разобраться как делать джойны в пандасе
  

    
        
    