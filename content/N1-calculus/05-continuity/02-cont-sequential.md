---
title: The sequential criterion
---

Go back to the function $H$ of @ex:cont-no-limit, with $H(x) = 0$ for $x < 0$ and $H(x) = 1$ for $x \ge 0$. Walk toward 0 along the sequence $x_n = -1/n$: the values $H(x_n)$ are $0, 0, 0, \dots$, with the limit 0. Walk toward 0 along $y_n = 1/n$: the values are $1, 1, 1, \dots$, with the limit 1. Two paths to the same point give two different limits, and that is a short proof that $H$ has no limit at 0.

This idea works in general. A limit of a function is a statement about all points near $a$ at the same time. A limit of a sequence is a statement about one path to $a$. The function has the limit $L$ exactly when every path gives $L$.

::: theorem thm:sequential-criterion (Sequential criterion)
Let $f : D \to \mathbb{R}$, and let $a$ be as in @def:function-limit. Then $\lim_{x \to a} f(x) = L$ if and only if $f(x_n) \to L$ for every sequence $(x_n)$ of points of $D$ with $x_n \ne a$ for all $n$ and $x_n \to a$.
:::

::: proof
Suppose first that $\lim_{x \to a} f(x) = L$, and let $(x_n)$ be a sequence in $D$ with $x_n \ne a$ and $x_n \to a$. Let $\varepsilon > 0$. The limit of $f$ gives a $\delta > 0$ such that $|f(x) - L| < \varepsilon$ when $x \in D$ and $0 < |x - a| < \delta$. Since $x_n \to a$, there is an $N$ with $|x_n - a| < \delta$ for $n \ge N$, and $x_n \ne a$ gives $0 < |x_n - a|$. So $|f(x_n) - L| < \varepsilon$ for $n \ge N$, and $f(x_n) \to L$.

For the converse we prove the contrapositive. Suppose that $f(x)$ does not tend to $L$ as $x \to a$. Then the definition fails for some $\varepsilon > 0$: for this $\varepsilon$ no $\delta$ works. In particular $\delta = 1/n$ does not work, for each $n \ge 1$. So there is a point $x_n \in D$ with
$$ 0 < |x_n - a| < \frac1n \quad\text{and}\quad |f(x_n) - L| \ge \varepsilon . $$
The sequence $(x_n)$ lies in $D$, has $x_n \ne a$, and tends to $a$, by the squeeze theorem (@thm:squeeze). But $f(x_n)$ stays at least $\varepsilon$ away from $L$, so $f(x_n)$ does not tend to $L$.
:::

::: lean thm:sequential-criterion
:::

The first half of the proof is a direct check. The second half needs one $x_n$ for each $n$, and it chooses one from each of infinitely many nonempty sets; that is the countable choice of F1, Chapter 10. The theorem has two uses, one for each direction.

::: corollary cor:cont-no-limit-test (A test for no limit)
If there are two sequences $(x_n)$ and $(y_n)$ in $D$, with all terms different from $a$ and both tending to $a$, such that $f(x_n)$ and $f(y_n)$ converge to different limits, then $\lim_{x \to a} f(x)$ does not exist. The same holds if there is one such sequence for which $f(x_n)$ does not converge.
:::

::: proof
If $\lim_{x \to a} f(x) = L$, then @thm:sequential-criterion gives $f(x_n) \to L$ and $f(y_n) \to L$, and the limit of a sequence is unique (@thm:limit-unique).
:::

::: lean cor:cont-no-limit-test
:::

::: example ex:cont-sequential-no-limit (Functions with no limit)
1. Let $g(x) = 1/x$ for $x \ne 0$. The sequence $x_n = 1/n$ tends to 0, and $g(x_n) = n$ does not converge. So $g$ has no limit at 0.
2. The Dirichlet function is $D(x) = 1$ for rational $x$ and $D(x) = 0$ for irrational $x$. Let $a$ be any number. By the density of the rationals (@thm:reals-rationals-dense) there is a rational $x_n$ with $a < x_n < a + 1/n$. In the same way there is an irrational $y_n$ with $a < y_n < a + 1/n$: take a rational $q \ne 0$ with $a/\sqrt2 < q < (a + 1/n)/\sqrt2$, and put $y_n = q\sqrt2$, which is irrational because $\sqrt2$ is. Then $D(x_n) = 1$ and $D(y_n) = 0$ for all $n$, so $D$ has no limit at any point.
3. (Uses $\sin$; Chapter 16 defines it.) Let $s(x) = \sin(1/x)$ for $x \ne 0$. Along $x_n = 1/(2\pi n + \pi/2)$ the values are $\sin(2\pi n + \pi/2) = 1$, and along $y_n = 1/(2\pi n)$ they are $0$. So $s$ has no limit at 0. @fig:cont-failures (c) shows the graph.
:::

The other direction moves theorems about sequences to theorems about functions. Each fact in Chapter 2 about limits of sequences gives a fact about limits of functions, with the same proof for all of them. Take a sequence $x_n \to a$, apply the fact for sequences to $f(x_n)$, and use @thm:sequential-criterion. The next section does this for sums, products and quotients.

::: remark rem:cont-sequential-variants (Other kinds of limits)
The same proof gives a sequential criterion for the other limits of @sec:cont-function-limits. For a one-sided limit from the right, use sequences with $x_n > a$. For a limit at infinity, use sequences with $x_n \to \infty$; in the second half of the proof choose $x_n > n$ in place of $|x_n - a| < 1/n$. For $\lim_{x \to a} f(x) = \infty$, the conclusion becomes $f(x_n) \to \infty$ (@def:tends-to-infinity).
:::

::: pitfall pit:cont-one-sequence
One sequence is not enough to prove a limit. Along $x_n = 1/n$ the Dirichlet function has $D(x_n) = 1$ for all $n$, so $D(x_n) \to 1$, but $D$ has no limit at 0. The criterion asks for every sequence that tends to $a$. A computer that evaluates $f$ at $a + 10^{-k}$ for $k = 1, 2, 3, \dots$ tests one sequence, so its table is evidence for a limit and never a proof.
:::

::: check chk:cont-sequential
1. Use two sequences to show that $\lim_{x \to 0} \dfrac{|x|}{x}$ does not exist.
2. The function $f(x) = x^2$ has the limit 9 at 3. What does @thm:sequential-criterion say about $f(3 + (-1)^n/n)$?
3. In the proof of the converse, why must $x_n \ne a$? Which part of @def:function-limit does it use?
:::
