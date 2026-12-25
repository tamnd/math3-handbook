---
title: The derived functor of a limit
---

## Towers

A *tower* of modules over a ring $R$ is a sequence of modules with homomorphisms
$$ \cdots \to M_2 \xrightarrow{f_1} M_1 \xrightarrow{f_0} M_0 , $$
the *transition maps*. A morphism of towers is a family of homomorphisms $M_n \to N_n$ that commute with the transition maps. Towers are the functors from the ordered set of the natural numbers, with its order reversed, to the modules. So they form an abelian category, with kernels, cokernels and exactness at each place $n$. The limit
$$ \lim M_n = \{ (x_n) \in \textstyle\prod_n M_n : f_n(x_{n+1}) = x_n \text{ for all } n \} $$
is the kernel of the homomorphism
$$ \Delta\colon \prod_n M_n \to \prod_n M_n, \qquad \Delta(x)_n = x_n - f_n(x_{n+1}) . $$ {#eq:drvf-delta-lim}
So $\lim$ is a left exact functor. It is not exact. The group $\mathbb{Z}$ maps onto every $\mathbb{Z}/p^n$. As a map from the constant tower $\mathbb{Z}$ to the tower $\mathbb{Z}/p^n$ this is epi, but on limits it is $\mathbb{Z} \to \mathbb{Z}_p$, where $\mathbb{Z}_p = \lim \mathbb{Z}/p^n$ is the ring of the $p$-adic integers. It is not onto, since $\mathbb{Z}_p$ is uncountable: there are $p$ ways to lift an element of $\mathbb{Z}/p^n$ to $\mathbb{Z}/p^{n+1}$.

::: theorem thm:drvf-lim (The derived functors of the limit of a tower) {lean="none: Mathlib has no the derived functors of the limit of a tower"}
The category of towers of $R$-modules has enough injectives. The **first derived functor of the limit** is $R^1\lim M_n = \operatorname{coker} \Delta$, and $R^i\lim = 0$ for $i \geq 2$. If all transition maps $f_n$ are onto, then $R^1\lim M_n = 0$.
:::

::: proof
For a module $N$ and a place $k$ let $N(k)$ be the tower with $N$ at the places $n \geq k$, with identities between them, and $0$ at the places $n < k$. A morphism $M \to N(k)$ is the same as a homomorphism $M_k \to N$, which we compose with $M_n \to M_k$ for $n \geq k$. So $N \mapsto N(k)$ is right adjoint to the exact functor $M \mapsto M_k$. By @prop:resl-adjoint the tower $N(k)$ is injective when $N$ is. For a tower $M$ choose embeddings $M_k \to N_k$ into injective modules (@thm:injf-enough-injectives). They give a mono $M \to \prod_k N_k(k)$, and a product of injective objects is injective. So there are enough injectives. At the place $n$ this product is $N_0 \times \cdots \times N_n$, and its transition maps are projections, so they are onto.

If all $f_n$ are onto, then $\Delta$ is onto: for given $y$ put $x_0 = 0$ and choose $x_{n+1}$ with $f_n(x_{n+1}) = x_n - y_n$, one after the other.

Now let $T^0 = \lim$, $T^1 = \operatorname{coker} \Delta$ and $T^i = 0$ for $i \geq 2$. A product of exact sequences of modules is exact. So a short exact sequence of towers gives two exact rows with the vertical maps $\Delta$, and @thm:chcx-snake gives the exact sequence
$$ 0 \to \lim A_n \to \lim B_n \to \lim C_n \xrightarrow{\ \delta\ } T^1(A) \to T^1(B) \to T^1(C) \to 0 $$ {#eq:drvf-lim-sequence}
with a natural $\delta$. So $T$ is a delta functor. We have embedded every tower in a tower with $T^1 = 0$, so $T$ is effaceable in positive degrees. By @cor:drvf-universal, $T^i \cong R^i\lim$.
:::

So a system of equations $x_n - f_n(x_{n+1}) = y_n$ in infinitely many unknowns has a solution exactly when the class of $y$ in $R^1\lim$ is $0$.

::: example ex:drvf-lim-p (Multiplication by p at each step)
Let $M$ be the tower $\cdots \to \mathbb{Z} \xrightarrow{p} \mathbb{Z} \xrightarrow{p} \mathbb{Z}$. The maps $p^n\colon M_n \to \mathbb{Z}$ form a mono from $M$ to the constant tower $\mathbb{Z}$, with the quotient tower $\mathbb{Z}/p^n$. The constant tower has $R^1\lim = 0$. So @eq:drvf-lim-sequence is
$$ 0 \to \lim M_n \to \mathbb{Z} \to \mathbb{Z}_p \to R^1\lim M_n \to 0 . $$
An integer that is divisible by all $p^n$ is $0$, so $\lim M_n = 0$ and $R^1\lim M_n \cong \mathbb{Z}_p/\mathbb{Z}$. All groups of the tower are $\mathbb{Z}$, the limit is $0$, and the derived limit is uncountable. The equations $x_n - p x_{n+1} = y_n$ explain it. They give $x_0 = y_0 + p y_1 + \cdots + p^{n} y_{n} + p^{n+1} x_{n+1}$. So $x_0$ must be the $p$-adic number $\sum p^n y_n$, and there is a solution exactly when this number is an integer.
:::

## When there is no obstruction

::: definition def:drvf-mittag-leffler (Mittag-Leffler condition)
A tower $M$ satisfies the **Mittag-Leffler condition** when for each $n$ there is an $m \geq n$ such that $M_k \to M_n$ and $M_m \to M_n$ have the same image for all $k \geq m$.
:::

::: lean def:drvf-mittag-leffler
:::

The images of the $M_k$ in $M_n$ form a descending chain, and the condition says that each of these chains is constant from some place on. It holds when all transition maps are onto, when all $M_n$ are finite, and when they are finite dimensional vector spaces. It fails in @ex:drvf-lim-p, as @fig:drvf-tower shows.

::: figure fig:drvf-tower {fig=a10-drvf-tower width=0.95}
The images of $M_k$ in $M_0$ for two towers. Left: the maps of $\cdots \to \mathbb{Z} \to \mathbb{Z}$ are multiplications by $2$, and the images $2^k\mathbb{Z}$ shrink forever. Right: the maps of $\cdots \to \mathbb{Z}/8 \to \mathbb{Z}/8$ are multiplications by $2$. The images become $0$ after three steps, and the Mittag-Leffler condition holds.
:::

::: proposition prop:drvf-mittag-leffler (Mittag-Leffler) {lean="none: the statement uses the derived functors of the limit of a tower, which Mathlib does not have"}
If a tower $M$ satisfies the Mittag-Leffler condition, then $R^1\lim M_n = 0$.
:::

The proof is @exr:drvf-mittag-leffler. The images that are left form a tower with maps that are onto, and in the quotient tower every long composite is $0$. A program can compare the images, for free groups by the Smith normal form.

::: algorithm alg:drvf-lim1 (Images in a tower of free groups)
Input: integer matrices for the maps $\mathbb{Z}^{r_k} \to \mathbb{Z}^{r_{k-1}}$ with $1 \leq k \leq N$, and a place $n$. Output: the places $k > n$ at which the image of $M_k$ in $M_n$ is smaller than the image of $M_{k-1}$.

1. For each $k \geq n$ compute the matrix $D_k$ of $M_k \to M_n$, its rank $\rho_k$, and the order $t_k$ of the torsion group of $\operatorname{coker} D_k$, from the Smith normal form.
2. Return the $k > n$ with $(\rho_k, t_k) \neq (\rho_{k-1}, t_{k-1})$.
:::

If two subgroups $L' \subseteq L$ of $\mathbb{Z}^r$ have the same rank, then the torsion group of $\mathbb{Z}^r/L'$ has $[L : L']$ times as many elements as the one of $\mathbb{Z}^r/L$. So the numbers in step 2 are equal exactly when the images are. A finite part of a tower never proves the condition, but it can suggest an answer.

## Towers of complexes

::: theorem thm:drvf-milnor (Milnor exact sequence) {lean="none: the statement uses the derived functors of the limit of a tower, which Mathlib does not have"}
Let $\cdots \to C_2 \to C_1 \to C_0$ be a tower of complexes of $R$-modules whose transition maps are onto in each degree. For each $i$ there is an exact sequence
$$ 0 \to R^1\lim H^{i-1}(C_n) \to H^i(\lim C_n) \to \lim H^i(C_n) \to 0 . $$ {#eq:drvf-milnor}
:::

::: proof
In each degree the tower has $R^1\lim = 0$ by @thm:drvf-lim. So $0 \to \lim C_n \to \prod C_n \xrightarrow{\Delta} \prod C_n \to 0$ is an exact sequence of complexes. Products of modules are exact, so $H^i(\prod C_n) = \prod H^i(C_n)$, and $\Delta$ induces the map @eq:drvf-delta-lim of the tower $H^i(C_n)$. By @thm:lexh-long-exact the sequence
$$ \prod H^{i-1}(C_n) \xrightarrow{\Delta} \prod H^{i-1}(C_n) \to H^i(\lim C_n) \to \prod H^i(C_n) \xrightarrow{\Delta} \prod H^i(C_n) $$
is exact. The cokernel of the first map is $R^1\lim H^{i-1}(C_n)$, and the kernel of the last map is $\lim H^i(C_n)$.
:::

The **Milnor exact sequence** says that cohomology commutes with this limit up to one correction, which comes from the degree below. In topology the $C_n$ are the cochains of an increasing sequence of subspaces. Here they will be the sections of sheaves on an increasing sequence of open sets.

::: check chk:drvf-lim
1. Find $\lim$ and $R^1\lim$ of the tower $\cdots \to \mathbb{Q} \xrightarrow{p} \mathbb{Q} \xrightarrow{p} \mathbb{Q}$.
2. Does the tower $\cdots \to \mathbb{Z}/8 \xrightarrow{2} \mathbb{Z}/8$ have a limit different from $0$?
3. In @ex:drvf-lim-p with $p = 2$, solve $x_n - 2x_{n+1} = 1$ for all $n$.
:::
