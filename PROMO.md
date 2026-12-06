# privy 推广文案

## 1. Hacker News

**Title:** Show HN: Privy – Privacy sharding proxy for single-cloud LLM calls

**Body:**
```
You want to use GPT-4o/Claude for chemical engineering analysis, code review, or business decisions, but your prompts contain substance names, process parameters, internal APIs — you don't want the cloud provider to see the raw data.

Existing redaction tools (PasteGuard, Maskit, cordon) only do PII regex. They can't handle domain entities like substance names or process parameters, and they pretend redaction has no side effects.

privy takes a different approach: split + noise + decoy + audit. Each shard contains only partial, noised data. The provider gets fragments it can't reassemble. A local vault (in-memory only) restores the response.

Honest: this is not cryptographic guarantee — it raises the cost of reassembly. Noise trades accuracy for privacy, and the tool outputs confidence intervals.

Repo: https://github.com/ly13915709988/privy
```

## 2. Reddit r/LocalLLaMA

**Title:** Privy: open-source privacy sharding proxy for single-cloud LLM calls

**Body:**
```
TL;DR: privy splits your prompt into noised shards + decoys, sends them via separate sessions to the same cloud provider, then aggregates locally with confidence intervals. The provider can't reassemble the original.

- Split by dimension (substance/param/term)
- Gaussian noise on numeric params
- Decoy shards to confuse reassembly
- Local in-memory vault (destroyed on exit)
- Audit report: what was redacted, confidence level

Honest: not cryptographic. Raises reassembly cost. Noise trades accuracy.

Repo: https://github.com/ly13915709988/privy
```

## 3. 掘金（中文）

**标题：** 用云端模型但不想泄露机密？privy 分片代理方案

**正文：**
```
你要用 GPT-4o 做化学工程分析，但不想让云端看到物质名和工艺参数。
现有脱敏工具只做 PII 正则，对领域实体无能为力。

privy 思路：分片+加噪+诱饵+审计。
每个分片只含部分加噪数据，服务商拼不出全貌。
本地 vault 只在内存，进程结束即销毁。
诚实标注：非数学保证，精度有 trade-off，输出置信区间。

https://github.com/ly13915709988/privy
```

## 4. V2EX

**标题：** privy — 单云端隐私分片代理

**正文：**
```
单云端下无法数学保密，但 privy 用分片+加噪+诱饵大幅提高拼凑成本。
消费级硬件可用，诚实标注精度 trade-off。
https://github.com/ly13915709988/privy
```

## 5. Twitter/X

```
1/ You want cloud LLMs but don't want them to see your secrets.

privy splits your prompt into noised shards + decoys, sends via separate sessions, aggregates locally.

The provider gets fragments. It can't reassemble.

2/ Honest: not cryptographic. Raises reassembly cost. Noise trades accuracy → confidence intervals.

3/ Open source, MIT, consumer hardware friendly.

https://github.com/ly13915709988/privy
```