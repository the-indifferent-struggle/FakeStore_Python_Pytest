import requests, pytest, yaml, os
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..", "testdata", "cart_update.yaml")
with open(yaml_path, encoding="utf-8") as f:
    all_data = yaml.safe_load(f)
    method_test = all_data["method_test"]
    body_test = all_data["body_test"]
    id_test = all_data["id_test"]

class TestCart:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("清除测试数据")

    @pytest.mark.parametrize("method_test", method_test)
    def test_cart_update_method(self, method_test, get_token):
        token = get_token
        method = method_test["method"]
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
        id = 1
        url = server_url() + f"/carts/{id}"
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        r = requests.request(url=url,method=method,json=json, headers=headers,timeout=10)
        assert r.status_code == method_test["expected_status"]

    @pytest.mark.parametrize("body_test",body_test)
    def test_cart_update_body(self,body_test,get_token):
        token = get_token
        json = body_test["body"]
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        id = 1
        url = server_url() + f"/carts/{id}"
        r = requests.put(url=url,json=json, headers=headers,timeout=10)
        assert r.status_code == body_test["expected_status"]

    @pytest.mark.parametrize("id_test", id_test)
    def test_cart_update_id(self,id_test,get_token):
        token = get_token
        id = id_test["id"]
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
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
        url = server_url() + f"/carts/{id}"
        r = requests.put(url=url,json=json, headers=headers,timeout=10)
        assert r.status_code == id_test["expected_status"]