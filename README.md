# bazi-analysis

八字（四柱/子平术）分析 Claude Code skill。它把命理当作一门有源流的学科来用：先用程序精确排盘（节气定月、真太阳时、大运），再按古籍原理推理。每个判断都要写出原文依据、推理过程和流派分歧。

## 内容

- `SKILL.md`：分析流程，依次是排盘、子平真诠定格与成败救应、滴天髓看中和与源流、穷通宝鉴查调候、三派协调、病药/做功/六亲、岁运应期
- `scripts/paipan.py`：排盘脚本（基于 lunar-python），可选真太阳时校正，离时辰交界太近时会提醒
- `references/foundations.md`：学科史，以及每条基础规则的出处、原理和争议
- `references/study-*.md`：《子平真诠》《滴天髓》《穷通宝鉴》《渊海子平》《三命通会》《神峰通考》的研读笔记，另有盲派、六亲与应期各一份
- `references/cases/`：《滴天髓阐微》513 命例逐例精读（推理链、岁运应验、一字对照）+ 任铁樵推理规则总表 RULES.md
- `scripts/find_cases.py`：按四柱找相似命例、按方法标签查例
- `references/sources/`：古籍原文（公版，含 full/ 下 9 部全文），用于核对引文

## 安装

```bash
git clone https://github.com/Minerva67/bazi-analysis.git ~/.claude/skills/bazi-analysis
pip install lunar-python
```

姊妹 skill：[ziwei-doushu](https://github.com/Minerva67/ziwei-doushu)（紫微斗数排盘与解盘）。
