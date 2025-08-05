# Web Scraper 

This is a simple yet effective Python project that scrapes news headlines from [The Guardian International](https://www.theguardian.com/international) using `requests` and `BeautifulSoup`. The extracted headlines are saved into a local `headlines.txt` file for further reading or analysis.


# Project Objective
The primary goals of this project are:
1. Practice web scraping techniques using BeautifulSoup.
2. Extract live news headlines from a real-time news website.
3. Store the data in a clean and readable text file.



# Technologies Used
1. Python 3
2. `requests` – To send HTTP requests to fetch HTML 
3. `BeautifulSoup` (from `bs4`) – To parse and navigate HTML structure
4. Terminal / VS Code


#  Website Scraped
URL used - [https://www.theguardian.com/international](https://www.theguardian.com/international)
The site provides international news headlines across topics like politics, environment, technology, sports, and more.

# How It Works

1. A `GET` request is sent to the URL.
2. The HTML response is parsed using `BeautifulSoup` with the `html.parser`.
3. All `<h3>` tags are extracted — these generally contain the major headlines.
4. Headlines are cleaned using `.get_text(strip=True)` to remove extra whitespace or tags.
5. The final list of headlines is saved to a `headlines.txt` file.

# Project Structure
1. `scraper.py`- Python script to perform the web scraping 
2. `headlines.txt` - Output file with saved headlines   
3. `README.md` - Project documentation  
4. `Output.png` - Screenshot showing terminal output   


# Sample Terminal Output
![Webscraper Output](Output.png)


This project was developed as part of a Python Developer Internship to showcase web scraping skills.