# Stability

[Back to AURUM12](../README.md)

![462 windows: 1 of 144, 10 of 156 and 19 of 162 lost money](../images/windows.png)

**Question.** Did the result depend on one lucky start date?

**What I did.** I ran the system from every month of the history, for 3, 6 and 12 months, with two settings. That makes 462 backtests. Two more cover the whole period.
Then I ran 84 single months, each with a new account.

| | First setting | Second setting |
|---|---:|---:|
| 12-month windows that lost | 1 of 72 | 0 of 72 |
| 6-month windows that lost | 5 of 78 | 5 of 78 |
| 3-month windows that lost | 10 of 81 | 9 of 81 |

| Single months, first setting | Result |
|---|---:|
| Won and lost | 58 and 26 |
| Longest row of losing months | 3 |
| Months in which gold fell | 40, of which 26 were won |

**What I learned.** The result did not hang on one lucky start date: 143 of 144 one-year windows made money. Weak times come in groups. 21 of the 30 losing windows
start in 2021 or 2025, and short windows lose more often than long ones.

## How to read these tables

- **Overlap.** Two neighbouring 12-month windows share eleven months.
- **History.** Engines and settings were chosen on the same years.
- **Engine.** The runs come from my C++ engine. Over seven years it finds 97.9% to 99.7% of MetaTrader's entries.
- **Ticks.** For most of the seven years the ticks inside a minute are generated from minute prices.
- **Counts.** The tables say how often a window lost. Sizes are part of the full reports.
