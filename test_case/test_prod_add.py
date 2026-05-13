import requests, pytest, yaml, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir,"..","testdata","prod_add_product.yaml")

with open(yaml_path,encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["add_test_method"]
    token_test = all_data["add_test_token"]
    case_test = all_data["add_test_case"]


class TestProd:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    #添加数据（字段错误）的测试
    @pytest.mark.parametrize("case_test",case_test)
    def test_case(self,case_test,get_token):
        token = get_token
        url = server_url()+"/products"
        headers = {
            "Content-Type": "application/json",
            "token":token
        }
        if case_test["case_name"] == "正确添加商品":
            json = case_test["json"]
            r=requests.post(url=url,json=json,headers=headers,timeout=10)
            assert r.status_code == case_test["expected_status"]
        else:
            json = case_test["json"]
            r=requests.post(url=url,json=json,headers=headers,timeout=10)
            assert r.status_code == case_test["expected_status"]



    #不同请求方式的测试
    @pytest.mark.parametrize("method_test",method_test)
    def test_add_method(self,method_test,get_token):
        token = get_token
        url = server_url()+"/products"
        headers = {
            "Content-Type": "application/json",
            "token":token
        }
        json = {
            "id": 2,
            "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
            "price": 109.95,
            "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
            "category": "men's clothing",
            "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png"
        }
        method = method_test["method"]
        r = requests.request(url=url,method=method,json=json,headers=headers,timeout=10)
        assert r.status_code == method_test["expected_status"]

    #有无token的测试
    @pytest.mark.parametrize("token_test",token_test)
    def test_add_token(self,token_test,get_token):
        if token_test["token"] == "Token":
            token = get_token
        else:
            token = {}
        url = server_url()+"/products"
        headers = {
            "Content-Type": "application/json",
            "token":token
        }
        json = {
            "id": 2,
            "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
            "price": 109.95,
            "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
            "category": "men's clothing",
            "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png"
        }
        r = requests.post(url=url, json=json, headers=headers, timeout=10)
        assert r.status_code == token_test["expected_status"]
