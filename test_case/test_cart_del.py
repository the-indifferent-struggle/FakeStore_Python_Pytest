import requests,pytest,yaml,os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","cart_del.yaml")
with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    id_test = all_data["id_test"]

class TestCart:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test",method_test)
    def test_cart_del_method(self,method_test,get_token):
        token = get_token
        method = method_test["method"]
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        id = 1
        url = server_url() + f"/carts/{id}"
        r = requests.request(url=url,headers=headers,method=method,timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("id_test",id_test)
    def test_cart_del_id(self,id_test,get_token):
        token = get_token
        id = id_test["id"]
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        url = server_url() + f"/carts/{id}"
        r = requests.delete(url=url,headers=headers,timeout=10)
        assert r.status_code == id_test["expected_status"]