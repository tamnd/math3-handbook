---
title: Lower bounds
---

A product of matrix units is often $0$. We choose $2n - 1$ units in $M_n$ whose product is not $0$ in one order only. Then $M_n(k)$ satisfies no identity of degree less than $2n$.

## Four units of $M_2$

::: example ex:plyi-four-orders (The four units of $M_2$)
Let $x_1 = E_{11}$, $x_2 = E_{12}$, $x_3 = E_{21}$ and $x_4 = E_{22}$ in $M_2(C)$, for a commutative ring $C$. A product $E_{ij} E_{lm}$ is $0$ unless $j = l$. So a product of the four units in some order is not $0$ exactly when the second index of each factor is the first index of the next one. Exactly four of the $24$ orders pass this test:
$$ E_{11} E_{12} E_{22} E_{21} = E_{11} , \qquad E_{12} E_{22} E_{21} E_{11} = E_{11} , $$
$$ E_{21} E_{11} E_{12} E_{22} = E_{22} , \qquad E_{22} E_{21} E_{11} E_{12} = E_{22} . $$
These are the orders $(1, 2, 4, 3)$, $(2, 4, 3, 1)$, $(3, 1, 2, 4)$ and $(4, 3, 1, 2)$ of the indices. Their signs are $-1$, $+1$, $+1$ and $-1$: the numbers of pairs in the wrong order are $1$, $4$, $2$ and $5$. So
$$ s_4(E_{11}, E_{12}, E_{21}, E_{22}) = -E_{11} + E_{11} + E_{22} - E_{22} = 0 . $$
The sum of all $24$ products without signs is $2 E_{11} + 2 E_{22} = 2I$.

This one computation shows that $M_2(C)$ satisfies $s_4$. The center $C$ of $M_2(C)$ acts on each argument, and $s_4$ is $C$-linear in each argument. So it is enough to evaluate $s_4$ on the four units. A list of four units with a repeat gives $0$ by part 1 of @prop:plyi-standard. A list without a repeat is an order of $E_{11}, E_{12}, E_{21}, E_{22}$, and the value is $\pm s_4(E_{11}, E_{12}, E_{21}, E_{22}) = 0$.
:::

To find the four orders, draw the units as arrows between the points $1$ and $2$: $E_{ij}$ is an arrow from $i$ to $j$. A product that is not $0$ is a path that uses each arrow once. @exr:plyi-trails counts such paths for all $n$.

## The staircase

For $n \geq 1$ let $y_1, \dots, y_{2n-1}$ be the units
$$ y_{2i - 1} = E_{ii} \quad (1 \leq i \leq n) , \qquad y_{2i} = E_{i, i+1} \quad (1 \leq i \leq n - 1) . $$ {#eq:plyi-staircase}
They are $E_{11}, E_{12}, E_{22}, E_{23}, \dots, E_{n-1, n}, E_{nn}$, a staircase from the upper left corner to the lower right one (@fig:plyi-staircase).

::: figure fig:plyi-staircase {fig=a18-plyi-staircase width=0.55}
The staircase @eq:plyi-staircase in $M_4$: the units $y_1 = E_{11}$, $y_2 = E_{12}$, $y_3 = E_{22}$, and so on up to $y_7 = E_{44}$. The product $y_1 y_2 \cdots y_7$ is $E_{14}$, and every other order of the seven units gives $0$.
:::

::: proposition prop:plyi-staircase (The staircase) {lean="none: Mathlib has no polynomial identities"}
Let $C$ be a nonzero commutative ring, $n \geq 1$, and $y_1, \dots, y_{2n-1} \in M_n(C)$ as in @eq:plyi-staircase.

1. Let $1 \leq m \leq 2n - 1$ and $\sigma \in S_m$. The product $y_{\sigma(1)} \cdots y_{\sigma(m)}$ is not $0$ only for $\sigma = \mathrm{id}$, and $y_1 y_2 \cdots y_m = E_{1, \lfloor m/2 \rfloor + 1}$.
2. Let $m \leq 2n - 1$ and $h = x_1 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(m)}$ with all $\alpha_\sigma \in C$. Then $h(y_1, \dots, y_m) = E_{1, \lfloor m/2 \rfloor + 1} \neq 0$.
3. For every field $k$, the algebra $M_n(k)$ satisfies no polynomial identity of degree less than $2n$.
:::

::: proof
1. Write $y_l = E_{r_l s_l}$. Then $r_l + s_l = l + 1$ and $s_l - r_l \in \{0, 1\}$: for $l = 2i - 1$ we have $r_l = s_l = i$, and for $l = 2i$ we have $r_l = i$ and $s_l = i + 1$. The product $y_{\sigma(1)} \cdots y_{\sigma(m)}$ is not $0$ exactly when $s_{\sigma(t)} = r_{\sigma(t+1)}$ for $1 \leq t < m$, and then it is $E_{r_{\sigma(1)}, s_{\sigma(m)}}$. Suppose that it is not $0$. Since $r_l \leq s_l$ for all $l$,
$$ \sigma(t+1) + 1 = r_{\sigma(t+1)} + s_{\sigma(t+1)} \geq 2 r_{\sigma(t+1)} = 2 s_{\sigma(t)} \geq r_{\sigma(t)} + s_{\sigma(t)} = \sigma(t) + 1 . $$
So $\sigma(t + 1) \geq \sigma(t)$, and $\sigma(t+1) > \sigma(t)$, since the values of $\sigma$ are distinct. An increasing permutation is the identity. For $\sigma = \mathrm{id}$ the test holds: $s_{2i - 1} = i = r_{2i}$ and $s_{2i} = i + 1 = r_{2i + 1}$. So $y_1 \cdots y_m = E_{1, s_m}$, and $s_m = \lfloor m/2 \rfloor + 1$ for both parities of $m$.

2. By part 1 only the word $x_1 \cdots x_m$ contributes, with coefficient $1$. The unit $E_{1j}$ is not $0$, since $1 \neq 0$ in $C$.

3. Suppose that $M_n(k)$ satisfies an identity of degree $d \leq 2n - 1$. Since $M_n(k) \neq 0$, @prop:plyi-linearization gives a multilinear identity $h$ of degree $m \leq d$ of the form in part 2. Part 2 says $h(y_1, \dots, y_m) \neq 0$, a contradiction.
:::

For $n = 1$ the staircase is $y_1 = E_{11} = 1$, and part 3 says that $k$ satisfies no identity of degree $0$ or $1$: no nonzero constant and no nonzero linear polynomial $\lambda_1 x_1 + \dots + \lambda_r x_r$.

::: example ex:plyi-s3 (The polynomial $s_3$ on $M_2$)
In $M_2(k)$ the staircase is $E_{11}, E_{12}, E_{22}$. Of the six products of these units only $E_{11} E_{12} E_{22} = E_{12}$ is not $0$. Its order is the identity, with sign $+1$. So
$$ s_3(E_{11}, E_{12}, E_{22}) = E_{12} \neq 0 , $$
and $M_2(k)$ does not satisfy $s_3$. Together with @ex:plyi-four-orders, the least degree of an identity of $M_2(k)$ is $4$.
:::

## Matrix rings inside PI-algebras

The proof of Kaplansky's theorem meets matrix rings as quotients of subrings. The next corollary says that they cannot be large.

::: corollary cor:plyi-staircase-bound (Matrix rings in a PI-algebra) {lean="none: Mathlib has no polynomial identities"}
Let $A$ be a $k$-algebra that satisfies an identity of degree $d$. Let $B \subseteq A$ be a $k$-subalgebra, with or without the $1$ of $A$, and $I$ an ideal of $B$. Suppose that $B/I$ contains a $k$-subalgebra $S$ with a bijective $k$-linear map $\varphi : M_m(k) \to S$ such that $\varphi(ab) = \varphi(a) \varphi(b)$. Then $2m \leq d$.
:::

::: proof
Here $m \geq 1$, so $S \neq 0$ and $A \neq 0$. By @prop:plyi-linearization, $A$ satisfies a multilinear identity $h$ of degree $r \leq d$ with the coefficient $1$ at $x_1 \cdots x_r$. Its values on $B$ are $0$, so its values on $B/I$ and on $S$ are $0$. Since $\varphi$ is $k$-linear and multiplicative and $h$ has constant term $0$, we get $\varphi(h(a_1, \dots, a_r)) = h(\varphi(a_1), \dots, \varphi(a_r)) = 0$ for all $a_i \in M_m(k)$. So $h$ is an identity of $M_m(k)$, since $\varphi$ is injective. By part 3 of @prop:plyi-staircase, $r \geq 2m$. So $2m \leq r \leq d$.
:::

The subalgebra $S$ may have a $1$ of its own, which need not be the $1$ of $B/I$. The proof does not use it, since $h$ has constant term $0$.

::: check chk:plyi-lower-bound

1. Compute the product of the staircase $y_1, \dots, y_5$ of $M_3(k)$ in its own order. Which other order gives a nonzero product?
2. What does @prop:plyi-staircase say about the least degree of an identity of $M_3(k)$?
3. In @ex:plyi-four-orders, the product $E_{12} E_{21} E_{11} E_{22}$ fails the test. At which factor?
:::
