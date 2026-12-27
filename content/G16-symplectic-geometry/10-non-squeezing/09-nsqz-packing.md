---
title: More about balls
---

The non-squeezing theorem was the first of many theorems on embeddings of balls. This section states some of them without proof. In dimension four the answers contain numbers that nobody could guess from the volume.

## Two balls in a ball

::: definition def:nsqz-packing (Ball packing) {lean="none: Mathlib has no symplectic embeddings"}
Let $(M, \omega)$ be a symplectic manifold of dimension $2n$. A **symplectic ball packing** of $M$ is a finite family of symplectic embeddings $\varphi_i \colon B^{2n}(r_i) \to M$ whose images are disjoint. For $M = B^{2n}(R)$ its *fraction* is $\sum_ir_i^{2n}/R^{2n}$. A *full packing by $k$ equal balls* exists if the supremum of the fractions for $k$ equal balls is $1$.
:::

The fraction is the part of the volume that the images fill, since symplectic maps keep the volume. So it is at most $1$. This is the *volume bound*.

::: theorem thm:nsqz-two-balls (Two balls, stated) {lean="none: Mathlib has no symplectic embeddings"}
If there is a symplectic packing of $B^{2n}(R)$ by two balls of the radii $r_1$ and $r_2$, then $r_1^2 + r_2^2 \le R^2$.
:::

This theorem is due to Gromov [@gromov1985]. For $n = 1$ it is the volume bound. For $n \ge 2$ it is much stronger. Two equal balls satisfy $r^2 \le \frac12R^2$, so their fraction is at most $2 \cdot 2^{-n} = 2^{1 - n}$. In dimension $4$ they fill at most half of the volume.

## The numbers in dimension four

::: theorem thm:nsqz-packing-numbers (Equal balls in $B^4$, stated) {lean="none: Mathlib has no symplectic embeddings"}
The supremum of the fractions of $B^4(1)$ that $k$ equal balls fill is given by the following table. For each $k \ge 9$ it is $1$.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| fraction | $1$ | $\frac12$ | $\frac34$ | $1$ | $\frac45$ | $\frac{24}{25}$ | $\frac{63}{64}$ | $\frac{288}{289}$ | $1$ |
| supremum of $r^2$ | $1$ | $\frac12$ | $\frac12$ | $\frac12$ | $\frac25$ | $\frac25$ | $\frac38$ | $\frac6{17}$ | $\frac13$ |
:::

McDuff and Polterovich found the numbers for $k \le 9$ in 1994, and Biran proved the last sentence in 1997 [@mcduffpolterovich1994; @biran1997]. A survey of Hutchings has the table [@hutchings2011b]. The proofs turn balls into points of a complex surface, and holomorphic spheres through these points give the bounds. @fig:nsqz-packing shows a ball as a triangle, and the fractions.

::: example ex:nsqz-packing-check (What the two bounds explain)
For $k$ equal balls of the radius $r$ in $B^4(1)$ the fraction is $kr^4$. For $k = 7$ the table gives $7 \cdot \frac9{64} = \frac{63}{64}$, and for $k = 8$ it gives $8 \cdot \frac{36}{289} = \frac{288}{289}$. The two ball theorem gives $r^2 \le \frac12$ for $k \ge 2$, so the fraction is at most $\frac k4$. This explains why the entries are not larger for $k = 2, 3, 4$. For $k = 5$ the bound $\frac54$ is weaker than the volume bound, and the true value $\frac45$ lies below both. So five balls know a restriction that no two of them see.
:::

::: figure fig:nsqz-packing {fig=g16-nsqz-packing width=0.95}
(a) The ball $B^4(1)$ as the triangle $x_1 + x_2 < 1$ with $x_j = |z_j|^2$. Areas in the triangle are proportional to volumes. The four triangles have the size of the image of a ball with $r^2 = \frac12$. (b) The fractions for $k = 1$ to $9$. The dashed line is the volume bound, and the short lines are the bound $\frac k4$.
:::

@fig:nsqz-packing (b) shows that the restrictions become weak for many balls and are absent from $k = 9$ on. In dimension $2n \ge 6$ less was known for a long time. A preprint of September 23, 2026 claims a complete answer [@openai2026cc]. Let closed balls of the radii $r_i$ be given. It says that they have disjoint symplectic embeddings in the open ball $B^{2n}(R)$ exactly if $\sum r_i^{2n} < R^{2n}$ and $r_i^2 + r_j^2 < R^2$ for $i \ne j$. So the two bounds of this section would be the only ones. The preprint is not refereed as of this writing.

## Moving a ball

Let $n \ge 2$ and $R > 0$. The *wall with a hole* is the hyperplane $\{ q_n = 0 \}$ in $\mathbb{R}^{2n}$ without its open ball of the radius $R$ about $0$. The wall does not separate $\mathbb{R}^{2n}$.

::: theorem thm:nsqz-camel (The symplectic camel, stated) {lean="none: Mathlib has no symplectic isotopies"}
Let $\varphi_t$ for $0 \le t \le 1$ be a smooth path of symplectomorphisms of $\mathbb{R}^{2n}$, and let $B$ be a closed ball of the radius $r$. Suppose that no $\varphi_t(B)$ meets the wall, that $\varphi_0(B)$ lies in $\{ q_n < 0 \}$, and that $\varphi_1(B)$ lies in $\{ q_n > 0 \}$. Then $r \le R$.
:::

The name comes from the proverb of the camel and the eye of a needle. The theorem is usually credited to Eliashberg and Gromov [@eliashberggromov1991], and Viterbo gave another proof [@viterbo1992]. We take the statement from a paper of Allais [@allais2018]. A path of maps that keep only the volume can bring a ball of each size through the hole.

::: theorem thm:nsqz-ball-isotopy (Embeddings of a ball in dimension four, stated) {lean="none: Mathlib has no symplectic embeddings"}
Let $r < R$. Any two symplectic embeddings of the closed ball of the radius $r$ in $B^4(R)$ can be joined by a continuous path of such embeddings.
:::

This is a theorem of McDuff [@mcduff1991b]. So there is no knotted ball in a ball of dimension four. @cor:hflw-ball-isotopy is a similar statement in each dimension, but there the balls can move through all of $\mathbb{R}^{2n}$.

## Three kinds of answers

The table compares three kinds of maps: smooth embeddings, embeddings that keep the volume, and symplectic embeddings. Let $n \ge 2$. An entry is a necessary condition on the radii. In the first three rows it is also sufficient.

| Problem | Smooth | Volume | Symplectic |
|---|---|---|---|
| $B^{2n}(r)$ into $B^{2n}(R)$ | none | $r \le R$ | $r \le R$ |
| $B^{2n}(r)$ into $Z(R)$ | none | none | $r \le R$ |
| $B^{2n}(r)$ into $\{ q_1^2 + q_2^2 < R^2 \}$ | none | none | none |
| two balls into $B^{2n}(R)$ | none | $r_1^{2n} + r_2^{2n} \le R^{2n}$ | $r_1^2 + r_2^2 \le R^2$ |

The second row is the subject of this chapter. The third row is @prop:nsqz-flexible. In Chapter 11 ellipsoids take the place of balls, and there the answers have more structure.

::: check chk:nsqz-packing
1. Can two balls of the radii $.8$ and $.7$ be packed in $B^4(1)$? Does the volume bound exclude it?
2. Compute the volume fraction for $k = 6$ from the largest $r^2$ in the table.
3. What does the two ball theorem say about two equal balls in $B^{2n}(1)$ for large $n$?
:::
