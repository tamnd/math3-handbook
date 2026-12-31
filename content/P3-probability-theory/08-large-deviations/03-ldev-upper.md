---
title: Cramér's upper bound
---

The Chernoff bound of P1 holds for every law with a finite moment generating function. With the rate function of @def:ldev-rate it takes a clean form, and it extends from half-lines to all closed sets.

## A die

Let $S_n$ be the sum of $n$ fair dice, with the mean $3.5n$. How likely is the mean of the dice to be $4$ or more? The Go function `DieTail` computes the law of $S_n$ exactly, by adding one die at a time, and sums its tail. The rate of the die at $4$ is $I(4) = 0.043253$; we compute it in @sec:ldev-sanov, where it comes out as a relative entropy.

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 4n)$ | $0.20497$ | $0.0018230$ | $7.7042 \times 10^{-21}$ |
| $e^{-n I(4)}$ | $0.64886$ | $0.013229$ | $1.6420 \times 10^{-19}$ |
| $-\frac1n \log \mathbb{P}(S_n \ge 4n)$ | $0.1585$ | $0.0631$ | $0.0463$ |

In each column the bound is above the exact value, and the exponent in the last row approaches $0.043253$ from above. The next theorem proves the first fact for all $n$ and all laws.

## The bound for every n

::: theorem thm:ldev-upper (Cramér's upper bound)
Let $X_1, X_2, \ldots$ be i.i.d. with the cumulant generating function $\Lambda$, with $0$ in the interior of $D_\Lambda$, the mean $m$ and the rate function $I$. Let $S_n = X_1 + \cdots + X_n$. For each $n \ge 1$:

1. $\mathbb{P}(S_n \ge nx) \le e^{-n I(x)}$ for each $x \ge m$;
2. $\mathbb{P}(S_n \le nx) \le e^{-n I(x)}$ for each $x \le m$;
3. $\mathbb{P}(S_n / n \in F) \le 2 e^{-n I(F)}$ for each closed set $F \subseteq \mathbb{R}$, where $I(F) = \inf_{x \in F} I(x)$.
:::

::: proof
1. By the Chernoff bound (@thm:chernoff-bound), for each $\theta \ge 0$,
$$ \mathbb{P}(S_n \ge nx) \le e^{-n\theta x} \, \mathbb{E}[e^{\theta X_1}]^n = e^{-n(\theta x - \Lambda(\theta))} . $$
Take the infimum of the right side over $\theta \ge 0$. By part 3 of @prop:ldev-rate-properties, $\sup_{\theta \ge 0} (\theta x - \Lambda(\theta)) = I(x)$ for $x \ge m$.
2. The variables $-X_i$ have the cumulant generating function $\theta \mapsto \Lambda(-\theta)$, the mean $-m$ and the rate function $x \mapsto I(-x)$. Apply part 1 to them at the point $-x \ge -m$.
3. If $m \in F$, then $I(F) = I(m) = 0$, and the bound $2$ holds. Otherwise the open set $\mathbb{R} \setminus F$ contains $m$. Let $x_+ = \inf (F \cap [m, \infty))$ and $x_- = \sup (F \cap (-\infty, m])$, with $x_+ = \infty$ or $x_- = -\infty$ when the set is empty. Since $F$ is closed, $x_+$ and $x_-$ are in $F$ when they are finite, and $F \subseteq (-\infty, x_-] \cup [x_+, \infty)$. By parts 1 and 2,
$$ \mathbb{P}(S_n / n \in F) \le \mathbb{P}(S_n \le n x_-) + \mathbb{P}(S_n \ge n x_+) \le e^{-n I(x_-)} + e^{-n I(x_+)} \le 2 e^{-n I(F)} , $$
where a term with an infinite end is $0$.
:::

::: lean thm:ldev-upper
:::

The proof is short, but it gives more than a limit: the bound holds for each $n$, with the constant $1$ in parts 1 and 2 and the constant $2$ in part 3. So it is a guarantee that a program or a statistician can use for a finite sample. For the die it says that $1000$ rolls have a mean of $4$ or more with the probability at most $1.6 \times 10^{-19}$.

Part 3 is the form that the large deviation principle of @sec:ldev-cramer needs. It says that $\limsup_n \frac1n \log \mathbb{P}(S_n/n \in F) \le -I(F)$. The rate $I(F)$ is set by the point of $F$ that is nearest to the mean in the sense of $I$, and the other points of $F$ do not change the exponent.

## Hoeffding's bound as a weaker rate

Let $a \le X \le b$. Hoeffding's lemma (@lem:lln-hoeffding-lemma), applied to $X - m$, says $\Lambda(\theta) \le \theta m + \theta^2 (b - a)^2 / 8$. A larger $\Lambda$ gives a smaller supremum in @eq:ldev-rate, so
$$ I(x) \ge \sup_\theta \Big( \theta (x - m) - \frac{\theta^2 (b - a)^2}{8} \Big) = \frac{2 (x - m)^2}{(b - a)^2} . $$ {#eq:ldev-hoeffding-rate}
Hoeffding's inequality (@thm:hoeffding) is the Cramér bound with this smaller rate. It needs only the range $[a, b]$, not the law, which is its strength. For a fair coin the two rates nearly agree: $2(0.1)^2 = 0.02$ against $I(0.6) = 0.020136$. For a coin with the head probability $0.1$ they do not, as @exr:ldev-hoeffding-weak shows.

::: check chk:ldev-upper
1. Use part 1 of @thm:ldev-upper with the Poisson rate to bound $\mathbb{P}(N \ge 200)$ for $N$ Poisson with the mean $100$.
2. Let $F = (-\infty, 2] \cup [5, \infty)$ for the die. Which two numbers $x_-$ and $x_+$ does the proof of part 3 use?
3. Why does the theorem need $x \ge m$ in part 1? What does the Chernoff bound give for $x < m$?
:::
