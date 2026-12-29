# When things go wrong

[Back to AURUM12](../README.md)

I do not wait for errors. I plant them. All rows are simulations or test programs unless the last column says "demo".

| Scenario | Expected | Actual | Scope and source |
|---|---|---|---|
| The order is executed, the answer is lost | Find it in the broker's records, do not send again | 1,287 of 1,287 found, 0 duplicates | Seven-year tester run, result file |
| The order is invisible for a while after a lost answer | Hold new orders of this engine, keep watching, adopt it late | 38 of 38 found | Tester, project log |
| The program restarts while an order is unknown | Restore the state and carry on | 38 of 38 restored | Tester, project log |
| Lost answers for seven years, stronger setting | No position without a stop loss, no duplicates | 1,714 unknown answers, 0 and 0 | Tester, project log |
| Crash with an open position | Rebuild volume and risk from the broker's history | 37 of 37 planted crashes passed. One real restart of the terminal on the demo passed too | Tester and **demo**, project log |
| The broker refuses an order | Write down the reason, do not lose track | 78 of 9,112 requests to open were refused, each with its code | Seven-year tester run, result file |
| The wrong type of account | Do not trade at all | Blocked | Tester, project log |
| The log file cannot be written | Trading must not change | Same trades | Tester, project log |
| A stop change or a close fails | Red light and an alert | 36 of 36 planted cases correct | Test program, result file |
| A new release | Same trades as before, unless a change was planned | 16,985 deal records byte for byte identical | Seven-year tester run, result file |

On the demo account, 14 to 22 December 2026: 23 requests, 22 filled, 1 refused because the position was already closed. A typical answer took 0.45 seconds, the slowest 6.6.

## The rule behind it

1. No answer is not a "no". It is a state of its own: **unknown**.
2. Look first: open positions, orders and history at the broker.
3. Found: adopt the order and check its stop loss.
4. Not found: save the state, hold this engine for a while and keep watching. An old signal is dropped, not sent late.

## Edge cases I still watch

- A broker that executes long after the hold has ended: the program finds the late position and adopts it.
- The whole computer is dead: this needs a watcher on a second machine.

Open code for the same idea: [lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab), a fake broker with six kinds of faults.
