---
title: Shifts
---

Throw a coin again and again and write down the results. When one day has passed, the list starts one place later, and its law is the same. This is a measure-preserving map.

Let $\Sigma_k$ be the space of the sequences $x = (x_0, x_1, x_2, \dots)$ with symbols in $\{0, \dots, k - 1\}$. Let $\Sigma_k^{\pm}$ be the space of the two-sided sequences $(x_i)_{i \in \mathbb{Z}}$. The [[shift-map|shift]] is $(\sigma x)_i = x_{i+1}$ on both. For a word $w = w_0 w_1 \dots w_{n-1}$ the [[cylinder-set|cylinder]] is
$$ [w] = \{ x : x_0 = w_0 , \dots , x_{n-1} = w_{n-1} \} . $$
Both spaces are compact and metric. In $\Sigma_k$ two cylinders are disjoint, or one contains the other. So the cylinders and $\emptyset$ form a π-system, and they generate the Borel sets.

::: lemma lem:mps-cylinders (A measure from the values of cylinders)
Let $c(w) \ge 0$ be a number for each word $w$ of length at least $1$, with
$$ \sum_j c(j) = 1 \qquad \text{and} \qquad \sum_j c(wj) = c(w) \text{ for each } w . $$ {#eq:mps-right-sum}

1. There is exactly one probability $\mu$ on $\Sigma_k$ with $\mu[w] = c(w)$ for each $w$.
2. The shift keeps $\mu$ exactly if $\sum_j c(jw) = c(w)$ for each $w$.
3. In that case there is exactly one probability on $\Sigma_k^{\pm}$ that the shift keeps and that has the value $c(w)$ on each $[w]$.
:::

::: proof
1. For $n \ge 1$ let $\nu_n$ be the probability on $\mathbb{R}^n$ that gives the mass $c(w)$ to the point $w$, for each word $w$ of length $n$. By @eq:mps-right-sum these probabilities are consistent, and @thm:indep-kolmogorov-extension gives a probability on the space of real sequences. Almost surely each coordinate is a symbol, so the measure lives on $\Sigma_k$. Uniqueness follows from @thm:salg-uniqueness.
2. The set $\sigma^{-1}[w]$ is the disjoint union of the cylinders $[jw]$. So $\sigma$ keeps the measures of all cylinders exactly if $\sum_j c(jw) = c(w)$, and @prop:mps-pi-system does the rest.
3. The two sums show that the numbers $c(w)$ with $w$ of length $2n + 1$ give consistent laws for the coordinates $x_{-n}, \dots, x_n$ with $n = 0, 1, 2, \dots$. Write the coordinates in the order $0, -1, 1, -2, 2, \dots$ and apply the extension theorem. In the measure that we get, the event $x_s = w_0, \dots, x_{s+n-1} = w_{n-1}$ has the measure $c(w)$ for each $s \in \mathbb{Z}$. These events, with $\emptyset$ and the whole space, contain a π-system that generates the Borel sets: the events that fix all symbols from $-n$ to $n$. So the shift keeps the measure, and the measure is unique.
:::

::: definition def:mps-bernoulli (Bernoulli shift)
Let $p = (p_0, \dots, p_{k-1})$ be a probability vector. The probability $\mu_p$ with $\mu_p[w] = p_{w_0} p_{w_1} \cdots p_{w_{n-1}}$ makes the symbols independent, each with the law $p$. The system $(\Sigma_k, \mu_p, \sigma)$ is the one-sided **Bernoulli shift** of $p$. On $\Sigma_k^{\pm}$ it is the two-sided one.
:::

Both sums of @lem:mps-cylinders are $c(w) \sum_j p_j = c(w)$. The two-sided shift is a homeomorphism, so its system is invertible. Suppose that $p_0 > 0$ and $p_1 > 0$. Then the one-sided shift is not invertible. If $\mu_p(X') = 1$, then for almost every $y$ the sequences $0y$ and $1y$ both lie in $X'$, and the shift sends both to $y$.

::: definition def:mps-markov (Markov shift)
Let $P$ be a stochastic $k \times k$ matrix: $P_{ij} \ge 0$, and each row adds to $1$. For a probability vector $p$ let $\mu_{p,P}$ be the probability on $\Sigma_k$ with
$$ \mu_{p,P}[w] = p_{w_0} P_{w_0 w_1} P_{w_1 w_2} \cdots P_{w_{n-2} w_{n-1}} . $$ {#eq:mps-markov}
Let $\pi$ be a stationary law, $\pi P = \pi$. The system $(\Sigma_k, \mu_{\pi,P}, \sigma)$ is the **Markov shift** of $P$ and $\pi$.
:::

This is the law of the Markov chain with the first law $p$ and the transition matrix $P$. If each row of $P$ is $p$, it is the Bernoulli shift of $p$. An irreducible matrix $P$ has exactly one stationary law, and all its entries are positive (@thm:stationary-exists-unique). In A1 the columns of a stochastic matrix add to $1$, and a steady state satisfies $P \mathbf{q} = \mathbf{q}$ (@def:steady-state). To compare the two books, transpose the matrix.

::: theorem thm:mps-stationary (Stationary laws and invariant laws)
Let $P$ be a stochastic matrix and $p$ a probability vector. The shift keeps $\mu_{p,P}$ exactly if $pP = p$.
:::

::: proof
The rows of $P$ add to $1$, so @eq:mps-right-sum holds. For a word $w$,
$$ \sum_j \mu_{p,P}[jw] = \Big( \sum_j p_j P_{j w_0} \Big) P_{w_0 w_1} \cdots P_{w_{n-2} w_{n-1}} . $$
If $pP = p$, the sum in brackets is $p_{w_0}$ and the right side is $\mu_{p,P}[w]$. By @lem:mps-cylinders the shift keeps the measure. Conversely, let the shift keep it. The word $w = i$ of length $1$ gives $(pP)_i = p_i$.
:::

::: example ex:mps-markov (Two states)
Let $P$ have the rows $(0.9, 0.1)$ and $(0.5, 0.5)$. The equation $\pi P = \pi$ gives $0.1 \, \pi_0 = 0.5 \, \pi_1$, so $\pi = (\frac56, \frac16)$. The cylinder of $010$ has the measure $\frac56 \cdot \frac1{10} \cdot \frac12 = \frac1{24}$. A symbol is $0$ with the frequency $\frac56$, but after a $1$ it is $0$ with the probability $\frac12$ only. @fig:mps-markov shows all words of length $3$.

```go file=examples/N16/systems/systems.go region=cylinder
// Cylinder returns the measure of the cylinder [w] of the Markov shift.
func Cylinder(pi []float64, p [][]float64, w []int) float64 {
	c := pi[w[0]]
	for i := 1; i < len(w); i++ {
		c *= p[w[i-1]][w[i]]
	}
	return c
}
```
:::

::: figure fig:mps-markov {fig=n16-mps-markov width=0.95}
The chain of @ex:mps-markov. Left: its graph with the transition probabilities. Right: the unit square, cut into the cylinders of length $3$. The width of a column is the measure of the first symbol, and the area of a box is the measure of its cylinder.
:::

## From coins to the doubling map

For $x \in \Sigma_2$ let $h(x) = \sum_{i \ge 0} x_i 2^{-i-1} \bmod 1$, the point of the circle with the binary digits $x$.

::: proposition prop:mps-digits (Digits)
Let $\mu$ be the measure of the one-sided Bernoulli shift of $(\frac12, \frac12)$, and let $T$ be the doubling map. Then $h \circ \sigma = T \circ h$ and $h_*\mu = m$. Outside the countable set of the sequences that are constant from some place on, $h$ is one-to-one.
:::

::: proof
From $2 \sum_i x_i 2^{-i-1} = x_0 + \sum_i x_{i+1} 2^{-i-1}$ we get $T(h(x)) = h(\sigma x)$. Let $J = [a 2^{-n}, (a+1) 2^{-n})$ with $0 \le a < 2^n$, and let $w$ be the word of the $n$ binary digits of $a$. The set $h^{-1}(J)$ differs from $[w]$ in at most two sequences, and single sequences have the measure $0$. So $\mu(h^{-1}J) = 2^{-n} = m(J)$. These intervals and $\emptyset$ form a π-system that generates the Borel sets, and @prop:mps-pi-system gives $h_*\mu = m$. A point with two binary expansions is of the form $a / 2^n$, and both its expansions are constant from some place on.
:::

So the doubling map and the coin shift are the same system up to null sets. Chapter 9 calls such systems isomorphic. A statement on coins is now a statement on binary digits.

::: check chk:mps-shifts
1. Find $\mu_{p,P}(\sigma^{-1}[0])$ for the matrix of @ex:mps-markov and $p = (1, 0)$.
2. Give a stochastic $2 \times 2$ matrix with more than one stationary law.
3. Which probability on $[0, 1)$ does $h$ make from the Bernoulli shift of $(1, 0)$? Does the doubling map keep it?
:::
