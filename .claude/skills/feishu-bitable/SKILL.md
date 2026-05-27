---
name: feishu-bitable
description: >
  飞书多维表格（Feishu Bitable / Lark Base）操作技能。当用户提到"飞书多维表格"、"feishu bitable"、
  "多维表格"、"lark base"、"飞书表格"、"bitable"，或者想要操作/查询/增删改飞书知识库中的表格数据、
  管理表格结构（字段/列）、批量导入导出数据、统计聚合分析表格数据时，必须触发此技能。
  也适用于用户提供 feishu.cn 多维表格链接、app_token、table_id 或想用自然语言操作表格数据的场景。
---

# 飞书多维表格操作技能

通过自然语言操作飞书多维表格（Feishu Bitable）。数据查询、增删改、表结构管理、聚合统计全支持。

## 架构

```
用户自然语言 → Claude（理解意图 + 规划步骤）→ MCP tools → Feishu Bitable API
```

MCP 服务器文件：[scripts/mcp_server.py](scripts/mcp_server.py)

## 前置条件

### 1. 飞书应用凭证（从用户处获取或使用已配置的）

- **App ID** (`FEISHU_APP_ID`): 飞书应用的 app_id
- **App Secret** (`FEISHU_APP_SECRET`): 飞书应用的 app_secret
- **App Token** (`FEISHU_APP_TOKEN`): 多维表格的 app_token（可选，可作为默认值）
- **Table ID** (`FEISHU_TABLE_ID`): 数据表的 table_id（可选，可作为默认值）

如果用户未提供，先询问：
> 需要飞书应用凭证才能操作多维表格。请提供：
> 1. App ID（应用的 app_id）
> 2. App Secret（应用的 app_secret）
> 3. 多维表格链接（feishu.cn 链接，我会解析出 app_token 和 table_id）
>
> 如果还没有应用，去 https://open.feishu.cn 创建一个企业自建应用/个人应用，开通多维表格权限即可。

### 2. 应用权限要求

确保应用在飞书开放平台开通了以下权限：
- `bitable:app` — 多维表格访问
- `bitable:table` — 数据表操作
- `bitable:field` — 字段管理
- `bitable:record` — 记录增删改查
- `wiki:wiki:readonly` — 读取知识库节点（用于从 wiki URL 解析 app_token）

### 3. MCP 配置

在 `.mcp.json` 中配置：

```json
{
  "mcpServers": {
    "feishu-bitable": {
      "command": "uvx",
      "args": ["--with", "mcp", "--with", "requests", "python", "scripts/mcp_server.py"],
      "env": {
        "FEISHU_APP_ID": "<your_app_id>",
        "FEISHU_APP_SECRET": "<your_app_secret>",
        "FEISHU_APP_TOKEN": "<default_app_token>",
        "FEISHU_TABLE_ID": "<default_table_id>"
      }
    }
  }
}
```

如果尚未配置 MCP，先帮用户创建 `.mcp.json`，填入他们的凭证。

## URL 解析

用户经常提供多维表格 URL，解析方式：

- **`feishu.cn/base/{app_token}?table={table_id}&view={view_id}`** → 直接提取 app_token 和 table_id
- **`feishu.cn/wiki/{wiki_token}?table={table_id}&view={view_id}`** → wiki_token 不是 app_token！先用 `resolve_wiki_url` tool 转换

URL 参数中的 `table=` 后的值就是 `table_id`。

## 核心概念

| 概念 | 说明 | 示例 |
|------|------|------|
| app_token | 多维表格应用的唯一标识 | `BUrKwyBibiQpl0kW0qXcXD0WnGd` |
| table_id | 数据表 ID | `tblAQyMSJa0KF37M` |
| field_id | 字段/列 ID | `fldXXXXXXX` |
| record_id | 记录/行 ID | `recXXXXXXX` |
| view_id | 视图 ID | `vewXXXXXXX` |

## 工作流程

### 第一步：理解用户意图

从用户输入中识别：
1. **操作类型**：查询/新增/修改/删除/聚合/结构调整
2. **目标表格**：URL 或 app_token + table_id
3. **涉及字段**：哪些列
4. **条件/筛选**：筛选条件
5. **数据内容**：要写入的值

### 第二步：获取表格上下文

如果是首次操作这个表格（或用户提供的上下文不完整），先获取表格结构：

```
1. 如果是 wiki URL → resolve_wiki_url(wiki_token) 获取 app_token
2. list_fields(app_token, table_id) → 了解有哪些字段、字段类型、字段 ID
3. 有需要时 search_records 取几条样本数据 → 了解数据格式
```

了解字段类型很重要，因为不同字段类型的数据格式不同（日期是毫秒时间戳、选项是名称字符串、人员是 open_id 数组等）。

### 第三步：执行操作

根据意图调用对应的 MCP 工具。见下方工具速查表。

### 第四步：呈现结果

将 API 返回的 JSON 整理为用户友好的格式：
- 数据用 Markdown 表格展示
- 聚合结果用简洁的统计摘要
- 操作成功/失败明确告知

---

## MCP 工具速查

### 表格管理
| 操作 | 工具 | 关键参数 |
|------|------|---------|
| 列出所有表 | `list_tables` | app_token |
| 查看表结构 | `get_table_info` | app_token, table_id |
| 创建新表 | `create_table` | app_token, table_name |
| 删除表 | `delete_table` | app_token, table_id |

### 字段管理
| 操作 | 工具 | 关键参数 |
|------|------|---------|
| 列出所有字段 | `list_fields` | app_token, table_id |
| 添加字段 | `create_field` | app_token, table_id, field_name, field_type, property_json |
| 修改字段 | `update_field` | app_token, table_id, field_id, ... |
| 删除字段 | `delete_field` | app_token, table_id, field_id |

### 记录查询
| 操作 | 工具 | 关键参数 |
|------|------|---------|
| 分页查询 | `search_records` | filter_expr, sort_order, field_names, page_size |
| 全量查询 | `search_records_all` | filter_expr, sort_order, field_names |
| 聚合统计 | `aggregate_records` | filter_expr, group_field, aggregate_json |

### 记录写入
| 操作 | 工具 | 关键参数 |
|------|------|---------|
| 新增记录 | `create_records` | records_json |
| 更新记录 | `update_record` | record_id, fields_json |
| 批量更新 | `batch_update_records` | updates_json |
| 删除记录 | `delete_records` | record_ids_json |

---

## 筛选表达式 (filter_expr)

飞书多维表格使用 `CurrentValue.[field_name]` 语法：

```
-- 等于
CurrentValue.[Status]="Done"

-- 不等于
CurrentValue.[Age]!=30

-- 大于/小于
CurrentValue.[Score]>80
CurrentValue.[Price]<=100

-- 包含
CurrentValue.[Name] contains "张"

-- 空值判断
CurrentValue.[Email] isEmpty
CurrentValue.[Phone] isNotEmpty

-- 组合条件
CurrentValue.[Status]="Active" AND CurrentValue.[Age]>25
(CurrentValue.[A]="X" OR CurrentValue.[A]="Y") AND CurrentValue.[B] contains "Z"
```

## 字段类型对照表

| type | 名称 | property 示例 | 数据格式 |
|------|------|-------------|---------|
| 1 | 文本 | — | 字符串 |
| 2 | 数字 | `{"decimal_places":2}` | 数字 |
| 3 | 单选 | `{"options":[{"name":"A","color":1}]}` | 选项名 |
| 4 | 多选 | `{"options":[{"name":"X"},{"name":"Y"}]}` | 选项名数组 |
| 5 | 日期 | `{"formatter":"yyyy-MM-dd"}` | 毫秒时间戳(数字) |
| 7 | 复选框 | — | true/false |
| 11 | 电话 | — | 字符串 |
| 13 | 超链接 | — | `{"text":"xxx","link":"url"}` |
| 15 | 附件 | — | `[{"file_token":"xxx","name":"a.png"}]` |
| 17 | 地理位置 | — | `{"location":"xxx","pname":"xxx"}` |
| 18 | 单向关联 | — | record_id 数组 |
| 20 | 公式 | `{"expression":"..."}` | 计算结果 |
| 21 | 双向关联 | — | record_id 数组 |
| 23 | 货币 | `{"currency_type":"CNY"}` | 数字 |
| 1001 | 条码 | — | 字符串 |

## 常见场景模板

### 场景1：查看表格概览

```
用户: "看看这个表格里有什么数据" / "帮我看下表的字段" / "分析下这个表格"
```

操作：
1. 如果用户给了 URL，先解析 app_token, table_id
2. `list_fields` → 展示字段列表
3. `search_records(page_size=5)` → 展示样本数据
4. `aggregate_records` → 给出记录总数、主要指标统计

### 场景2：条件查询

```
用户: "查找所有状态为'已完成'的记录" / "筛选金额大于1000的" / "找出包含'测试'的标题"
```

操作：
1. 获取字段列表确认字段名
2. 构建 filter_expr
3. `search_records_all` 获取全部匹配记录
4. 用 Markdown 表格展示结果

### 场景3：新增数据

```
用户: "添加一条新记录" / "把这些数据导入表格"
```

操作：
1. 获取字段列表确认字段名和类型
2. 根据字段类型格式化数据（日期→毫秒时间戳、选项→用选项名）
3. `create_records` 写入
4. 确认返回的 record_id

### 场景4：修改数据

```
用户: "把 XXX 的状态改成已完成" / "给所有评分<60的加上'不合格'标签"
```

操作：
1. `search_records_all` 找到目标记录
2. 确认要修改的记录数，如果太多先让用户确认
3. `update_record` 或 `batch_update_records` 执行修改

### 场景5：数据统计

```
用户: "统计每个状态的记录数" / "按部门汇总销售额" / "求平均分"
```

操作：
1. `aggregate_records` 设置 group_field 和 aggregate_json
2. 用 Markdown 表格或列表展示统计结果

### 场景6：调整表结构

```
用户: "添加一个'备注'列" / "把'价格'字段改成货币类型" / "删除不需要的列"
```

操作：
1. `create_field` / `update_field` / `delete_field` 操作字段
2. 操作前确认，删除前特别提醒

---

## 注意事项

1. **日期格式**：飞书多维表格日期以毫秒时间戳存储。创建/更新记录时，将日期字符串转为毫秒时间戳。
2. **选项字段**：单选/多选的值是选项名称，不是选项 ID。需要先 `list_fields` 获取可用选项列表。
3. **批量操作**：单次 API 最多 500 条记录。数据量大时，分批次写入。
4. **删除操作**：不可逆。执行前让用户确认。
5. **公式字段**：公式字段是只读的（由飞书自动计算），不能手动写入。
6. **关联字段**：写入时需要提供目标记录的 record_id，确保关联的记录已存在。
7. **每次操作前先获取字段列表**：不同表格字段名不同，不要猜测字段名。
