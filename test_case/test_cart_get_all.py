import requests,pytest,yaml,os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","cart_get_all.yaml")
with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    params_test = all_data["params_test"]

class TestCart:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test",method_test)
    def test_cart_method(self,method_test,get_token):
        token = get_token
        method = method_test["method"]
        url = server_url() + "/carts"
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        r = requests.request(method=method,url=url,headers=headers,timeout=10)
        assert r.status_code == method_test["expected_status"]
        assert len(r.json()) > 0

    @pytest.mark.parametrize("params_test",params_test)
    def test_cart_params(self,params_test,get_token):
        token = get_token
        param = params_test["param"]
        value = params_test["value"]
        url = server_url() + "/carts"
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        params = {param:value}
        r = requests.get(url=url,headers=headers,params=params,timeout=10)
        if param == "limit":
            assert len(r.json()) == value
        else:
            assert len(r.json()) == 0
        assert r.status_code == params_test["expected_status"]


