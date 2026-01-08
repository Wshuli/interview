# interview
interview
# ChinaMoney Bond Data Crawler & Regex Parser

# 项目简介

本项目为开发工程师技术测试示例，主要包含两个独立但可组合使用的功能模块：

1. 中国货币网（ChinaMoney）债券数据抓取与结构化存储

   从 ChinaMoney 官网公开接口获取债券发行数据
   按指定条件筛选 Treasury Bond（国债）且发行年份为 2023 年的数据
   解析关键字段并保存为标准 CSV 文件

2. 自定义正则信息抽取函数 `reg_search`

   面向金融文本（如募集说明书、债券公告）
   支持配置化字段抽取
   输出结构化结果，便于后续分析或入库

项目代码结构清晰，适合作为金融数据采集、ETL 或 NLP 信息抽取的基础模块。


# 项目结构
.
├── 1.py          # 第一题
├── 2.py     # 自定义正则匹配函数 reg_search
├── requirements.txt    # Python 依赖列表
└── README.md           # 项目说明文档


# 环境要求

Python 3.8 及以上

# 依赖库
requests
pandas

安装方式：

bash
pip install -r requirements.txt


# 一、ChinaMoney 债券数据抓取

# 功能说明

数据来源：中国货币网（ChinaMoney）公开接口
筛选条件：

Bond Type = `Treasury Bond`
Issue Year = `2023`
 解析字段：

  * ISIN
  * Bond Code
  * Issuer
  * Bond Type
  * Issue Date
  * Latest Rating

# 实现思路

* 通过浏览器开发者工具分析网络请求
* 直接请求后台 JSON 接口（避免解析动态 HTML）
* 自动处理分页
* 使用 Pandas 进行数据清洗和 CSV 输出

# 使用方式
bash
python 1.py

运行完成后，将在项目目录下生成：
txt
treasury_bond_2023.csv

该文件为 UTF-8 编码，可直接用 Excel、Pandas、数据库工具导入。

---

# 二、自定义正则匹配函数 `reg_search`

# 功能说明

`reg_search` 用于从非结构化金融文本中提取关键信息，例如：

* 标的证券（股票代码）
* 换股期限（起止日期）

函数设计为字段驱动 + 可扩展正则规则，便于在实际业务中横向扩展。

# 函数定义
python
reg_search(text: str, regex_list: List[Dict[str, str]]) -> List[Dict[str, Any]]

# 参数说明

* `text`：待解析的文本内容
* `regex_list`：字段名与正则规则的映射（本示例中规则内置）

# 返回结果示例
python
[
  {
    "标的证券": "600900.SH",
    "换股期限": ["2023-06-02", "2027-06-01"]
  }
]

# 使用示例
bash
python 2.py
或在代码中直接调用：

python
from regex_parser import reg_search

result = reg_search(text, regex_list)


# 说明
本项目仅使用公开数据，不涉及任何账号或权限绕过行为

