---
title: The lower tail of the clique number
---

Chapter 3 found the two values of the clique number $\omega(G(n, 1/2))$. Its bound on the event $\omega < k$ is only a power of $n$. With the extended form we show that a clique a little below $k_0$ is missing with a probability of order $e^{-n^{2 - o(1)}}$.

## Two values recalled

As in Chapter 3, let $f(k) = \binom{n}{k} 2^{-\binom{k}{2}}$ be the mean number of cliques of size $k$ in $G(n, 1/2)$, and let $k_0$ be the largest $k$ with $f(k) \ge 1$. By @thm:smm-clique-two-point, the clique number lies in $\{k, k + 1\}$ for a $k \in \{k_0 - 1, k_0\}$ whp. By @prop:smm-clique-k0, $k_0 = 2 \log_2 n - O(\log_2 \log_2 n)$. @fig:jsn-clique shows the clique numbers of sampled graphs.

::: figure fig:jsn-clique {fig=d4-jsn-clique width=1}
The clique numbers of sampled graphs $G(n, 1/2)$ (seed 11), with the bar at $k_0$ in blue. (a) $n = 50$, $1000$ graphs: $2$, $526$, $443$ and $29$ have $\omega = 6, 7, 8, 9$, and $k_0 = 8$. (b) $n = 100$, $400$ graphs: $4$, $310$ and $86$ have $\omega = 8, 9, 10$, and $k_0 = 9$. (c) $n = 200$, $100$ graphs: $2$, $94$ and $4$ have $\omega = 10, 11, 12$, and $k_0 = 11$.
:::

The proof of @lem:smm-clique-variance bounds $\mathbb{P}(\omega < k)$ by $2/f(k) + 4k^4/n$. The term $4k^4/n$ comes from the pairs of cliques that share two vertices, and it does not get smaller below $k_0$. Janson's inequality pays for those pairs in the exponent.

## The tail bound

::: theorem thm:jsn-clique-tail (The lower tail of the clique number) {lean="none: rests on thm:jsn-extended"}
For all large $n$,
$$ \mathbb{P}\big( \omega(G(n, 1/2)) < k_0 - 3 \big) \le \exp\Big( -\frac{n^2}{6 (2 \log_2 n + 1)^8} \Big) . $$ {#eq:jsn-clique-tail}
:::

::: proof
Let $k = k_0 - 3$. Let $\Omega$ be the set of pairs of vertices, let $R$ be the set of edges, and for each $k$-set $S$ of vertices let $B_S$ be the set of pairs inside $S$. Then $A_S$ is the event that $S$ is a clique, and $\omega < k$ is the event that no $A_S$ occurs. Two sets $B_S$ and $B_T$ meet when $\lvert S \cap T \rvert \ge 2$. So $\mu = f(k)$, and $\Delta$ is the sum of the proof of @lem:smm-clique-variance:
$$ \frac{\Delta}{\mu^2} = \sum_{i=2}^{k-1} h(i) , \qquad h(i) = \frac{\binom{k}{i} \binom{n - k}{k - i}}{\binom{n}{k}} \, 2^{\binom{i}{2}} . $$
By @prop:smm-clique-k0, for large $n$ we have $\frac32 \log_2 n \le k < 2 \log_2 n + 1$ and $2^{k} > n^2 / (32 \log_2^2 n)$. Take $n$ so large that also $k \ge \log_2 n \ge 8$ and that the conditions of the proof of @lem:smm-clique-variance hold.

First we bound $\mu$ from below. Let $k \le j < k_0$. Then $j + 1 \ge \log_2 n$ and $2^j \ge 2^k$, so @eq:smm-clique-ratio gives
$$ \frac{f(j)}{f(j + 1)} = \frac{(j + 1) \, 2^j}{n - j} > \frac{\log_2 n}{n} \cdot \frac{n^2}{32 \log_2^2 n} = \frac{n}{32 \log_2 n} . $$
With $f(k_0) \ge 1$ and three such steps, $\mu = f(k) > n^3 / (32768 \log_2^3 n)$.

Next we bound $\Delta / \mu^2$. The proof of @lem:smm-clique-variance shows, for $2 \le i \le k/2$,
$$ h(i) \le \frac{1}{i!} \Big( \frac{k^2 \, 2^{(i-1)/2}}{n - k} \Big)^i \le \frac{b^i}{i!} , \qquad b = 2 k^2 n^{-1/2} \le \frac12 . $$
With $n - k \ge n/2$, the first bound gives $h(2) \le 4k^4/n^2$ and $h(3) \le (64/6) \, k^6/n^3$. The second gives $\sum_{i \ge 4} b^i / i! \le b^4 e^b / 24 \le b^4/12 = 4k^8 / (3n^2)$. Since $k^4 \ge 12$ and $k^2 n \ge 32$, the small overlaps add at most $2k^8/n^2$. The same proof bounds the large overlaps, $k/2 < i \le k - 1$, by $1/f(k)$. From $k \ge \log_2 n \ge 8$ we get $k^8 \ge 2^{15} \log_2^3 n$, so $1/f(k) < 32768 \log_2^3 n / n^3 \le k^8/n^2$. Hence $\Delta/\mu^2 \le 3k^8/n^2$.

Now @eq:jsn-combined gives $\mathbb{P}(\omega < k) \le \exp\big( -\frac12 \min(\mu, \mu^2/\Delta) \big)$. Here $\mu^2/\Delta \ge n^2/(3k^8)$, and also $\mu > n^3/(2^{15} \log_2^3 n) \ge n^2/(3k^8)$. So the probability is at most $e^{-n^2/(6k^8)}$, and $k < 2 \log_2 n + 1$ gives @eq:jsn-clique-tail.
:::

The proof keeps the bound of Chapter 3 for the large overlaps. It needs the finer count of the small overlaps, since $\Delta / \mu^2$ enters the exponent. For $k = k_0 - 3$ the mean $\mu$ is more than $n^3 / (32 \log_2 n)^3$, and the pairs that share two vertices give a $\Delta$ of order $\mu^2 k^4 / n^2$. So $\mu^2 / \Delta$ is of order $n^2 / k^4$, and the proof loses a further factor $k^4$ in its bound for $i \ge 4$.

@fig:jsn-tail compares the bounds for $n = 200$, where $k_0 = 11$. For $k \le 10$ we have $\Delta \ge \mu$, so the extended form gives Janson's curve there. At $k = 8 = k_0 - 3$ it gives $\mathbb{P}(\omega < 8) \le 10^{-2.46}$, while the second moment gives only $10^{-1.05}$.

::: figure fig:jsn-tail {fig=d4-jsn-tail width=1}
Bounds on $\log_{10} \mathbb{P}(\omega(G(200, 1/2)) < k)$ for $k = 5, \dots, 12$. Janson's bound (blue) falls from $-0.009$ at $k = 12$ to $-21.25$ at $k = 5$, and it is $-2.46$ at the dashed line $k = 8 = k_0 - 3$. The bound $1/\mu + \Delta/\mu^2$ of the second moment (orange) falls only to $-1.99$, and it is $0$ for $k \ge 11$, where $1/\mu + \Delta/\mu^2 \ge 1$. The open dots are Harris's lower bound, $-4.67$ at $k = 11$ and $-0.036$ at $k = 12$; for $k \le 10$ it lies below $-22$.
:::

## The independence number

The complement of $G(n, 1/2)$ is again $G(n, 1/2)$, and it maps the independent sets of a graph to the cliques of its complement. So the independence number $\alpha(G(n, 1/2))$ has the same law as $\omega(G(n, 1/2))$.

::: corollary cor:jsn-independence-number (The independence number of G(n, 1/2)) {lean="none: rests on thm:jsn-clique-tail"}
For all large $n$,
$$ \mathbb{P}\big( k_0 - 3 \le \alpha(G(n, 1/2)) \le k_0 + 1 \big) \ge 1 - n^{-1/2} - \exp\Big( -\frac{n^2}{6 (2 \log_2 n + 1)^8} \Big) . $$
In particular, $\alpha(G(n, 1/2)) < 2 \log_2 n + 2$ whp.
:::

::: proof
By the first moment, $\mathbb{P}(\alpha \ge k_0 + 2) \le f(k_0 + 2)$. Part 1 of @prop:smm-clique-k0 applies at $k_0 + 1 \ge \frac32 \log_2 n$, so $f(k_0 + 2) \le n^{-1/2} f(k_0 + 1) < n^{-1/2}$. The lower side is @thm:jsn-clique-tail for the complement. The last claim follows from $k_0 < 2 \log_2 n + 1$.
:::

The upper side has only a polynomial bound. A clique larger than $k_0$ needs one rare set, and the first moment is sharp for it. A missing clique needs all of about $n^3$ sets to fail, and Janson's inequality shows that this is far less likely.

::: check chk:jsn-clique
1. For $n = 200$, the program of @fig:jsn-tail finds $\Delta \ge \mu$ at $k = 8$. Which form of the bound does it use there?
2. Show that the complement of $G(n, 1/2)$ has the law of $G(n, 1/2)$.
3. In the proof of @thm:jsn-clique-tail, why does $k = k_0 - 3$ give a larger $\mu$ than $k = k_0$?
:::
