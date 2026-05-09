import requests, yaml, os, pytest
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "prod_update_a_product.yaml")
with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    token_test = all_data["token_test"]
    case_old_test = all_data["case_test_old"]
    case_new_test = all_data["case_test_new"]


class TestProd:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test",method_test)
    def test_prod_update_method(self,method_test,get_token):
        method = method_test["method"]
        id = 1
        url = server_url() + f"/products/{id}"
        token = get_token
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        json = {
            "id": 2,
            "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
            "price": 109.95,
            "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
            "category": "men's clothing",
            "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png"
        }
        r = requests.request(method=method, url=url, headers=headers, json=json, timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("token_test",token_test)
    def test_prod_update_token(self,token_test,get_token):
        id = 1
        url = server_url() + f"/products/{id}"
        if token_test["token"] == "Token":
            token = get_token
        else:
            token = ""
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        json = {
            "id": 2,
            "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
            "price": 109.95,
            "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
            "category": "men's clothing",
            "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png"
        }
        r = requests.put(url=url, headers=headers, json=json, timeout=10)
        assert r.status_code == token_test["expected_status"]

    @pytest.mark.parametrize("case_old_test",case_old_test)
    def test_prod_update_old(self,case_old_test,get_token):
        id = case_old_test["id"]
        expected_response = case_old_test["expected_response"]
        url = server_url() + f"/products/{id}"
        token = get_token
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        json = {
            "id": 2,
            "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
            "price": 109.95,
            "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
            "category": "men's clothing",
            "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png"
        }
        r = requests.put(url=url, headers=headers, json=json, timeout=10)
        assert r.status_code == case_old_test["expected_status"]
        if expected_response is not None:
            if len(r.json) > 0:
                for key in r.json():
                    assert key in expected_response
            else:
                assert r.json() == expected_response
        else:
            pass

    @pytest.mark.parametrize("case_new_test",case_new_test)
    def test_prod_update_new(self,case_new_test,get_token):
        id = 1
        url = server_url() + f"/products/{id}"
        token = get_token
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        json = case_new_test["json"]
        r = requests.put(url=url, headers=headers, json=json, timeout=10)
        assert r.status_code == case_new_test["expected_status"]



