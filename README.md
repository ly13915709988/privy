[English](README.md) | [中文](README.zh.md)

# privy

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
[![CI](https://github.com/ly13915709988/privy/actions/workflows/ci.yml/badge.svg)](https://github.com/ly13915709988/privy/actions)

> **Use cloud models, but don't let the cloud see your secrets.**
> privy is a single-cloud privacy sharding proxy: split + noise + decoy + audit, raising the cost for a provider to reassemble the original text.

---

## Why you need it

You use GPT-4o / Claude / Codex for chemical-engineering analysis, code review, or business decisions,
but your requests contain substance names, process parameters, internal APIs, business terms — you don't want the cloud provider to see the raw text.

Existing redaction tools (PasteGuard / Maskit / cordon) only do PII regex redaction,
which can't handle "substance names, parameters, business terms", and pretend redaction has no side effects.

privy takes a **different approach: split + noise + decoy**, so the provider receives fragments that can't be reassembled into the full picture.

---

## Three-way division of labor (judgeguard / privy / local-first)

| Project | Position | Guarantee strength |
|---|---|---|
| **judgeguard** | LLM-as-a-Judge supervisor | Audit judge trustworthiness |
| **privy** | Single-cloud privacy sharding proxy | Split + noise + decoy, raise reassembly cost |
| **local-first** | Local feature extraction | Cloud never gets raw data at all (strongest) |

Composable; local-first gives the strongest guarantee, privy a weaker one.

---

## How it works

```
Raw data: substance=methyl acrylate, temp=180, pressure=2.5
   ↓ splitter: split by dimension + add noise
shard 0: substance=ENT_0_0, pressure=ENT_0_1
shard 1: temp=202.63, catalyst=p-toluenesulfonic acid
   ↓ add decoy shards + independent sessions
   ↓ dispatch to cloud (same provider, different sessions)
   ↓ aggregator: aggregate + vault restore
Aggregated result + confidence interval + audit report
```

**Key**: each shard carries only partial info plus noise; a single point cannot reconstruct the original; the vault mapping lives only in local memory and is destroyed when the process ends.

---

## 30-second quickstart

```python
from privy import split, add_decoys, Vault, aggregate, audit_report

raw = "substance=methyl acrylate, temp=180, pressure=2.5"
result = split(raw, noise_ratio=0.05)
shards = add_decoys(result.shards, n_decoys=1)

# dispatch to cloud... (omitted)
answers = ["cloud answer 1", "cloud answer 2", "decoy answer"]

agg = aggregate(answers, Vault(result.vault))
print(agg.answer, agg.confidence)
print(audit_report(result))
```

---

## Install & test

```bash
git clone https://github.com/ly13915709988/privy.git
cd privy
pip install privy-shield
python -m pip install -e .
python -m unittest discover -s tests
```

---

## Honest disclaimer

- **Not a mathematical guarantee**: split + noise raise attack cost, not cryptographic secrecy
- **Precision trade-off**: noise loses precision; the tool reports a confidence interval
- **Critical decisions should be re-verified on raw data**

---

## Enterprise

Private deploy, custom redaction policies, audit logs, SSO?
📧 enterprise@privy.dev

---

## Sponsorship

If privy reduced your leak risk, consider sponsoring:

| Tier | Price | Perks |
|---|---|---|
| ☕ Coffee | $5/mo | Your name in README acknowledgements |
| 🚀 Supporter | $20/mo | Priority issue response + your logo on README |
| 🏢 Enterprise sponsor | $100/mo | 1 hour private-deploy consult + enterprise discount |

👉 [Open Collective](https://opencollective.com/li-yong)

---

## License

MIT
