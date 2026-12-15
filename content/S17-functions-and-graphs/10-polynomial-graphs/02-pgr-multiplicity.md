---
title: "Roots and their multiplicity"
---

The roots of a polynomial are the points where its graph meets the $x$-axis. At some roots the graph crosses the axis, and at others it only touches it. The difference comes from the number of times the factor $x - a$ divides the polynomial. In this section we define this number and prove what it does to the graph.

## The multiplicity of a root

By the factor theorem (@thm:rft-factor), $a$ is a root of $p$ exactly when $x - a$ divides $p$. Sometimes a higher power of $x - a$ divides $p$ as well. For example,
$$ x^4 - 2x^3 + 2x - 1 = (x - 1)^3 (x + 1). $$
Here $(x - 1)^3$ divides the polynomial, and the quotient $x + 1$ is not 0 at $x = 1$.

::: definition def:pgr-multiplicity (Multiplicity of a root)
Let $p$ be a polynomial that is not the zero polynomial, and let $k \ge 1$ be a whole number. The root $a$ of $p$ has the multiplicity $k$ when $p(x) = (x - a)^k q(x)$ for a polynomial $q$ with $q(a) \ne 0$.
:::

The **multiplicity** of a root counts how often the factor $x - a$ occurs. A root of multiplicity 1 is a simple root, a root of multiplicity 2 is a double root, as in @def:qf-double-root, and a root of multiplicity 3 is a triple root. In the example above, 1 is a triple root and $-1$ is a simple root.

Every root has a multiplicity. Divide $p$ by $x - a$, then divide the quotient by $x - a$ again, and go on while the quotient has the root $a$. Each step lowers the degree by 1, so the process stops. The number of divisions is the multiplicity. The next proposition shows that no other way of writing $p$ gives a different number.

::: proposition prop:pgr-mult-unique (The multiplicity is unique)
If $p(x) = (x - a)^k q(x) = (x - a)^m s(x)$ with $q(a) \ne 0$ and $s(a) \ne 0$, then $k = m$.
:::

::: proof
Suppose that $k < m$. Then $(x - a)^k \big(q(x) - (x - a)^{m - k} s(x)\big)$ is the zero polynomial. A product of two nonzero polynomials is not the zero polynomial, since by @prop:pgr-leading-product its leading coefficient is a product of two nonzero numbers. As $(x - a)^k$ is not zero, $q(x) = (x - a)^{m - k} s(x)$. Put $x = a$: since $m - k \ge 1$, $q(a) = 0$. This contradicts $q(a) \ne 0$. In the same way $m < k$ is impossible. So $k = m$.
:::

::: example ex:pgr-mult-find (Multiplicity by repeated division)
Find the multiplicity of the root 2 of $p(x) = x^4 - 5x^3 + 6x^2 + 4x - 8$.

Divide by $x - 2$ with synthetic division (@thm:pdiv-synthetic). The coefficients $1, -5, 6, 4, -8$ give the quotient $x^3 - 3x^2 + 4$ and the remainder 0. The quotient again has the root 2: $8 - 12 + 4 = 0$. Divide again: the quotient is $x^2 - x - 2$. Its value at 2 is $4 - 2 - 2 = 0$, so divide once more: the quotient is $x + 1$, and its value at 2 is $3 \ne 0$. So
$$ p(x) = (x - 2)^3 (x + 1), $$
and 2 is a triple root.
:::

## Counting roots with multiplicity

Chapter 8 proved that a polynomial of degree $n$ has at most $n$ roots (@thm:rft-at-most-n). When we count each root as often as its multiplicity says, the bound still holds. We need a lemma first.

::: lemma lem:pgr-other-root (A factor at another root)
Let $a \ne b$, and let $(x - b)^j$ divide $(x - a)^k q(x)$, where $j \ge 0$ and $k \ge 0$. Then $(x - b)^j$ divides $q(x)$.
:::

::: proof
We use induction on $j$. For $j = 0$ there is nothing to prove. Let $j \ge 1$, and suppose that the lemma holds for $j - 1$. Since $x - b$ divides $(x - a)^k q(x)$, the number $b$ is a root of it: $(b - a)^k q(b) = 0$. As $b - a \ne 0$, we get $q(b) = 0$. By the factor theorem, $q(x) = (x - b) q_1(x)$. Now $(x - b)^j u(x) = (x - a)^k (x - b) q_1(x)$ for some polynomial $u$. Cancel one factor $x - b$, as in the proof of @prop:pgr-mult-unique: $(x - b)^{j - 1} u(x) = (x - a)^k q_1(x)$. By the induction hypothesis, $(x - b)^{j - 1}$ divides $q_1(x)$. So $(x - b)^j$ divides $(x - b) q_1(x) = q(x)$.
:::

::: theorem thm:pgr-count (Roots counted with multiplicity)
Let $p$ have degree $n \ge 1$, and let $a_1, \dots, a_m$ be different roots of $p$ with the multiplicities $k_1, \dots, k_m$. Then
$$ p(x) = (x - a_1)^{k_1} (x - a_2)^{k_2} \cdots (x - a_m)^{k_m} \, s(x) $$
for a polynomial $s$, and $k_1 + k_2 + \dots + k_m \le n$.
:::

::: proof
We show by induction on $i$ that $(x - a_1)^{k_1} \cdots (x - a_i)^{k_i}$ divides $p$. For $i = 1$ this is the definition of $k_1$. Suppose that $p = (x - a_1)^{k_1} \cdots (x - a_i)^{k_i} t(x)$. The factor $(x - a_{i + 1})^{k_{i + 1}}$ divides $p$. Apply @lem:pgr-other-root $i$ times, once for each of $a_1, \dots, a_i$: it divides $t$. This finishes the induction. Compare the degrees in the final product: $k_1 + \dots + k_m + \deg s = n$, so $k_1 + \dots + k_m \le n$.
:::

For example, $x^4 - 5x^3 + 6x^2 + 4x - 8$ has the triple root 2 and the simple root $-1$, and $3 + 1 = 4$ is the degree.

## Crossing and touching

Near a number where a polynomial is not 0, the polynomial keeps its sign. This is the tool for the main theorem of the section.

::: lemma lem:pgr-near (A polynomial keeps its sign near a point)
Let $q$ be a polynomial with $q(a) \ne 0$. Then there is a number $\delta > 0$ such that $q(x)$ has the sign of $q(a)$ for every $x$ with $|x - a| < \delta$.
:::

::: proof
Put $x = a + t$ and multiply out. This writes $q(x) - q(a)$ as a polynomial in $t$ with the constant term 0, since $t = 0$ gives 0:
$$ q(x) - q(a) = c_1 t + c_2 t^2 + \dots + c_d t^d. $$
Let $B = |c_1| + |c_2| + \dots + |c_d|$. If $B = 0$, then $q$ is the constant $q(a)$, and any $\delta$ works. Otherwise let $\delta$ be the smaller of 1 and $\frac{|q(a)|}{B}$. For $|t| < \delta$ we have $|t|^i \le |t|$ for each $i \ge 1$, so
$$ |q(x) - q(a)| \le B |t| < B \delta \le |q(a)|. $$
A number that differs from $q(a)$ by less than $|q(a)|$ has the sign of $q(a)$.
:::

::: theorem thm:pgr-cross-touch (Crossing and touching)
Let $a$ be a root of $p$ with the multiplicity $k$.

1. If $k$ is odd, then $p$ changes its sign at $a$: on one side of $a$, near $a$, the values are positive, and on the other side they are negative. The graph crosses the $x$-axis at $a$.
2. If $k$ is even, then $p$ has the same sign on both sides of $a$, near $a$. The graph touches the $x$-axis at $a$ and turns back.
:::

::: proof
Write $p(x) = (x - a)^k q(x)$ with $q(a) \ne 0$. By @lem:pgr-near there is a $\delta > 0$ such that $q(x)$ has the sign of $q(a)$ for $|x - a| < \delta$. For such $x$ with $x \ne a$, the sign of $p(x)$ is the sign of $q(a)$ times the sign of $(x - a)^k$. For $x > a$ the power $(x - a)^k$ is positive. For $x < a$ it is negative when $k$ is odd, and positive when $k$ is even. This gives both parts.
:::

The multiplicity also changes the shape near the root. @fig:pgr-mult shows $y = (x + 1)(x - 1)^k$ for $k = 1, 2, 3$. At a simple root the graph crosses at an angle, like a line. At a double root it touches the axis like a parabola. At a triple root it crosses, but it is flat there, like the graph of $y = x^3$ at 0. In each case the graph near $a$ looks like the graph of $q(a)(x - a)^k$, a moved copy of the power $x^k$.

::: figure fig:pgr-mult {fig=s17-pgr-mult width=1}
The graphs of $y = (x + 1)(x - 1)^k$ near the root 1. (a) For $k = 1$ the graph crosses at an angle. (b) For $k = 2$ it touches the axis and turns back. (c) For $k = 3$ it crosses and is flat at the crossing.
:::

::: example ex:pgr-cross-touch (Reading the roots)
For $p(x) = (x + 3)^2 (x - 1)(x - 4)^3$: at $-3$ the graph touches the axis, at 1 it crosses at an angle, and at 4 it crosses and is flat there. The degree is $2 + 1 + 3 = 6$, and the leading term is $x^6$, so the graph goes up at both ends.
:::

::: pitfall pit:pgr-flat-cross (A flat crossing is still a crossing)
Near a triple root the graph is so flat that a quick drawing may show it lying on the axis, or touching it. But the sign changes at a root of odd multiplicity. For $y = x^3$ the value at $-0.1$ is $-0.001$, which is negative. The graph is below the axis on the left of 0 and above it on the right.
:::

::: check chk:pgr-multiplicity
1. Find the roots and their multiplicities: $x^3 (x - 2)^2$, $x^3 - 3x - 2$ and $x^4 - 8x^2 + 16$.
2. At which roots does the graph of $(x - 1)^4 (x + 2)^5 (x - 3)$ cross the $x$-axis?
3. Find a polynomial of degree 5 with the double root 0 and the triple root 1, and with the leading coefficient $-2$.
:::
