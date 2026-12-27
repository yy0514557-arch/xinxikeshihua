# CASE-VSCF-0004｜皖寺图鉴 · 复古像素刺绣题字

- 日期：2026-12-19
- 文档版本：1.1.0；状态：用户确认3:4标题样稿，跨主题稳定性待验证
- 模式：风格提取 → 均衡克隆 `balanced_clone` → 画幅局部编辑
- [VSCF 15系统](../../01-风格克隆系统.md) · [字段词典](../../04-字段参数词典.md) · [SC-0006风格分析](../../风格库/SC-0006-复古像素刺绣字体/解析与迁移.md) · [四版通用提示词](../../风格库/SC-0006-复古像素刺绣字体/风格母版.md)
- 项目关联：[皖寺图鉴 · 字体与排版](../../../99-皖寺图鉴主题信息图形设计/PROJECT-202612-001-皖寺图鉴/03-视觉叙事、编码与线框/视觉编码/03-字体与排版/说明.md)

## 原始参考
[春雨 / SPRING RAIN · 用户提供的参考图](https://i.pinimg.com/736x/48/a7/e2/48a7e2f3ab8510c6977e0e4e711d99ee.jpg)。上传图600×600；可见2023与REPLAYFONTS，来源作者、版权及原始设计文件未核实；仅引用来源，不再发布第三方原图。

## 出图记录
| 记录 | 图像 | 条件与观察 |
|---|---|---|
| SAMPLE-01 | [1:1 方版试作一](样图/01-皖寺图鉴-方版试作一.png) | 1254×1254；两组字斜向错落、细X阵列、寺檐装饰；边框偏重 |
| SAMPLE-02 | [1:1 方版试作二](样图/02-皖寺图鉴-方版试作二.png) | 1254×1254；字群集中、圆角细框、圆弧和屋脊符号；网格较粗；作为下一轮编辑输入 |
| CONFIRM-01 | [3:4 竖版确认稿](样图/03-皖寺图鉴-3比4-确认稿.png) | 1086×1448；基于第二张，延展上下留白及细线外框；用户回复“嗯可以，同步到库里相应的位置” |

![皖寺图鉴3:4用户确认样稿](样图/03-皖寺图鉴-3比4-确认稿.png)

三张图片均为本次ChatGPT图像生成的原始PNG，不是原参考图。生成后端具体版本与种子未记录。确认稿为独立题字海报/字体资产，并不是完整数据型信息图的替代稿。

## 本案锁定关系
1. R06/R16：用规则X形网格和菱形孔构造字形，而不是将纹样随意覆盖在实心字表面。
2. R02：源图目标色值 #646D55、#CCF4EB、#D9FFFF、#7A8B4D；确认版实际底色有轻微明暗变化，不伪称颜色完全一致。
3. R14：准确简体「皖寺图鉴」、英文「ANHUI TEMPLE ATLAS」，主字尖角与曲线收笔；英文为辅助层。
4. R04/R09：本次要求3:4竖版；上下延展负空间、字骨不得拉伸，外围细框保持低对比。
5. R15：以与寺庙相关的抽象屋脊替代原图主题符号。不复制原文字、年份与署名。

## 生成条件与指令记录
- 方版试作1：根据提取规则生成1:1原创字体海报；“皖寺”偏左上、“图鉴”偏右下；X形十字针脚、指定四色、细弧线、辅助英文与少量屋檐轮廓，无模拟数据。
- 方版试作2：独立生成1:1的集中错落两行布局；强化几何字体骨架、菱形镂空，弱化边框，与屋脊意象结合；准确中英文；不添加来源署名。上述两项为当次生成指令摘要。
- 竖版编辑实际指令（英文）：

> Edit this exact attached poster by changing ONLY the canvas aspect ratio to portrait 3:4 (width:height, e.g. 1200×1600). Output a tall vertical image, NOT a square. Extend the olive-green background vertically above and below to achieve the portrait ratio, maintaining the existing central graphic, exact Chinese characters 皖寺图鉴, English ANHUI TEMPLE ATLAS, typeface shapes, cross-stitch lattice, color palette, roof motif, arcs and stars without stretching, warping, cropping, redesigning or adding content. The thin outer custom rounded border should extend to frame the new tall portrait canvas with consistent margins. Preserve original central art at natural proportions, centered within the new portrait canvas. No other changes.

实际输出达到3:4；其余形态大体保留，但图片生成属于重绘，未证明字形、色值和像素逐点不变。用户确认构图效果；最终正式排印仍建议人工校字。

## 提示词和回测
[中文JSON、English JSON、中文简易提示词、自然语言提示词（统一母版 V1.1）](../../风格库/SC-0006-复古像素刺绣字体/风格母版.md)。所有可迁移参数及R01–R17证据集中在[解析与迁移](../../风格库/SC-0006-复古像素刺绣字体/解析与迁移.md)，避免重复记录。

- 单主题生成与3:4带图编辑：通过用户确认。
- 归档母版独立复现、纯文字复现、跨品类稳定性：待验证。
- 现有皖寺图鉴主信息图已独立存在；本次不替换原彩色稿、不改变原数据和图例。
