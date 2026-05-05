import requests
import pytest
import yaml
from config.conf_url import server_url

with open("E:/2025Pycharm_item/FakeStore_API/testdata/login.yaml",encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    test_data_list = all_data['data']


@pytest.mark.parametrize("username,password",test_data_list)
def test_auth_login(username,password):
    url = server_url()+"/auth/login"
    json = {
        "username":username,
        "password":password
    }
    r = requests.post(url=url,json=json,timeout=5)
    print(r.json())

    if username == "mor_2314" and password == "83r5^_":
        assert r.status_code in [200,201]
        assert "token" in r.json()
    else:
        assert r.status_code in [400,401]
        #若返回数据无message字段时，.get就会返回空字符串，防止程序崩溃

