<<<<<<< HEAD
# FakeStore_Python_Pytest
基于 Python + Pytest + Requests 的企业级电商接口自动化测试框架，包含持续集成(CI/CD)实践
=======
# 🛒 FakeStore API 自动化测试框架

[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![Pytest](https://img.shields.io/badge/Pytest-Latest-brightgreen)](https://docs.pytest.org/)
[![Requests](https://img.shields.io/badge/Requests-Library-orange)](https://docs.python-requests.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 📝 项目简介

本项目是基于 **Python + Pytest + Requests** 构建的接口自动化测试框架，针对 FakeStore 电商平台的四大核心业务模块（**Auth, Users, Products, Carts**）进行全流程接口测试。

项目采用 **数据驱动（DDT）** 设计模式，实现了测试数据（YAML）与测试逻辑的分离。通过 `conftest.py` 实现了接口间的**动态关联（如 Token 鉴权）**，并封装了一键执行脚本，支持生成 **HTML、XML、Allure** 多种格式的测试报告，为 CI/CD 集成做好了充分准备。

## 🛠️ 技术栈

- **核心语言**: Python 3.x
- **测试框架**: Pytest (参数化 `@pytest.mark.parametrize`、Fixture 夹具管理)
- **接口请求**: Requests (封装通用请求方法)
- **数据驱动**: PyYAML (测试用例与数据分离)
- **测试报告**: Allure + Pytest-HTML + JunitXML
- **工具库**: OS (动态路径处理), JSON (响应解析)

## 📂 项目架构

项目采用分层设计思想，结构清晰，便于维护与扩展：

```text
FakeStore_API/
├── common/             # [预留] 公共方法封装层 (日志、数据库操作等)
├── config/             # 配置层 (conf_url.py: 基础URL、环境配置)
├── log/                # 运行日志存储目录
├── report/             # 测试报告输出目录 (HTML, XML, Allure结果)
├── run_case/           # 执行层
│   └── run_all_case.py # 主入口：运行所有用例并自动生成多格式报告
├── test_case/          # 测试用例层 (业务逻辑脚本)
│   ├── conftest.py     # 核心：Fixture管理 (Token动态关联、登录前置)
│   ├── test_auth.py    # 认证模块测试
│   ├── test_user.py    # 用户模块测试
│   └── ...             # 其他业务模块
├── test_parametrize/   # 参数化辅助模块
├── testdata/           # 数据层 (YAML文件：存储各接口的测试用例数据)
├── pytest.ini          # Pytest 核心配置文件 (用例路径、标记等)
└── .gitignore          # Git 忽略配置
>>>>>>> develop
