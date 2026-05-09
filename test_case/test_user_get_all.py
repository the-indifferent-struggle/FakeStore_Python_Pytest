import requests,pytest,yaml,os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","user_get_all.yaml")
with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    params_test = all_data["params_test"]

class TestUser:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test",method_test)
    def test_user_get_method(self,method_test):
        method = method_test["method"]
        url = server_url() + "/users"
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.request(method=method,url=url,headers=headers,timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("params_test",params_test)
    def test_user_get_params(self,params_test):
        url = server_url() + "/users"
        headers = {
            "Content-Type": "application/json"
        }
        param = params_test["params"]
        value = params_test["values"]
        params = {param:value}
        r = requests.get(url=url,headers=headers,params=params,timeout=10)
        assert r.status_code == params_test["expected_status"]