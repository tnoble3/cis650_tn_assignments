import requests

def get_dog(number):
    url = f"https://dogapi.dog/api/v2/facts?limit={number}"
    while url:
        response = requests.get(url)
        data = response.json()
        return data["data"] if "data" in data else []
        

if __name__ == "__main__":
    while True:
        number = input("Please enter the number of dog facts you would wish to hear (1-5), or x to exit")
        
        if number.lower() != "x":
            print("Thanks for using Dog Facts!")
            break
            
            if dog:
                print("\n Dog Breed Information")