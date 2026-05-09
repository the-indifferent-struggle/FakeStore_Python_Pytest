import requests, yaml, pytest, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "cart_add.yaml")
with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    body_test = all_data["body_test"]


class TestCart:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test", method_test)
    def test_cart_add_method(self, method_test, get_token):
        token = get_token
        method = method_test["method"]
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        url = server_url() + "/carts"
        json = {
            "id": 1,
            "userId": 1,
            "products": [
                {
                    "productId": 1,
                    "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
                    "price": 109.95,
                    "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
                    "category": "men's clothing",
                    "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png",
                    "quantity": 3
                }
            ]
        }
        r = requests.request(method=method, url=url, headers=headers, json=json, timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("body_test", body_test)
    def test_cart_add_body(self,body_test,get_token):
        token = get_token
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        url = server_url() + "/carts"
        json = body_test["body"]
        r = requests.post(url=url,headers=headers,json=json,timeout=10)
        assert r.status_code == body_test["expected_status"]