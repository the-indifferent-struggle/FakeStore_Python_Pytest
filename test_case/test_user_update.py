import requests, pytest, yaml, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "user_update.yaml")
with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    id_test = all_data["id_test"]


class TestUser:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test", method_test)
    def test_user_update_method(self, method_test):
        method = method_test["method"]
        id = 1
        url = server_url() + f"/users/{id}"
        json = {
            "id": 2,
            "username": "5519116",
            "email": "123456",
            "password": "123456"
        }
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.request(method=method,url=url,headers=headers,json=json,timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("id_test", id_test)
    def test_user_update_id(self,id_test):
        id = id_test["id"]
        json = id_test["body"]
        headers = {
            "Content-Type": "application/json"
        }
        url = server_url() + f"/users/{id}"
        r = requests.put(url=url,headers=headers,json=json,timeout=10)
        assert r.status_code == id_test["expected_status"]
