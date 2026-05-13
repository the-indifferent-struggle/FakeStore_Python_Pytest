import requests, pytest, yaml, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "user_del.yaml")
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
    def test_user_del_method(self,method_test):
        id = 1
        url = server_url() + f"/users/{id}"
        headers = {
            "Content-Type": "application/json"
        }
        method = method_test["method"]
        r = requests.request(method=method, url=url, headers=headers,timeout=10,verify=False) #verify=false表示跳过SSL证书验证
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("id_test", id_test)
    def test_user_del_id(self,id_test):
        id = id_test["id"]
        url = server_url() + f"/users/{id}"
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.delete(url=url, headers=headers,timeout=10,verify=False)
        assert r.status_code == id_test["expected_status"]
