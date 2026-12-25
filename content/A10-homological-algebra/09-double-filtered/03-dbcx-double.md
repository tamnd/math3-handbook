---
title: A double complex
---

## Two filtrations of the total complex

Let $C$ be a double complex, and let $\operatorname{Tot}(C)$ be $\operatorname{Tot}^{\oplus}(C)$, with direct sums. If the diagonals are finite, this is the total complex of @def:chcx-total. There are two filtrations by subcomplexes:
$$ {}^{I}F^p\operatorname{Tot}(C)^n = \bigoplus_{i \geq p} C^{i,\,n-i} , \qquad {}^{II}F^p\operatorname{Tot}(C)^n = \bigoplus_{j \geq p} C^{n-j,\,j} . $$ {#eq:dbcx-two-filtrations}
The first one keeps the columns from $p$ on, and the second one keeps the rows from $p$ on (@fig:dbcx-two-filtrations). They are subcomplexes because $D$ only goes to the right and up. Both are exhaustive.

::: figure fig:dbcx-two-filtrations {fig=a10-dbcx-two-filtrations width=0.95}
The two filtrations of one total complex. On the left the subcomplex ${}^{I}F^2$ consists of the columns $p \geq 2$, and on the right ${}^{II}F^1$ consists of the rows $q \geq 1$. The gray diagonals are the terms of $\operatorname{Tot}(C)$.
:::

Write $H_I^{p,q}(C)$ for the cohomology of the row $q$ at the place $(p, q)$, and $H_{II}^{p,q}(C)$ for the cohomology of the column $p$ at this place. The morphism $d_I$ acts on $H_{II}(C)$, and $d_{II}$ acts on $H_I(C)$, because the squares commute.

::: theorem thm:dbcx-double (The two spectral sequences of a double complex) {lean="none: Mathlib has no the two spectral sequences of a double complex"}
Let $C$ be a double complex. The filtrations @eq:dbcx-two-filtrations give two **spectral sequences of a double complex**, with
$$ {}^{I}E_1^{p,q} = H_{II}^{p,q}(C), \qquad {}^{I}E_2^{p,q} = H^p\big(H_{II}^{\bullet,q}(C), d_I\big) , $$ {#eq:dbcx-first}
$$ {}^{II}E_1^{p,q} = H_I^{q,p}(C), \qquad {}^{II}E_2^{p,q} = H^p\big(H_I^{q,\bullet}(C), d_{II}\big) . $$ {#eq:dbcx-second}

1. If each diagonal $p + q = n$ has only finitely many nonzero terms, both converge to $H^{p+q}(\operatorname{Tot}(C))$, with finite filtrations.
2. If there is a $q_0$ with $C^{p,q} = 0$ for $q < q_0$, the first one converges to $H^{p+q}(\operatorname{Tot}^{\oplus}(C))$.
3. If there is a $p_0$ with $C^{p,q} = 0$ for $p < p_0$, the second one converges to $H^{p+q}(\operatorname{Tot}^{\oplus}(C))$.
:::

::: proof
*The first pages.* The layer $p$ of ${}^{I}F$ in the total degree $p + q$ is $C^{p,q}$. The part of $D$ that stays in the layer is $(-1)^pd_{II}$. So ${}^{I}E_1^{p,q} = H_{II}^{p,q}(C)$. Let $x \in C^{p,q}$ with $d_{II}x = 0$. Then $Dx = d_Ix$ lies in ${}^{I}F^{p+1}$, and $d_1[x] = [d_Ix]$. This gives @eq:dbcx-first.

*The second sequence.* Let $C'$ be the double complex with $C'^{p,q} = C^{q,p}$ and with the two differentials exchanged. As in the proof of @thm:chcx-acyclic-rows, the sign $(-1)^{pq}$ on $C^{p,q}$ is an isomorphism from $\operatorname{Tot}(C')$ to $\operatorname{Tot}(C)$. It takes the filtration ${}^{I}F$ of the first to ${}^{II}F$ of the second. So @eq:dbcx-second is @eq:dbcx-first for $C'$.

*Convergence.* For part 1 both filtrations are bounded, and @thm:dbcx-convergence applies. In part 2 we have ${}^{I}F^p\operatorname{Tot}(C)^n = 0$ for $p > n - q_0$, since $n - i < q_0$ for all $i \geq p$. So the filtration is bounded below, and @thm:dbcx-bounded-below applies. Part 3 is part 2 for $C'$.
:::

In the first sequence $p$ counts columns. In the second one $p$ counts rows, so the place $(p, q)$ of its page belongs to the place $(q, p)$ of the grid.

Many double complexes come from chain complexes, with $C^{-p,-q} = C_{p,q}$. Then we write $E^r_{p,q} = E_r^{-p,-q}$, and the second pages are $E^2_{p,q} \Rightarrow H_{p+q}(\operatorname{Tot}(C))$, with $d^r$ of the bidegree $(-r, r - 1)$. If $C_{p,q} = 0$ for $p < 0$ and for $q < 0$, all diagonals are finite.

## The staircase

::: proposition prop:dbcx-staircase (The differentials by a staircase) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Let $x_0 \in C^{p,q}$ with $d_{II}x_0 = 0$, and let $r \geq 1$. The class of $x_0$ in ${}^{I}E_1^{p,q}$ lives to page $r$ exactly when there are $x_i \in C^{p+i,\,q-i}$ for $1 \leq i \leq r - 1$ with
$$ d_Ix_{i-1} = (-1)^{p+i-1}\,d_{II}x_i \qquad (1 \leq i \leq r - 1) . $$ {#eq:dbcx-staircase}
Then $d_r[x_0] = [d_Ix_{r-1}]$. In particular, if $d_Ix_0 = d_{II}y$, then $d_2[x_0] = (-1)^p[d_Iy]$.
:::

::: proof
The component of $D(x_0 + x_1 + \cdots)$ in the column $p + i$ is $d_Ix_{i-1} + (-1)^{p+i}d_{II}x_i$. So @eq:dbcx-staircase says that $D(x_0 + \cdots + x_{r-1})$ has no component in the columns before $p + r$, and its component in the column $p + r$ is $d_Ix_{r-1}$. This element is then in $Z_r^{p,q}$, and $D$ of it represents $d_r$.

Conversely, let the class of $x_0$ in $E_1$ be that of some $z \in Z_r^{p,q}$. By @eq:dbcx-page for $r = 1$ we have $z = x_0 + f + Dg$ with $f \in {}^{I}F^{p+1}$ and $g \in {}^{I}F^p$. So $D(x_0 + f) = Dz$ lies in ${}^{I}F^{p+r}$. The components of $f$ in the columns $p + 1, \dots, p + r - 1$ are the $x_i$.

For $r = 2$ take $x_1 = (-1)^py$.
:::

@fig:dbcx-staircase shows $d_2$. The choice of $y$ has no influence on the class in $E_2$.

::: figure fig:dbcx-staircase {fig=a10-dbcx-staircase width=0.9}
The differential $d_2$ in two steps. From $x_0$ the map $d_I$ goes to the right. The result is $d_{II}y$ for some $y$ in the row below. Then $d_Iy$ represents $d_2[x_0]$, up to the sign $(-1)^p$.
:::

::: example ex:dbcx-nine (All pages of the opening complex)
For the complex @eq:dbcx-nine the first sequence has ${}^{I}E_1 = {}^{I}E_2$ with one class at each of $(0, 0)$, $(0, 1)$, $(0, 2)$ and $(2, 0)$. For $d_2$ start with $x_0 = x$. Then $d_Ix = u = d_{II}y$, and $d_2[x] = [d_Iy] = [w]$. For $a$ we have $d_Ia = v = d_{II}b$ and $d_Ib = 0$, so $d_2[a] = 0$. The page ${}^{I}E_3 = {}^{I}E_\infty$ has the classes of $e$ at $(0, 0)$ and of $a$ at $(0, 2)$.

The second sequence has ${}^{II}E_1$ with the class of $e$ at $(0, 0)$ and the class of $b$ at $(1, 1)$. Its differentials are $0$, so ${}^{II}E_1 = {}^{II}E_\infty$. Both limits have the dimension $1$ in the total degrees $0$ and $2$, as in @ex:dbcx-opening.
:::

## Both sequences by computer

Over a field the dimensions of all pages come from ranks. For a filtered complex $C$ of finite dimension let $\rho_n(p, q)$ be the rank of the map $F^pC^n \to C^{n+1}/F^qC^{n+1}$ that $d$ induces. Then $\dim Z_r^{p,n-p} = \dim F^pC^n - \rho_n(p, p + r)$.

::: proposition prop:dbcx-ranks (Pages from ranks) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Write $z_r^p(n) = \dim Z_r^{p,\,n-p}$. For $r \geq 1$ and $n = p + q$,
$$ \dim E_r^{p,q} = z_r^p(n) - z_{r-1}^{p+1}(n) - z_{r-1}^{p-r+1}(n - 1) + z_r^{p-r+1}(n - 1) . $$ {#eq:dbcx-ranks}
:::

::: proof
Let $W = Z_{r-1}^{p-r+1}$ in the degree $n - 1$. The denominator of @eq:dbcx-page has the dimension $z_{r-1}^{p+1}(n) + \dim dW - \dim(Z_{r-1}^{p+1} \cap dW)$. The elements $w \in W$ with $dw \in F^{p+1}C$ are those of $Z_r^{p-r+1}$, and their $dw$ are in $Z_{r-1}^{p+1}$. So the intersection is $dZ_r^{p-r+1}$. The map $d$ has the same kernel on $W$ and on $Z_r^{p-r+1}$. So $\dim dW - \dim dZ_r^{p-r+1} = z_{r-1}^{p-r+1}(n - 1) - z_r^{p-r+1}(n - 1)$.
:::

::: algorithm alg:dbcx-two (Both spectral sequences of a double complex)
Input: a double complex with finitely many basis elements over a field with a prime number of elements. Output: $\dim {}^{I}E_r^{p,q}$ and $\dim {}^{II}E_r^{p,q}$ for all $r \geq 1$.

1. Form the matrices of $D$ by @alg:chcx-total. Give each basis element of $C^{p,q}$ the layer $p$ for the first sequence and $q$ for the second one.
2. The number $\rho_n(p, q)$ is the rank of the block of $D$ with the columns of the layers $\geq p$ and the rows of the layers $< q$.
3. Return the numbers @eq:dbcx-ranks, until $r$ is larger than the number of layers.
:::

```go file=examples/A10/dbcx/pages.go region=page
func (f Filtered) Page(r, p, n int) int {
    return f.z(r, p, n) - f.z(r-1, p+1, n) - f.z(r-1, p-r+1, n-1) + f.z(r, p-r+1, n-1)
}
```

::: algorithm alg:dbcx-staircase (A staircase)
Input: a double complex as before, and $x_0 \in C^{p,q}$ with $d_{II}x_0 = 0$. Output: the largest $r$ for which the $x_i$ of @eq:dbcx-staircase exist, these $x_i$, and $d_Ix_{r-1}$, or the answer that $x_0$ is a component of a cocycle.

1. For $r = 1, 2, \dots$ solve the equations @eq:dbcx-staircase for all $x_1, \dots, x_{r-1}$ together.
2. When $r$ is the first number for which $r + 1$ has no solution, return the solution for $r$.
3. If the column $p + r$ is outside the complex, return the cocycle.
:::

One must solve for all $x_i$ together. A wrong $x_1$ can stop the staircase although a different $x_1$ goes on. For the largest $r$ the class $d_r[x_0]$ is not $0$, because otherwise $x_0$ would live to page $r + 1$. The tests of the package `examples/A10/dbcx` run both programs on @eq:dbcx-nine and on $100$ random double complexes over $\mathbb{F}_3$. The limits have the same dimensions in each total degree, and they agree with the ranks of $D$.

::: check chk:dbcx-double
1. Where in the grid is the class at the place $(3, 1)$ of the second sequence, and to which place does its $d_2$ go?
2. In @ex:chcx-square with $\mathbb{Q}$ in place of $\mathbb{Z}$, what is ${}^{I}E_1$?
3. A double complex has nonzero terms only for $q \in \{0, 1\}$. Which differentials of the first sequence can be nonzero?
:::
