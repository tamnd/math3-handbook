---
title: Shellings
---

## Building the boundary facet by facet

Put the six facets of the cube $[-1, 1]^3$ down one at a time, in the order
$$ z_+, \ x_+, \ y_+, \ x_-, \ y_-, \ z_-, $$
where $x_+$ is the facet $x_1 = 1$, $x_-$ is the facet $x_1 = -1$, and so on. @fig:fltc-shelling shows the six steps. The second facet $x_+$ meets the first one in one edge. The third facet $y_+$ meets the first two in two edges with a common vertex. The facets $x_-$ and $y_-$ meet the earlier ones in a path of two and of three edges. The last facet $z_-$ meets the earlier ones in its whole boundary. At each step the new square meets the old part in a piece that we can build edge by edge in the same manner.

::: figure fig:fltc-shelling {fig=g26-fltc-shelling width=0.95}
Six steps of a shelling of the cube, drawn flat: the small square is $z_+$, the outside of the large square is $z_-$, and the four trapezoids are the other facets. Each panel shows the facets that are down. The new facet is dark, and the edges where it meets the earlier facets are thick. From the second panel to the sixth panel these edges are $1$, $2$, $2$, $3$ and $4$ in number, and in each panel except the last they form a path.
:::

Not every order works. In the order $z_+, x_+, x_-, z_-, \dots$ the fourth facet $z_-$ meets the first three in two opposite sides of the square $z_-$. In the rule below, these must be the first two edges of an order of the four edges in which the second edge meets the first. Opposite sides do not meet, so this order fails at step four. The order $z_+, z_-, \dots$ fails at step two, since $z_+ \cap z_- = \varnothing$.

::: definition def:fltc-shelling (Shelling) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$, and let $F_1, \dots, F_m$ be the facets of $P$ in some order. If $d = 1$, each of the two orders of the two vertices of $P$ is a **shelling** of $P$. If $d \ge 2$, the order is a shelling if for each $j$ there is a shelling $G_1, \dots, G_s$ of the facets of the polytope $F_j$ and a number $r_j$ with
$$ F_j \cap (F_1 \cup \dots \cup F_{j-1}) = G_1 \cup \dots \cup G_{r_j}, $$
where $r_1 = 0$ and $1 \le r_j \le s$ for $j \ge 2$.
:::

For $j = 1$ the union on the left is empty, so the condition says only that $F_1$ has a shelling. Each facet $F_j$ has dimension $d - 1$, so the definition calls itself in dimension $d - 1$ and ends at dimension $1$.

For $d = 2$ the polytope $P$ is a polygon, its facets are its edges, and the facets of an edge are its two endpoints. So a shelling of a polygon is an order of its edges in which each edge after the first meets the earlier edges in one of its endpoints or in both of them. For $d = 3$ each facet after the first meets the earlier facets in the union of the first $r_j \ge 1$ edges of a shelling of the polygon $F_j$. In the first order of the cube these unions are the thick paths of @fig:fltc-shelling.

## Lines in general position

A shelling can come from a line. We first fix a normal form. Let $P \subseteq \mathbb{R}^d$ be a polytope of dimension $d \ge 1$ and $z \in \operatorname{int} P$. Translate $P$ so that $z = 0$. For each facet $F$ let $u_F \ne 0$ satisfy $F = F(P, u_F)$. Since $0$ is an interior point, it is not in $F$ (@prop:pltp-faces, part 3), so $h_P(u_F) > \langle 0, u_F \rangle = 0$. Put $a_F = u_F / h_P(u_F)$. By @thm:pltp-facets, part 1,
$$ P = \{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}, \qquad F_i = \{ x \in P : \langle a_i, x \rangle = 1 \}, $$
where $a_i = a_{F_i}$. Different facets have different vectors $a_i$, since $F_i = F(P, a_i)$. We call this the *normal form* of $P$ at $z$.

::: definition def:fltc-line-shelling (Line shelling) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$ with the facets $F_1, \dots, F_m$. Let $z \in \operatorname{relint} P$, and let $c \ne 0$ be a vector with $z + c \in \operatorname{aff} P$. For each $i$ the line $z + sc$, $s \in \mathbb{R}$, meets $\operatorname{aff} F_i$ in one point $z + s_i c$ or not at all. Put $t_i = 1 / s_i$ in the first case and $t_i = 0$ in the second case. The line, with the direction $c$, is *general* for $P$ if the numbers $t_1, \dots, t_m$ are different and not $0$. The order of the facets by decreasing $t_i$ is then a **line shelling** of $P$.
:::

The definition makes sense. An affine bijection of $\operatorname{aff} P$ onto $\mathbb{R}^d$ keeps faces (@sec:pltp-faces) and sends $z + sc$ to $z' + sc'$ with the same $s$, so it keeps the $t_i$. So let $P \subseteq \mathbb{R}^d$ be in normal form at $z$. Then $\operatorname{aff} F_i$ is the hyperplane $\langle a_i, x \rangle = 1$, since it lies in it and has dimension $d - 1$. The line $sc$ meets it where $s \langle a_i, c \rangle = 1$, so
$$ t_i = \langle a_i, c \rangle. $$
For a point $z \ne 0$ of $\operatorname{int} P$ and the rows $\langle a_i, x \rangle \le 1$, the same count gives $t_i = \langle a_i, c \rangle / (1 - \langle a_i, z \rangle)$.

Here is the meaning of the order, and @fig:fltc-line shows it for a pentagon. Fly from $z$ along the line in the direction $c$. As $s$ grows from $0$, the flight crosses the hyperplanes with $t_i > 0$ at $s = 1/t_i$, in the order of decreasing $t_i$. After each crossing, one more facet is *visible*: the point is beyond its hyperplane. Then the flight passes through infinity and comes back from the other side, with $s$ from $-\infty$ up to $0$. It crosses the hyperplanes with $t_i < 0$, again in the order of decreasing $t_i$, and at each crossing one facet stops being visible. List each facet when the flight crosses its hyperplane. This list is the order by decreasing $t$, with the step through infinity between the positive and the negative values.

::: figure fig:fltc-line {fig=g26-fltc-line width=0.9}
The flight along a line past the pentagon with the corners $(0, 0)$, $(4, 0)$, $(5, 3)$, $(2, 5)$ and $(-1, 3)$. The line starts at $z = (3/4, 15/4)$ with the direction $c = (4, 3)$. The dots are the points where it crosses the lines of the five edges, and the numbers $1$ to $5$ give the order of the line shelling.
:::

Let $E_1, \dots, E_5$ be the edges of the pentagon of @fig:fltc-line, where $E_k$ joins the $k$-th and the $(k + 1)$-th corner in the list, and $E_5$ joins $(-1, 3)$ to $(0, 0)$. With $z = (3/4, 15/4)$ and $c = (4, 3)$ the numbers are
$$ t(E_3) = \tfrac{68}{25}, \quad t(E_4) = \tfrac{4}{5}, \quad t(E_2) = \tfrac{2}{3}, \quad t(E_1) = -\tfrac{4}{5}, \quad t(E_5) = -\tfrac{5}{2}. $$
The order $E_3, E_4, E_2, E_1, E_5$ is a shelling: each edge meets the earlier ones in one endpoint, and $E_5$ meets them in both. For the cube $[-1, 1]^3$ with the rows $\pm x_k \le 1$, the point $z = (1/2, 0, 0)$ and $c = (1, 1, 3)$, the formula with $z \ne 0$ gives $t = 3, 2, 1, -2/3, -1, -3$ for $z_+, x_+, y_+, x_-, y_-, z_-$. This is the order of @fig:fltc-shelling.

General lines exist, by a small lemma on affine functions.

::: lemma lem:fltc-general-point (Avoiding finitely many hyperplanes) {lean="none: the lemma is a step of the proofs of this chapter"}
Let $A \subseteq \mathbb{R}^n$ be an affine subspace of dimension $k \ge 0$, and let $U \subseteq A$ be a nonempty set that is open in $A$. Let $\varphi_1, \dots, \varphi_r$ be affine functions on $\mathbb{R}^n$, none of which is $0$ at all points of $A$. Then some $z \in U$ has $\varphi_i(z) \ne 0$ for all $i$.
:::

::: proof
If $k = 0$, then $A = U = \{p\}$ and each $\varphi_i(p) \ne 0$. Let $k \ge 1$, take $p \in U$ and a basis $e_1, \dots, e_k$ of the directions of $A$. Write $\varphi_i(x) = \lambda_i(x) + \beta_i$ with $\lambda_i$ linear. For a number $\tau$ put $e(\tau) = e_1 + \tau e_2 + \dots + \tau^{k-1} e_k$. If $\lambda_i(e_l) = 0$ for all $l$, then $\varphi_i$ is constant on $A$, and this constant is not $0$. For the other $i$, the function $\tau \mapsto \lambda_i(e(\tau))$ is a nonzero polynomial of degree at most $k - 1$, so it has at most $k - 1$ roots. Choose $\tau$ outside these finitely many roots and put $e = e(\tau)$. For each $i$ of the second kind, $s \mapsto \varphi_i(p + se)$ is an affine function of $s$ with a nonzero slope, so it has exactly one zero. Since $U$ is open in $A$, the points $p + se$ with $|s| < \delta$ lie in $U$ for some $\delta > 0$. Take such an $s$ outside the finitely many zeros, and put $z = p + se$.
:::

In the normal form at $z$, the line with the direction $c$ is general if $\langle a_i, c \rangle \ne 0$ and $\langle a_i - a_j, c \rangle \ne 0$ for all $i \ne j$. The vectors $a_i$ and $a_i - a_j$ are not $0$, so these linear functions of $c$ are not $0$ on all of $\mathbb{R}^d$. By @lem:fltc-general-point with $A = U = \mathbb{R}^d$, a general direction $c$ exists. So each polytope of dimension $d \ge 1$ has line shellings, and by the next theorem it has shellings.

## The theorem of Bruggesser and Mani

::: theorem thm:fltc-line-shelling (Line shellings are shellings) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$. Let a line $z + sc$ be general for $P$, and let $F_1, \dots, F_m$ be the facets in the order of the line, so $t_1 > t_2 > \dots > t_m$. Put $U_j = F_j \cap (F_1 \cup \dots \cup F_{j-1})$.

1. $t_1 > 0 > t_m$.
2. The line $z + s(-c)$ is general for $P$, and its order is $F_m, \dots, F_1$.
3. For $1 < j < m$, the set $U_j$ is not empty, and it is not the union of all facets of $F_j$. The set $U_m$ is the union of all facets of $F_m$.
4. The order $F_1, \dots, F_m$ is a shelling of $P$. If $d \ge 2$, then for each $j \ge 2$ the set $U_j$ is the union of the first $r_j \ge 1$ facets of a line shelling of $F_j$.
:::

The proof follows this plan.

1. Put $P$ in normal form at $z$, so that $t_i = \langle a_i, c \rangle$.
2. The point $x_j = c / t_j$ where the flight crosses the hyperplane of $F_j$ tells which facets come before $F_j$.
3. The set $U_j$ is the union of the facets of $F_j$ that $x_j$ sees, or of those that it does not see.
4. These facets come first in a line shelling of $F_j$ through $x_j$, so induction on $d$ ends the proof.

::: proof
*Normal form.* By the remarks after @def:fltc-line-shelling we may take $P \subseteq \mathbb{R}^d$ in normal form at $z = 0$, with the rows $\langle a_i, x \rangle \le 1$ and $t_i = \langle a_i, c \rangle$. Let $H_j = \{ x : \langle a_j, x \rangle = 1 \}$.

*Parts 1 and 2.* The polytope $P$ is bounded, so the point $sc$ is outside $P$ for a large $s > 0$. Then some row breaks, so some $\langle a_i, c \rangle > 0$. The same with $-c$ gives some $\langle a_i, c \rangle < 0$. So $t_1 > 0 > t_m$. For the direction $-c$ the numbers are $-t_i$, which are different and not $0$, and their decreasing order is $F_m, \dots, F_1$.

*The points $x_j$.* Put $x_j = c / t_j$. Then $x_j \in H_j$ and $\langle a_i, x_j \rangle = t_i / t_j$ for all $i$. Since the $t_i$ are different, $\langle a_i, x_j \rangle \ne 1$ for $i \ne j$, and

(A) if $t_j > 0$, then $i < j$ if and only if $\langle a_i, x_j \rangle > 1$; if $t_j < 0$, then $i < j$ if and only if $\langle a_i, x_j \rangle < 1$.

*Dimension one.* If $d = 1$, then $P$ is a segment and $m = 2$. Part 4 holds by @def:fltc-shelling. In part 3 only $j = m = 2$ occurs, and $U_2 = F_2 \cap F_1$ is empty, the union of the facets of the point $F_2$ (its only facet is $\varnothing$). Now let $d \ge 2$, and assume that the theorem holds in dimension $d - 1$.

*The facets of $F_j$.* Let $G$ be a facet of $F_j$. By @lem:fltc-faces-of-face it is a face of $P$ of dimension $d - 2$, so by @prop:pltp-ridge it lies in exactly two facets of $P$, namely $F_j$ and one more facet $F_{i(G)}$. The set $F_j \cap F_{i(G)}$ is a face of $F_j$ (@prop:pltp-faces, part 5, and @lem:fltc-faces-of-face). It contains $G$, and it is not $F_j$, since two facets of the same dimension cannot lie one in the other (@thm:fltc-lattice, part 2). By the same part, $F_j \cap F_{i(G)} = G$. So $\langle a_{i(G)}, x \rangle \le 1$ on $F_j$ with equality exactly on $G$, that is, $G = F(F_j, a_{i(G)})$ and $h_{F_j}(a_{i(G)}) = 1$. The affine hull of $F_j$ is $H_j$, since both have dimension $d - 1$. Now @thm:pltp-facets, part 1, applied to $F_j$ with $u_G = a_{i(G)}$, gives

(B) $F_j = H_j \cap \{ x : \langle a_{i(G)}, x \rangle \le 1 \text{ for each facet } G \text{ of } F_j \}$.

A point $y \in \operatorname{relint} G$ lies in no other facet $G'$ of $F_j$. Indeed, $G \cap G'$ would be a face of $G$ that meets $\operatorname{relint} G$, so $G \cap G' = G$ by @prop:pltp-faces, part 3, and then $G = G'$ by @thm:fltc-lattice, part 2.

*The set $U_j$.* We show that

(C) $U_j$ is the union of the facets $G$ of $F_j$ with $i(G) < j$.

Each such $G$ lies in $F_j \cap F_{i(G)} \subseteq U_j$. Conversely, let $y \in F_j \cap F_i$ with $i < j$. Put $w = x_j - y$ if $t_j > 0$, and $w = y - x_j$ if $t_j < 0$. Then $\langle a_j, w \rangle = 0$, and $\langle a_i, w \rangle > 0$ by (A), since $\langle a_i, y \rangle = 1$. For each $\varepsilon > 0$ the point $y + \varepsilon w$ lies in $H_j$ and breaks row $i$, so it is not in $F_j$. By (B), some facet $G$ of $F_j$ has $\langle a_{i(G)}, y + \varepsilon w \rangle > 1$. There are finitely many facets, so one facet $G$ serves for arbitrarily small $\varepsilon$. Then $\langle a_{i(G)}, y \rangle \ge 1$, so $y \in G$ and $\langle a_{i(G)}, w \rangle > 0$. If $t_j > 0$, this says $\langle a_{i(G)}, x_j \rangle > 1$, and if $t_j < 0$, it says $\langle a_{i(G)}, x_j \rangle < 1$. In both cases $i(G) < j$ by (A).

*A line for $F_j$.* For a facet $G$ of $F_j$ write $a = a_{i(G)}$ and $\alpha_G = \langle a, x_j \rangle$, so $\alpha_G \ne 1$. For $y \in \mathbb{R}^d$ put $\varphi_G(y) = \alpha_G - \langle a, y \rangle$. For two facets $G \ne G'$, with $a' = a_{i(G')}$ and $\alpha' = \alpha_{G'}$, put
$$ \psi_{G, G'}(y) = (\alpha_G - \alpha') + (\alpha' - 1) \langle a, y \rangle - (\alpha_G - 1) \langle a', y \rangle. $$
On $G$ we have $\varphi_G = \alpha_G - 1 \ne 0$. At a point $y \in \operatorname{relint} G$ we have $\psi_{G, G'}(y) = (\alpha_G - 1)(1 - \langle a', y \rangle) \ne 0$, since $y \notin G'$. So none of these affine functions is $0$ on all of $H_j$. By @lem:fltc-general-point there is a point $z_j \in \operatorname{relint} F_j$ where all of them are not $0$. Put $c_j = x_j - z_j$. It is not $0$, since $\varphi_G(x_j) = 0$, and $z_j + c_j = x_j \in H_j$. The line $z_j + s c_j$ meets $\operatorname{aff} G = H_j \cap \{ \langle a, x \rangle = 1 \}$ where $\langle a, z_j \rangle + s(\alpha_G - \langle a, z_j \rangle) = 1$. So its number for $G$ is
$$ t_G = \frac{\alpha_G - \langle a, z_j \rangle}{1 - \langle a, z_j \rangle}, \qquad t_G - 1 = \frac{\alpha_G - 1}{1 - \langle a, z_j \rangle}, $$
where $1 - \langle a, z_j \rangle > 0$ because $z_j \notin G$. The number $t_G$ is $0$ only if $\varphi_G(z_j) = 0$. After multiplication by the two positive denominators, $t_G = t_{G'}$ only if $\psi_{G, G'}(z_j) = 0$. So the line is general for $F_j$. Also $t_G > 1$ if and only if $\alpha_G > 1$, and $t_G < 1$ if and only if $\alpha_G < 1$.

*Part 4.* By (A) and (C), $U_j$ is the union of the facets $G$ of $F_j$ with $\alpha_G > 1$ if $t_j > 0$, and with $\alpha_G < 1$ if $t_j < 0$. In the first case these are the facets with $t_G > 1$. They are the first $r_j$ facets of the line shelling of $F_j$ with the direction $c_j$, where $r_j$ is their number. In the second case they are the facets with $t_G < 1$, that is, with $-t_G > -1$. By part 2 for $F_j$ they are the first $r_j$ facets of the line shelling with the direction $-c_j$. Both orders are line shellings of $F_j$, so they are shellings by part 4 in dimension $d - 1$. For $j = 1$ we have $U_1 = \varnothing$ and $r_1 = 0$. So the order $F_1, \dots, F_m$ is a shelling once $r_j \ge 1$ for $j \ge 2$, and this follows from part 3.

*Part 3.* Let $1 < j < m$. If $t_j > 0$, then $\langle a_1, x_j \rangle = t_1 / t_j > 1$. If $t_j < 0$, then $\langle a_m, x_j \rangle = t_m / t_j > 1$, since $t_m < t_j < 0$. In both cases $x_j \notin P$, so $x_j \in H_j \setminus F_j$. By (B) some facet $G$ of $F_j$ has $\alpha_G > 1$, so $t_G > 1$. By part 1 for $F_j$ some facet $G'$ has $t_{G'} < 0 < 1$. So neither the set of facets with $t_G > 1$ nor the set with $t_G < 1$ is empty, and neither contains all facets of $F_j$. The union of the facets in one of these sets misses the points of $\operatorname{relint} G''$ for each facet $G''$ outside the set. So $U_j$ is not empty and is not the union of all facets of $F_j$. For $j = m$ we have $t_m < 0$ and $\langle a_i, x_m \rangle = t_i / t_m < 1$ for all $i \ne m$, so $\alpha_G < 1$ for all $G$, and $U_m$ is the union of all facets of $F_m$.
:::

::: check chk:fltc-shelling

1. Put the square $[-1, 1]^2$ in normal form at $0$, and take $c = (2, 1)$. Find the four numbers $t_i$ and the line shelling.
2. Is the order $x_+, x_-, y_+, y_-$ of the edges of the square a shelling?
3. In the line shelling $z_+, x_+, y_+, x_-, y_-, z_-$ of the cube, which edges of the fifth facet $y_-$ lie in earlier facets? Is their union the beginning of a shelling of the square $y_-$?
:::
