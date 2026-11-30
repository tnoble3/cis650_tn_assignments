import requests

def get_dog(breed):
    url = "https://dogapi.dog/api/v2"
    while url:
        response = requests.get(url)
        data = response.json()
        
        #The code below searches through the dog breeds and finds the one that matches to the user's inpujt
        for dog in data["data"]: 
            attributes = dog["attributes"]
            if attributes["name"].lower() == breed.lower():
                return attributes
        url = data["links"]["next"]
    return None