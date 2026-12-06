"""privy 演示：分片+加噪+诱饵+聚合+审计全流程。"""

from privy import split, add_decoys, Vault, aggregate, audit_report


def main():
    raw = "物质=丙烯酸甲酯, 温度=180, 压力=2.5, 催化剂=对甲苯磺酸"
    print("原始数据:", raw)

    result = split(raw, noise_ratio=0.05)
    print(f"\n分片数: {len(result.shards)}  策略: {result.strategy}")
    for s in result.shards:
        print(f"  shard {s.shard_id} session={s.session_id}")
        print(f"    prompt: {s.prompt!r}")

    # 加诱饵
    shards = add_decoys(result.shards, n_decoys=1)
    print(f"\n加诱饵后分片数: {len(shards)}")

    # 模拟云端返回
    answers = [f"基于 {s.shard_id} 的分析结果" for s in shards]
    vault = Vault(result.vault)
    agg = aggregate(answers, vault, restore=True)
    print(f"\n聚合结果 (置信度={agg.confidence}):")
    print(agg.answer)

    print("\n审计报告:")
    for k, v in audit_report(result).items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()