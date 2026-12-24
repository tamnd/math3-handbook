---
title: The reals and the p-adic numbers
---

The rational numbers carry two kinds of metrics: the usual distance $|x - y|$ and, for each prime $p$, the $p$-adic distance $|x - y|_p$ of Chapter 1. Each of them gives a completion of $\mathbb{Q}$. The usual distance gives $\mathbb{R}$, and the $p$-adic distance gives a field of a new kind.

## The real numbers as a completion

Since $\mathbb{Q}$ is dense in the complete space $\mathbb{R}$ (@thm:reals-rationals-dense), the line $\mathbb{R}$ is a completion of $\mathbb{Q}$. By @thm:cmpl-completion-exists it is the only one up to an isometry that fixes the rational numbers. This uses the real numbers, which N1 takes from an axiom and builds with Dedekind cuts (@def:reals-dedekind-cut).

The construction of the completion offers a second way to build $\mathbb{R}$ from $\mathbb{Q}$, and Cantor and Méray used it. There is one difficulty. A metric takes real values, so we cannot use the metric $\widehat{d}$ of @eq:cmpl-completion-metric before we have the real numbers. The construction avoids the difficulty by working with rational numbers only. A sequence of rationals is a Cauchy sequence when for each rational $\varepsilon > 0$ there is an $N$ with $|x_m - x_n| < \varepsilon$ for $m, n \ge N$. Two such sequences are equivalent when $|x_n - y_n|$ tends to $0$ in the same sense. A real number is a class of equivalent Cauchy sequences of rationals. The sum and the product of two classes are the classes of the sums $x_n + y_n$ and the products $x_n y_n$. A class is positive when its sequences satisfy $x_n > c$ for some rational $c > 0$ and all large $n$.

One checks that these operations are well defined, that they make the classes an ordered field, and that each Cauchy sequence of classes converges. A complete ordered field is unique up to an isomorphism (@prop:reals-unique-field), so the classes and the Dedekind cuts give the same real numbers. The cuts make the supremum easy to find, and the Cauchy sequences make the arithmetic easy. The sequences also show that the same method builds other fields from $\mathbb{Q}$, with another distance in place of the usual one.

## The p-adic numbers

Fix a prime $p$. By Chapter 1, the $p$-adic distance $|x - y|_p$ is a metric on $\mathbb{Q}$, and in fact an ultrametric.

::: definition def:cmpl-p-adic-numbers (p-adic numbers)
The completion of $\mathbb{Q}$ for the $p$-adic distance is the space $\mathbb{Q}_p$ of the **p-adic numbers**. The closed unit ball $\mathbb{Z}_p = \{ \xi \in \mathbb{Q}_p : |\xi|_p \le 1 \}$ is the set of the **p-adic integers**. Here $|\xi|_p$ is the distance from $\xi$ to $0$ in $\mathbb{Q}_p$.
:::

::: lean def:cmpl-p-adic-numbers
:::

The sum and the product of rational numbers extend to $\mathbb{Q}_p$ as for the real numbers. The sum of the classes of $(x_n)$ and $(y_n)$ is the class of $(x_n + y_n)$, and the product is the class of $(x_n y_n)$. With these operations $\mathbb{Q}_p$ is a field, and the rules $|\xi \eta|_p = |\xi|_p |\eta|_p$ and $|\xi + \eta|_p \le \max(|\xi|_p, |\eta|_p)$ hold there (@exr:cmpl-qp-field). In particular $\mathbb{Q}_p$ is an ultrametric space. The field $\mathbb{Q}_p$ differs from $\mathbb{R}$ in many ways. The last part of this section shows one: in $\mathbb{Q}_5$ the number $-1$ has a square root, so $\mathbb{Q}_5$ is not an ordered field.

A $p$-adic integer has digits in base $p$, as a real number has decimal digits, with one change: the digits run to the left. For digits $c_k \in \{0, 1, \dots, p - 1\}$, the partial sums $s_n = c_0 + c_1 p + \dots + c_{n-1} p^{n-1}$ are integers with $|s_{n+1} - s_n|_p = |c_n p^n|_p \le p^{-n}$. By @prop:cmpl-geometric-steps they form a Cauchy sequence, so the series
$$ c_0 + c_1 p + c_2 p^2 + \cdots $$
converges in $\mathbb{Q}_p$, and its limit lies in $\mathbb{Z}_p$. For instance, the digits $p - 1, p - 1, \dots$ give $s_n = p^n - 1$, and the limit is $-1$, as in @ex:ms-2-adic-series for $p = 2$. Each element of $\mathbb{Z}_p$ is the sum of such a series with unique digits (@exr:cmpl-completion-examples for $p = 2$). Two $p$-adic integers are close when they agree in many digits from the right: $|\xi - \eta|_p \le p^{-k}$ exactly when their first $k$ digits agree.

## A square root of $-1$ in the 5-adic numbers

No real number has square $-1$. In $\mathbb{Q}_5$ there is one, and we find it digit by digit. The first digit must solve $x^2 + 1 \equiv 0 \pmod 5$, and $x = 2$ does, since $2^2 + 1 = 5$. The next step finds a solution modulo $25$ that agrees with $2$ modulo $5$, and so on. This method of lifting a solution from $p^k$ to $p^{k+1}$ is the lemma of Hensel.

::: proposition prop:cmpl-hensel-five (A square root of $-1$ in $\mathbb{Q}_5$)
There are integers $x_1 = 2$, $x_2 = 7$, $x_3 = 57$, $x_4 = 182$, $\dots$ with
$$ x_k^2 + 1 \equiv 0 \pmod{5^k} \quad \text{and} \quad x_{k+1} \equiv x_k \pmod{5^k} $$
for each $k$. They form a Cauchy sequence for the 5-adic distance, and its limit $\xi \in \mathbb{Z}_5$ satisfies $\xi^2 = -1$.
:::

::: proof
We build the $x_k$ by induction. Let $x_k^2 + 1 = 5^k c$ with an integer $c$, and let $x_k \equiv 2 \pmod 5$. Look for $x_{k+1} = x_k + t\, 5^k$ with $t \in \{0, 1, 2, 3, 4\}$. Then
$$ x_{k+1}^2 + 1 = 5^k (c + 2 x_k t) + t^2 5^{2k} . $$
The last term is divisible by $5^{k+1}$, so we need $c + 2 x_k t \equiv 0 \pmod 5$. Since $2 x_k \equiv 4 \equiv -1 \pmod 5$, the condition is $c - t \equiv 0$, and $t$ is the remainder of $c$ modulo $5$. This gives $x_{k+1}$, and $x_{k+1} \equiv x_k \equiv 2 \pmod 5$. For $x_1 = 2$ we have $c = 1$, so $t = 1$ and $x_2 = 7$. Then $50 = 25 \cdot 2$ gives $t = 2$ and $x_3 = 57$, and $3250 = 125 \cdot 26$ gives $t = 1$ and $x_4 = 182$.

By construction $|x_{k+1} - x_k|_5 \le 5^{-k}$, so $(x_k)$ is a Cauchy sequence by @prop:cmpl-geometric-steps, with a limit $\xi$ in $\mathbb{Q}_5$. Each $x_k$ is an integer, so $|x_k|_5 \le 1$ and $|\xi|_5 \le 1$. The product in $\mathbb{Q}_5$ is the class of the products, so $\xi^2 + 1$ is the limit of $x_k^2 + 1$. Since $|x_k^2 + 1|_5 \le 5^{-k} \to 0$, this limit is $0$, and $\xi^2 = -1$.
:::

::: lean prop:cmpl-hensel-five
:::

The digits of $\xi$ in base 5 are the numbers $t$ of the proof, as in @fig:cmpl-five-adic-digits:
$$ \xi = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 + 4 \cdot 5^5 + 2 \cdot 5^6 + 3 \cdot 5^7 + \cdots . $$
The other square root is $-\xi$, with the first digit $3$. In $\mathbb{Q}_3$ there is no square root of $-1$, since already $x^2 + 1 \equiv 0 \pmod 3$ has no solution (@exr:cmpl-squares-qp). So the fields $\mathbb{Q}_3$, $\mathbb{Q}_5$ and $\mathbb{R}$ are all different completions of the same field $\mathbb{Q}$.

::: figure fig:cmpl-five-adic-digits {fig=n3-cmpl-five-adic-digits width=0.75}
The 5-adic square root of $-1$ that starts with the digit $2$. Row $k$ shows $x_k$, the root of $x^2 + 1$ modulo $5^k$, in base 5 with the lowest digit on the right. Each row keeps the digits of the row above and adds one new digit on the left, shaded.
:::

## Computing the digits

The proof is an algorithm. For an odd prime $p$ and an integer $a$, it lifts a root of $x^2 \equiv a$ modulo $p$ to roots modulo each power of $p$, provided that $p$ does not divide the first root.

::: algorithm alg:cmpl-hensel (Hensel lifting of a square root)
1. given an odd prime $p$, an integer $a$, an integer $x$ with $x^2 \equiv a \pmod p$ and $p \nmid x$, and a number $k \ge 1$
2. for $j = 1, 2, \dots, k - 1$
3. | set $c = (x^2 - a)/p^j$, an integer
4. | set $t = -c\,(2x)^{-1}$ modulo $p$, with the inverse of $2x$ modulo $p$
5. | set $x = x + t\, p^j$
6. return $x$, a root of $x^2 \equiv a \pmod{p^k}$
:::

Step 4 needs $2x$ to have an inverse modulo $p$, and this holds since $p$ is odd and does not divide $x$. Each step costs a few operations on numbers of about $k$ digits in base $p$. The Go package uses the integers of any size of `math/big`, so that the roots are exact. The loop body is:

```go file=examples/N3/padic/hensel.go region=lift
// x^2 - a = p^j c; find t with x + t p^j a root modulo p^(j+1).
c.Mul(x, x).Sub(c, a).Quo(c, pj)
inv.ModInverse(t.Lsh(x, 1), P) // the inverse of 2x modulo p
t.Mul(c, inv).Neg(t).Mod(t, P) // t = -c / (2x) modulo p
x.Add(x, t.Mul(t, pj))
pj.Mul(pj, P)
```

The tests compute the first twenty digits of both 5-adic square roots of $-1$. The root that starts with $2$ has the digits $2, 1, 2, 1, 3, 4, 2, 3, 0, 3, 2, 2, 0, 4, 1, 3, 2, 4, 0, 4$, lowest first. The tests also check that $x_k$ and the number with the first $k$ digits of the root that starts with $3$ add up to $5^k$. They also lift square roots of $2$ modulo powers of $7$ and of $-1$ modulo powers of $13$.

::: check chk:cmpl-reals-padics
1. Find the 5-adic distance between $x_3 = 57$ and $x_4 = 182$, and between $57$ and the root $\xi$.
2. Which rational number has the 3-adic digits $2, 2, 2, \dots$? Which has the digits $1, 0, 1, 0, \dots$?
3. Start the lifting with $x_1 = 3$ for $p = 5$ and $a = -1$, and compute $x_2$ and $x_3$.
:::
