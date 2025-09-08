import requests
import json

def main():
    # API endpoint
    url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

    # Your student info
    data = {
        "UCID": "nf244",  
        "first_name": "Nagy",
        "last_name": "Fouad",
        "github_username": "nagysfouad",
        "discord_username": "nigy8156",
        "favorite_cartoon": "Tom and Jerry",
        "favorite_language": "Java",
        "movie_or_game_or_book": "Interstellar",
        "section": "101"
    }

    try:
        # Send POST request
        response = requests.post(url, json=data)

        # Print status + response
        print("Status:", response.status_code)
        print("Response:", response.text)

        # Handle error
        if response.status_code != 200:
            print("Error: Request failed")
        else:
            print("Successfully submitted student info!")

    except Exception as e:
        print("An error occurred:", str(e))


if __name__ == "__main__":
    main()
