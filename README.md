# 高校就业大数据平台（初始版本）

这是一个 Flask 实现的轻量级初始版本，包含岗位数据管理、基础分析和岗位推荐能力。

## 已实现功能

- 学生、企业、岗位、投递记录的数据模型与基础 API。
- 岗位创建时的薪资解析与文本清洗。
- 岗位查询（按城市、关键词筛选）。
- 简历投递接口。
- 推荐接口：基于 TF-IDF + 余弦相似度进行 Top-N 岗位推荐。
- 仪表盘统计接口：岗位总量、有效岗位数、职位分布、城市分布。
- 健康检查接口。

## 运行方式

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

默认数据库使用 SQLite (`employment.db`)。如需切换到 MySQL：

```bash
export DATABASE_URL='mysql+pymysql://user:password@127.0.0.1:3306/employment?charset=utf8mb4'
```

## API 概览

- `POST /api/students`
- `POST /api/companies`
- `POST /api/jobs`
- `GET /api/jobs?city=北京&keyword=开发`
- `POST /api/applications`
- `GET /api/recommendations/<student_id>?top_n=10`
- `GET /api/dashboard`
- `GET /health`

## 测试

```bash
python -m unittest discover -s tests
```
