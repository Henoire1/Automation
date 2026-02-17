import requests 
from bs4 import BeautifulSoup 
import html5lib

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response = requests.get("https://en.wikipedia.org/wiki/Love", headers=headers)
soup = BeautifulSoup(response.content, 'html5lib')
table_of_content = soup.find("ul", attrs={"id": "mw-panel-toc-list"})
list_item = table_of_content.findAll("div", attrs={"class": "vector-toc-text"})

for i in list_item:
      value = i.text.strip()
      for j in value:
            if j.isnumeric() or j == ".":
                  continue
            else:
                  print(j, end="")
      print()
