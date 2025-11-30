import requests
def get_random_joke():
    url="https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)

    if response.status_code == 200:
        joke_data = response.json()
        setup = joke_data.get("setup")
        punchline = joke_data.get("punchline")
        return f"{setup} - {punchline}"
    else:
        return "Failed to retrieve a joke."
    
def main():
    print("Welcome to the Random Joke generator")
    while True:
        user_input = input("Press Enter to get a joke or type 'exit' to quit: ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        joke = get_random_joke()
        print(joke)
if __name__ == "__main__":
    main() 