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

- Click a button to generate both random dog facts, and display a random dog.
- Generate new photographs without changing the facts.
- Generate new facts without changing the photographs.
- Provide a simple, interactive, and user-friendly interface.

By combining these two API services, PawFacts will provide an enjoyable educational experience that encourages users to discover new and interesting information about dogs.

### Wireframe
![
](image-1.png)
### Steps to Accomplish the Development
The following steps will be taken to develop the PawFacts webpage:

1. Review API Documentation

    Review the documentation for the Dog API and Dog CEO API to understand their endpoints, request parameters, and JSON response structures.

2. Set Up the Development Environment
    
    Create a project folder in Visual Studio Code and install the necessary Python packages, including Flask and Requests.

3. Develop the Backend

    Use the Flask framework to develop the backend of the webpage. Flask will handle user requests, communicate with the API services, and return the retrieved information to the frontend.

4. Integrate the Dog API

    Use the Python Requests library to send HTTP GET requests to the Dog API. Extract the random dog fact from the JSON response so that it can be displayed on the webpage.

5. Integrate the Dog CEO API

    Use the Requests library to send HTTP GET requests to the Dog CEO API. Extract the image URL from the JSON response and use it to display a random dog photograph.

6. Develop the Frontend

    Use HTML and CSS to develop the webpage based on the wireframe created in draw.io. This will include the navigation bar, webpage title, buttons, dog photograph, and fun fact display section.

7. Implement Interactive Buttons

    - Use JavaScript to implement the functionality of the three buttons:

    - Generate a dog fun fact and picture: Retrieves a new fact and photograph from both API services.

    - Generate a new image: Retrieves a new dog photograph without changing the displayed fact.

    - Generate a new fact: Retrieves a new dog fact without changing the displayed photograph.

JavaScript will allow these elements to be updated without refreshing the entire webpage.

8. Implement Error Handling

    Implement error handling to display appropriate messages if either API service is unavailable or fails to return the requested information.

9. Test the Webpage

    Test each button to ensure that the correct API service is called and the appropriate content is updated. Additionally, test the webpage on different screen sizes to ensure that the layout is responsive and user-friendly.

10. Deploy the Webpage

    Once development and testing are completed, deploy the Flask application using a web hosting platform that supports Python applications.

### Libraries, Packages, and Technologies

| Library, Package, or Technology | Purpose |
|---|---|
| Python | Develop the backend of the web application. |
| Flask | Create the web application and handle user requests. |
| Requests | Send HTTP GET requests to both API services. |
| Jinja2 | Render HTML templates and display dynamic content. |
| HTML | Create the structure of the webpage. |
| CSS | Style the webpage according to the wireframe. |
| JavaScript | Implement interactive buttons and dynamically update content. |
| JSON | Exchange and process data retrieved from the API services. |
| Draw.io | Design the webpage wireframe. |
| Git | Maintain version control and store project files and documentation. |