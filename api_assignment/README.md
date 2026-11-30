# Dog Fun Facts

## Script Description
This Python script uses the Dog API (https://dogapi.dog) to retrieve and display random fun facts about dogs.

The program prompts the user to enter the number of dog facts they would like to receive, ranging from one to five. Based on the user's input, the script uses the Python `requests` library to send an HTTP GET request to the API. The response is returned in JSON format, and the program extracts and displays each dog fact in an easy to read format.

The script also includes input validation to ensure that the user enters a valid number between one and five. If an invalid number is entered, the program displays an error message and prompts the user to try again.

The program continues to retrieve and display random dog facts until the user enters "x" to exit.

## API Used

- **API Name:** Dog API
- **Website:** https://dogapi.dog
- **Endpoint:** https://dogapi.dog/api/v2/facts
- **API Key Required:** No

## Requirements

- Python 3
- Requests library
- Internet connection

## Task 2: Webpage Proposal

### PawFacts – Interactive Dog Discovery

The proposed webpage, PawFacts, is an interactive educational platform designed for dog lovers interested in learning more about dogs.

The webpage will combine two API services to display random fun facts about dogs alongside randomly generated dog photographs. Users will be able to select the number of dog facts they would like to receive, ranging from one to five. They will also have the option to generate new photographs and facts independently.

The purpose of this webpage is to make learning about dogs more entertaining and engaging by combining educational information with visual content.

### Selected API Services

#### API 1: Dog API

- **Website:** https://dogapi.dog
- **Endpoint:** https://dogapi.dog/api/v2/facts
- **Purpose:** Retrieve random fun facts about dogs.
- **API Key Required:** No

#### API 2: Dog CEO API

- **Website:** https://dog.ceo/dog-api/
- **Endpoint:** https://dog.ceo/api/breeds/image/random
- **Purpose:** Retrieve random photographs of dogs.
- **API Key Required:** No

### Proposed Webpage Features

- Select the number of dog facts to display.
- Generate random dog facts.
- Display random dog photographs.
- Generate new photographs without changing the facts.
- Generate new facts without changing the photographs.
- Provide a simple, interactive, and user-friendly interface.

By combining these two API services, PawFacts will provide an enjoyable educational experience that encourages users to discover new and interesting information about dogs.

### Wireframe
![alt text](image.png)

### Steps to Accomplish the Development
