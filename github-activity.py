import urllib.request
import json
from http.client import InvalidURL, error
import sys

def input_username() -> str:
    username: str = input("Enter your username: ")
    return username


def get_url(username: str) -> str:
    return f"https://api.github.com/users/{username}/events"


def fetch_events(username: str):
    request = urllib.request.Request(get_url(username))
    response = urllib.request.urlopen(request)
    events = response.read()
    return json.loads(events)


def display_events(events: dict) -> None:
    num_events: int = len(events)
    print(f"{num_events} events found.")
    for event in events:
        event_type: str = event["type"]
        event_repo: str = event["repo"]["name"]
        event_repo_url: str = event["repo"]["url"]
        event_created_at: str = event["created_at"]
        action: str = event["payload"].get("action", "")

        print(f"----{event_created_at}----")

        print(f"{action} {event_type} in {event_repo}: {event_repo_url}")





def main():
    try:
        username = sys.argv[1]
        events = fetch_events(username)
        display_events(events)
    except error as e:
        print(str(e))


if __name__ == "__main__":
    main()