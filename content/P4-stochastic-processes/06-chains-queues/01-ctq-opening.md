---
title: A call centre
---

Calls arrive at a help desk as a [[poisson-process|Poisson process]] with the rate $\lambda = 40$ per hour. Three agents answer them in the order of arrival, and a caller waits when all agents are busy. The service times are independent and exponential with the mean $3$ minutes, so one agent serves at the rate $\mu = 20$ per hour. We ask how often a caller waits.

The calls bring $40 \cdot 3 = 120$ minutes of work in an hour, and the agents have $180$ minutes. So each agent is busy for the fraction $\frac23$ of the time. A quick guess treats the agents as three independent coins, and gives $(\frac23)^3 = \frac{8}{27} \approx 0.30$ for the probability that all are busy.

A simulation says something else. The Go function `CallCentre` runs one day of ten hours that starts with no caller, from seed $1$. On this day there were $415$ calls, and $170$ of the callers waited, which is the fraction $0.410$. The longest wait was $6.3$ minutes.

Among $2000$ simulated days, from seed $2$, the fraction was between $0.319$ and $0.556$ on the middle $90$ percent. A run over $1.5$ million minutes, with about a million calls, gave $0.4441$ from seed $3$. So the guess of $0.30$ is wrong. The agents are not independent: when one of them is busy, it is more likely that many calls came lately.

Let $X_t$ be the number of callers at the time $t$. When $X_t = k$, the next call comes after a time with the law $\operatorname{Exp}(\lambda)$, and the next of the $\min(k, 3)$ services in progress ends after a time with the law $\operatorname{Exp}(\mu \min(k, 3))$. By the [[memoryless|memoryless property]] nothing else about the past matters. So $X$ is a Markov chain in continuous time on the infinite set $\{0, 1, 2, \ldots\}$, with rates that depend only on the state. To find the fraction $0.444$, we need three things: that such a chain is well defined, that it has a stationary law, and that long run fractions agree with this law.

A. K. Erlang, who worked for the telephone company of Copenhagen, asked in 1909 how calls arrive at an exchange [@erlang1909]. The formula for the probability of waiting that carries his name is @prop:ctq-erlang-c.

::: check chk:ctq-opening
1. How many agents are busy on average, and why does the answer not depend on their number, as long as the line does not grow for ever?
2. The calls stop for a moment, and two callers are in service. What is the law of the time until one of them is done?
3. What changes in the rates of $X$ when a fourth agent joins?
:::
