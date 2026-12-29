![AURUM12. 12 engines, one architecture, evidence behind every claim](cover.jpg)

# AURUM12

**A multi-engine trading system for gold, built for MetaTrader 5.**

![More than 27 million simulated runs, more than 14,000 engine versions in one search, 12 engines today](images/search.png)

**Most ideas died on the way here.** One search alone tested more than 14,000 engine versions, and only 3 of them made money in both halves of history.
The twelve engines of AURUM12 come out of several such searches, with more than 27 million simulated runs in total.
What survived had to face the tests on this page.

Twelve engines read the same gold market. One risk layer sizes their trades. One gateway talks to the broker. A separate program checks
what the broker really did.

This page shows how the system is built and how it was tested. It runs around the clock on a **demo** account.
The strategy code and the trading rules are private.

![Eight results at a glance](images/evidence.png)

Every number has a definition, a test environment and a source: **[the evidence table](docs/evidence.md)**.

**On this page:** [Architecture](#architecture) · [Why twelve engines](#why-twelve-engines) · [Demo against backtest](#demo-against-backtest) ·
[When things go wrong](#when-things-go-wrong) · [Stability](#stability) · [Demo record](#demo-record) · [What I rejected](#what-i-rejected) · [Scope](#scope)

## Architecture

![From market data through twelve engines, shared risk and one order gateway to the broker, with saved state, a position guard, a log and a separate monitor](images/architecture.svg)

Three decisions shape everything else:

- **Engines never talk to the broker.** They ask for a trade. The risk layer and the gateway decide if and how it is sent.
- **The broker's records are the truth.** A crash can wipe the program's memory. The broker keeps its own history, so the program rebuilds itself from that.
- **The checker is a separate program.** [ExecMonitor](https://github.com/mehran-hashemi-quant/exec-monitor) only reads. If it stops, trading goes on.

## Why twelve engines

![Best engine of each month: every engine is on top at least twice in 84 months](images/engines.png)

Twelve engines are only useful if they do not all win and lose together. So I measured it.

| Monthly results of the twelve engines, 66 pairs | Result |
|---|---:|
| Average correlation between two engines | **0.09** |
| Pairs below 0.5 | **65 of 66** |
| Highest pair | 0.67 |
| Engines that made money in a typical month | 5 of 12 |

They take turns. That is the reason to run twelve and not one.

## Demo against backtest

![98 of 98 demo entries found in the backtest, 82 in the same second](images/timing.png)

A backtest is only useful if the running program does the same thing. All 98 entries of two demo periods were found in the backtest of the same days:
same direction, at most 7 seconds apart. So the running program opens the trades that the backtest opens.

**A second engine, in C++.** One seven-year test in MetaTrader takes long, so I rebuilt its tester in C++. On ten weeks of broker ticks, **340 of 340** deals
matched, 335 of them in the same second. Over seven years the two versions end within 0.14% of each other. The C++ engine
compares hundreds of settings, and MetaTrader has the last word. [Full note](https://github.com/mehran-hashemi-quant/gold-research-notes/blob/main/notes/09-cpp-engine.md)

## When things go wrong

![Send, silence, search, then adopt the order or keep watching](images/lost_reply.svg)

| What happens | What the program must do | Result |
|---|---|---|
| The broker executes, but the answer is lost | Find the order, do not send it twice | 1,287 of 1,287 found, 0 duplicates |
| The program restarts while an answer is missing | Remember the open question and carry on | 38 of 38 restored |
| An order stays invisible for a while | Keep watching and adopt it | 38 of 38 found |
| The program crashes with an open position | Rebuild its data from the broker's history | 37 of 37 crashes passed |
| A new release changes something by accident | Show it before release | 16,985 deal records, byte for byte identical |

These faults were **planted in simulations**. More cases, with the scope and source of each result: **[failure tests](docs/failure-tests.md)**.
Try the idea yourself: [lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab) is open code.

## Stability

![84 separate months: 58 won, 26 lost](images/months.png)

One long backtest can hide bad periods. So I cut history into pieces: 84 single months, and 462 windows of 3, 6 and 12 months with two settings.

| Length of the window | Windows that lost money |
|---|---:|
| 12 months | 1 of 144 |
| 6 months | 10 of 156 |
| 3 months | 19 of 162 |

[All windows, and how to read them](docs/stability.md)

## Demo record

![All 27 demo trades from 7 to 29 December 2026](images/demo.png)

Every closed trade of the current demo account, winners and losers: [demo_trades.csv](data/demo_trades.csv).
It is the second account; the first one expired, and its entries are part of the 98 above. One risk setting was changed on 27 December.
The program keeps running and the record grows every week.

## What I rejected

Good-looking ideas that did not make it into the system:

| Idea | Result | Decision |
|---|---|---|
| 32 rules for smarter position size, stops and profit protection | 0 of 32 reached the bar I had set before the test | Rejected |
| 250,000 ways to divide the risk between the engines | Best 1% of the first period: score 7.26 in the second. Equal weights: 7.17 | Weights not changed |
| A release with extra market-hours checks | 69 entries fewer, no better quality | Not released |

More rejected ideas: [gold-research-notes](https://github.com/mehran-hashemi-quant/gold-research-notes), 72 studies and checks.

## Scope

- **Account:** demo. Market: gold.
- **Backtests:** December 2019 to November 2026, the same history on which the engines and settings were chosen.
- **Fault tests:** planted in simulations, plus one real restart on the demo account.
- **Seven-year return and largest loss:** not on this page. I show them in an interview, together with the full reports.

## What it took to build

| Skill | One real example |
|---|---|
| MQL5 | An order gateway that treats silence as "unknown" and survives restarts |
| C++ | A tester rebuilt from zero, matched deal by deal with MetaTrader |
| Python and statistics | 72 documented studies and checks, with the rejected ideas on record |
| Testing | 160 automated checks and planted faults before a release |
| Execution analysis | A monitor that compares every request with the broker's record |

## The other repositories

| Repository | Question |
|---|---|
| [exec-monitor](https://github.com/mehran-hashemi-quant/exec-monitor) | Your program says "filled". What did the broker really do? |
| [lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab) | You send an order and get no answer. Now what? |
| [gold-order-flow](https://github.com/mehran-hashemi-quant/gold-order-flow) | Who moved the price, buyers or sellers? |
| [backtest-luck-test](https://github.com/mehran-hashemi-quant/backtest-luck-test) | Is a good backtest real, or luck? |
| [gold-research-notes](https://github.com/mehran-hashemi-quant/gold-research-notes) | What was tested and rejected? |

They are clean, separate projects. None of them contains code or rules of AURUM12.

## Check the numbers

The data behind the charts is in [`data/`](data). This prints the main figures again and stops if one of them is wrong:

```bash
python tools/check.py      # Python 3.9 or newer, nothing to install
```

---

Mehran Hashemi · [LinkedIn](https://www.linkedin.com/in/mehran-hashemi-algo) · hashemimehran67@gmail.com

Trading rules, settings, engine names, broker and account are private. Not financial advice.
© 2026 Mehran Hashemi. Text, data and images may be quoted with a link to this page.
