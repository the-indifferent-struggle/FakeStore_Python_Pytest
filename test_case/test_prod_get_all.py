import requests
import pytest
from config.conf_url import server_url
import os
import yaml

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","prod_get_all_products.yaml")

with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data.get("method_test",[])
    body_test = all_data.get("body_test",[])

class TestProd:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清理测试数据")

    #测试请求方式
    @pytest.mark.parametrize("method_test",method_test)
    def test_get_all_products(self,method_test):
        url = server_url() + "/products"
        headers = {
            "Content-Type": "application/json"
        }
        method = method_test["method"]
        r = requests.request(method=method,url=url,headers=headers,timeout=10)

        #如果是get请求
        if method == "GET":
            #判断状态码
            assert r.status_code == 200
            #判断是否包含以下字段
            jsonData = r.json()
            expect_keys = ["id","title","price","description","category","image"]
            assert len(jsonData) > 0 #判断返回的数据不为空
            if len(jsonData) > 0:
                for jsonData_Dict in jsonData:
                    for key in expect_keys:
                        assert key in jsonData_Dict.keys()
        else:
            assert r.status_code == method_test["expected_status"]

    #测试添加不必要的参数
    @pytest.mark.parametrize("body_test",body_test)
    def test_get_all_prod_body(self,body_test):
        url = server_url() + "/products"
        headers = {
            "Content-Type": "application/json"
        }
        key = body_test["param"]
        value = body_test["value"]
        params = {
            "key":key,
            "value":value
        }
        r = requests.get(url=url,headers=headers,params=params,timeout=10)
        assert r.status_code == body_test["expected_status"]




