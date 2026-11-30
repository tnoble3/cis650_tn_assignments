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