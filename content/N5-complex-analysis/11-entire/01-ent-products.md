---
title: Infinite products
---

A product of infinitely many numbers is a limit of finite products, like a series. There is one difference. A limit $0$ can come from factors that all differ from $0$, as for $\prod 1/2$. Such a product says nothing about zeros, so we do not count it as convergent.

## Convergence

::: definition def:ent-infinite-product (Infinite product)
Let $p_1, p_2, \dots$ be complex numbers. The **infinite product** $\prod_{n=1}^{\infty} p_n$ *converges* when only finitely many $p_n$ are $0$, and when for some $n_0$ beyond the last zero factor the partial products $\prod_{n = n_0}^{N} p_n$ have a limit $Q \ne 0$ as $N \to \infty$. The value of the product is then
$$ \prod_{n=1}^{\infty} p_n = \lim_{N \to \infty} P_N , \qquad P_N = \prod_{n=1}^{N} p_n , $$
which is $p_1 \cdots p_{n_0 - 1} Q$. Otherwise the product diverges.
:::

::: lean def:ent-infinite-product
:::

The value of a convergent product is $0$ exactly when one of its factors is $0$. The definition does not depend on the choice of $n_0$. If the product converges, then $p_n = P_n/P_{n-1} \to Q/Q = 1$ for large $n$. So we write the factors as $p_n = 1 + a_n$ with $a_n \to 0$.

The two simplest cases telescope. The product $\prod_{n \ge 1} (1 + \frac{1}{n})$ has $P_N = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{N + 1}{N} = N + 1$, so it diverges. The product $\prod_{n \ge 2} (1 - \frac{1}{n^2})$ has the factors $\frac{(n - 1)(n + 1)}{n \cdot n}$, and
$$ \prod_{n=2}^{N} \Big( 1 - \frac{1}{n^2} \Big) = \frac{1 \cdot 3}{2 \cdot 2} \cdot \frac{2 \cdot 4}{3 \cdot 3} \cdots \frac{(N - 1)(N + 1)}{N \cdot N} = \frac{N + 1}{2N} \to \frac{1}{2} . $$
The difference is in the sizes of $a_n$: the series $\sum 1/n$ diverges and $\sum 1/n^2$ converges.

The next estimate compares a product with the sum of its $|a_n|$. For finitely many numbers $a_1, \dots, a_N$,
$$ \Big| \prod_{n=1}^{N} (1 + a_n) - 1 \Big| \le \prod_{n=1}^{N} (1 + |a_n|) - 1 \le e^{\sum_{n=1}^{N} |a_n|} - 1 . $$ {#eq:ent-product-bound}
The first inequality holds for $N = 1$. If it holds for $N$, write $P_{N+1} - 1 = (P_N - 1)(1 + a_{N+1}) + a_{N+1}$ and apply the triangle inequality. The second inequality follows from $1 + x \le e^{x}$ for $x \ge 0$.

::: theorem thm:ent-product-convergence (Absolutely convergent products)
Let $\sum_n |a_n| < \infty$. Then the product $\prod_n (1 + a_n)$ converges. Its value is $0$ exactly when $a_n = -1$ for some $n$.
:::

::: proof
Take $n_0$ with $\sum_{n \ge n_0} |a_n| \le \frac{1}{2}$. Then $|a_n| < 1$ for $n \ge n_0$, so no factor beyond $n_0$ is $0$. Put $Q_N = \prod_{n = n_0}^{N} (1 + a_n)$. By @eq:ent-product-bound, $|Q_N - 1| \le e^{1/2} - 1 < 0.65$, so $|Q_N| \le 2$ and $|Q_N| \ge 1 - 0.65 = 0.35$. For $M > N \ge n_0$,
$$ |Q_M - Q_N| = |Q_N| \, \Big| \prod_{n = N + 1}^{M} (1 + a_n) - 1 \Big| \le 2 \big( e^{\sum_{n > N} |a_n|} - 1 \big) . $$
The right side tends to $0$ as $N \to \infty$, so the $Q_N$ form a Cauchy sequence and have a limit $Q$. Since $|Q_N| \ge 0.35$, also $|Q| \ge 0.35$, and $Q \ne 0$.
:::

::: lean thm:ent-product-convergence
:::

For $a_n \ge 0$ the converse also holds. Expand the product: $\prod_{n \le N} (1 + a_n) \ge 1 + \sum_{n \le N} a_n$. So the product of $1 + a_n$ converges exactly when $\sum a_n$ converges. For complex $a_n$ the series $\sum a_n$ can converge while the product diverges (@exr:ent-products-converge).

Logarithms give a second view. If $|a_n| < 1$, the principal logarithm (@def:cps-principal-log) gives $1 + a_n = e^{\operatorname{Log}(1 + a_n)}$, and $P_N = \exp \sum_{n \le N} \operatorname{Log}(1 + a_n)$. By @prop:cps-log-series, $|\operatorname{Log}(1 + a) - a| \le |a|^2$ for $|a| \le \frac{1}{2}$. So for absolutely convergent $\sum a_n$ the series of logarithms converges absolutely too.

## Products of holomorphic functions

::: theorem thm:ent-product-holomorphic (Products of holomorphic functions)
Let $U$ be open and $f_n = 1 + g_n$ holomorphic on $U$. Assume that $\sum_n \sup_K |g_n| < \infty$ for each compact $K \subseteq U$. Then:

1. The partial products $F_N = f_1 \cdots f_N$ converge locally uniformly on $U$ to a holomorphic function $F$.
2. A point $a \in U$ is a zero of $F$ exactly when it is a zero of some $f_n$. Its order as a zero of $F$ is the sum of its orders as a zero of the $f_n$, and only finitely many of these are positive.
3. On the set where $F \ne 0$,
$$ \frac{F'}{F} = \sum_{n=1}^{\infty} \frac{f_n'}{f_n} , $$ {#eq:ent-log-derivative}
and the series converges locally uniformly there.
:::

::: proof
1. Let $K$ be compact and $S = \sum_n \sup_K |g_n|$. By @eq:ent-product-bound, $|F_N| \le e^{S}$ on $K$, and for $M > N$
$$ |F_M - F_N| \le |F_N| \, \Big| \prod_{n = N + 1}^{M} f_n - 1 \Big| \le e^{S} \big( e^{\sum_{n > N} \sup_K |g_n|} - 1 \big) \quad \text{on } K . $$
So $(F_N)$ is uniformly Cauchy on $K$. The limit $F$ is holomorphic by @thm:cif-weierstrass.

2. Let $a \in U$, and take a closed disc $K \subseteq U$ about $a$. Choose $n_0$ with $\sum_{n \ge n_0} \sup_K |g_n| \le \frac{1}{2}$. The proof of @thm:ent-product-convergence shows that $Q_N = \prod_{n = n_0}^{N} f_n$ converges uniformly on $K$ to a function $Q$ with $|Q| \ge 0.35$. On the interior of $K$ we have $F = f_1 \cdots f_{n_0 - 1} \, Q$, and $Q$ has no zeros. So the zeros of $F$ near $a$ are those of the first $n_0 - 1$ factors, and their orders add (@prop:cif-factor).

3. On the interior of $K$, minus the zeros of $f_1, \dots, f_{n_0 - 1}$,
$$ \frac{F'}{F} = \sum_{n < n_0} \frac{f_n'}{f_n} + \frac{Q'}{Q} , \qquad \frac{Q_N'}{Q_N} = \sum_{n = n_0}^{N} \frac{f_n'}{f_n} . $$
By @thm:cif-weierstrass, $Q_N' \to Q'$ locally uniformly. Since $|Q_N| \ge 0.35$, the quotients $Q_N'/Q_N$ converge locally uniformly to $Q'/Q$.
:::

::: lean thm:ent-product-holomorphic
:::

The formula @eq:ent-log-derivative is the reason why products and sums are close: the logarithmic derivative (@def:argp-log-derivative) turns a product into a sum. @sec:ent-sine uses it for the sine.

::: check chk:ent-products
1. Does $\prod_{n \ge 1} (1 + \frac{1}{n^3})$ converge? Does $\prod_{n \ge 1} (1 - \frac{1}{n + 1})$ converge?
2. Show that $\prod_{n \ge 1} (1 + \frac{z}{n^2})$ is an entire function, and find its zeros.
3. Let $F = \prod_{n \ge 1} (1 - z^2/n^2)$. Write $F'/F$ as a series.
:::
