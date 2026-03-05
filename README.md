IMDb Top Movies Web Scraper
Project Overview

This project is a Python web scraping script that extracts information from the IMDb Top 250 Movies page. The script collects movie details such as Title, Year, and Rating and stores them in a structured format.

The data is scraped using Python libraries Requests and BeautifulSoup, and can be saved or analyzed using Pandas.

Objective

The goal of this project is to:

Understand the basics of web scraping

Extract structured data from a webpage

Store the extracted data for analysis

Technologies Used

Python

Requests – for sending HTTP requests

BeautifulSoup (bs4) – for parsing HTML

Pandas – for organizing and saving data

VS Code – development environment

Installation

Install the required libraries using pip:

pip install requests
pip install beautifulsoup4
pip install pandas

Key Concepts Learned

HTTP Requests

HTML Parsing

CSS Selectors

Data Extraction

Data Storage with Pandas

Challenges

IMDb sometimes blocks automated requests.

Proper headers must be used to mimic a browser.

Website structure may change, affecting selectors


Conclusion

This project demonstrates how web scraping can be used to collect structured data from websites. It highlights the importance of HTML inspection, CSS selectors, and data processing in Python