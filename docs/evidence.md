# The evidence table

[Back to AURUM12](../README.md)

What each number means, where it was measured and where it comes from.

**Sources.** *Data here*: you can count it again from a file in [`data/`](../data). *Result file*: I hold the output file and can show it on a screen-share.
*Project log*: written down when the test was run.

| Number | Exact meaning | Where and when | Source |
|---|---|---|---|
| **27 million+** | Simulated runs of trading rules with different settings: 24.1 million in the largest search for one idea (6.7 million of them unique) and 3.4 million in a test for overfitting | Research phase, own simulators | Project log |
| **14,000+** | Engine versions tested in one discovery search. 3 were profitable in both halves of the data | Research phase | Project log |
| **12 engines** | Separate decision modules, each with its own settings, order ID and risk share | Source code | Private code |
| **98 of 98** | Every checked demo entry has a partner in the backtest: same direction, at most 7 seconds apart. 82 in the same second, 93 with the same volume, median price gap $0.15 per ounce. Entries only | Two demo periods, 12 Nov to 23 Dec 2026 | [Data here](../data/demo_vs_backtest_98.csv) |
| **340 of 340** | Deals of my C++ engine paired with the MetaTrader 5 tester. 335 in the same second, 334 at the same price, largest gap $0.81, closed balance 0.047% apart. Over seven years on generated ticks: final balance within 0.14%, largest gap on the way 12% | 7 Sep to 18 Nov 2026, 27.8 million broker ticks | [Data here](../data/cpp_vs_mt5_340.csv) |
| **1,287 and 0** | Broker replies hidden on purpose, and orders sent twice because of it | Seven-year run in the MetaTrader 5 tester | Result file |
| **16,985** | Deal records of the old and the new release, compared byte by byte: identical | Seven-year tester run | Result file, SHA-256 |
| **160 of 160** | Automated checks: order state 31, storage 15, order matching 17, database 24, log 12, monitor 25, failure alerts 36 | Test programs | Result file |
| **464** | 462 rolling windows of 3, 6 and 12 months, and two runs over the whole period. Neighbouring windows overlap | C++ engine, Nov 2019 to Nov 2026, two settings | [Data here](../data/rolling_windows.csv) (the 462 windows) |
| **84** | Single months, each with a new account. 58 won, 26 lost. Gold fell in 40 of them, 26 of those were won. Same history as used for choosing the settings | C++ engine, Dec 2019 to 18 Nov 2026 | [Data here](../data/independent_months.csv) |
| **0.09** | Average correlation of the monthly results of two engines, 66 pairs | C++ engine, same 84 months, one continuous run | [Data here](../data/engine_correlation.csv) |
| **27** | Closed trades of the current demo account | 7 to 29 Dec 2026 | [Data here](../data/demo_trades.csv) |

**A cross-check of the engine picture.** I repeated the calculation with the deal list of MetaTrader's own tester and an earlier release. The average correlation was 0.11, the highest
pair 0.51, and again every engine was the best of a month at least twice.

## Files

| File | Content |
|---|---|
| `engine_months.csv` | Result of each engine per month: win, loss or flat, and the best engine. Letters are in random order |
| `engine_correlation.csv` | Correlation of monthly results |
| `independent_months.csv` | 84 single months: system won or lost, gold up or down |
| `rolling_windows.csv` | 462 windows: length, setting, start, won or lost |
| `demo_vs_backtest_98.csv` | Time and price gap of 98 entries |
| `cpp_vs_mt5_340.csv` | Time, volume and price gap of 340 deals |
| `demo_trades.csv` | Demo trades with dates, side and net result in dollars |
