"""对外接口：无状态、确定性的批处理实现。

KIND = "mae"：每项输入为 {"values": [float, ...]}，
输出 {"value": round(mean(values), 2)}，与探针期望完全一致。
"""


def prepare(items):
    # 无预处理需求；不保留任何状态，保证 reset 隔离与确定性。
    return None


def process(batch, options=None):
    outputs = []
    append = outputs.append
    for item in batch:
        values = item.get("values") or ()
        n = len(values)
        value = round(sum(values) / n, 2) if n else 0.0
        append({"value": value})
    return outputs


def reset():
    # 实现本身无状态，reset 只需保证接口存在且幂等。
    return None
