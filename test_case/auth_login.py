import requests
import pytest
import yaml
from config.conf_url import server_url

with open("../testdata/login.yaml",encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    test_data_list = all_data['data']


@pytest.mark.parametrize("username,password",test_data_list)
def auth_login(username,password):
    url = server_url()+"/auth/login"
    json = {
        "username":username,
        "password":password
    }
    r = requests.post(url=url,json=json,timeout=5)
    print(r.json())
    print(r.status_code)

if __name__ == "__main__":
    auth_login()