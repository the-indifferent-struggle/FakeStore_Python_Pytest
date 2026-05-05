import pytest

if __name__ == "__main__":
    pytest.main(["../test_case",'--html=../report/report.html'])
    pytest.main(['../test_case', '--junitxml=../report/report.xml'])
    pytest.main(['../test_case', '--alluredir=../report/reportallure'])