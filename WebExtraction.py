import pandas as pd
import requests
from io import StringIO

# Wikipedia URL of The Simpsons episodes
url = "https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_(seasons_1%E2%80%9320)#Season_1_(1989%E2%80%931990)"

# Fetch page with headers to avoid 403
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
response.raise_for_status()  # stop if request failed

# Convert HTML text to file-like object and read tables
simpsons_tables = pd.read_html(StringIO(response.text))

# Example: see how many tables were found
print("Number of tables found:", len(simpsons_tables))

pd.set_option('display.max_columns', None)   # show all columns
pd.set_option('display.width', 200)          # adjust console width
pd.set_option('display.max_colwidth', None)  # don't truncate long strings

print(simpsons_tables[1])