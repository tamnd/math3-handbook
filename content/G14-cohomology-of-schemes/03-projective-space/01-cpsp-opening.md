---
title: A symmetric table
---

## The line

Let $k$ be a field. Chapter 2 found a basis of monomials for each group $H^i(\mathbb{P}^1_k, \mathcal{O}(m))$ (@ex:cech-line). Here are the dimensions, with $h^i(\mathcal{F}) = \dim_k H^i(X, \mathcal{F})$ for a sheaf $\mathcal{F}$ on a scheme $X$ over $k$:

| $m$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}(m))$ | $0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| $h^1(\mathcal{O}(m))$ | $4$ | $3$ | $2$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Read the first row from left to right and the second row from right to left: they are the same list. The point of symmetry is $m = -1$, where both numbers are $0$ (@fig:cpsp-line). So
$$ h^1(\mathcal{O}(m)) = h^0(\mathcal{O}(-2 - m)) \qquad \text{for all } m \in \mathbb{Z} . $$ {#eq:cpsp-line-symmetry}

::: figure fig:cpsp-line {fig=g14-cpsp-line width=0.9}
The table for $\mathbb{P}^1$. Dots are $h^0(\mathcal{O}(m))$ and rings are $h^1(\mathcal{O}(m))$. The map $m \mapsto -2 - m$ is the reflection in the dashed line at $m = -1$. It exchanges dots and rings.
:::

The monomials show the reason. The space $H^0(\mathcal{O}(m))$ has the basis $x_0^ax_1^b$ with $a, b \geq 0$ and $a + b = m$. The space $H^1(\mathcal{O}(m'))$ has the basis $x_0^{a'}x_1^{b'}$ with $a', b' \leq -1$ and $a' + b' = m'$. The map
$$ x_0^ax_1^b \mapsto x_0^{-1-a}x_1^{-1-b} $$ {#eq:cpsp-flip}
goes from the first basis to the second one for $m' = -2 - m$, and doing it twice gives the start again. For $m = 2$ it sends $x_0^2, x_0x_1, x_1^2$ to
$$ \frac{1}{x_0^3x_1} , \qquad \frac{1}{x_0^2x_1^2} , \qquad \frac{1}{x_0x_1^3} , $$
the basis of $H^1(\mathcal{O}(-4))$. A monomial times its image is always $\frac{1}{x_0x_1}$, the only basis element of $H^1(\mathcal{O}(-2))$. This is the product of @ex:cech-pairing.

## The plane

What is the table for $\mathbb{P}^2$? The three sets $U_i = \{x_i \neq 0\}$ cover the plane. So there are cochains for one, two and three sets, and there can be groups $H^0$, $H^1$ and $H^2$, but no higher ones (@cor:cech-bound).

A cochain of degree $2$ is one section over $U_0 \cap U_1 \cap U_2$, a sum of monomials $x_0^ax_1^bx_2^c$ with any exponents and $a + b + c = m$. A coboundary is a sum of three sections, one over each $U_i \cap U_j$. There a monomial can have negative exponents of $x_i$ and $x_j$ only. So the monomials with three negative exponents are the ones that no coboundary contains, and $H^2(\mathcal{O}(m))$ has the basis
$$ x_0^ax_1^bx_2^c , \qquad a, b, c \leq -1 , \quad a + b + c = m . $$
There is $1$ such monomial for $m = -3$. There are $3$ for $m = -4$ and $6$ for $m = -5$. The map $x^a \mapsto x^{-1-a}$ in each variable sends the forms of degree $m$ to this basis for $-3 - m$. So the symmetry $m \mapsto -3 - m$ exchanges $h^0$ and $h^2$.

What is left is $H^1$. Look at one mixed monomial, $\frac{x_0x_1}{x_2^3}$, in degree $m = -1$. It has a negative exponent at $x_2$ only. So it is a section over $U_2$, over $U_0 \cap U_2$, over $U_1 \cap U_2$ and over $U_0 \cap U_1 \cap U_2$, and over no other set. A $1$-cochain of its multiples is $(c_{01}, c_{02}, c_{12}) = (0, c_{02}, c_{12})$. It is a cocycle if $c_{12} - c_{02} + c_{01} = 0$, so if $c_{12} = c_{02}$. Then it is the coboundary of the $0$-cochain $(0, 0, c_{02})$. So this monomial gives nothing in $H^1$.

It remains to do this for all monomials, for all $n$, and for all rings. Then we know which part of the table is an accident of the line, and which part is a law: there is a dual partner for each form.

::: check chk:cpsp-opening

1. Which monomial of $H^1(\mathbb{P}^1, \mathcal{O}(-5))$ belongs to $x_0^3$ under @eq:cpsp-flip? What is the partner of $x_0x_1^2$?
2. For which $m$ are all groups $H^i(\mathbb{P}^2, \mathcal{O}(m))$ equal to $0$, if we believe that $H^1 = 0$ always?
3. Over which of the seven sets $U_i$, $U_i \cap U_j$ and $U_0 \cap U_1 \cap U_2$ of $\mathbb{P}^2$ is $\frac{x_1^2}{x_0x_2}$ a section of $\mathcal{O}$? Which $1$-cochains and which $2$-cochains can you form with its multiples? Is each of these $2$-cochains a coboundary?
:::
