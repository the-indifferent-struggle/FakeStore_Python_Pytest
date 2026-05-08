import requests
import pytest
import yaml
import os
from config.conf_url import server_url

#获取当前文件所在的目录
base_dir = os.path.dirname(os.path.abspath(__file__))
#拼接yaml文件的绝对路径
yaml_path = os.path.join(base_dir,"..","testdata","auth_login.yaml")

with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    test_data_list = all_data['data']
    method_test = all_data.get("method_test",[])
    #如果有method_test就返回[{method:"GET",expect_status:404},{method}...],若没有就返回[]空列表

class TestAuth:
    #类中的每个函数就是一个测试方法，所以用method，非类中的测试方法（函数）才用function
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清理测试数据")

    #测试账号密码
    @pytest.mark.parametrize("username,password", test_data_list)
    def test_auth_login(self,username, password):
        url = server_url() + "/auth/login"
        json = {
            "username": username,
            "password": password
        }
        r = requests.post(url=url, json=json, timeout=5)

        if username == "mor_2314" and password == "83r5^_":
            assert r.status_code in [200, 201]
            assert "token" in r.json()
        else:
            assert r.status_code in [400, 401]
            # 若返回数据无message字段时，.get就会返回空字符串，防止程序崩溃

    #测试请求方式
    @pytest.mark.parametrize("method_test", method_test)
    def test_auth_login_method(self,method_test):
        url = server_url() + "/auth/login"
        method = method_test["method"]
        json = {
            "username": "mor_2314",
            "password": "83r5^_"
        }

        r = requests.request(method=method, url=url, json=json, timeout=5)
        assert r.status_code == method_test["expected_status"]

