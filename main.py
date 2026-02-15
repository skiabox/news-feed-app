import requests

query = input("What type of news are you interested in today? ")
api = "9de2f02874da4b2b95900d1a2472e584"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-01-15&sortBy=publishedAt&apiKey={api}"

print(url)

r = requests.get(url)

# get the JSON response as a python object (this time a dictionary, but it may be other things)
data = r.json()

# in this JSON response (dictionary in this case), articles is a list of dictionaries
articles = data["articles"]

# iterate the articles list (article is a dictionary)
# enumerate(articles) returns a tuple of (index, article) for each article in the list
# so we unpack the tuple into index and article variables
for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print("\n*****************************************\n")