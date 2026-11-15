# FDE Customer Management API

## 1. 项目介绍

这是一个基于 Python、FastAPI 和 SQLite 开发的客户管理 API 项目。

实现客户信息的创建、查询、更新和删除，并使用 pytest 进行自动化测试。

## 2. 技术栈

- Python
- FastAPI
- SQLite
- Pydantic
- Pytest
- HTTPX

## 3. API 接口

| HTTP 方法 | API 路径 | 功能 |
|---|---|---|
| POST | `/customers` | 创建客户 |
| GET | `/customers` | 查询所有客户 |
| GET | `/customers/{customer_id}` | 查询指定客户 |
| PUT | `/customers/{customer_id}` | 更新客户 |
| DELETE | `/customers/{customer_id}` | 删除客户 |

## 4. 安装依赖

```bash
pip install -r requirements.txt
```

## 5. 启动项目

```bash
uvicorn database_test.main:app --reload
```

## 6. API 文档

启动项目后访问：

http://127.0.0.1:8000/docs

## 7. 运行自动化测试

```bash
pytest -v
```

## 8. 测试说明

使用 pytest 和 SQLite 临时数据库进行自动化测试，避免测试数据污染正式数据库。