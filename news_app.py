from requests import get
api_key = "db8d715631807b1f44418c6a63585a11"
name = input("Enter news which you want to search\n")
url = f"https://gnews.io/api/v4/search?q={name}&lang=en&apikey={api_key}"
response = get(url)
data = response.json()
for i in data['articles']:
    print(f"Headline : {i['title']}")
    print(f"description : {i['description']}")
    print("----------------------------------------------")