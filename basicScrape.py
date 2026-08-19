#basic scrape no storage
import requests 
from bs4 import BeautifulSoup

#the URL of the website you want to scrape
url = "https://quotes.toscrape.com/"

#send a GET request to the website server
response = requests.get(url)

#print the status code of the response  
print("Status Code: ", response.status_code)

#print the first 250 characters of the response content
print(response.text[:250])

#parse html content using BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')

#Find the first <h1> tag in the parsed HTML
heading= soup.find('h1')

#print the tag object
print("Tag Object: ", heading)

#print the text inside the <h1> tag
print("Clean Text: ", heading.text.strip())

#returns a list of all matching tags across the document
quote_blocks = soup.find_all('div', class_='quote')

print(f"Found {len(quote_blocks)} quote blocks on the page.")

#loop through each container individually
for block in quote_blocks:
    #target elements inside this specific container node
    text_element= block.find('span', class_='text')
    author_element= block.find('small', class_='author')
    
    #extract the text content from the elements
    quote_text=text_element.get_text(strip=True)
    author_name=author_element.get_text(strip=True)
    
    #print the extracted information
    print(f"Quote: {quote_text} - Author: {author_name}")