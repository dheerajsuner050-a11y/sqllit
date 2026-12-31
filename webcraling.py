from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup 
app = FastAPI()

@app.get("/news")
def get_news():
    url = "https://.com/"
    
    response = requests.get(url)
    
    soup = BeautifulSoup(response.content, "html.parser")
    
    title =[]
    
    for item in soup.find_all("a", class_="article-click topblockNews__sidebarLink"):
        title.append(item.text)
        
    return {
        "news": title[:10]
        
        }
