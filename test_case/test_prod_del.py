import requests,yaml,os,pytest
from config.conf_url import server_url

base_dir = os.path.dirname(os.path.abspath(__file__))
yaml_path = os.path.join(base_dir, "..","testdata","prod_del_a_product.yaml")
with open(yaml_path,encoding = "utf-8") as f:
    all_data = yaml.safe_load(f)
    case_test = all_data["case_test"]

class TestProd:
    def setup_method(self):
        print("准备测试数据")

    def teardown_method(self):
        print("删除测试数据")

    @pytest.mark.parametrize("case_test",case_test)
    def test_prod_del(self,case_test,get_token):
        token = get_token
        id = case_test["id"]
        url = server_url() + f"/products/{id}"
        headers = {
            "Content-Type": "application/json",
            "token": token
        }
        r = requests.delete(url=url, headers=headers,timeout=10)
        assert r.status_code == case_test["expected_status"]
