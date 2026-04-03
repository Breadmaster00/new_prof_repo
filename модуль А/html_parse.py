from bs4 import BeautifulSoup
import pandas as pd
import re
from sqlalchemy import create_engine
import dotenv, os

dotenv.load_dotenv()

host = os.getenv("host")
port = os.getenv("port")
name = os.getenv("name")
user = os.getenv("user")
password = os.getenv("password")

engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{name}")

base_url = "module_a_html/competencies/"
registry = "registry.html"

with open(base_url + registry, encoding='utf-8') as registry_html:
    soup = BeautifulSoup(registry_html, 'html.parser')

links = soup.select("td > a[href]")

comp_id = []
comp_name = []
category = []
reg_lead = []
short_desc = []
events = {}
status = []
comment = []
source_page = []

for link in links:
    card_ref = link.get("href")
    with open(base_url + card_ref, encoding='utf-8') as card:
        card_soup = BeautifulSoup(card, 'html.parser')

    comp_id_text = card_soup.select("main > section:nth-child(1) > div > div:nth-child(1) > dd")[0].getText()
    comp_id.append(comp_id_text)
    comp_name.append(card_soup.select("h1")[0].getText())
    category.append(card_soup.select("main > section:nth-child(1) > div > div:nth-child(2) > dd")[0].getText())
    reg_lead.append(card_soup.select("main > section:nth-child(1) > div > div:nth-child(3) > dd")[0].getText())
    short_desc.append(card_soup.select("main > section:nth-child(2) > section > div > p")[0].getText())
    status.append(card_soup.select("main > section:nth-child(4) > div > div:nth-child(1) > dd")[0].getText())
    comment.append(card_soup.select("main > section:nth-child(4) > div > div:nth-child(2) > dd")[0].getText())
    source_page.append("competency/" + card_ref)

    events_refs = card_soup.select("a.event-ref")
    for event in events_refs:
        event_name = event.getText()
        event_ref = event.get("data-event-page")
        events[event_ref] = comp_id_text

def normilize_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", ' ', text)
    text = re.sub(r"\s+", " ", text)
    return text

competency_df = pd.DataFrame({
        "comp_id": comp_id,
        "comp_name": comp_name,
        "comp_name_norm": [normilize_text(name) for name in comp_name],
        "category": category,
        "reg_lead": reg_lead,
        "reg_lead_norm": [normilize_text(lead) for lead in reg_lead],
        "short_desc": short_desc,
        "status": status,
        "comment": comment,
        "source_page": source_page
    })

comp_event_links_df = pd.DataFrame(events.items(), columns=["source_page", 'comp_id'])

events_df = pd.read_csv("base_tables/base_events.csv")
event_comp_link_df = pd.merge(events_df, comp_event_links_df, "inner", on="source_page")

fact_results_df = pd.read_csv('base_tables/base_fact_results.csv')
fact_results_enriched = pd.merge(fact_results_df, competency_df[["comp_id", "comp_name", "category", "reg_lead", "short_desc", "status", "comment", "source_page"]], "inner", on="comp_id")

event_comp_link_df.to_csv("csv/competency_event_link.csv", index=None)
competency_df.to_csv("csv/compentency.csv", index=None)
fact_results_enriched.to_csv("csv/fact_results_enriched.csv", index=None)

# competency_df.to_sql('stg_competencies', engine, schema="p04", if_exists="append", index=None)
# event_comp_link_df.to_sql('stg_competency_event_link', engine, schema="p04", if_exists='append', index=None)
# fact_results_enriched.to_sql('stg_fact_results_enriched', engine, schema='p04', if_exists="append", index=None)
regions = pd.read_csv("base_tables/base_regions.csv")
regions.to_sql('raw_regions', engine, schema='p04', if_exists="append", index=None)


    