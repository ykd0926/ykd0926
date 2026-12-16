"""杨凯迪（Cody）个人量化研究 | 两个合成教学示例，运行 python replay.py。"""

from dataclasses import dataclass
from math import fsum, isfinite, sqrt
from statistics import fmean
from typing import Optional, Sequence


# 仅用于手算。固定每股 10 元、每手 100 股，不收费用。
START = 10_000
PRICE = 10
LOT = 100


@dataclass(frozen=True)
class Ledger:
    kept: str
    b_shares: int
    cash_before_c: int
    c_shares: int
    cash_after_c: int
    pending: int

    @property
    def day3_cash(self) -> int:
        return self.cash_after_c + self.pending

    @property
    def day3_total(self) -> int:
        return self.day3_cash + self.c_shares * PRICE


def replay(budget: int, *, early: bool) -> Ledger:
    """只切换一个条件，即首日 09:32 能否提前使用 09:34 的甲涨停标记。"""
    if budget < 0:
        raise ValueError("意向金额不能为负")

    # 首日 09:32。两单均有预配且剩余不足 3,000 元时，撤较小的乙。
    a, b = (0 if early else 6_000), 3_000
    drop_b = a > 0 and b > 0 and START - a - b < 3_000
    kept = "甲" if drop_b else "乙"

    # 首日 09:34。甲受阻且不恢复已撤的乙。预配不扣钱，只扣模拟成交款。
    b_shares = 0 if drop_b else b // PRICE
    cash = START - b_shares * PRICE

    # 次日先买丙，再卖出全部乙。示例约定卖款到第三日才可用。
    c_shares = min(budget, cash) // (PRICE * LOT) * LOT
    remaining = cash - c_shares * PRICE
    pending = b_shares * PRICE
    return Ledger(kept, b_shares, cash, c_shares, remaining, pending)


@dataclass(frozen=True)
class Correlation:
    n: int
    r: Optional[float]
    note: str = ""


def pearson(
    x: Sequence[Optional[float]], y: Sequence[Optional[float]]
) -> Correlation:
    """输入须按同一观测顺序对齐。n 是双方都有有效值的配对数。"""
    if len(x) != len(y):
        raise ValueError("序列长度不同，请先按观测位置对齐")
    pairs = [
        (a, b) for a, b in zip(x, y)
        if a is not None and b is not None and isfinite(a) and isfinite(b)
    ]
    n = len(pairs)
    if n < 2:
        return Correlation(n, None, "有效配对不足 2 个")
    xs, ys = zip(*pairs)
    if min(xs) == max(xs) or min(ys) == max(ys):
        return Correlation(n, None, "有一列为常数")
    mx, my = fmean(xs), fmean(ys)
    xx = fsum((a - mx) ** 2 for a in xs)
    yy = fsum((b - my) ** 2 for b in ys)
    xy = fsum((a - mx) * (b - my) for a, b in pairs)
    note = "只有两对，不能据此判断稳定性" if n == 2 else ""
    return Correlation(n, xy / sqrt(xx * yy), note)


def main() -> None:
    print("杨凯迪（Cody）个人量化研究 | 以下数据均为虚构")
    print("\nA246 | 09:34 的涨停标记能否用于 09:32 筛选？")
    print("初始 10,000 元。甲预配 6,000 元，乙预配 3,000 元。")
    print("两单都在且预配后剩余不足 3,000 元就撤乙。提前排除甲时，乙得以保留。")
    print("丙按意向金额和可用现金的较小值买入，每手 100 股，每股 10 元，零费用。")
    for budget in (8_000, 7_000):
        print(f"\n次日丙的意向金额 {budget:,} 元")
        for early in (False, True):
            row = replay(budget, early=early)
            mode = "提前使用" if early else "正确时序"
            fill = f"买乙 {row.b_shares} 股" if row.b_shares else "甲受阻，乙已撤，零成交"
            sale = f"随后卖乙，{row.pending:,} 元待入账" if row.b_shares else "无乙可卖"
            print(f"  {mode} | 09:32 留{row.kept}，09:34 {fill}，可用 {row.cash_before_c:,} 元")
            print(f"    次日买丙 {row.c_shares} 股，余 {row.cash_after_c:,} 元，{sale}")
            print(f"    第三日现金 {row.day3_cash:,} 元，持丙 {row.c_shares} 股，"
                  f"总值 {row.day3_total:,} 元")
    print("7,000 元时两边期末持仓相同，首日保留的订单仍不同。")

    print("\nWorldQuant BRAIN 研究方法示例 | 线性相关为零能证明有新信息吗？")
    x = [-2, -1, 0, 1, 2]
    print(f"X = {x}。n 只统计同一位置上两列都有效的观测。")
    for label, y in [
        ("Y = X^2 - 2", [v * v - 2 for v in x]),
        ("Y = 2X + 1", [2 * v + 1 for v in x]),
        ("常数列", [1] * len(x)),
        ("缺失示例", [None, None, 0, None, None]),
    ]:
        result = pearson(x, y)
        value = "未定义" if result.r is None else f"{result.r:.2f}"
        print(f"  {label} | {y} | n = {result.n}，r = {value} {result.note}".rstrip())
    print("平方例中正负贡献抵消，仍可由 X 精确计算 Y。未定义不能记作零。")
    print("以上仅演示记账与普通皮尔逊相关系数，不代表历史业绩或平台评分。")


if __name__ == "__main__":
    main()
