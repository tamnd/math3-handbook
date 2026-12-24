---
title: More dimensions
---

## The conjecture

::: definition def:hkk-conjecture (Kakeya set conjecture) {lean="none: a conjecture, and Mathlib has no Besicovitch sets"}
The **Kakeya set conjecture** in $\mathbb{R}^n$ says that each compact set with a unit segment in every direction has Hausdorff dimension $n$.
:::

For $n = 2$ this is @thm:hkk-davies. In more dimensions the overlap argument of Córdoba is too weak, because there are many more tubes at a small angle to a given one. But a simple count still gives half of the way. The union of tubes through one point is a *bush* (@fig:hkk-bush). Away from this point the tubes of a bush are almost disjoint. So if many tubes meet at a point, their union is large, and if few tubes meet at each point, the union is large too.

::: figure fig:hkk-bush {fig=n13-hkk-bush width=0.7}
A bush of $19$ tubes in space with the length $1$ and the width $\delta = 0.05$. Their directions have distances of at least $0.2$. At the distance $r$ from the common point, a point can be in two tubes only if their directions differ by at most about $\frac{\delta}{r}$.
:::

::: theorem thm:hkk-bush (The bush) {lean="none: new; Mathlib has no maximal function over tubes"}
Let $n \ge 2$. There is $c > 0$ such that for all Borel sets $E \subseteq \mathbb{R}^n$, $0 < \delta < 1$, $0 < \lambda \le 1$ and $S = \{e : K_\delta 1_E(e) \ge \lambda\}$
$$ |E| \ge c \, \delta^{(n-1)/2} \, \lambda^{(n+1)/2} \, \sigma(S)^{1/2} . $$ {#eq:hkk-bush}
So each set in $\mathbb{R}^n$ with a unit segment in every direction has a Hausdorff dimension of at least $\frac{n+1}{2}$.
:::

::: proof
*The tubes.* Let $\sigma(S) > 0$ and $|E| < \infty$. Let $e_1, \dots, e_N$ be a maximal set of directions in $S$ with $|e_j - e_k| \ge \delta$ for $j \ne k$. The caps of radius $\delta$ around them cover $S$, so $N \ge c \, \delta^{-(n-1)} \sigma(S)$. For each $j$ there is a tube $T_j$ in the direction $e_j$ with $|T_j \cap E| \ge \frac\lambda2 |T_j|$, and $|T_j| = c_n \delta^{n-1}$.

*A bush.* The sum of the measures $|T_j \cap E|$ is at least $c N \lambda \delta^{n-1}$. This is the integral of $\sum_j 1_{T_j}$ over $E$. So $|E| > 0$, and there is a point $x \in E$ that is in at least $\mu$ of the tubes, where
$$ \mu = \frac{c N \lambda \delta^{n-1}}{|E|} . $$ {#eq:hkk-multiplicity}

*The outer part.* Take the tubes $T_j$ that contain $x$, and let $r = \frac\lambda8$. The part of $T_j$ in the ball of radius $r$ around $x$ has at most the length $2r$ in the direction $e_j$. So its measure is at most $2r |T_j| = \frac\lambda4 |T_j|$, and the part of $T_j \cap E$ outside of the ball has at least the measure $\frac\lambda4 |T_j|$.

*The overlap.* Let $y$ be a point with $|y - x| \ge r$. If $x$ and $y$ are in $T_j$, the component of $y - x$ orthogonal to $e_j$ is at most $\delta$. So the angle between $y - x$ and the line $\mathbb{R} e_j$ has a sine of at most $\frac\delta r = \frac{8\delta}{\lambda}$. The directions $e_j$ have distances of at least $\delta$, so at most $C\lambda^{-(n-1)}$ of them satisfy this. Hence
$$ C \lambda^{-(n-1)} \, |E| \ge \sum_{T_j \ni x} \big| \{ y \in T_j \cap E : |y - x| \ge r \} \big| \ge \mu \, \tfrac\lambda4 \, c_n \delta^{n-1} . $$ {#eq:hkk-outer}
With @eq:hkk-multiplicity this gives $|E|^2 \ge c \lambda^{n+1} \delta^{2(n-1)} N \ge c \lambda^{n+1} \delta^{n-1} \sigma(S)$, which is @eq:hkk-bush.

*The dimension.* For $M = \frac{n+1}{2}$ we have $\sigma(S)^{1/2} \ge c \, \sigma(S)^M$. So @eq:hkk-dimension holds with $n - s_0 = \frac{n-1}{2}$, that is, $s_0 = \frac{n+1}{2}$, and @lem:hkk-dimension applies.
:::

::: example ex:hkk-bush (The size of a bush)
Let $n = 3$, and let one tube go through $0$ in each direction of a maximal $\delta$-separated set. There are about $\delta^{-2}$ tubes, each of volume about $\delta^2$. They fill a fixed part of the ball of radius $\frac12$, and at the distance $r$ about $r^{-2}$ tubes overlap. So a full bush is as large as possible. If each point is in at most $\delta^{-1}$ tubes, the union has a volume of at least $c \, \delta$. If some point is in more than $\delta^{-1}$ tubes, its bush by itself has a volume of more than $c \, \delta$. This compromise gives the loss $\delta^{(n-1)/2} = \delta$, and the dimension $2$.
:::

## What is known

Wolff replaced the bush by a *hairbrush*, the tubes that meet one given tube. He proved in 1995 that the dimension is at least $\frac{n+2}{2}$ [@wolff1995].

Here is the count for $n = 3$ in rough form, for about $\delta^{-2}$ tubes with separated directions. Let $V$ be the volume of their union. The sum of the volumes is about $1$, so a typical point of the union is in $\mu = \frac1V$ tubes. Follow one tube $T$ from end to end. It consists of $\delta^{-1}$ pieces of length $\delta$, and at each piece about $\mu$ other tubes cross it. So the hairbrush of $T$ has $\frac\mu\delta$ tubes. Each of them is near a plane that contains the axis of $T$, and there are $\delta^{-1}$ such planes with different $\delta$-neighborhoods. Inside one of them the tubes are as in the plane, and there Córdoba's bound @eq:hkk-overlap says that they are disjoint up to a logarithm. Different planes meet only near $T$. So the hairbrush has a volume of about $\frac\mu\delta \, \delta^2 = \mu\delta$, up to the logarithm. From $V \ge \mu\delta$ and $\mu = \frac1V$ we get $V \ge \delta^{1/2}$, and the dimension $3 - \frac12 = \frac52$. A bush gives only $V \ge \delta$. This count assumes that most tubes cross $T$ at a large angle. The general case needs more care, and @exr:hkk-wolff has the special case in full.

We state the present results without proof.

::: remark rem:hkk-known (Lower bounds for the dimension) {lean="none: results without proof here"}
1. For $n = 3$ the bound of Wolff is $\frac52$. Wang and Zahl proved in a preprint of 2025 that each such set in $\mathbb{R}^3$ has Hausdorff dimension $3$ [@wangzahl2025]. Guth, Wang and Zahl have a shorter proof [@guthwangzahl2026]. So the conjecture is proved for $n = 3$.
2. For $n = 4$ Katz and Zahl proved the bound $3.059$ [@katzzahl2021]. A preprint of 2026 by Choudhuri gives $3.073$ [@choudhuri2026].
3. For $n \ge 4$ no refereed proof of the conjecture is known as of December 2026. A preprint of OpenAI, dated September 24, 2026, claims a proof for $n = 4$ [@openai2026af]. The bound $\lVert K_\delta f \rVert_n \le C_\varepsilon \delta^{-\varepsilon} \lVert f \rVert_n$ for the maximal function is stronger than the conjecture. For $n = 2$ it follows from @thm:hkk-cordoba. For $n = 3$ it is an open problem in the survey [@zahl2025] of December 2025. A preprint of OpenAI, dated September 23, 2026, claims a proof for $n = 3$ [@openai2026ae]. A preprint of OpenAI, dated October 25, 2026, claims both the conjecture and this bound for every $n \ge 2$ [@openai2026aj]. These three preprints of OpenAI are not refereed at the time of writing, and this chapter does not use them.
:::

Over a finite field Dvir solved the same problem in all dimensions with one page of algebra (@exr:hkk-finite-fields).

## Restriction and tubes

Why does the restriction problem of Chapter 11 need tubes? In this section $E$ is the extension operator of Chapter 11, not the set of @thm:hkk-bush. It turns a small cap of the sphere into a wave that has a constant size on a tube (@eq:hrs-knapp). With one cap for each direction we can place the tubes as we like. So a bound for the extension operator is a bound for the overlap of arbitrary tubes.

::: proposition prop:hkk-restriction-kakeya (Restriction gives Kakeya) {lean="none: new; Mathlib has no restriction estimates"}
Let $n \ge 2$, and suppose that the restriction conjecture of @rem:hrs-conjectures is true in $\mathbb{R}^n$. Then each bounded set in $\mathbb{R}^n$ with a unit segment in every direction has the box-counting dimension $n$.
:::

The idea is as follows, and @exr:hkk-box has the details. The conjecture says in particular that $E$ maps $L^\infty(\sigma)$ to $L^s(\mathbb{R}^n)$ for each $s > \frac{2n}{n-1}$ (@eq:hrs-restriction-conjecture). We take $g = \sum_j \pm g_j$ with one modulated cap of radius $\delta$ for each direction $e_j$. Then $|g| \le 1$ for all signs. By Khinchin's inequality the mean over the signs gives a bound for $\int (\sum_j |E g_j|^2)^{s/2} \, dx$. The functions $|E g_j|$ are at least $c \, \delta^{n-1}$ on tubes of length $\delta^{-2}$ and width $\delta^{-1}$. After a dilation by $\delta^2$ these tubes have the length $1$ and the width $\delta$, and we get
$$ \int \Big( \sum_j 1_{T_j} \Big)^{s/2} dx \le C \, \delta^{2n - (n-1)s} . $$ {#eq:hkk-square-tubes}
For $s$ near $\frac{2n}{n-1}$ the exponent is near $0$. So the tubes cannot overlap much.

Tao proved in 1999 that the Bochner-Riesz conjecture implies the restriction conjecture [@tao1999]. So it has the same consequence for sets with a unit segment in every direction.

Bourgain used bounds for such tubes in the other direction, to improve the exponent of Stein and Tomas in $\mathbb{R}^3$ [@bourgain1991]. So the restriction problem and the Kakeya problem have been studied together since then.

::: check chk:hkk-higher
1. Which bounds do @thm:hkk-bush and the theorem of Wolff give for $n = 2$, $3$ and $10$?
2. Where does the proof of @thm:hkk-bush use that the directions are separated?
3. Why is the exponent $s = \frac{2n}{n-1}$ the natural limit in @eq:hkk-square-tubes?
:::
