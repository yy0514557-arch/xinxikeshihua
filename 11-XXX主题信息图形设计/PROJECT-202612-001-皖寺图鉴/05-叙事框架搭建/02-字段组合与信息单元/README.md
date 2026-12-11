# 字段组合与信息单元
记录每个信息单元由哪些基础字段组成、对应哪个基础数据 ID、传递什么信息、采用什么表达形式。

## 市级参考版信息单元

| 图区 | 字段与计算 | 表达形式 |
|---|---|---|
| 全表概览 | SUM(total_temples)、SUM(through_1664_temples)，以及全表早期组占比 309 ÷ 1335 | 1,335座与23.15%的摘要 |
| 各市收录量 | city_name、total_temples、total_rank | 按总量降序的横向条形，共16市，单位为座 |
| 各市早期组占比 | city_name、through_1664_ratio、through_1664_ratio_rank、through_1664_temples、total_temples | 百分比横向条形，共16市。沿用总量图的行序，便于同一城市横向对照；突出池州并标注分子与分母 |
| 数据来源 | city_code、source_id | 城市记录通过city_code关联基础主表；U01关联阶段03来源登记表 |

两张图各用独立零起点刻度，并分别标「座」和「%」。城市名称只需在共同行首显示一次。
