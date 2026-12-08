[English](README.md) | [中文](README.zh.md)

# privy

> **用云端模型，但别让云端看到你的机密。**
> privy 是单云端隐私分片代理：分片+加噪+诱饵+审计，大幅提高服务商拼凑原文的成本。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/ly13915709988/privy/actions/workflows/ci.yml/badge.svg)](https://github.com/ly13915709988/privy/actions)

---

## 为什么需要它

你要用 GPT-4o / Claude / Codex 做化学工程分析、代码审查、商业决策，
但请求里包含物质名、工艺参数、内部 API、业务术语——你不想让云端服务商看到原文。

现有脱敏工具（PasteGuard / Maskit / cordon）只做 PII 正则脱敏，
对「物质名、参数、业务术语」无能为力，且假装脱敏无副作用。

privy Different approach：**分片+加噪+诱饵**，让服务商拿到的是碎片，拼不出全貌。

---

## 安装与测试

```bash
git clone https://github.com/ly13915709988/privy.git
cd privy
pip install privy-shield
python -m pip install -e .
python -m unittest discover -s tests
```

## 它怎么处理

```
原始数据: 物质=丙烯酸甲酯, 温度=180, 压力=2.5
   ↓ splitter 按维度拆分+加噪
shard 0: 物质=ENT_0_0, 压力=ENT_0_1
shard 1: 温度=202.63, 催化剂=对甲苯磺酸
   ↓ 加诱饵分片 + 独立 session
   ↓ 分发到云端（同一服务商，不同会话）
   ↓ aggregator 聚合 + vault 还原
聚合结果 + 置信区间 + 审计报告
```

**关键**：每个分片只含部分信息且加噪，单点无法还原原文；vault 映射只在本地内存，进程结束即销毁。

---

## 30 秒上手

```python
from privy import split, add_decoys, Vault, aggregate, audit_report

raw = "物质=丙烯酸甲酯, 温度=180, 压力=2.5"
result = split(raw, noise_ratio=0.05)
shards = add_decoys(result.shards, n_decoys=1)

# 分发到云端...（略）
answers = ["云端返回1", "云端返回2", "诱饵返回"]

agg = aggregate(answers, Vault(result.vault))
print(agg.answer, agg.confidence)
print(audit_report(result))
```

---

## 三者分工（judgeguard / privy / local-first）

| 项目 | 定位 | 保证强度 |
|---|---|---|
| **judgeguard** | LLM-as-a-Judge 监理 | 给 judge 做可信度体检 |
| **privy** | 单云端隐私分片代理 | 分片+加噪+诱饵，提高拼凑成本 |
| **local-first** | 本地特征提取 | 云端根本拿不到原文（最强） |

可组合使用；local-first 保证最强，privy 保证弱一些。

## 诚实声明

- **非数学保证**：分片+加噪提高攻击成本，不是密码学保密
- **精度 trade-off**：加噪会损失精度，工具输出置信区间量化
- **关键决策请用原始数据复核**

---

## 企业版

需要私有化部署、自定义脱敏策略、审计日志、SSO？
📧 enterprise@privy.dev

---

## 赞助

如果 privy 帮你降低了泄密风险，请考虑赞助：

| 档位 | 价格 | 回报 |
|---|---|---|
| ☕ 咖啡 | $5/月 | 你的名字进 README 致谢 |
| 🚀 支持者 | $20/月 | 优先 issue 响应 + 你的 logo 上 README |
| 🏢 企业赞助 | $100/月 | 私有化部署咨询 1 小时 + 企业版折扣 |

👉 [Open Collective](https://opencollective.com/li-yong)

---

## License

MIT