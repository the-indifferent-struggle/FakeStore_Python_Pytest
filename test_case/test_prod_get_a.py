from contextlib import nullcontext
from logging import NullHandler

import requests,pytest,yaml,os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","prod_get_a_product.yaml")
with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    case_test = all_data["case_test"]
    method_test = all_data["method_test"] #元素是字典的列表 可迭代

class TestProd:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("test_case",case_test)
    def test_prod_get_case(self,test_case):
        id = test_case["id"]
        expected_response = test_case["expected_response"]
        url = server_url()+f"/products/{id}"
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.get(url=url,headers=headers,timeout=10)
        assert r.status_code == test_case["expected_status"]
        jsonData = r.json()
        assert len(jsonData) > 0
        if r.status_code == 200 and len(jsonData) > 0:
            for key in jsonData:
                assert key in expected_response
        else:
            assert jsonData == expected_response

    @pytest.mark.parametrize("test_method",method_test) #method_test依次将元素（字典）迭代给test_method
    def test_prod_get_method(self,test_method):
        id = 1
        url = server_url()+f"/products/{id}"
        headers = {
            "Content-Type": "application/json"
        }
        method = test_method["method"]
        r = requests.request(method=method,url=url,headers=headers,timeout=10)
        assert r.status_code == test_method["expected_status"]


