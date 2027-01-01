---
title: "Long random permutations"
---

Shuffle a deck of $n$ cards numbered $1, \dots, n$, and play the game of @sec:rskc-opening. How long is the first row at the end, on average? In other words, how long is a longest increasing subsequence of a random permutation? This section turns the question into a question about random shapes. It proves a lower bound of $\sqrt{n}$ for the mean. Then it states, with their sources, the two theorems that answer the question for large $n$.

## The Plancherel measure

Choose $w \in S_n$ uniformly at random, so that each permutation has the probability $1/n!$. Let $l_n(w)$ be the length of a longest increasing subsequence of $w$, and let $d_n(w)$ be the length of a longest decreasing subsequence. Let $\lambda$ be the shape of $P(w)$. By part 2 of @thm:rskc-robinson-schensted, exactly $(f^\lambda)^2$ permutations have the shape $\lambda$. So the shape is a random partition of $n$, and

$$ \Pr(\text{the shape is } \lambda) = \frac{(f^\lambda)^2}{n!} \qquad (\lambda \vdash n) . $$

These numbers sum to $1$ by @eq:rskc-sum-squares. This law on the partitions of $n$ is the *Plancherel measure*. By @thm:rskc-schensted, $l_n = \lambda_1$, and by @thm:rskc-greene with $k = 1$, $d_n = \ell(\lambda)$. So the mean of $l_n$ is a sum over shapes:

$$ \mathbb{E}\, l_n = \frac{1}{n!} \sum_{\lambda \vdash n} \lambda_1 \bigl( f^\lambda \bigr)^2 . $$

For $n = 3$ the shapes $(3)$, $(2, 1)$ and $(1, 1, 1)$ have $f^\lambda = 1, 2, 1$. So $\mathbb{E}\, l_3 = (3 \cdot 1 + 2 \cdot 4 + 1 \cdot 1)/6 = 2$. For $n = 4, 8, 12$ the sum gives $29/12 \approx 2.417$, $7601/2016 \approx 3.770$ and $232429801/47900160 \approx 4.852$. The mean grows a little faster than $\sqrt{n}$, which is $2$, $2.828$ and $3.464$ at these points.

::: proposition prop:rskc-mean-bound (The mean is at least $\sqrt{n}$) {lean="none: Mathlib has no row insertion"}
For every $n \ge 1$, $\mathbb{E}\, l_n \ge \sqrt{n}$.
:::

The idea is that $l_n$ and $d_n$ cannot both be small, and that they have the same law.

::: proof
Let $w \in S_n$ have the shape $\lambda$. Each of the $\ell(\lambda)$ rows of $\lambda$ has at most $\lambda_1$ cells, so $n \le \lambda_1 \ell(\lambda) = l_n(w)\, d_n(w)$.

The reversal $w^r = w_n w_{n-1} \cdots w_1$ is a bijection from $S_n$ onto $S_n$. It maps the increasing subsequences of $w$ to the decreasing subsequences of $w^r$ of the same length, and conversely. So $d_n(w) = l_n(w^r)$, and

$$ \sum_{w \in S_n} d_n(w) = \sum_{w \in S_n} l_n(w^r) = \sum_{w \in S_n} l_n(w) . $$

By the inequality of the arithmetic and the geometric mean, $l_n(w) + d_n(w) \ge 2 \sqrt{l_n(w)\, d_n(w)} \ge 2 \sqrt{n}$. We add these inequalities over all $w$ and use the last display:

$$ 2 \sum_{w \in S_n} l_n(w) = \sum_{w \in S_n} \bigl( l_n(w) + d_n(w) \bigr) \ge 2 \, n! \, \sqrt{n} . $$

We divide by $2\, n!$ and get $\mathbb{E}\, l_n \ge \sqrt{n}$.
:::

The tests compute $\mathbb{E}\, l_n$ exactly from the shapes and check the bound for $n \le 30$. For $n \le 8$ they compare the sum over shapes with a count over all permutations. @exr:rskc-tail gives a bound in the other direction: the probability that $l_n \ge 3\sqrt{n}$ tends to $0$.

## The answer for large $n$

@fig:rskc-random shows a random permutation of $2000$ letters. A program with a fixed seed chose it. Its longest increasing subsequence has $83$ letters, and $2 \sqrt{2000} \approx 89.4$. The right panel follows the first row of $P$ while the letters come in. After $t$ letters, its length is the length of a longest increasing subsequence of $w_1 \cdots w_t$, by @thm:rskc-schensted. This length stays close to $2\sqrt{t}$.

::: figure fig:rskc-random {fig=d6-rskc-random width=0.97}
A random permutation $w$ of $2000$ letters, from the seed $2027$. Left: the points $(i, w_i)$ and a longest increasing subsequence, with $83$ points. Right: the length $\lambda_1$ of the first row of $P(w_1 \cdots w_t)$ against $t$, and the curve $2\sqrt{t}$.
:::

The constant $2$ is a theorem, and we do not prove it here. Ulam asked for the limit of $\mathbb{E}\, l_n / \sqrt{n}$ in the early 1960s. Hammersley proved in 1972 that the limit exists. Logan and Shepp proved that it is at least $2$. At the same time, Vershik and Kerov showed that it is $2$ [@baikdeiftjohansson1999, Section 1]. Chapter 9 of A8 states the limit shape of a random diagram under the Plancherel measure. It draws a random diagram of size $1000$ against the limit curve.

The size of the error $l_n - 2\sqrt{n}$ is of the order $n^{1/6}$, and its law has a limit. We state this theorem and do not prove it. No proof in this volume uses it.

::: theorem thm:rskc-bdj (The theorem of Baik, Deift and Johansson, stated) {lean="none: Mathlib has no Painlevé transcendents; stated without proof"}
Let $u$ be the solution of the Painlevé II equation $u'' = 2u^3 + xu$ with $u(x) \sim -\operatorname{Ai}(x)$ as $x \to \infty$, where $\operatorname{Ai}$ is the Airy function. Let

$$ F(t) = \exp \Bigl( - \int_t^\infty (x - t)\, u(x)^2 \, dx \Bigr) . $$

Then for every real $t$,

$$ \lim_{n \to \infty} \Pr \Bigl( \frac{l_n - 2\sqrt{n}}{n^{1/6}} \le t \Bigr) = F(t) . $$
:::

This is Theorem 1.1 of [@baikdeiftjohansson1999]. The function $F$ is the distribution function of Tracy and Widom. Tracy and Widom found it first in random matrix theory. Take a random Hermitian matrix from the Gaussian unitary ensemble. Then $F$ is the limit law of its largest eigenvalue, centered and scaled [@baikdeiftjohansson1999, Section 1].

The proof starts from @thm:rskc-gessel. Its left side converges for every real $t$, since $u_k(n) \le n!$, and its right side is a determinant of entire functions. Put $t = \sqrt{s}$ with $s > 0$, and multiply by $e^{-s}$. Since $u_k(n)/n!$ is the probability that $l_n \le k$, we get

$$ \sum_{n \ge 0} e^{-s} \frac{s^n}{n!} \Pr(l_n \le k) = e^{-s} \det \bigl( I_{i - j}(2 \sqrt{s}) \bigr)_{i, j = 1}^{k} . $$

Let the length $N$ of the permutation be itself random, with the Poisson law of mean $s$. Then the left side is the probability that $l_N \le k$. The right side is a Toeplitz determinant, since its entries depend only on $i - j$. Baik, Deift and Johansson start from this determinant, and they say that the formula follows from the work of Gessel. They find its limit as $s$ and $k$ grow together. Their proof uses the steepest descent method for Riemann-Hilbert problems [@baikdeiftjohansson1999]. Romik's book [@romik2015] treats this subject, with the Plancherel measure, the limit shape and the theorem of Baik, Deift and Johansson.

::: check chk:rskc-random
1. Compute $\mathbb{E}\, l_4$ from the five shapes of $4$.
2. Which shapes $\lambda \vdash 4$ give $l_4(w)\, d_4(w) = 4$? How many permutations in $S_4$ have these shapes?
3. Use @thm:rskc-gessel with $k = 1$ to find the probability that $l_N \le 1$ when $N$ has the Poisson law of mean $s$.
:::
