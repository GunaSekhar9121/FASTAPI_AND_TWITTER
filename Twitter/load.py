import requests 
import pandas as pd 

def extract():
    HASHTAG='CashAppFriday'
    bearer_token='AAAAAAAAAAAAAAAAAAAAAGJZ4AEAAAAA1YKUymksqxEhaKCD4nEgP%2FvvUvU%3D39HagkfZnbmgTdmTrA4H3SIvGXWAIMQBi2Ck5QNerWRFqTlW4F'
    SEARCH_URL=r'https://api.twitter.com/2/tweets/search/recent'
    headers = {
    'Authorization': f'Bearer {bearer_token}',
    'Content-Type': 'application/json'
    }
    params = {
    'query': HASHTAG,
    'tweet.fields': 'tweet_id,created_at,text,author_id,retweet_count,like_count',
    'max_results': 10
    }
    response = requests.get(SEARCH_URL, headers=headers, params=params)
    return response.json



