from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_roast(profile):
    prompt = f"""
    You are a savage but funny roast comedian.
    Roast this GitHub user based on their profile.
    Be funny, witty, and sarcastic. Keep it fun, not mean.
    Write exactly 6 funny roast lines. Use emojis in each line.
    Make jokes about their stats, language choice, follower count etc.

    GitHub Profile Data:
    - Name: {profile['name']}
    - Username: {profile['username']}
    - Bio: {profile['bio']}
    - Followers: {profile['followers']}
    - Following: {profile['following']}
    - Public Repos: {profile['public_repos']}
    - Original Repos: {profile['original_repos']}
    - Forked Repos: {profile['forked_repos']}
    - Total Stars: {profile['total_stars']}
    - Top Language: {profile['top_language']}
    - Member Since: {profile['account_created']}
    - Location: {profile['location']}

    Now roast them mercilessly but funnily!
    """

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=1024
    )

    return response.choices[0].message.content