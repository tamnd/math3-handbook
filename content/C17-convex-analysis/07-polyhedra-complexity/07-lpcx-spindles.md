---
title: Spindles
---

The square $[0, 1]^2$ has the vertices $0$ and $\mathbf{1} = (1, 1)$. The edges $x_1 = 0$ and $x_2 = 0$ contain $0$, and the edges $x_1 = 1$ and $x_2 = 1$ contain $\mathbf{1}$. So each edge contains exactly one of the two vertices, and their distance is $2 = n - d$. This section shows that a polytope with this property and a distance larger than $d$ gives a counterexample to the [[hirsch-conjecture|Hirsch conjecture]].

::: definition def:lpcx-spindle (Spindle) {lean="none: the graph of a polyhedron is not in Mathlib"}
A $d$-**spindle** is a polytope $P \subseteq \mathbb{R}^d$ of dimension $d$ with two vertices $u$ and $v$ such that each facet of $P$ contains exactly one of them. The vertices $u$ and $v$ are the apices, and the length of the spindle is $\delta(u, v)$.
:::

The definition is the one of Santos [@santos2012, Definition 1.4]. Let $A x \le b$ be an irredundant system for $P$ with $n$ rows, so the rows are the facets (@prop:lpcx-facets). Put $I_u = I(u)$ and $I_v = I(v)$. These two sets partition the rows. Each has rank $d$, so it has at least $d$ rows, and $n \ge 2d$.

::: example ex:lpcx-spindles (The cube and the cross-polytope)
The cube $[0, 1]^d$ with the apices $0$ and $\mathbf{1}$ is a spindle: the facets $x_j = 0$ contain $0$, and the facets $x_j = 1$ contain $\mathbf{1}$. Its length is $d$ by @sec:lpcx-opening. With $0$ and $e_1$ it is not a spindle for $d \ge 2$, since the facet $x_2 = 0$ contains both.

The cross-polytope $\{ x : \sum_j \lvert x_j \rvert \le 1 \}$ has the $2^d$ facets $\sigma^{\mathsf T} x \le 1$ for $\sigma \in \{ \pm 1 \}^d$. The facet of $\sigma$ contains $e_d$ if $\sigma_d = 1$ and $-e_d$ if $\sigma_d = -1$. So it is a spindle with the apices $\pm e_d$. The segment $[e_d, -e_d]$ passes through the interior point $0$, so the apices are not adjacent. For $d \ge 2$ the rows with $\sigma_1 = \sigma_d = 1$ have rank $d - 1$, so $e_1$ is adjacent to $e_d$, and likewise to $-e_d$. So the length is $2$. With $e_1$ and $e_2$ it is not a spindle, since the facet with $\sigma_1 = \sigma_2 = -1$ contains neither.

A simplex of dimension $d \ge 2$ is not a spindle. Each vertex lies in all facets but one, and there are $d + 1 \ge 3$ facets, so two vertices share a facet.
:::

@fig:lpcx-spindle shows the $3$-spindle $P$ of @ex:lpcx-step-example, with $9$ vertices, $7$ facets and length $3$. Near $u$ it agrees with the cone of the facets through $u$, and near $v$ with the cone of the facets through $v$.

::: figure fig:lpcx-spindle {fig=c17-lpcx-spindle width=0.55}
A $3$-spindle with the apices $u$ at the bottom and $v$ at the top. Four facets pass through $u$ and three through $v$. A shortest walk from $u$ to $v$ has three edges.
:::

## Two operations

The construction uses two operations on a polyhedron: a cut by a half-space and a wedge over a facet. For a vector $c \ne 0$ and a number $\beta$ we write $h = \{ x : c^{\mathsf T} x \le \beta \}$, $H = \{ x : c^{\mathsf T} x = \beta \}$, and $H^<$ and $H^>$ for the open sides where $c^{\mathsf T} x < \beta$ and $c^{\mathsf T} x > \beta$.

::: lemma lem:lpcx-cut (Cutting by a half-space) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $R = \{ x \in \mathbb{R}^D : A x \le b \}$, and assume that each nonempty face of $R$ in $H$ is a vertex.

1. The vertices of $R \cap h$ are the vertices of $R$ in $h$ and the points $E \cap H$ for the edges $E$ of $R$ that meet $H^<$ and $H^>$.
2. The edges of $R \cap h$ are of two kinds. They are the sets $E \cap h$ for the edges $E$ of $R$ that meet $H^<$, and the sets $\Phi \cap H$ for the faces $\Phi$ of $R$ of dimension $2$ that meet $H^<$ and $H^>$.
:::

::: proof
We describe $R \cap h$ by the rows of $A$ and the row $(c, \beta)$. Let $F$ be a nonempty face of $R \cap h$. By part (2) of @prop:lpcx-faces it has a point $\bar x$ whose tight rows are the rows tight on $F$. Let $T$ be the set of rows of $A$ tight at $\bar x$, and $G = F_T(R)$. Then $\bar x \in G$, so $I(G) = T$. There are three cases.

(a) If $c^{\mathsf T} \bar x < \beta$, then $F = G \cap h$, and $\dim F = D - \operatorname{rank} A_T = \dim G$. Also $G$ meets $H^<$ at $\bar x$.

(b) If $c^{\mathsf T} \bar x = \beta$ and $c$ lies in the row space of $A_T$, then $c^{\mathsf T} x$ is constant on $G$, so $G \subseteq H$. By the assumption $G$ is a vertex, and $F = G$.

(c) If $c^{\mathsf T} \bar x = \beta$ and $c$ is not in the row space of $A_T$, then $F = G \cap H$ and $\dim F = \dim G - 1$. Take $y$ with $A_T y = 0$ and $c^{\mathsf T} y > 0$. The rows outside $T$ hold strictly at $\bar x$, so $\bar x \pm s y \in G$ for small $s > 0$. So $G$ meets $H^<$ and $H^>$.

Let $F$ be a vertex. In the cases (a) and (b) it is a vertex of $R$ in $h$. In the case (c) it is $E \cap H$ for an edge $E = G$ that meets $H^<$ and $H^>$. If $F$ is an edge, then (b) is not possible. Case (a) gives $F = E \cap h$ for an edge $E = G$ that meets $H^<$, and (c) gives $F = \Phi \cap H$ for a face $\Phi = G$ of dimension $2$ that meets $H^<$ and $H^>$.

Conversely, a vertex $w$ of $R$ in $h$ has tight rows of rank $D$, so it is a vertex of $R \cap h$. Let $E$ be an edge of $R$ that meets $H^<$ and $H^>$. Then $c^{\mathsf T} x$ is not constant on $E$, so $E \cap H$ is one point $z$, and $c$ is not in the row space of $A_{I(E)}$. At $z$ the rows of $I(E)$ and the row $(c, \beta)$ are tight, and their rank is $D$. So $z$ is a vertex of $R \cap h$. If $E$ meets $H^<$, then $E \cap h = \{ x \in R \cap h : A_{I(E)} x = b_{I(E)} \}$ is a face of $R \cap h$ by part (1) of @prop:lpcx-faces. It holds a segment of $E$ in $H^<$, so its dimension is $1$. Let $\Phi$ be a face of dimension $2$ with points $p \in H^<$ and $q \in H^>$, and take $r \in \Phi$ off the line through $p$ and $q$. The set $\Phi \cap H = \{ x \in R \cap h : A_{I(\Phi)} x = b_{I(\Phi)}, \ c^{\mathsf T} x = \beta \}$ is a face of $R \cap h$. The hyperplane $H$ meets the plane of the triangle $p q r$ in a line. This line passes through a point strictly inside the side $[p, q]$ and differs from the line $p q$, so it meets the triangle in a segment of positive length. Since $\Phi \not\subseteq H$, we get $\dim (\Phi \cap H) = 1$.
:::

::: lemma lem:lpcx-wedge (The wedge over a facet) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $R = \{ x \in \mathbb{R}^D : A x \le b \}$, let $f$ be a row, and put $s(x) = b_f - a_f^{\mathsf T} x$. The wedge of $R$ over $f$ (@fig:lpcx-d-step) is $W = \{ (x, t) \in \mathbb{R}^{D + 1} : x \in R, \ \lvert t \rvert \le s(x) \}$, and $\pi(x, t) = x$.

1. For each nonempty face $F$ of $W$, the set $\pi(F)$ is a face of $R$.
2. If $F$ contains a point $(\bar x, \bar t)$ with $\lvert \bar t \rvert < s(\bar x)$, then $F = \{ (x, t) : x \in \pi(F), \ \lvert t \rvert \le s(x) \}$ and $\dim F = \dim \pi(F) + 1$.
3. The vertices of $W$ are the points $(x, s(x))$ and $(x, -s(x))$ for the vertices $x$ of $R$.
:::

::: proof
The rows $f^\pm = (a_f, \pm 1) \le b_f$ say $\pm t \le s(x)$. Together they say $\lvert t \rvert \le s(x)$, and they imply row $f$. So $W$ is the solution set of the rows $(a_i, 0) \le b_i$ for $i \ne f$ and of $f^+$ and $f^-$. Let $F$ be a nonempty face of $W$, and let $T$ be the set of rows $i \ne f$ that are tight on $F$. By part (2) of @prop:lpcx-faces, $F$ is the set of $(x, t) \in W$ with $A_T x = b_T$, and with $t = s(x)$ if $f^+$ is tight on $F$ and $t = -s(x)$ if $f^-$ is.

(1) If at most one of $f^\pm$ is tight on $F$, then $\pi(F) = F_T(R)$, since for $x \in F_T(R)$ one of the points $(x, 0)$ and $(x, \pm s(x))$ lies in $F$. If both are tight, then $t = 0$ and $s(x) = 0$ on $F$, and $\pi(F) = F_{T \cup \{ f \}}(R)$.

(2) Neither $f^+$ nor $f^-$ is tight on $F$, so $F$ is the stated set, and the rows tight on $F$ are those of $T$. A row $i \ne f$ that is tight on $\pi(F)$ is tight on $F$, and row $f$ is not tight at $\bar x$. So the rows tight on $\pi(F)$ are those of $T$, and part (3) of @prop:lpcx-faces gives $\dim F = D + 1 - \operatorname{rank} A_T = \dim \pi(F) + 1$.

(3) If $\{ (x, t) \}$ is a face, then $\{ x \}$ is a face of $R$ by (1), and $\lvert t \rvert = s(x)$ by (2). Conversely, let $x$ be a vertex of $R$. If $s(x) > 0$, the tight rows at $(x, s(x))$ are $(a_i, 0)$ for $i \in I(x)$ and $f^+$, and their rank is $D + 1$. If $s(x) = 0$, the rows $(a_i, 0)$ for $i \in I(x) \setminus \{ f \}$, $f^+$ and $f^-$ are tight. Their span contains $(a_f, 0)$ and $(0, 1)$, so their rank is $D + 1$. The point $(x, -s(x))$ is the same.
:::

## One step

The plan of the proof is this. A spindle with $n > 2d$ facets has a facet $g$ through $u$ whose removal keeps $u$ a vertex, and a facet $f$ through $v$. First we tilt the facet $g$ a little about $u$. Then we take the wedge over $f$ and tilt $g$ once more, in the new direction $t$, so that it cuts the edge above $u$ in its midpoint. This midpoint is the new apex, and it is one edge further from $v$.

::: lemma lem:lpcx-step (One step) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $P \subseteq \mathbb{R}^d$ be a $d$-spindle with $n > 2d$ facets and length $l$. Then there is a $(d + 1)$-spindle with $n + 1$ facets and length at least $l + 1$.
:::

::: proof
*Setup.* Take an irredundant system $A x \le b$ for $P$ with $n$ rows. Since $n > 2d$, one of $I_u$ and $I_v$ has at least $d + 1$ rows. We name the apices so that $\lvert I_u \rvert \ge d + 1$, and we translate $P$ so that $u = 0$. Then $b_i = 0$ for $i \in I_u$, and $b_i > 0$ for $i \in I_v$. The rows of $I_u$ are linearly dependent. Choose $g \in I_u$ with a nonzero coefficient in a linear relation. Then $K = I_u \setminus \{ g \}$ still has rank $d$. Choose $f \in I_v$, and put $q = \sum_{i \in K} a_i$ and $C = \{ y : A_K y \le 0 \}$. For $y \in C$ we have $q^{\mathsf T} y \le 0$, with equality only if $A_K y = 0$, that is, $y = 0$. Let $\hat P$ be the solution set of the rows $i \ne g$. Then $P \subseteq \hat P \subseteq C$, so $\hat P$ has no line. By @prop:lpcx-facets there are points $x_i \in P$ with $I(x_i) = \{ i \}$, and there is $w \in P$ with $A w < b$.

*The first tilt.* For $\varepsilon > 0$ put $c = a_g - \varepsilon q$, $h_1 = \{ x : c^{\mathsf T} x \le 0 \}$, $H_1 = \{ x : c^{\mathsf T} x = 0 \}$ and $P_1 = \hat P \cap h_1$. For $x \in P_1$ we have $x \in C$ and $a_g^{\mathsf T} x \le \varepsilon q^{\mathsf T} x \le 0$, so $P_1 = P \cap h_1$. On $F_g$ we have $c^{\mathsf T} x = -\varepsilon q^{\mathsf T} x \ge 0$. The points $v$, $w$, $x_i$ for $i \ne g$ and the vertices of $P$ outside $F_g$ satisfy $a_g^{\mathsf T} x < 0$. We take $\varepsilon$ so small that $c^{\mathsf T} x < 0$ at all of them. If a nonempty face $G$ of $P$ lies in $H_1$ for two values of $\varepsilon$, then $q^{\mathsf T} x = 0$ on $G$, so $G = \{ u \}$. There are finitely many faces, so we can also take $\varepsilon$ such that $\{ u \}$ is the only nonempty face of $P$ in $H_1$.

(a) *$P_1$ is a $d$-spindle with the apices $u$ and $v$ and $n$ facets.* It is bounded, and its $n$ rows, those of $i \ne g$ and $c^{\mathsf T} x \le 0$, hold strictly at $w$. The point $x_i$ with $i \ne g$ has only row $i$ tight. Since $\lvert I(0) \rvert \ge 2$, $x_g \ne 0$, so $c^{\mathsf T} x_g = -\varepsilon q^{\mathsf T} x_g > 0$. So $[w, x_g]$ has a point $z_g$ with $c^{\mathsf T} z_g = 0$, and only the row $c$ is tight at $z_g$. No row is zero, since the rows $i \ne g$ are irredundant in $P$ and $c^{\mathsf T} w < 0$. By part (2) of @prop:lpcx-facets the $n$ rows are irredundant. At $u$ the tight rows are those of $K$ and $c$, of rank $d$. At $v$ they are those of $I_v$, since $c^{\mathsf T} v < 0$. So each facet contains exactly one apex.

(b) *$\delta_{P_1}(u, v) \ge l$.* @lem:lpcx-cut applies to $P$ and $h_1$. So the vertices of $P_1$ are the vertices of $P$ in $h_1$ and the crossing points $z = E \cap H_1$ of the edges $E = [x, y]$ of $P$ with $c^{\mathsf T} x < 0 < c^{\mathsf T} y$. Put $\psi(z) = y$, and let $\psi$ be the identity on the vertices of $P$ in $h_1$. Two edges of $P$ meet at most in a vertex of $P$, so $E$ is unique. A face of $P$ that contains $z$ contains $E$, since it meets $E$ in a face of $E$ with a point strictly inside $E$. We show that $\psi$ maps the two ends of each edge of $P_1$ to equal or adjacent vertices of $P$. For an edge $E \cap h_1$ the images are the two ends of $E$. Let $\Phi \cap H_1$ be an edge. Its ends lie in $H_1$, so each is $u$ or a crossing point, and their images are vertices of $\Phi$ with $c^{\mathsf T} x \ge 0$. These lie in $F_g$ by the choice of $\varepsilon$. Since $\Phi$ meets $\{ c^{\mathsf T} x < 0 \}$, $\Phi \not\subseteq F_g$, so $\Phi \cap F_g$ is a face of $P$ of dimension at most $1$. So the images are equal or adjacent. A walk from $u$ to $v$ in $G(P_1)$ thus gives a walk from $u$ to $v$ in $G(P)$ with at most as many edges.

(c) *A vertex $z \ne u$ of $P_1$ in $H_1$.* It is a crossing point $E \cap H_1$, strictly inside $E$. The rows of $P$ tight at $z$ are those of $I(E)$, and they have rank $d - 1$. Also $g \notin I(E)$, since $E \not\subseteq F_g$.

*The wedge and the second tilt.* The rows of $\hat P$ are the rows of $P_1$ without $c$.

(p1) *$u$ is the only vertex of $\hat P$ in $H_1$.* A vertex $y$ of $\hat P$ in $H_1$ is a vertex of $P_1$. If $y \ne u$, then by (c) its tight rows in $\hat P$ have rank $d - 1$, which is false.

(p2) *$\{ u \}$ is the only nonempty face of $\hat P$ in $H_1$.* Such a face $G$ lies in $P_1$, so it is bounded. Its vertices are vertices of $\hat P$ in $H_1$. If $G$ had a point $x \ne u$, then $u$ would not maximize $(x - u)^{\mathsf T} y$ on $G$, and @lem:lpcx-connected would give a second vertex.

(p3) *$c^{\mathsf T} r > 0$ for each $r \ne 0$ in the recession cone of $\hat P$.* Otherwise the ray of the points $t r$ with $t \ge 0$ lies in $\hat P \cap h_1 = P_1$, which is bounded.

Let $s(x) = b_f - a_f^{\mathsf T} x$, and recall that all rows of $P_1$ hold strictly at $w$. We choose $\eta > 0$ with these properties.

(i) $\eta s(x) < \lvert c^{\mathsf T} x \rvert$ for each vertex $x \ne u$ of $\hat P$. This is possible by (p1).

(ii) $\eta \lvert a_f^{\mathsf T} r \rvert < c^{\mathsf T} r$ for each $r \ne 0$ in the recession cone of $\hat P$. This is possible by (p3), since $c^{\mathsf T} r$ has a positive minimum on the unit vectors of the cone.

(iii) $c^{\mathsf T} w + \eta s(w) < 0$.

Let $\hat W$ be the wedge of $\hat P$ over $f$, let $h_2 = \{ (x, t) : c^{\mathsf T} x + \eta t \le 0 \}$ with boundary $H_2$, and put $W = \hat W \cap h_2$. Its $n + 1$ rows are $(a_i, 0) \le b_i$ for $i \notin \{ g, f \}$, the rows $f^\pm$, and the row $\tilde c = (c, \eta) \le 0$. Put $\tilde u = (u, 0)$ and $\tilde v = (v, 0)$.

(A) *$W$ is a $(d + 1)$-spindle with the apices $\tilde u$ and $\tilde v$ and $n + 1$ facets.* Let $(r, \tau)$ be in the recession cone of $W$. Then $r$ is in the recession cone of $\hat P$, $\lvert \tau \rvert \le -a_f^{\mathsf T} r$, and $c^{\mathsf T} r \le -\eta \tau \le \eta \lvert a_f^{\mathsf T} r \rvert$. By (ii), $r = 0$, and then $\tau = 0$. So $W$ is bounded. All rows hold strictly at $(w, 0)$. Only row $i$ is tight at $(x_i, 0)$ for $i \notin \{ g, f \}$, and only $\tilde c$ at $(z_g, 0)$. By (iii), only $f^+$ is tight at $(w, s(w))$, and only $f^-$ at $(w, -s(w))$. No row is zero, so by part (2) of @prop:lpcx-facets the $n + 1$ rows are irredundant. At $\tilde u$ the tight rows are those of $K$ and $\tilde c$, since $s(u) = b_f > 0$, and their rank is $d + 1$, since $\eta \ne 0$. At $\tilde v$ we have $s(v) = 0$ and $c^{\mathsf T} v < 0$, so the tight rows are $f^+$, $f^-$ and those of $I_v \setminus \{ f \}$. Their span contains $(0, 1)$ and $(a_i, 0)$ for $i \in I_v$, so their rank is $d + 1$. So each facet contains exactly one apex.

(B) *$\delta_W(\tilde u, \tilde v) \ge l + 1$.* By part (3) of @lem:lpcx-wedge, the vertices of $\hat W$ are the points $(x, \pm s(x))$ for the vertices $x$ of $\hat P$. None lies in $H_2$: for $x \ne u$ by (i), and for $x = u$ since $\eta s(u) > 0$. $\hat W$ has no line, so each nonempty face of $\hat W$ has a vertex, and no such face lies in $H_2$. So @lem:lpcx-cut applies to $\hat W$ and $h_2$. A nonzero $(r, \tau)$ in the recession cone of $\hat W$ has $r \ne 0$ and $c^{\mathsf T} r + \eta \tau \ge c^{\mathsf T} r - \eta \lvert a_f^{\mathsf T} r \rvert > 0$ by (ii), and $c^{\mathsf T} r > 0$ by (p3).

Let $E$ be an edge of $\hat W$ that meets both open sides of $H_2$. It is a segment between two vertices of $\hat W$ or a ray from a vertex. The recession directions point into $\{ c^{\mathsf T} x + \eta t > 0 \}$, so $E$ has a vertex $(x, t)$ in the other open side. By (i), $x = u$ or $c^{\mathsf T} x < 0$. Likewise $E$ has a vertex $(x, t)$ with $x = u$ or $c^{\mathsf T} x > 0$, or a recession direction $(r, \tau)$ with $c^{\mathsf T} r > 0$. So the face $\pi(E)$ of $\hat P$ meets both closed sides of $H_1$, and its dimension is at most $1$. If $\pi(E) \subseteq H_1$, then $\pi(E) = \{ u \}$ by (p2). Else $\pi(E)$ meets $H_1$ in one point. Let $T$ be the set of rows tight on $\pi(E)$. Then $\pi(E) \cap H_1 = \{ x \in P_1 : A_T x = b_T, \ c^{\mathsf T} x = 0 \}$ is a face of $P_1$ with one point, a vertex of $P_1$.

Define $\varphi$ on the vertices of $W$ as follows. A vertex $(x, t)$ of $\hat W$ in $h_2$ has $x = u$, or $c^{\mathsf T} x < 0$ by (i), so $x$ is a vertex of $P_1$, and $\varphi(x, t) = x$. For a crossing point $z = E \cap H_2$, $\varphi(z)$ is the point of $\pi(E) \cap H_1$. As in (b), $E$ is unique, and if $z$ lies in a face $G$ of $\hat W$, then $\varphi(z) \in \pi(G) \cap P_1$.

The images of the two ends of an edge $E \cap h_2$ of $W$ lie in $\pi(E) \cap P_1$. This is a face of $P_1$ of dimension at most $1$. The ends of an edge $\Phi \cap H_2$ are crossing points, so their images lie in $\pi(\Phi) \cap H_1$, which is a face of $P_1$. If $\pi(\Phi) \subseteq H_1$, it is $\{ u \}$ by (p2). Else its dimension is at most $\dim \pi(\Phi) - 1 \le 1$. So $\varphi$ maps the ends of each edge of $W$ to equal or adjacent vertices of $P_1$.

The point $\tilde v = (v, s(v))$ is a vertex of $\hat W$ in $h_2$, so $\varphi(\tilde v) = v$. The face $E_u = \{ (x, t) \in \hat W : A_K x = 0 \} = \{ 0 \} \times [-b_f, b_f]$ is an edge of $\hat W$ that meets both open sides of $H_2$, and $\tilde u = E_u \cap H_2$. So $\varphi(\tilde u) = u$. Each face of $\hat W$ that contains $\tilde u$ contains $E_u$. So an edge of $W$ at $\tilde u$ is $E_u \cap h_2$, whose other end $(u, -b_f)$ maps to $u$, or $\Phi \cap H_2$ with $\Phi \supseteq E_u$. In the second case $\Phi$ contains $(u, 0)$ and $0 < s(u)$, so by part (2) of @lem:lpcx-wedge, $\pi(\Phi)$ is a face of $\hat P$ of dimension $1$ through $u$. By (p2), $\pi(\Phi) \cap H_1 = \{ u \}$, so the other end maps to $u$. So each neighbor of $\tilde u$ maps to $u$.

Let $\tilde u = z_0, z_1, \dots, z_k = \tilde v$ be a walk in $G(W)$. Then $\varphi(z_1) = u$ and $\varphi(z_k) = v$, and consecutive images are equal or adjacent. So $l \le \delta_{P_1}(u, v) \le k - 1$, and $k \ge l + 1$.
:::

::: figure fig:lpcx-d-step {fig=c17-lpcx-d-step width=0.6}
The wedge over the top edge $f$ of a pentagon. Over each point $x$ it has the vertical segment $\lvert t \rvert \le s(x)$, which shrinks to a point over $f$. The plane through the midpoint $\tilde u$ of the segment over $u$ cuts the wedge, and $W$ is the part below the plane.
:::

The step needs $n > 2d$. For $n = 2d$ each of $I_u$ and $I_v$ has exactly $d$ rows, and the removal of a row of $I_u$ leaves rank $d - 1$. So there is no row $g$. The cube is such a spindle. So is each $2$-spindle, since each vertex of a polygon lies in exactly two edges, and so $n = 4$.

## The strong d-step theorem

::: theorem thm:lpcx-d-step (Santos) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $P$ be a $d$-spindle with $n$ facets and length $l$. Then there is a spindle of dimension $n - d$ with $2n - 2d$ facets and length at least $l + n - 2d$.
:::

::: proof
We have $n \ge 2d$. After $k$ steps of @lem:lpcx-step we have a $(d + k)$-spindle with $n + k$ facets and length at least $l + k$. A further step is possible if $n + k > 2(d + k)$, that is, $k < n - 2d$. So we can make $k = n - 2d$ steps. The result has dimension $n - d$, $2n - 2d$ facets and length at least $l + n - 2d$.
:::

This is Theorem 1.5 of Santos [@santos2012]. The theorem turns a spindle with $n$ facets into one whose number of facets is twice its dimension.

::: corollary cor:lpcx-hirsch-fails (The Hirsch conjecture fails) {lean="none: the graph of a polyhedron is not in Mathlib"}
1. If a $d$-spindle with $n$ facets has length $l > d$, then there is a polytope of dimension $D = n - d$ with $N = 2n - 2d$ facets and two vertices at distance greater than $N - D$.
2. There is a $5$-spindle with $48$ facets and length $6$. So there is a polytope of dimension $43$ with $86$ facets and diameter at least $44$.
:::

::: proof
(1) By @thm:lpcx-d-step the distance is at least $l + n - 2d > n - d = N - D$.

(2) Santos lists $48$ points $p \in \mathbb{R}^5$ with the last entry $\pm 1$ [@santos2012, Table 1]. Let $S$ be the set of $y \in \mathbb{R}^5$ with $p^{\mathsf T} y \le 1$ for all $48$ points. With exact integers, `TestSantos` finds that $S$ has $322$ vertices and no ray, and that each of the $48$ rows defines a facet. It also finds that $\pm e_5$ are vertices, that each facet contains exactly one of them, and that $\delta(e_5, -e_5) = 6$. So $S$ is a $5$-spindle with $48$ facets and length $6$. Part (1) with $d = 5$, $n = 48$ and $l = 6$ gives $D = 43$, $N = 86$ and a distance of at least $44$.
:::

The numbers agree with Theorem 1.6 and Corollary 1.7 of Santos [@santos2012]. Santos also reports two other results [@santos2012, Section 1]. All $4$-spindles have length at most $4$, by Santos, Stephen and Thomas. Matschke, Santos and Weibel found a counterexample of dimension $20$ with $40$ facets and diameter $21$.

::: example ex:lpcx-step-example (One step in dimension 3)
The spindle of @fig:lpcx-spindle is
$$ P = \{ x \in \mathbb{R}^3 : \lvert x_1 \rvert \le x_3, \ \lvert x_2 \rvert \le x_3, \ 2 x_1 + x_3 \le 2, \ -x_1 \pm 2 x_2 + x_3 \le 2 \} , $$
with $u = 0$ and $v = (0, 0, 2)$. The four rows through $u$ are $a_1 = (1, 0, -1)$, $a_2 = (-1, 0, -1)$, $a_3 = (0, 1, -1)$ and $a_4 = (0, -1, -1)$, and $a_1 + a_2 - a_3 - a_4 = 0$. The three rows through $v$ have $b_i = 2$. Take $g = 1$, so $q = a_2 + a_3 + a_4 = (-1, 0, -3)$ and $c = a_1 - \varepsilon q = (1 + \varepsilon, 0, -1 + 3 \varepsilon)$. Take $f$ to be the row $2 x_1 + x_3 \le 2$. The program counts rows from $0$, so it uses $g = 0$ and $f = 4$. For $\varepsilon = \eta = \frac{1}{100}$ the new row is $101 x_1 - 97 x_3 + t \le 0$, and the other rows are
$$ \lvert t \rvert \le 2 - 2 x_1 - x_3 , \quad -x_1 \le x_3 , \quad \lvert x_2 \rvert \le x_3 , \quad -x_1 \pm 2 x_2 + x_3 \le 2 . $$
`DStep` builds this system:

```go file=examples/C17/polyhedra/spindle.go region=dstep
// DStep makes one step of the strong d-step construction of Section 7.7. The
// apex u is the origin, so the rows through u are those with b_i = 0. Row g
// passes through u, and the other rows through u still have rank d. Row f
// passes through the other apex. The step first tilts row g to
// a_g - eps q, where q is the sum of the other rows through u. Then it forms
// the wedge over f and adds eta t to the tilted row. Here eps = ep/eq and
// eta = hp/hq.
func DStep(s System, g, f int, ep, eq, hp, hq int64) System {
    d := s.Dim()
    q := make([]int64, d)
    for i, a := range s.A {
        if s.B[i] == 0 && i != g {
            for j := range q {
                q[j] += a[j]
            }
        }
    }
    tilted := make([]int64, d)
    for j := range tilted {
        tilted[j] = sub(mul(eq, s.A[g][j]), mul(ep, q[j]))
    }
    w := Wedge(s, f)
    row := make([]int64, d+1)
    for j := 0; j < d; j++ {
        row[j] = mul(hq, tilted[j])
    }
    row[d] = mul(hp, eq)
    w.A[g] = row
    return w
}

```

`TestDStep` finds that $P$ has $9$ vertices, $7$ facets and length $3$, and that the new polytope is a $4$-spindle with $16$ vertices, $8$ facets and length $4$.
:::

The tilt is necessary. The wedge of $P$ over $f$ without the tilt has $13$ vertices. The point $\tilde u$ is not a vertex of it, so we take the vertex $(u, b_f) = (0, 0, 0, 2)$ in its place. The facet $f^+$ contains both $(u, b_f)$ and $\tilde v$, so the wedge is not a spindle with these apices, and `TestDStep` finds the distance $3$ between them. In general a wedge adds $1$ to $d$ and to $n$, and the diameter does not become smaller. This is the $d$-step lemma of Klee and Walkup [@kleewalkup1967; @santos2013, Lemma 4.7]. The tilt adds the extra unit of length.

Santos proves @thm:lpcx-d-step in the polar setting [@santos2012, Section 2]. There a spindle becomes a prismatoid, a polytope whose vertices lie in two parallel facets, and facets become vertices. The wedge over a facet becomes the one-point suspension over a vertex. The two tilts of the row $g$ do a similar job as his pushing and moving of one vertex. The proof above stays with inequalities and uses only @lem:lpcx-cut and @lem:lpcx-wedge.

::: check chk:lpcx-spindles
1. Is a regular hexagon a $2$-spindle for some pair of vertices?
2. Which pairs of vertices of the cube $[0, 1]^3$ make it a spindle?
3. In @ex:lpcx-step-example, which rows through $u$ can play the part of $g$?
:::
