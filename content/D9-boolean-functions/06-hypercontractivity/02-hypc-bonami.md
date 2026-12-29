---
title: The lemma of Bonami
---

Start with degree $1$. Let $\ell = a_1 x_1 + \dots + a_n x_n$ with real numbers $a_i$. Expand $\ell^4$ into the terms $a_i a_j a_k a_m \, x_i x_j x_k x_m$. By @lem:wcub-characters, the mean of $x_i x_j x_k x_m$ is $1$ if each index occurs an even number of times, and $0$ otherwise. So only two kinds of terms remain: all four indices equal, and two distinct indices, each twice. The second kind comes in $3$ orders for each pair, since $x_i x_i x_j x_j$, $x_i x_j x_i x_j$ and $x_i x_j x_j x_i$ are distinct terms. Hence
$$ \mathbb{E}[\ell^4] = \sum_i a_i^4 + 3 \sum_{i \ne j} a_i^2 a_j^2 = 3 \Big( \sum_i a_i^2 \Big)^2 - 2 \sum_i a_i^4 \le 3 \, \mathbb{E}[\ell^2]^2 . $$ {#eq:hypc-linear}
With all $a_i = 1/\sqrt{n}$ this is the value $3 - 2/n$ of the table in @sec:hypc-opening. So for degree $1$ the ratio of the fourth moment to the square of the second moment is less than $3$. It comes as close to $3$ as you like. The lemma of Bonami gives a bound of this kind for each degree.

::: lemma lem:hypc-bonami (The lemma of Bonami) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $k \ge 0$, and let $f : \{-1, 1\}^n \to \mathbb{R}$ have degree at most $k$. Then
$$ \mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2 , \qquad \text{that is,} \qquad \lVert f \rVert_4 \le \sqrt{3}^{\,k} \, \lVert f \rVert_2 . $$ {#eq:hypc-bonami}
:::

The bound depends on $k$ and not on $n$. This is the **lemma of Bonami**. The proof splits off the last coordinate and uses the lemma for $n - 1$ coordinates.

::: proof
We use induction on $n$, for all $k$ at once. For $n = 0$ the function $f$ is a constant $c$, and $\mathbb{E}[f^4] = c^4 = \mathbb{E}[f^2]^2$.

Let $n \ge 1$, and assume the lemma for $n - 1$ coordinates. Write $x = (x', x_n)$ with $x' = (x_1, \dots, x_{n-1})$. Let $h = D_n f$ be the derivative of @def:infl-derivative, and let $g = f - x_n h$. By @eq:infl-derivative,
$$ g = \sum_{S \not\ni n} \hat{f}(S) \, \chi_S , \qquad h = \sum_{S \ni n} \hat{f}(S) \, \chi_{S \setminus \{n\}} . $$
So $g$ and $h$ depend only on $x'$, $f = g + x_n h$, the degree of $g$ is at most $k$, and the degree of $h$ is at most $k - 1$. If $k = 0$, then $h = 0$. Put $G = \mathbb{E}[g^2]$ and $H = \mathbb{E}[h^2]$. By Parseval's identity (@thm:wcub-parseval) each $\hat{f}(S)^2$ occurs in exactly one of the two sums, so $\mathbb{E}[f^2] = G + H$.

Since $x_n^2 = 1$,
$$ f^4 = g^4 + 4 x_n g^3 h + 6 g^2 h^2 + 4 x_n g h^3 + h^4 . $$
The sign $x_n$ is independent of $x'$ and has mean $0$, so the two terms with $x_n$ have mean $0$. The inequality of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation), applied to $g^2$ and $h^2$, gives $\mathbb{E}[g^2 h^2] \le \sqrt{\mathbb{E}[g^4] \, \mathbb{E}[h^4]}$. By the lemma for $n - 1$ coordinates, $\mathbb{E}[g^4] \le 9^k G^2$ and $\mathbb{E}[h^4] \le 9^{k-1} H^2$. If $k = 0$, then $h = 0$ and the terms with $h$ are $0$. In all cases
$$ \begin{aligned} \mathbb{E}[f^4] &\le 9^k G^2 + 6 \sqrt{9^k \cdot 9^{k-1}} \, G H + 9^{k-1} H^2 \\ &= 9^k \Big( G^2 + 2 G H + \frac{H^2}{9} \Big) \le 9^k (G + H)^2 . \end{aligned} $$
This is @eq:hypc-bonami for $f$. Take fourth roots for the form with norms.
:::

The proof shows where the number $9$ comes from. With a constant $C$ in place of $9$, the middle term is $6 \sqrt{C^k C^{k-1}} \, G H = (6/\sqrt{C}) \, C^k G H$, and the induction closes when $6/\sqrt{C} \le 2$, that is, when $C \ge 9$. So $9$ is the least constant for which this proof works. For small $k$ the examples stay far below $9^k$. For linear forms the best constant is $3$, by @eq:hypc-linear, and the ratios of the functions $Q_n$ of degree $2$ tend to $15$, not to $81$.

::: pitfall pit:hypc-boolean (Boolean functions)
For a Boolean $f$, with values $\pm 1$, both sides of @eq:hypc-bonami are trivial: $f^4 = f^2 = 1$, so $\mathbb{E}[f^4] = \mathbb{E}[f^2]^2 = 1$. The lemma is a statement about real functions. Its uses for Boolean functions apply it to a real function made from $f$, as $D_i f$, $f - \hat{f}(\emptyset)$ or the part of $f$ at level $1$.
:::

A large fourth moment is the mark of a function with high peaks. The lemma bounds it, and the next corollary turns the bound into a lower bound for the probability of large values. The proof is the inequality of Paley and Zygmund, proved here in the line where it is used.

::: corollary cor:hypc-anticoncentration (A polynomial of low degree is often large) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $f : \{-1, 1\}^n \to \mathbb{R}$ have degree at most $k$, and let $0 \le \theta < 1$. Then
$$ \Pr\big[ f(x)^2 > \theta \, \mathbb{E}[f^2] \big] \ge (1 - \theta)^2 \, 9^{-k} \qquad \text{if } f \ne 0 . $$
With $\theta = \frac{1}{4}$: $\Pr\big[ \lvert f(x) \rvert > \frac{1}{2} \lVert f \rVert_2 \big] \ge \frac{9}{16} \cdot 9^{-k}$.
:::

::: proof
Put $F = f^2$, $\mu = \mathbb{E}[F] > 0$ and $B = \{x : F(x) > \theta \mu\}$. Off $B$ we have $F \le \theta \mu$. By the inequality of Cauchy and Schwarz for $F$ and $1_B$,
$$ \mu = \mathbb{E}[F \, 1_B] + \mathbb{E}[F \, 1_{B^c}] \le \sqrt{\mathbb{E}[F^2] \, \Pr[B]} + \theta \mu . $$
So $(1 - \theta) \mu \le \sqrt{\mathbb{E}[f^4] \Pr[B]}$. Square, and use $\mathbb{E}[f^4] \le 9^k \mu^2$ from @lem:hypc-bonami: $(1 - \theta)^2 \mu^2 \le 9^k \mu^2 \Pr[B]$. Divide by $9^k \mu^2$.
:::

For $k = 2$ the corollary gives $\frac{9}{16} \cdot \frac{1}{81} = \frac{1}{144}$. The function $Q_{12}$ of @fig:hypc-spread has the probability $\frac{761}{2048} \approx 0.372$, so the bound is far from sharp for this $f$. But it holds for every $n$ and every $f$ of degree $2$, with no other condition. With $\theta = 0$ the corollary says that $\Pr[f \ne 0] \ge 9^{-k}$. This is weaker than the bound $2^{-k}$ of @lem:dsen-nonzero. The gain of the corollary is that the values are not only different from $0$, but at least half the size of $\lVert f \rVert_2$.

::: example ex:hypc-quadratic (A form of degree 2)
Let $f = x_1 x_2 + x_2 x_3 + x_3 x_1$ on $\{-1, 1\}^3$. If the three signs are equal, $f = 3$. Otherwise two signs are equal and one is not, and $f = 1 - 1 - 1 = -1$. So $f = 3$ with probability $\frac{1}{4}$ and $f = -1$ with probability $\frac{3}{4}$. Then $\mathbb{E}[f^2] = \frac{9}{4} + \frac{3}{4} = 3$ and $\mathbb{E}[f^4] = \frac{81}{4} + \frac{3}{4} = 21$, so the ratio is $\frac{21}{9} = \frac{7}{3}$, the value of $Q_3$ in the table. Here $\lVert f \rVert_2 = \sqrt{3}$, and $\lvert f \rvert \ge 1 > \frac{1}{2} \sqrt{3}$ at every point.
:::

::: check chk:hypc-bonami

1. Compute $\mathbb{E}[\ell^4]$ for $\ell = 3 x_1 - x_2 + 2 x_3 + 5 x_4$ with @eq:hypc-linear.
2. In the proof of @lem:hypc-bonami, why does the term $4 x_n g^3 h$ have mean $0$, although $g$ and $h$ are not independent of each other?
3. Run the induction with the constant $8$ in place of $9$. Which inequality fails?
:::
