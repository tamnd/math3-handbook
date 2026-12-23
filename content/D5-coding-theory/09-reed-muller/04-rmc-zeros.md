---
title: Zeros of polynomials
---

The distance $2^{m-r}$ is a fact about polynomials: a nonzero reduced polynomial of small degree cannot be 0 at too many points. We now prove it without codes, for every field, and then allow higher degrees in each variable.

## Points with coordinates 0 and 1

::: proposition prop:rmc-zeros (Nonzero values on the cube) {lean="none: an induction on the number of the variables of a polynomial that is multilinear; the proof is long"}
Let $0 \le r \le m$, and let $F$ be a field. Let $f \ne 0$ be a polynomial over $F$ in $m$ variables, of degree at most 1 in each variable and of total degree at most $r$. Then $f$ is nonzero at $2^{m-r}$ or more points of $\{0, 1\}^m$.
:::

::: proof
Use induction on $m$. For $m = 0$ the polynomial is a nonzero constant, and there is one point. Let $m \ge 1$ and write $f = g + x_m h$ as in @eq:rmc-split. The values of $f$ are those of $g$ at the points with $x_m = 0$, and those of $g + h$ at the points with $x_m = 1$. The polynomials $g$ and $g + h$ are not both zero.

Let $r = m$. One of $g$ and $g + h$ is nonzero, with degree at most $m - 1$ in $m - 1$ variables. By the induction hypothesis it is nonzero at one point or more. This is the claim.

Let $r \le m - 1$. If $g$ and $g + h$ are both nonzero, each has degree at most $r$, and so each is nonzero at $2^{m-1-r}$ or more points. Together this gives $2^{m-r}$. If exactly one of them is zero, then the other one is $h$ or $-h$. So $h \ne 0$, which needs $r \ge 1$, and $h$ has degree at most $r - 1$. Then $h$ is nonzero at $2^{(m-1) - (r-1)} = 2^{m-r}$ or more points.
:::

The monomial $x_1 x_2 \cdots x_r$ shows that the bound is sharp for every field. Over $\mathbb{F}_2$ the proposition is a second proof of @thm:rmc-distance.

## All points of a larger field

::: proposition prop:rmc-zeros-q (Zeros over $\mathbb{F}_q$)
Let $m \ge 1$, and let $f \ne 0$ be a polynomial over $\mathbb{F}_q$ in $m$ variables of total degree $d$. Then $f$ has at most $d q^{m-1}$ zeros in $\mathbb{F}_q^m$.
:::

::: proof
Use induction on $m$. For $m = 1$ a polynomial of degree $d$ has at most $d$ roots (@thm:pring-roots). Let $m \ge 2$ and sort $f$ by the powers of the last variable:
$$ f = h_0 + h_1 x_m + \dots + h_t x_m^t , \qquad h_t \ne 0 , $$
with polynomials $h_j$ in $x_1, \dots, x_{m-1}$. Then $\deg h_t \le d - t$.

Fix a point $x' \in \mathbb{F}_q^{m-1}$ and count the zeros $(x', x_m)$. If $h_t(x') = 0$, there are at most $q$ of them. By the induction hypothesis this happens for at most $(d - t) q^{m-2}$ points $x'$. If $h_t(x') \ne 0$, then $f(x', x_m)$ is a polynomial of degree $t$ in $x_m$, so it has at most $t$ zeros. There are at most $q^{m-1}$ such points. In all, there are at most $(d - t) q^{m-2} \cdot q + t q^{m-1} = d q^{m-1}$ zeros.
:::

::: lean prop:rmc-zeros-q
:::

For $d \le q$ the bound is sharp. Take $d$ different elements $\alpha_1, \dots, \alpha_d$ of $\mathbb{F}_q$ and the polynomial $(x_1 - \alpha_1) \cdots (x_1 - \alpha_d)$. For $d \ge q$ the bound says nothing, since there are only $q^m$ points. And a nonzero polynomial can then vanish everywhere: $x_1^q - x_1$ does.

::: example ex:rmc-two-bounds (The two bounds side by side)
Let $f = x_1 x_2 + x_3 x_4$, with $m = 4$ and total degree 2. By @prop:rmc-zeros it is nonzero at 4 or more points of $\{0, 1\}^4$, over every field. Over $\mathbb{R}$ the value is 0 only if both products are 0, and there are $16 - 9 = 7$ other points. Over $\mathbb{F}_2$ the point $(1, 1, 1, 1)$ is a zero too, and 6 points are left. Over $\mathbb{F}_5$ it has at most $2 \cdot 5^3 = 250$ zeros among all 625 points, by @prop:rmc-zeros-q.
:::

## Codes over larger fields

The definition of $\operatorname{RM}(r, m)$ makes sense over $\mathbb{F}_q$. We have $x^q = x$ for all $x \in \mathbb{F}_q$, so we may reduce each exponent to at most $q - 1$. Different reduced polynomials give different functions (@exr:rmc-dim-q). The generalized Reed-Muller code of order $r$ consists of the words $(f(x))_{x \in \mathbb{F}_q^m}$ for all polynomials $f$ of total degree at most $r$. Its length is $q^m$. For $q = 2$ it is $\operatorname{RM}(r, m)$. For $m = 1$ and $r \le q - 1$ it is the Reed-Solomon code $\operatorname{RS}_q[q, r + 1]$ of Chapter 7.

::: proposition prop:rmc-grm (Distance of the generalized codes) {lean="none: the theorem of Kasami, Lin and Peterson on the generalized codes is not in Mathlib; the proof is long"}
Let $m \ge 1$ and $0 \le r < m(q - 1)$. Write $r = a(q - 1) + b$ with integers $a \ge 0$ and $0 \le b < q - 1$. Then the generalized Reed-Muller code of order $r$ over $\mathbb{F}_q$ in $m$ variables has minimum distance
$$ d = (q - b) \, q^{m - a - 1} . $$ {#eq:rmc-grm}
:::

This is due to Kasami, Lin and Peterson [@kasami1968], and [@ghorpade2024, Section 2] states it with its history. For $r = m(q - 1)$ every function occurs, and the distance is 1.

For $r \le q - 2$ we have $a = 0$ and $b = r$, and the formula follows from @prop:rmc-zeros-q and its case of equality. For $q = 2$ we have $b = 0$ and $a = r$, and the formula gives $2^{m-r}$. The program of this chapter tried all polynomials in eight small cases with $q = 2, 3, 4, 5$, and the formula held each time. For example, the codes with $q = 3$, $m = 2$ and $r = 1, 2, 3$ have the distances 6, 3 and 2.

## A random test for zero {#sec:rmc-link-d3 link=D3}

Take a random point of $\mathbb{F}_q^m$. By @prop:rmc-zeros-q a nonzero polynomial of degree $d$ is 0 there with probability at most $d/q$. D3 proves this for every finite set of values, under the name [[schwartz-zippel-lemma|Schwartz-Zippel lemma]] (@thm:gmx-schwartz-zippel). It uses the lemma to test whether a graph has a perfect matching.

::: check chk:rmc-zeros
1. A nonzero polynomial over $\mathbb{F}_7$ in two variables has total degree 3. What does @prop:rmc-zeros-q say about its zeros?
2. Find the distance of the generalized Reed-Muller code of order 4 in two variables over $\mathbb{F}_4$.
3. Why does @prop:rmc-zeros need degree at most 1 in each variable?
:::
