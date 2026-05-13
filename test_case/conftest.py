import pytest
import requests
from config.conf_url import server_url


@pytest.fixture(scope="class")
def get_token():
    url = server_url() + "/auth/login"
    json = {
        "username":"mor_2314",
        "password":"83r5^_"
    }
    r = requests.post(url=url,json=json)
    token = r.json()["token"]
    return token

