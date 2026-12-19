
Project's goal and the Expected Output:
This project is the 1st ever repo of the author. It is only for the test purposes. It does not contain any valuable code. Goal and what you should expect is to see if everything runs smoothly and connected to each other - whithout crushing 

Setup:
    Clone your repo in your device
    Open a new folder for the project
    Place the clone inside the folder
    Create a new Virtual environment in the terminal by: 
        python3 -m venv .venv
    Actvate your virtual environment in the terminal by: 
        source .venv/bin/activate
    Load the dependencies of the project with : 
        pip install -r requirements.txt
    Copy .env.example to .env and fill in the values with your own URL,KEY
        Keys and the Variables in the main.py file represents themselves
            DATABASE_URL = Url from the database of your choice
            API_KEY = API key from the distributer you want
            DEBUG = being the default value for the developer mode to be active
    Run the program in the terminal with the (.venv) active by reading: 
        python main.py

Output 

1. Empty .env (DATABASE_URL= with nothing after it):
    Error: DATABASE_URL is missing or empty. Set it in .env
2. Filled .env:
    DATABASE_URL loaded: True
    API_KEY loaded: True
    Debug mode: True
    This was a test for our 1st GIT repo