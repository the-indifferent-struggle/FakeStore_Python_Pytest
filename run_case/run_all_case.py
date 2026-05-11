import pytest

if __name__ == "__main__":
    pytest.main(["../test_case",'--html=../report/report.html','--junitxml=../report/report.xml','--alluredir=../report/reportallure'])
