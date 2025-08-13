import os
import tweepy
import requests

from dotenv import load_dotenv

load_dotenv()


def scrape_user_tweets(username, num_tweets=5, mock: bool = False):
    """
    Scrapes a Twitter user's orginal tweets and returns the list of dictionaries.
    Each dictionaries containing time posted(relative to now), text, and url.
    """

    tweet_list = []

    # No Global API Request because of PAYMENT issue😉
    if mock:
        EDEN_TWITTER_GIST = "https://gist.githubusercontent.com/emarco177/827323bb599553d0f0e662da07b9ff68/raw/57bf38cf8acce0c87e060f9bb51f6ab72098fbd6/eden-marco-twitter.json"
        tweets = requests.get(EDEN_TWITTER_GIST, timeout=5).json()

        for tweet in tweets:
            tweet_dict = {}
            tweet_dict["text"] = tweet["text"]
            tweet_dict["url"] = f"https://x.com/{username}/status/{tweet['id']}"

            tweet_list.append(tweet_dict)

    return tweet_list


if __name__ == "__main__":

    tweets = scrape_user_tweets(username="EdenEmarco177", mock=True)
    print(tweets)
