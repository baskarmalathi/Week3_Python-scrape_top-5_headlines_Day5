from bs4 import BeautifulSoup
import requests

URL = "https://www.bbc.com/news"
headers={"User-Agent": "Mozilla/5.0"}

try:
    response = requests.get(URL, headers=headers, timeout=10)
    #print("Status Code:", response.status_code)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.select("h2.IndexCardHeading-styles__CardHeadlineStyled-sc-c7d910a6-3")
    for index, headline in enumerate(headlines[:5], start=1):
        print(f"{index}. {headline.get_text(strip=True)}")
    #print("website fetched successfully")
except requests.exceptions.RequestException as e:
    print("Error in fetching BBC news", e)