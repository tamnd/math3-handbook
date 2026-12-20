---
title: Candidates and coverings
---

Over $\mathbb{Q}$ the group $(\mathbb{Q}^\times/\mathbb{Q}^{\times 2})^2$ is infinite. This section shows that the image of $\delta$ lies in a finite set, and turns each element of that set into a question about a curve.

## A finite list

From now on $K = \mathbb{Q}$ and $e_1, e_2, e_3$ are integers. Write $S$ for the set of primes that divide $(e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$.

::: theorem thm:tdsc-image-finite (The image is finite)
Let $E$ be the curve @eq:tdsc-full-two with distinct integers $e_1$, $e_2$, $e_3$. For every $P \in E(\mathbb{Q})$, write $\delta(P) = (d_1, d_2)$ with squarefree integers $d_1$ and $d_2$. Then every prime factor of $d_1$ divides $(e_1 - e_2)(e_1 - e_3)$, and every prime factor of $d_2$ divides $(e_2 - e_1)(e_2 - e_3)$. In particular, $\delta(E(\mathbb{Q}))$ is finite.
:::

::: proof
For $O$ and the $T_i$ the claim can be read off the values $\delta(T_i)$. Let $P = (x, y)$ with $y \neq 0$, and let $p$ be a prime with $v_p(x - e_1)$ odd. We show that $p$ divides $(e_1 - e_2)(e_1 - e_3)$.

If $v_p(x) < 0$, then $v_p(x - e_i) = v_p(x)$ for each $i$, since the $e_i$ are integers. So $2v_p(y) = 3v_p(x)$, and $v_p(x)$ is even, against the choice of $p$. So $v_p(x) \geq 0$, and $v_p(x - e_1) \geq 1$. If $p$ divided neither $e_1 - e_2$ nor $e_1 - e_3$, then $x - e_2 = (x - e_1) + (e_1 - e_2)$ would have $v_p = 0$, and so would $x - e_3$. Then $2v_p(y) = v_p(x - e_1)$ would be odd, which is impossible.

The prime factors of $d_1$ are the primes $p$ with $v_p(x - e_1)$ odd, so they divide $(e_1 - e_2)(e_1 - e_3)$. The same argument with $e_2$ in place of $e_1$ gives the claim for $d_2$.
:::

So $d_1$ runs over the squarefree divisors of $(e_1 - e_2)(e_1 - e_3)$ with either sign, and $d_2$ over those of $(e_2 - e_1)(e_2 - e_3)$. These pairs are the candidates. If the two products have $s_1$ and $s_2$ distinct prime factors, there are $2^{s_1 + 1} \cdot 2^{s_2 + 1}$ candidates. For $y^2 = x^3 - 36x$ the products are $-36$ and $72$, so $d_1, d_2 \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$, and there are 64 candidates.

The proof uses nothing but the valuation $v_p$. It works word for word for points over the $p$-adic numbers, a fact that @sec:tdsc-selmer will need.

## The rank from the image

The size of the image gives the rank. Recall from @thm:mord-mordell that $E(\mathbb{Q})$ is finitely generated, and from @def:mord-rank that its rank $r$ is the number of factors $\mathbb{Z}$.

::: theorem thm:tdsc-rank-formula (The rank formula)
Let $E$ be the curve @eq:tdsc-full-two with distinct integers $e_i$, and let $r$ be the rank of $E(\mathbb{Q})$. Then $\delta(E(\mathbb{Q}))$ has exactly $2^{r + 2}$ elements.
:::

::: proof
By @thm:fab-structure, $E(\mathbb{Q}) \cong \mathbb{Z}^r \times T$ with $T$ finite. So $E(\mathbb{Q})/2E(\mathbb{Q}) \cong (\mathbb{Z}/2\mathbb{Z})^r \times T/2T$. In a finite abelian group, the map $t \mapsto 2t$ has kernel $T[2]$ and image $2T$, so $|T/2T| = |T|/|2T| = |T[2]|$. Here $T[2] = E(\mathbb{Q})[2]$ has four elements, by @prop:tors-order-two. So $E(\mathbb{Q})/2E(\mathbb{Q})$ has $2^r \cdot 4$ elements, and @thm:tdsc-descent-hom maps it bijectively onto $\delta(E(\mathbb{Q}))$.
:::

The image of the torsion subgroup, $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, always has exactly four elements. A point $P$ with $2P$ in $T$ lies in $T$ itself, so $T \cap 2E(\mathbb{Q}) = 2T$, and @thm:tdsc-descent-hom gives $\delta(T) \cong T/2T$. The counting in the proof above uses only that $T$ is a finite abelian group with $T[2]$ of order 4, and gives $|T/2T| = 4$. When $E(\mathbb{Q})$ has no point of order 4, the four elements are $\delta(O)$, $\delta(T_1)$, $\delta(T_2)$, $\delta(T_3)$, which are then distinct. So rank 0 means that the image is no bigger than $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, and each extra independent point doubles it.

## The 2-coverings

Which candidates are values of $\delta$? Let $(d_1, d_2)$ be a candidate and suppose $\delta(P) = (d_1, d_2)$ for a point $P = (x, y)$ with $y \neq 0$. Then $x - e_1 = d_1u^2$ and $x - e_2 = d_2v^2$ for some rationals $u$, $v$. Since $(x - e_1)(x - e_2)(x - e_3) = y^2$, also $x - e_3 = d_1d_2w^2$ for some rational $w$. Eliminating $x$ gives two equations in $u$, $v$, $w$.

::: definition def:tdsc-covering (2-covering)
Let $d_1, d_2 \in \mathbb{Q}^\times$. The **2-covering** $C_{d_1, d_2}$ of $E$ is the curve in projective space $\mathbb{P}^3$, with coordinates $[u : v : w : t]$, given by
$$ d_1u^2 - d_2v^2 = (e_2 - e_1)t^2 , \qquad d_1u^2 - d_1d_2w^2 = (e_3 - e_1)t^2 . $$ {#eq:tdsc-covering}
Its map to $E$ sends a point with $t = 1$ to $(x, y) = (e_1 + d_1u^2, \; d_1d_2uvw)$.
:::

Each equation is a quadric surface in $\mathbb{P}^3$, and $C_{d_1, d_2}$ is their intersection (@fig:tdsc-covering). A direct check shows that the map lands on $E$: $x - e_1 = d_1u^2$, $x - e_2 = d_2v^2$, $x - e_3 = d_1d_2w^2$, and $y^2$ is the product of the three.

::: figure fig:tdsc-covering {fig=t4-tdsc-covering width=0.95}
The 2-covering $C_{-3,-1}$ of $y^2 = x^3 - 36x$, in the space $t = 1$. Left: the quadrics $v^2 - 3u^2 = 6$ and $u^2 + w^2 = 2$ meet in two closed curves, one with $v > 0$ and one with $v < 0$. The rational point $(u, v, w) = (1, 3, 1)$ is marked. Right: the map $(u, v, w) \mapsto (-3u^2, 3uvw)$ sends both curves onto the oval of $E$, and $(1, 3, 1)$ to $P = (-3, 9)$.
:::

::: proposition prop:tdsc-covering-point (Points of coverings and values of the descent map)
Let $d_1, d_2$ be nonzero rationals. Then $(d_1, d_2) \in \delta(E(\mathbb{Q}))$ if and only if $C_{d_1, d_2}$ has a rational point. The points with $t = 0$ exist only when $(d_1, d_2) = (1, 1)$, and they map to $O$. The points with $u = 0$, $v = 0$ or $w = 0$ map to $T_1$, $T_2$ or $T_3$.
:::

::: proof
Let $P = (x, y) \in E(\mathbb{Q})$ with $\delta(P) = (d_1, d_2)$ and $y \neq 0$. As above, $x - e_1 = d_1u^2$ and $x - e_2 = d_2v^2$ with $u, v \neq 0$, and then $w = y/(d_1d_2uv)$ gives $x - e_3 = d_1d_2w^2$. So $[u : v : w : 1] \in C_{d_1, d_2}(\mathbb{Q})$. If $P = T_1$, the classes say $d_2 = (e_1 - e_2)s^2$ and $d_1d_2 = (e_1 - e_3)s'^2$ for rationals $s, s'$. Then $[0 : 1/s : 1/s' : 1]$ is a point. The cases $T_2$, $T_3$ are the same with $v = 0$, $w = 0$. If $P = O$, then $(d_1, d_2) = (1, 1)$ and $[1 : 1 : 1 : 0]$ is a point.

Conversely let $[u : v : w : t]$ be a rational point. If $t = 0$, then $d_1u^2 = d_2v^2$ and $u^2 = d_2w^2$. Here $u \neq 0$, since otherwise all coordinates vanish. So $d_2$ is a square, and then so is $d_1$. If $t \neq 0$, scale to $t = 1$ and let $P = (x, y)$ be the image. At most one of $u$, $v$, $w$ is 0, since the $e_i$ are distinct. If none is, then $y \neq 0$ and $\delta(P) = (d_1u^2, d_2v^2) = (d_1, d_2)$. If $u = 0$, then $P = T_1$, and the equations give $d_2 = e_1 - e_2$ and $d_1d_2 = e_1 - e_3$ in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, so $(d_1, d_2) = \delta(T_1)$. The cases $v = 0$ and $w = 0$ are the same.
:::

Together with @thm:tdsc-image-finite this gives a method. The **complete 2-descent** of $E$ lists the candidates, decides for each one whether its covering has a rational point, and counts those that do. The count is $2^{r+2}$.

The search for points is the easy half to program.

::: algorithm alg:tdsc-search (Search a covering for points)
Input: the roots $e_1, e_2, e_3$, a candidate $(d_1, d_2)$, and a bound $B$.

1. For each pair of coprime integers $a$, $b$ with $0 \leq a \leq B$ and $1 \leq b \leq B$, put $u = a/b$ and $x = e_1 + d_1u^2$.
2. If $x - e_2$ is $d_2$ times a nonzero square and $x - e_3$ is $d_1d_2$ times a nonzero square, return the point $(x, y)$ of $E$ with $y = \sqrt{(x - e_1)(x - e_2)(x - e_3)}$.
3. If $x = e_i$ for some $i$ and $\delta(T_i)$ equals $(d_1, d_2)$, return $T_i$.
4. If no $u$ succeeds, report that the search failed.
:::

A success proves that $(d_1, d_2)$ is in the image. A failure proves nothing: the point may be beyond the bound, or there may be no point at all. The other half, proving that a covering has no rational point, needs the local tests of the next section.

::: check chk:tdsc-candidates
1. List the candidates $d_1$ for $y^2 = x^3 - x$ with $e_1 = 0$, $e_2 = 1$, $e_3 = -1$, and the candidates $d_2$.
2. A curve has $|\delta(E(\mathbb{Q}))| = 16$. What is its rank?
3. Write down the covering $C_{-1,-1}$ of $y^2 = x^3 - x$ and find a rational point on it.
:::
