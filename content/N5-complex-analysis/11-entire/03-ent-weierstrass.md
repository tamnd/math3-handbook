---
title: The Weierstrass factorization theorem
---

Let $a_1, a_2, \dots$ be nonzero complex numbers with $|a_n| \to \infty$. Is there an entire function with exactly these zeros? If $\sum 1/|a_n| < \infty$, the product $\prod (1 - z/a_n)$ converges locally uniformly by @thm:ent-product-holomorphic, and it is such a function. For $a_n = n$ the product diverges at each $z \ne 0$: its factors are positive for $z = -x < 0$, and $\sum x/n = \infty$. The sine product avoided this by pairing $n$ with $-n$. Weierstrass found a method that works for every sequence.

## Elementary factors

The idea is to multiply $1 - w$ by an exponential that cancels the first terms of its logarithm. Since $\operatorname{Log}(1 - w) = -w - \frac{w^2}{2} - \cdots$ for $|w| < 1$, the factor $(1 - w) e^{w + w^2/2 + \cdots + w^p/p}$ is $e$ to a power series that starts with $w^{p + 1}$.

::: definition def:ent-elementary-factor (Elementary factor)
The **elementary factors** are the entire functions
$$ E_0(w) = 1 - w , \qquad E_p(w) = (1 - w) \exp \Big( w + \frac{w^2}{2} + \cdots + \frac{w^p}{p} \Big) \quad (p \ge 1) . $$
:::

::: lean def:ent-elementary-factor
:::

Each $E_p$ has one zero, at $w = 1$, and it is simple. Near $w = 0$, $E_p(w)$ is close to $1$ to the order $p + 1$, with a bound that holds on the whole closed disc.

::: proposition prop:ent-elementary-bound (Bound for the elementary factors) {lean="none: needs the signs of the Taylor coefficients of an elementary factor; the proof is long"}
For $p \ge 0$ and $|w| \le 1$,
$$ |1 - E_p(w)| \le |w|^{p + 1} . $$ {#eq:ent-elementary-bound}
:::

::: proof
For $p = 0$ there is equality. Let $p \ge 1$ and $q(w) = w + \cdots + w^p/p$. Then $q'(w) = 1 + w + \cdots + w^{p-1}$ and $(1 - w) q'(w) = 1 - w^p$, so
$$ E_p'(w) = -e^{q(w)} + (1 - w) q'(w) e^{q(w)} = -w^p e^{q(w)} . $$
The power series of $e^{q(w)}$ has coefficients that are not negative, since $q$ has positive coefficients. So $-E_p'(w) = \sum_{k \ge p} c_k w^k$ with all $c_k \ge 0$. Integrate from $0$: $1 - E_p(w) = \sum_{k \ge p} \frac{c_k}{k + 1} w^{k + 1} = \sum_{j \ge p + 1} b_j w^j$ with all $b_j \ge 0$. At $w = 1$ this gives $\sum_j b_j = 1 - E_p(1) = 1$. So for $|w| \le 1$,
$$ |1 - E_p(w)| \le \sum_{j \ge p + 1} b_j |w|^{j} \le |w|^{p + 1} \sum_{j} b_j = |w|^{p + 1} . $$
:::

@fig:ent-elementary compares the three first factors on the real segment $[-1, 1]$. Near $0$ each new term of the exponential gains one power of $|w|$.

::: figure fig:ent-elementary {fig=n5-ent-elementary width=0.55}
The values $|1 - E_p(x)|$ for $p = 0$, $1$ and $2$ and $-1 \le x \le 1$, on a logarithmic scale (solid), with the bounds $|x|^{p+1}$ of @eq:ent-elementary-bound (dashed). At $x = 1/2$ the values are $0.5$, $0.176$ and $0.066$, below the bounds $0.5$, $0.25$ and $0.125$. At $x = 1$ all values and bounds are $1$.
:::

## Entire functions with given zeros

::: theorem thm:ent-weierstrass (Weierstrass factorization theorem) {lean="none: rests on prop:ent-elementary-bound"}
1. Let $a_1, a_2, \dots$ be nonzero complex numbers with $|a_n| \to \infty$, where a number may occur more than once, and let $m \ge 0$. Let $p_1, p_2, \dots$ be integers $p_n \ge 0$ with
$$ \sum_{n} \Big( \frac{r}{|a_n|} \Big)^{p_n + 1} < \infty \qquad \text{for every } r > 0 . $$ {#eq:ent-weierstrass-condition}
Then
$$ P(z) = z^m \prod_{n=1}^{\infty} E_{p_n} \Big( \frac{z}{a_n} \Big) $$ {#eq:ent-weierstrass-product}
converges locally uniformly on $\mathbb{C}$. It is an entire function whose zeros are $0$, of order $m$, and the points $a_n$, each of an order equal to the number of times it occurs. The choice $p_n = n - 1$ satisfies @eq:ent-weierstrass-condition for every such sequence.
2. Let $f \ne 0$ be entire, with a zero of order $m \ge 0$ at $0$ and with the other zeros $a_n$, repeated by their orders. Then $f = e^{g} P$ for an entire function $g$ and the product $P$ of part 1.
:::

::: proof
1. Fix $r > 0$. For all but finitely many $n$ we have $|a_n| \ge r$, and then $|z/a_n| \le 1$ on $|z| \le r$. For these $n$, @prop:ent-elementary-bound gives $|1 - E_{p_n}(z/a_n)| \le (r/|a_n|)^{p_n + 1}$ on $|z| \le r$. The finitely many other factors are bounded on the disc. So @eq:ent-weierstrass-condition gives $\sum_n \sup_{|z| \le r} |1 - E_{p_n}(z/a_n)| < \infty$, and @thm:ent-product-holomorphic applies on $D(0, r)$ for each $r$. The factor $E_{p_n}(z/a_n)$ has one simple zero, at $a_n$, so part 2 of @thm:ent-product-holomorphic gives the zeros and their orders. For $p_n = n - 1$, all but finitely many $n$ have $|a_n| \ge 2r$, and for them $(r/|a_n|)^{n} \le 2^{-n}$.

2. The function $f/P$ is holomorphic on $\mathbb{C}$ minus the zeros of $P$. At each zero, $f$ and $P$ have the same order, so by @prop:cif-factor the quotient has a removable singularity with a nonzero value. So $f/P$ is an entire function without zeros. By @cor:cint-log-simply-connected it has a logarithm $g$ on $\mathbb{C}$: $f/P = e^{g}$.
:::

The name **Weierstrass product theorem** is also used for @thm:ent-weierstrass. The factor $e^{g}$ in part 2 is not unique in general: the product depends on the choice of the $p_n$, and changing the $p_n$ changes $g$. Hadamard's theorem in @sec:ent-hadamard makes a canonical choice for functions of finite growth.

Two cases are common. If $\sum 1/|a_n| < \infty$, then $p_n = 0$ works, and $P(z) = z^m \prod (1 - z/a_n)$. If $\sum 1/|a_n|^{2} < \infty$, then $p_n = 1$ works, and
$$ P(z) = z^m \prod_{n=1}^{\infty} \Big( 1 - \frac{z}{a_n} \Big) e^{z/a_n} . $$
For $a_n = n$ and $a_n = -n$ this gives $z \prod_{n \ne 0} (1 - z/n) e^{z/n}$. The factors for $n$ and $-n$ multiply to $1 - z^2/n^2$, so this product is $\sin(\pi z)/\pi$.

For the points $a_n = -n$ with no other zeros, $p_n = 1$ gives
$$ G(z) = z \prod_{n=1}^{\infty} \Big( 1 + \frac{z}{n} \Big) e^{-z/n} , $$
an entire function with simple zeros at $0, -1, -2, \dots$. Chapter 12 shows that $1/\Gamma(z) = e^{\gamma z} G(z)$, where $\gamma$ is Euler's constant. For the slow sequence $a_n = \log(n + 1)$ no constant $p$ works, since $\sum (\log n)^{-k} = \infty$ for each $k$. The choice $p_n = n - 1$ still works (@exr:ent-weierstrass-proof).

::: check chk:ent-weierstrass
1. Write $E_1(w)$ and $E_2(w)$, and check that $E_1(w) = 1 - \frac{w^2}{2} + \cdots$ near $0$.
2. Which $p$ makes $\prod E_p(z/a_n)$ converge for $a_n = n^{2/3}$?
3. Let $f$ be entire without zeros. What does part 2 of @thm:ent-weierstrass say about $f$?
:::
