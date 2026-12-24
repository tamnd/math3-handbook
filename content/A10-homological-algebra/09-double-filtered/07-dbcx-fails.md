---
title: When it fails
---

## A half plane with exact rows

The pages of a filtered complex exist without any hypothesis, but the convergence needs one. The next double complex has all rows exact and lies in the half plane $q \geq 0$.

::: proposition prop:dbcx-half-plane (A half plane of $\mathbb{Z}/4$) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Let $C^{p,q} = \mathbb{Z}/4$ for all $p \in \mathbb{Z}$ and $q \geq 0$, and $C^{p,q} = 0$ for $q < 0$. Let $d_I$ and $d_{II}$ be the multiplication by $2$. Then all rows are exact, and

1. $H^n(\operatorname{Tot}^{\oplus}(C)) \cong \mathbb{Z}/2$ for all $n$;
2. $\operatorname{Tot}^{\Pi}(C)$ is acyclic.
:::

::: proof
The squares commute, and $2 \cdot 2 = 0$. The rows are the complex of @eq:chcx-periodic, and they are exact.

*Part 1.* The first sequence converges to $H(\operatorname{Tot}^{\oplus}(C))$ by @thm:dbcx-double. The columns are exact except at $q = 0$, where the kernel of $d_{II}$ is $2\mathbb{Z}/4$. So ${}^{I}E_1^{p,0} = 2\mathbb{Z}/4$, and all other places are $0$. The differential $d_1$ is multiplication by $2$, so it is $0$. All other differentials start or end in a row that is $0$. So $H^n = {}^{I}E_\infty^{n,0} \cong \mathbb{Z}/2$.

*Part 2.* Let $x = (x_q)_{q \geq 0}$ with $x_q \in C^{n-q,\,q}$ be a cocycle of $\operatorname{Tot}^{\Pi}(C)$. We look for $y_q \in C^{n-1-q,\,q}$ with
$$ d_Iy_q = x_q - (-1)^{n-q}\,d_{II}y_{q-1} \qquad (q \geq 0, \ y_{-1} = 0) . $$ {#eq:dbcx-infinite}
Then $Dy = x$. Let $y_0, \dots, y_{q-1}$ be found, and let $w_q$ be the right side. The equation $Dx = 0$ says $d_Ix_q = -(-1)^{n-q+1}d_{II}x_{q-1} = (-1)^{n-q}d_{II}x_{q-1}$. So $d_Iw_q = (-1)^{n-q}d_{II}(x_{q-1} - d_Iy_{q-1})$. By the equation before, this is a multiple of $d_{II}d_{II}y_{q-2} = 0$. The row is exact, so $y_q$ exists.
:::

The class in part 1 is that of the element $2$ at $(n, 0)$. In the row it is $d_I(1)$. To remove it we take $y_0 = 1$, which leaves $\pm 2$ at $(n - 1, 1)$. So we need $y_1 = \pm 1$, and so on (@fig:dbcx-half-plane). By @eq:dbcx-infinite all $y_q$ are odd, so none of them is $0$. The staircase $y$ is an element of the product, but not of the sum.

::: figure fig:dbcx-half-plane {fig=a10-dbcx-half-plane width=0.95}
The half plane of $\mathbb{Z}/4$. The element $2$ at $(n, 0)$ is the image of $1$ from the left. Then an error $2$ appears one step up and to the left, and it needs a new correction. The staircase never ends, so in $\operatorname{Tot}^{\oplus}$ the class of $2$ is not $0$.
:::

The second sequence has ${}^{II}E_1 = 0$, and it does not converge to $H(\operatorname{Tot}^{\oplus}(C))$. The filtration by rows is exhaustive, but ${}^{II}F^p\operatorname{Tot}(C)^n$ is not $0$ for any $p$. So @thm:dbcx-bounded-below does not apply. For $\operatorname{Tot}^{\Pi}$ the roles change. There the filtration by columns is not exhaustive.

## A filtration that is not complete

::: example ex:dbcx-not-complete (All layers are acyclic)
Let $C$ be $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ in the degrees $0$ and $1$. Let $F^pC = 2^pC$ for $p \geq 0$ and $F^pC = C$ for $p < 0$. Each layer $p \geq 0$ is $\mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/2$, and this is an isomorphism. So $E_1 = 0$. But $H^1(C) = \mathbb{Z}/3$.

The filtration is exhaustive, and $\bigcap_p F^pC = 0$. It is not bounded below. The group $F^pH^1(C)$ is all of $\mathbb{Z}/3$ for each $p$, because $2^p$ is invertible modulo $3$. The layers see a number only through its last binary digits, and with these digits $3$ is invertible: the series $3^{-1} = 1 - 2 + 4 - 8 + \cdots$ converges in the $2$-adic integers. If we replace $\mathbb{Z}$ by its completion, then the complex is acyclic, and page and limit agree again.
:::

So before using a page, check that its filtration reaches all elements and is $0$ far out in each degree. There are theorems for complete filtrations as well [@weibel1994, Section 5.5], but we do not need them.

::: check chk:dbcx-fails
1. In @prop:dbcx-half-plane remove all places with $p < 0$. What is the cohomology of the total complex now?
2. In @ex:dbcx-not-complete replace $3$ by $4$. What are the pages, and is the limit right?
3. Why is $\operatorname{Tot}^{\oplus}(C)$ in @prop:dbcx-half-plane not a counterexample to @thm:chcx-acyclic-rows?
:::
