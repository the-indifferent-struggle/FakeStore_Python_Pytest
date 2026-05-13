import requests, pytest, yaml, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "user_add.yaml")
with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    body_test = all_data["body_test"]


class TestUser:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test", method_test)
    def test_user_add_method(self, method_test):
        method = method_test["method"]
        url = server_url() + "/users"
        json = {
            "id": 1,
            "username": "admin",
            "email": "123456",
            "password": "123456"
        }
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.request(method=method, url=url, json=json, headers=headers,timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("body_test", body_test)
    def test_user_add_body(self,body_test):
        url = server_url() + "/users"
        json = body_test["body"]
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.post(url=url, json=json, headers=headers,timeout=10)
        assert r.status_code == body_test["expected_status"]

