import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

def get_github_profile(username):
    user_url = f"https://api.github.com/users/{username}"
    user_res = requests.get(user_url, headers=HEADERS)

    if user_res.status_code == 404:
        return None

    user = user_res.json()

    repos_url = f"https://api.github.com/users/{username}/repos?per_page=100"
    repos_res = requests.get(repos_url, headers=HEADERS)
    repos = repos_res.json()

    total_stars = sum(r["stargazers_count"] for r in repos)

    languages = [r["language"] for r in repos if r["language"]]
    top_language = max(set(languages), key=languages.count) if languages else "None"

    forked = sum(1 for r in repos if r["fork"])
    original = len(repos) - forked

    profile = {
        "name": user.get("name") or username,
        "username": username,
        "bio": user.get("bio") or "No bio",
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "public_repos": user.get("public_repos", 0),
        "total_stars": total_stars,
        "top_language": top_language,
        "forked_repos": forked,
        "original_repos": original,
        "account_created": user.get("created_at", "")[:4],
        "location": user.get("location") or "Unknown",
    }

    return profile