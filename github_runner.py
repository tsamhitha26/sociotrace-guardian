import requests

def fetch_github_data(username):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "name": data.get("name"),
        "bio": data.get("bio"),
        "location": data.get("location"),
        "company": data.get("company"),
        "followers": data.get("followers"),
        "public_repos": data.get("public_repos"),
        "email": data.get("email")
    }