---
title: A curve of degree 4
---

## One missing monomial

Let $k$ be a field, and let $C \subset \mathbb{P}^3_k$ be the image of
$$ \mathbb{P}^1_k \to \mathbb{P}^3_k , \qquad (s : t) \mapsto (s^4 : s^3t : st^3 : t^4) . $$ {#eq:sfin-quartic}
By @exr:cpsp-rational-quartic this map is a closed immersion, and $\mathcal{O}_C(1)$ is the sheaf $\mathcal{O}(4)$ of $\mathbb{P}^1$. So $H^0(C, \mathcal{O}_C(1))$ is the space of the forms of degree $4$ in $s$ and $t$. It has dimension $5$. The linear forms on $\mathbb{P}^3$ give only the four monomials in @eq:sfin-quartic. The section $s^2t^2$ is no restriction of a linear form (@fig:sfin-quartic).

::: figure fig:sfin-quartic {fig=g14-sfin-quartic width=0.95}
The exponents $e$ of the monomials $s^{4m-e}t^e$ in $H^0(C, \mathcal{O}_C(m))$. A filled dot is the restriction of a monomial of degree $m$ on $\mathbb{P}^3$. For $m = 1$ the exponent $2$ is missing. For $m = 2$ and $m = 3$ no exponent is missing.
:::

Cohomology measures the gap. Let $\mathcal{I}$ be the ideal sheaf of $C$, let $m \in \mathbb{Z}$, and let $S_m$ be the space of the forms of degree $m$ on $\mathbb{P}^3$. The group $H^1(\mathbb{P}^3, \mathcal{O}(m))$ is $0$ by @thm:cpsp-cohomology. So the sequence $0 \to \mathcal{I}(m) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ gives the exact sequence
$$ 0 \to H^0(\mathcal{I}(m)) \to S_m \to H^0(\mathcal{O}_C(m)) \to H^1(\mathcal{I}(m)) \to 0 . $$ {#eq:sfin-gap}
So $H^1(\mathbb{P}^3, \mathcal{I}(m))$ is the space of the sections of $\mathcal{O}_C(m)$ modulo the restrictions of forms. We have found $h^1(\mathcal{I}(1)) = 1$.

## The gap closes

Which exponents occur for a larger $m$? A monomial of degree $m$ in $x_0, x_1, x_2, x_3$ restricts to $s^{4m-e}t^e$, where $e$ is a sum of $m$ numbers from $\{0, 1, 3, 4\}$. Two numbers give all sums from $0$ to $8$:
$$ 0, \quad 1, \quad 2 = 1 + 1, \quad 3, \quad 4, \quad 5 = 1 + 4, \quad 6 = 3 + 3, \quad 7 = 3 + 4, \quad 8 = 4 + 4 . $$
If $m$ numbers give all sums from $0$ to $4m$ and $m \geq 2$, then one more number $0$ or $4$ gives all sums from $0$ to $4m + 4$. So $h^1(\mathcal{I}(m)) = 0$ for all $m \geq 2$. For $m \leq 0$ it is $0$ too, because $H^0(\mathcal{O}_C(m))$ is $0$ or has only the constants. In total one class is missing, in one degree.

Is this a law or luck? Let us take $d \geq 3$ and the curve $C_d$ that is the image of
$$ (s : t) \mapsto (s^d : s^{d-1}t : st^{d-1} : t^d) . $$
For each $m \geq 0$ take $j$ of the $m$ numbers from $\{d - 1, d\}$ and the other $m - j$ from $\{0, 1\}$. Their sums are all integers from $j(d - 1)$ to $jd + m - j$. This is a block $B_j$. Between $B_j$ and $B_{j+1}$ there are
$$ (j + 1)(d - 1) - (jd + m - j) - 1 = d - 2 - m $$
integers, if this number is positive. There are $m$ such spaces between blocks. The map is a closed immersion with $\mathcal{O}_{C_d}(1) = \mathcal{O}(d)$, by the same rings as for $d = 4$. So the ideal sheaf $\mathcal{I}_d$ has
$$ h^1(\mathcal{I}_d(m)) = m(d - 2 - m) \quad \text{for } 0 \leq m \leq d - 2 , \qquad h^1(\mathcal{I}_d(m)) = 0 \quad \text{otherwise.} $$ {#eq:sfin-gaps}

| $d$ | $m = 0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $3$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $4$ | $0$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $5$ | $0$ | $2$ | $2$ | $0$ | $0$ | $0$ |
| $6$ | $0$ | $3$ | $4$ | $3$ | $0$ | $0$ |
| $7$ | $0$ | $4$ | $6$ | $6$ | $4$ | $0$ |

The program `examples/G14/regularity` finds the same numbers from the ranks of the maps $S_m \to H^0(\mathcal{O}_{C_d}(m))$ in @eq:sfin-gap.

## Two questions

In each row the gaps stop, but no bound works for all rows. *Why must such gaps stop, and where?*

Section 4.2 answers the first question, for each coherent sheaf $\mathcal{F}$ on a projective scheme: the groups $H^i(\mathcal{F}(m))$ are finite, and those with $i > 0$ are $0$ for all large $m$. Section 4.7 answers the second question. It attaches a number to $\mathcal{F}$ that says where the zeros begin, and for $\mathcal{I}_d$ this number is $d - 1$.

::: check chk:sfin-opening

1. Which exponents are missing for $C_5$ and $m = 1, 2, 3$?
2. On $C$ the product of $s^2t^2$ with each of the four coordinates is the restriction of a form of degree $2$ on $\mathbb{P}^3$. Find these forms. What does this say about the class of $s^2t^2$ in $H^1(\mathcal{I}(1))$?
3. The twisted cubic is $C_3$. Show with blocks that each section of $\mathcal{O}_{C_3}(m)$ is the restriction of a form.
:::
