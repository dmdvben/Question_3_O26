import os

import requests

# The course API, which has the counts
BASE_URL = "http://165.22.92.178:8080"


def get_bikes(station, week):
    """Gets the daily counts of one counting station in one week from the endpoint /bikes."""
    url = BASE_URL + "/bikes"
    # THE STATION AND THE WEEK MUST BE SENT AS QUERY PARAMETERS
    params = {}
    # THE API WANTS ITS KEY IN THE HEADER authorization. THE KEY IS IN THE FILE .env
    headers = {}
    response = requests.get(url, params=params, headers=headers)
    return response.json()
