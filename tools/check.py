"""Counts the main figures again from the files in data/. Standard library only."""
import csv
from pathlib import Path
from statistics import mean, median

DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(text, found, expected):
    print(f"{'ok ' if found == expected else 'BAD'}  {text}: {found}")
    return found == expected


def main():
    ok = []
    entries = read("demo_vs_backtest_98.csv")
    gaps = [abs(float(r["time_gap_seconds"])) for r in entries]
    ok.append(check("demo entries paired", len(entries), 98))
    ok.append(check("  in the same second", gaps.count(0), 82))
    ok.append(check("  largest time gap, seconds", max(gaps), 7))
    ok.append(check("  median price gap, dollars", round(median(float(r["price_gap_usd_per_oz"]) for r in entries), 2), 0.15))

    deals = read("cpp_vs_mt5_340.csv")
    ok.append(check("C++ and MetaTrader deals paired", len(deals), 340))
    ok.append(check("  in the same second", sum(float(r["time_gap_seconds"]) == 0 for r in deals), 335))
    ok.append(check("  same price", sum(abs(float(r["price_gap_usd_per_oz"])) < 0.005 for r in deals), 334))

    months = read("engine_months.csv")
    engines = "ABCDEFGHIJKL"
    top = [sum(r["best"] == e for r in months) for e in engines]
    winners = [sum(r[e] == "win" for e in engines) for r in months]
    ok.append(check("months with engine results", len(months), 84))
    ok.append(check("  fewest months on top for one engine", min(top), 2))
    ok.append(check("  months in which all twelve won", winners.count(12), 0))
    ok.append(check("  median number of winning engines", median(winners), 5))

    table = read("engine_correlation.csv")
    pairs = [float(table[i][engines[j]]) for i in range(12) for j in range(i + 1, 12)]
    ok.append(check("pairs of engines", len(pairs), 66))
    ok.append(check("  average correlation", round(mean(pairs), 2), 0.09))
    ok.append(check("  highest correlation", round(max(pairs), 2), 0.67))
    ok.append(check("  pairs below 0.5", sum(p < 0.5 for p in pairs), 65))

    single = read("independent_months.csv")
    ok.append(check("single months won", sum(r["system"] == "win" for r in single), 58))
    ok.append(check("single months lost", sum(r["system"] == "loss" for r in single), 26))
    ok.append(check("months in which gold fell", sum(r["gold"] == "down" for r in single), 40))
    ok.append(check("  of these won", sum(r["gold"] == "down" and r["system"] == "win" for r in single), 26))

    windows = read("rolling_windows.csv")
    for length, total, lost in (("12", 144, 1), ("6", 156, 10), ("3", 162, 19)):
        part = [r for r in windows if r["window_months"] == length]
        ok.append(check(f"{length}-month windows", len(part), total))
        ok.append(check("  lost money", sum(r["result"] == "loss" for r in part), lost))

    trades = [float(r["net_usd"]) for r in read("demo_trades.csv")]
    ok.append(check("demo trades", len(trades), 27))
    ok.append(check("  won", sum(t > 0 for t in trades), 17))
    ok.append(check("  net result, dollars", round(sum(trades), 2), 949.48))

    print(f"\n{sum(ok)} of {len(ok)} figures agree")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    raise SystemExit(main())
