import os
from typing import List

import requests
from dotenv import load_dotenv


TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
API_BASE_URL = "https://oauth.reddit.com"


def load_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def get_access_token(client_id: str, client_secret: str, user_agent: str) -> str:
    response = requests.post(
        TOKEN_URL,
        auth=(client_id, client_secret),
        headers={"User-Agent": user_agent},
        data={"grant_type": "client_credentials"},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()
    token = payload.get("access_token")
    if not token:
        raise RuntimeError("Reddit token response did not include access_token")
    return token


def fetch_new_posts(token: str, user_agent: str, subreddit: str, limit: int = 5) -> List[dict]:
    response = requests.get(
        f"{API_BASE_URL}/r/{subreddit}/new",
        headers={
            "Authorization": f"bearer {token}",
            "User-Agent": user_agent,
        },
        params={
            "limit": limit,
            "raw_json": 1,
        },
        timeout=30,
    )
    response.raise_for_status()
    children = response.json()["data"]["children"]
    return [item["data"] for item in children]


def main() -> None:
    load_dotenv()

    client_id = load_required_env("REDDIT_CLIENT_ID")
    client_secret = load_required_env("REDDIT_CLIENT_SECRET")
    user_agent = load_required_env("REDDIT_USER_AGENT")
    subreddit_names = os.getenv("REDDIT_SUBREDDITS", "python,programming,MachineLearning")
    subreddits = [name.strip() for name in subreddit_names.split(",") if name.strip()]

    token = get_access_token(client_id, client_secret, user_agent)

    for subreddit in subreddits:
        print(f"\n=== r/{subreddit} ===")
        posts = fetch_new_posts(token, user_agent, subreddit)
        for post in posts:
            print(f"- {post['title']}")
            print(f"  https://www.reddit.com{post['permalink']}")


if __name__ == "__main__":
    main()
