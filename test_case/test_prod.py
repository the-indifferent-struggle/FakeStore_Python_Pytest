import requests
import pytest
from config.conf_url import server_url



class TestProd:
    def setup_class(self):
        print("准备测试数据")

    def teardown_class(self):
        print("清理测试数据")

    def test_get_all_products(self):
        url = server_url() + "/products"
        headers = {
            "Content-Type": "application/json"
        }
        r = requests.get(url=url,headers=headers,timeout=10)
        assert r.status_code in [200,201]

        jsonData = r.json()
        expect_keys = ["id","title","price","description","category","image"]
        assert len(jsonData) > 0
        for jsonData_Dict in jsonData:
            for key in expect_keys:
                assert key in jsonData_Dict.keys() #可以直接jsonData_Dict，默认是键组成的列表，值列表就是jsonData_Dict.values()




