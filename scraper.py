import requests
from bs4 import BeautifulSoup


# specifying which website we want to extract 
url = "https://www.theguardian.com/international"
 
response = requests.get(url) # send HTTp request to the website 

soup = BeautifulSoup(response.text, "html.parser") # parese the HTML with beautifusoup
headlines = soup.find_all("h3") # find all headlines tags 
print(f"Total <h3> tags found: {len(headlines)}") 

# save headlines to a textfile
with open ("headlines.txt", "w", encoding="utf-8") as file:
    for headline in headlines:
        text = headline.get_text(strip=True)
        if text:
            print(text)
            file.write(text + "\n")

print("Headlines saved successfully in headlines.txt")

