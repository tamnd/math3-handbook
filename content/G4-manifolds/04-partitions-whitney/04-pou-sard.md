---
title: Measure zero and Sard's theorem
---

A smooth map $F \colon M \to N$ has critical points, where its differential is not onto, and critical values, the images of the critical points (@def:sie-critical-point, @def:sie-regular-value). Chapter 3 showed that the preimage of a regular value is a submanifold. This section shows that regular values are plentiful: the critical values form a set of measure zero. So almost every value of a smooth map is regular, and we may pick one whenever a proof needs it.

## Measure zero in Euclidean space and in a manifold

N2 and N3 defined sets of measure zero by countable covers with boxes or intervals (@rem:mult-measure-zero, @def:leb-measure-zero). We recall the definition in $\mathbb{R}^n$ and carry it to manifolds.

::: definition def:pou-measure-zero (Measure zero)
A set $A \subseteq \mathbb{R}^n$ has measure zero when for each $\varepsilon > 0$ there are countably many closed cubes $Q_1, Q_2, \dots$ that cover $A$ with $\sum_j \operatorname{vol}(Q_j) < \varepsilon$. A subset $A$ of a smooth $n$-manifold $M$ has measure zero in $M$ when $\varphi(A \cap U)$ has measure zero in $\mathbb{R}^n$ for each smooth chart $(U, \varphi)$ of $M$. This is the notion of **measure zero in a manifold**.
:::

::: lean def:pou-measure-zero
:::

Boxes and cubes give the same sets of measure zero, since a box can be covered by finitely many small cubes of total volume as close to its own volume as we like. Open and closed cubes also give the same sets: enlarge each cube a little. Three facts in $\mathbb{R}^n$ are used again and again.

1. A subset of a set of measure zero has measure zero.
2. A countable union of sets $A_1, A_2, \dots$ of measure zero has measure zero: cover $A_j$ by cubes of total volume $\varepsilon/2^j$.
3. A nonempty open set does not have measure zero. It contains a closed cube $Q$ of volume $v > 0$. A cover of $Q$ by open cubes of total volume less than $v$ has a finite subcover, since $Q$ is compact, and this is impossible by the content of N2 (@def:content-zero).

So the complement of a set of measure zero is dense. A hyperplane $\{ x^n = c \}$ has measure zero, as a countable union of pieces $[-k, k]^{n-1} \times \{ c \}$, each inside a box of volume $(2k)^{n-1} \delta$ for every $\delta > 0$.

The definition on a manifold asks a condition in every chart. The next proposition shows that one atlas is enough, since the transition maps keep sets of measure zero.

::: proposition prop:pou-measure-zero-invariant (C¹ maps keep measure zero)
Let $U \subseteq \mathbb{R}^n$ be open, let $F \colon U \to \mathbb{R}^n$ be of class $C^1$, and let $A \subseteq U$ have measure zero. Then $F(A)$ has measure zero.
:::

::: proof
The open set $U$ is a countable union of closed cubes $K$ such that a slightly larger closed cube $K'$ with the same centre also lies in $U$. By fact 2 it is enough to show that $F(A \cap K)$ has measure zero for one such $K$. The cube $K'$ is compact and convex, and the derivative $DF$ is continuous on it, so $\lVert DF \rVert \le L$ on $K'$ for some $L$. By the mean value inequality (@thm:mean-value-inequality), $\lVert F(\mathbf{x}) - F(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for $\mathbf{x}, \mathbf{y} \in K'$.

Let $\varepsilon > 0$, and cover $A \cap K$ by closed cubes $Q_j$ of total volume less than $\varepsilon$. We may take each side smaller than the gap between $K$ and the boundary of $K'$, and drop the cubes that miss $K$. Then each $Q_j$ lies in $K'$. A cube of side $s$ has diameter $\sqrt{n} \, s$, so its image lies in a ball of radius $L \sqrt{n} \, s$, and so in a cube of side $2L\sqrt{n} \, s$. So $F(A \cap K)$ is covered by cubes of total volume less than $(2L\sqrt{n})^n \varepsilon$. Since $\varepsilon$ is arbitrary, $F(A \cap K)$ has measure zero.
:::

::: lean prop:pou-measure-zero-invariant
:::

Let $\mathcal{A}$ be a smooth atlas of $M$, and suppose that $\varphi(A \cap U)$ has measure zero for each chart of $\mathcal{A}$. Let $(V, \psi)$ be any smooth chart. Countably many charts $(U_i, \varphi_i)$ of $\mathcal{A}$ cover $M$, by second countability, and
$$ \psi(A \cap V) = \bigcup_i (\psi \circ \varphi_i^{-1}) \big( \varphi_i(A \cap U_i \cap V) \big) . $$
Each piece is the image of a set of measure zero under a smooth transition map, so it has measure zero, and so has the union. So measure zero in $M$ can be tested in one atlas, and a diffeomorphism keeps sets of measure zero. The three facts above hold in $M$ as well: in particular, a set of measure zero in $M$ has a dense complement.

## The image of a smaller manifold

::: proposition prop:pou-mini-sard (Images of manifolds of lower dimension) {lean="none: this library has sets of measure zero, but not this result"}
Let $M$ be a smooth $m$-manifold and $N$ a smooth $n$-manifold with $m < n$, and let $F \colon M \to N$ be smooth. Then $F(M)$ has measure zero in $N$.
:::

::: proof
First let $M = U$ be open in $\mathbb{R}^m$ and $N = \mathbb{R}^n$. Define $G \colon U \times \mathbb{R}^{n - m} \to \mathbb{R}^n$ by $G(\mathbf{x}, \mathbf{y}) = F(\mathbf{x})$. It is smooth on an open set of $\mathbb{R}^n$, and $F(U) = G(U \times \{ \mathbf{0} \})$. The set $U \times \{ \mathbf{0} \}$ lies in a hyperplane, so it has measure zero, and @prop:pou-measure-zero-invariant shows that $F(U)$ has measure zero.

In general, cover $M$ by countably many charts $(U_i, \varphi_i)$ such that $F(U_i)$ lies in the domain of a chart $(V_i, \psi_i)$ of $N$. Then $\psi_i(F(U_i))$ is the image of $\varphi_i(U_i)$ under the local representative $\psi_i \circ F \circ \varphi_i^{-1}$, which has measure zero by the first case. Since one atlas is enough, $F(M)$ is a countable union of sets of measure zero in $N$.
:::

A smooth curve in the plane is a set of measure zero, and so is a smooth surface in $\mathbb{R}^3$. @fig:pou-mini-sard shows the covers of the proof for a curve. The proof needs a differentiable map. A continuous curve can fill a square, as the curve of Peano does, and its image does not have measure zero.

::: figure fig:pou-mini-sard {fig=g4-pou-mini-sard width=1.0}
A closed smooth curve in the plane, the image of $S^1$, covered by squares. (a) The squares of side $1/4$ of a grid that meet the curve. (b) The squares of side $1/16$. The total area of the squares is printed under each panel. It is roughly proportional to the side, so it tends to $0$ as the side shrinks.
:::

## Sard's theorem

The proof of Sard's theorem uses one form of the theorem of Fubini for sets of measure zero. We need it only for compact sets, where it has a short proof.

::: lemma lem:pou-fubini (Slices of measure zero)
Let $K \subseteq \mathbb{R} \times \mathbb{R}^{n-1}$ be compact, and suppose that each slice $K_t = \{ \mathbf{y} : (t, \mathbf{y}) \in K \}$ has measure zero in $\mathbb{R}^{n-1}$. Then $K$ has measure zero in $\mathbb{R}^n$.
:::

::: proof
Let $K \subseteq [a, b] \times \mathbb{R}^{n-1}$ and $\varepsilon > 0$. Each slice $K_t$ is compact, so it is covered by finitely many open cubes of total volume less than $\varepsilon$; let $O_t$ be their union. The compact set $K$ does not meet the closed set $\{ t \} \times (\mathbb{R}^{n-1} \setminus O_t)$, so it has a positive distance from it. Hence there is an open interval $I_t \ni t$ with $K \cap (I_t \times \mathbb{R}^{n-1}) \subseteq I_t \times O_t$. Finitely many $I_t$ cover $[a, b]$, and we may drop intervals until each point of $[a, b]$ lies in at most two of them. Then their total length is at most $2(b - a + 2)$ if each has length at most $1$. The boxes $I_t \times O_t$ cover $K$ with a total volume less than $2(b - a + 2)\varepsilon$.
:::

::: lean lem:pou-fubini
:::

::: theorem thm:pou-sard (Sard's theorem) {lean="none: Mathlib has Sard's theorem only for maps of a vector space to itself"}
Let $M$ and $N$ be smooth manifolds, and let $F \colon M \to N$ be smooth. Then the set of critical values of $F$ has measure zero in $N$.
:::

This is **Sard's theorem**. By fact 3, the regular values of $F$ are dense in $N$. A point of $N$ outside $F(M)$ is a regular value, with an empty preimage. If $\dim M < \dim N$, every point of $M$ is critical, and the theorem says that $F(M)$ has measure zero, which is @prop:pou-mini-sard again.

The proof below is the one of Milnor [@milnor1965]. Charts reduce it to $\mathbb{R}^m$ and $\mathbb{R}^n$, as in the proof of @prop:pou-mini-sard. So let $U \subseteq \mathbb{R}^m$ be open, $F \colon U \to \mathbb{R}^n$ smooth, and let $C$ be the set of critical points of $F$. We prove that $F(C)$ has measure zero by induction on $m$. For $m = 0$ the set $U$ has at most one point, and its image has measure zero when $n \ge 1$. When $n = 0$ there are no critical points. So let $m \ge 1$.

For $k \ge 1$ let $C_k$ be the set of points of $U$ where all partial derivatives of $F$ of orders $1$ to $k$ vanish. These sets are closed, and $C \supseteq C_1 \supseteq C_2 \supseteq \cdots$. The proof has three steps.

1. **$F(C \setminus C_1)$ has measure zero.** If $n = 1$, then $C = C_1$ and there is nothing to prove. Let $n \ge 2$ and $\mathbf{p} \in C \setminus C_1$. Some first partial derivative is not $0$ at $\mathbf{p}$; renumber so that $\partial F^1/\partial x^1(\mathbf{p}) \ne 0$. The map $\mathbf{x} \mapsto \big( F^1(\mathbf{x}), x^2, \dots, x^m \big)$ has an invertible derivative at $\mathbf{p}$, so by the inverse function theorem it is a diffeomorphism $\eta$ of a neighbourhood $V$ of $\mathbf{p}$ onto an open set $V'$. The map $G = F \circ \eta^{-1}$ has the form $G(t, \mathbf{y}) = \big( t, G_t(\mathbf{y}) \big)$, so it sends each hyperplane $\{ t \} \times \mathbb{R}^{m-1}$ into $\{ t \} \times \mathbb{R}^{n-1}$. Its derivative has the block form
$$ DG(t, \mathbf{y}) = \begin{pmatrix} 1 & 0 \\ * & DG_t(\mathbf{y}) \end{pmatrix} , $$
so $(t, \mathbf{y})$ is critical for $G$ exactly when $\mathbf{y}$ is critical for $G_t$. By induction on $m$, the critical values of each $G_t$ have measure zero in $\mathbb{R}^{n-1}$. The critical points of $G$ in $V'$ are $\eta(C \cap V)$, and $F(C \cap V)$ is the set of their images. A closed set in $V'$ is a countable union of compact sets, so $F(C \cap V)$ is a countable union of compact sets whose slices have measure zero. By @lem:pou-fubini each of them has measure zero. Countably many such $V$ cover $C \setminus C_1$.
2. **$F(C_k \setminus C_{k+1})$ has measure zero for $k \ge 1$.** Let $\mathbf{p} \in C_k \setminus C_{k+1}$. Some partial derivative $w$ of order $k$ of some $F^i$ vanishes on $C_k$ and has a first derivative that is not $0$ at $\mathbf{p}$, say $\partial w/\partial x^1(\mathbf{p}) \ne 0$. As in step 1, $\eta(\mathbf{x}) = \big( w(\mathbf{x}), x^2, \dots, x^m \big)$ is a diffeomorphism of a neighbourhood $V$ of $\mathbf{p}$, and it sends $C_k \cap V$ into the hyperplane $\{ 0 \} \times \mathbb{R}^{m-1}$. Let $g$ be the restriction of $F \circ \eta^{-1}$ to this hyperplane, a smooth map on an open set of $\mathbb{R}^{m-1}$. All first partial derivatives of $F \circ \eta^{-1}$ vanish on $\eta(C_k \cap V)$, so these points are critical for $g$. By induction, $g$ maps them to a set of measure zero, and this set is $F(C_k \cap V)$. Countably many such $V$ cover $C_k \setminus C_{k+1}$.
3. **$F(C_k)$ has measure zero when $kn \ge m$.** Let $Q \subseteq U$ be a closed cube of side $\delta$. By Taylor's formula (@thm:taylor-higher-order-rn) there is a constant $c$ with $\lVert F(\mathbf{x} + \mathbf{h}) - F(\mathbf{x}) \rVert \le c \lVert \mathbf{h} \rVert^{k+1}$ for $\mathbf{x} \in C_k \cap Q$ and $\mathbf{x} + \mathbf{h} \in Q$. Divide $Q$ into $r^m$ cubes of side $\delta/r$. A small cube that contains a point $\mathbf{x}$ of $C_k$ has points $\mathbf{x} + \mathbf{h}$ with $\lVert \mathbf{h} \rVert \le \sqrt{m} \, \delta/r$, so its image lies in a cube of side $a/r^{k+1}$, with $a = 2c(\sqrt{m} \, \delta)^{k+1}$. There are at most $r^m$ such cubes, so $F(C_k \cap Q)$ is covered by cubes of total volume at most $r^m a^n r^{-(k+1)n}$. This tends to $0$ as $r \to \infty$, since $(k + 1)n > m$.

Now $C$ is the union of $C \setminus C_1$, the sets $C_j \setminus C_{j+1}$ for $1 \le j < k$, and $C_k$, with $k \ge m/n$. Each part has an image of measure zero, so $F(C)$ has measure zero. This proves @thm:pou-sard.

Step 3 is the only place where many derivatives are needed. Sard proved the theorem for maps of class $C^r$ with $r \ge \max(1, m - n + 1)$, by a finer proof, and this bound is sharp [@sard1942]. Whitney found a function $f \colon \mathbb{R}^2 \to \mathbb{R}$ of class $C^1$ and an arc of critical points of $f$ on which $f$ is not constant [@whitney1935b]. Its critical values fill an interval, which does not have measure zero.

## The height of a torus

Let $T$ be the torus of revolution
$$ \mathbf{x}(u, v) = \big( (a + b \cos v) \cos u, \ (a + b \cos v) \sin u, \ b \sin v \big) , \qquad a > b > 0 , $$
stood up on its side, and let $f(\mathbf{x}) = x^1$ be its height. The angles $(u, v)$ near each point are the coordinates of a smooth chart of $T$ (@ex:smf-torus), and in them $f = (a + b \cos v) \cos u$. Its partial derivatives are
$$ \frac{\partial f}{\partial u} = -(a + b \cos v) \sin u , \qquad \frac{\partial f}{\partial v} = -b \sin v \cos u . $$
Both vanish only when $\sin u = 0$ and $\sin v = 0$. So $f$ has four critical points, with $u, v \in \{ 0, \pi \}$, and four critical values
$$ a + b , \qquad a - b , \qquad -(a - b) , \qquad -(a + b) . $$
Each other value $c$ is regular, and $f^{-1}(c)$ is a compact $1$-manifold: empty for $\lvert c \rvert > a + b$, one circle for $a - b < \lvert c \rvert < a + b$, and two circles for $\lvert c \rvert < a - b$. @fig:pou-sard draws these level sets. The critical values are the heights where the shape of the level set changes.

::: figure fig:pou-sard {fig=g4-pou-sard width=1.0}
(a) The torus with $a = 2$ and $b = 0.75$ standing on its side, with level sets of the height $f(\mathbf{x}) = x^1$. The four critical points are marked. (b) The axis of heights with the four critical values $\pm 2.75$ and $\pm 1.25$, and the number of circles in the level set between them. The critical values are a finite set, of measure zero, as @thm:pou-sard says.
:::

::: check chk:pou-sard
1. Show that a countable set in $\mathbb{R}^n$ has measure zero.
2. Find the critical points and critical values of $f(x) = x^3 - 3x$ on $\mathbb{R}$.
3. Let $f \colon \mathbb{R} \to \mathbb{R}$ be constant. Which points are critical, and which values are critical? Is this consistent with @thm:pou-sard?
:::
