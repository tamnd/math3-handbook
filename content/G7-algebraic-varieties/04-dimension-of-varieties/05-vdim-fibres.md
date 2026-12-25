---
title: The dimension of fibres
---

## A map that crushes a line

::: example ex:vdim-crush (The map (x, y) to (x, xy))
Let $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$, $\varphi(x, y) = (x, xy)$ (@fig:vdim-fibres). What are the fibres?

- If $a \ne 0$, the fibre over $(a, b)$ is the single point $(a, b/a)$.
- Over $(0, 0)$ the fibre is the whole line $x = 0$.
- Over $(0, b)$ with $b \ne 0$ it is empty.

So the image is $\{ a \ne 0 \} \cup \{ (0, 0) \}$. It is dense. It is not open. An open set that contains the origin contains all but finitely many points of the line $a = 0$, and so also points $(0, b)$ with $b \ne 0$. So it is neither open nor closed.
:::

::: figure fig:vdim-fibres {fig=g7-vdim-fibres width=0.95}
The map $(x, y) \mapsto (u, v) = (x, xy)$. The horizontal lines $y = c$ go to the lines through the origin with slope $c$. The vertical line $x = 0$ goes to the origin. The rest of the vertical axis on the right is not in the image.
:::

Most fibres have the dimension $0 = 2 - 2$. Some special fibres are larger. No nonempty fibre is smaller, since this would need a negative dimension. These statements hold in general.

::: theorem thm:vdim-fibres (Theorem on the dimension of fibres) {lean="none: Mathlib has no morphisms of quasi-projective varieties as maps with the Zariski topology, so the dimension of fibres has no statement there"}
Let $\varphi : X \to Y$ be a dominant morphism of irreducible quasi-projective varieties, with $r = \dim X$ and $s = \dim Y$. Then $s \le r$.

1. For every $q \in \varphi(X)$, each component of $\varphi^{-1}(q)$ has dimension at least $r - s$.
2. There is a nonempty open set $V \subseteq Y$ with $V \subseteq \varphi(X)$ such that $\varphi^{-1}(q)$ has pure dimension $r - s$ for all $q \in V$.
:::

We call it the **theorem on the dimension of fibres**. Part 1 counts equations. A point of an $s$-dimensional variety is given by $s$ equations near this point, and their pullbacks are $s$ equations for the fibre. In part 2, $X$ becomes a product with an affine space over an open set, up to a finite morphism.

::: proof
The homomorphism $\varphi^* : k(Y) \to k(X)$ is injective (@thm:mrat-function-fields), so $s \le r$ by @thm:vdim-trdeg.

*Part 1.* Replace $Y$ by an affine open neighbourhood of $q$ and $X$ by its preimage. The dimensions do not change. By Noether normalization there is a finite surjective morphism $(g_1, \dots, g_s) : Y \to \mathbb{A}^s$. The common zeros in $Y$ of the functions $g_i - g_i(q)$ are finitely many points $q = q_1, q_2, \dots, q_t$. So the common zeros in $X$ of the $s$ functions $\varphi^*(g_i - g_i(q))$ form the disjoint union of the closed sets $\varphi^{-1}(q_1), \dots, \varphi^{-1}(q_t)$. Hence a component of $\varphi^{-1}(q)$ is a component of the zero set of $s$ functions on $X$. By @cor:vdim-many-equations its dimension is at least $r - s$.

*Part 2 for affine $X$ and $Y$.* Put $e = r - s$. As $\varphi$ is dominant, $\varphi^*$ is injective, and we regard $A = k[Y]$ as a subring of $B = k[X]$. Let $K = k(Y)$, and let $B_K \subseteq k(X)$ be the ring of the fractions $b/a$ with $b \in B$ and $a \in A \setminus \{ 0 \}$. It is a finitely generated $K$-algebra with the field of fractions $k(X)$, and $\operatorname{trdeg}_K k(X) = r - s = e$, since transcendence degrees add in towers (A5, @exr:aclo-tower-additive). By Noether normalization over the field $K$ (A7, @prop:nlst-finite-field-normalization) there are $t_1, \dots, t_e \in B_K$, algebraically independent over $K$, such that $B_K$ is finite over $K[t_1, \dots, t_e]$. We multiply the $t_i$ by a common denominator in $A$, and then $t_i \in B$.

Let $b_1, \dots, b_l$ generate the $k$-algebra $B$. Each $b_j$ satisfies a monic equation with coefficients in $K[t_1, \dots, t_e]$. Finitely many elements of $K$ occur, so they have a common denominator $f \in A$, $f \ne 0$. Now allow the denominator $f$ in $A$ and in $B$. The ring $B_f$ is a finite algebra over the polynomial ring $A_f[t_1, \dots, t_e]$, which is a subring of it. In geometry this is a finite morphism
$$ \psi = (\varphi, t_1, \dots, t_e) : \ D(\varphi^*f) \longrightarrow D(f) \times \mathbb{A}^e , $$ {#eq:vdim-generic-fibre}
and it is dominant and closed, so surjective. Hence $D(f) \subseteq \varphi(X)$. For $q \in D(f)$, the map $\psi$ restricts to a finite surjective morphism $\varphi^{-1}(q) \to \{ q \} \times \mathbb{A}^e$. So $\dim \varphi^{-1}(q) = e$ by @prop:vdim-finite. By part 1 no component is smaller.

*Part 2 in general.* Let $Y' \subseteq Y$ be a nonempty affine open set, and cover $\varphi^{-1}(Y')$ by nonempty affine open sets $X_1, \dots, X_l$. Each $X_i$ is dense in $X$, so $X_i \to Y'$ is dominant, and there is a set $V_i \subseteq Y'$ as above. Let $V = V_1 \cap \dots \cap V_l$. For $q \in V$ the sets $X_i \cap \varphi^{-1}(q)$ are an open cover of the fibre, and each of them has pure dimension $e$.
:::

Follow part 2 for the map $(x, y) \mapsto (x, xy)$. Here $A = k[u, v]$ and $B = k[x, y]$ with $u = x$ and $v = xy$, so $e = 0$. We have $B_K = K$, since $x = u$ and $y = v/u$. The common denominator is $f = u$, and over $D(u)$ each fibre is one point.

## The shape of an image

::: definition def:vdim-constructible (Constructible set)
A subset $C$ of a quasi-projective variety $X$ is a **constructible set** if it is a finite union of sets $U \cap Z$ with $U$ open and $Z$ closed in $X$.
:::

::: lean def:vdim-constructible
:::

The image in @ex:vdim-crush is constructible: it is the union of the open set $a \ne 0$ and the closed set $\{ (0, 0) \}$. The next result says that no image can be worse.

::: proposition prop:vdim-image (Images are constructible) {lean="none: Mathlib has Chevalley's theorem for finitely presented morphisms of schemes, not for morphisms of quasi-projective varieties as sets of points"}
Let $\varphi : X \to Y$ be a morphism of quasi-projective varieties. If $C \subseteq X$ is constructible, then $\varphi(C)$ is constructible in $Y$. If $X$ and $Y$ are irreducible and $\varphi$ is dominant, then $\varphi(X)$ contains a nonempty open subset of $Y$.
:::

::: proof
The second claim is part of @thm:vdim-fibres. For the first, $C$ is a finite union of quasi-projective varieties $U \cap Z$, and these have finitely many components. So it is enough to show that $\varphi(X)$ is constructible for irreducible $X$. We use induction on the dimension of $Y' = \overline{\varphi(X)}$, which is irreducible too. There is a nonempty open subset $V$ of $Y'$ with $V \subseteq \varphi(X)$, and
$$ \varphi(X) = V \cup \varphi(\varphi^{-1}(Y' \setminus V)) . $$
Each component of the closed set $\varphi^{-1}(Y' \setminus V)$ has its image in $Y' \setminus V$, whose dimension is smaller than $\dim Y'$. So these finitely many images are constructible by induction, and $V$ is constructible in $Y$.
:::

## Fibres can only jump up

::: corollary cor:vdim-semicontinuous (Jumps of the fibre dimension) {lean="none: Mathlib has no theorem on the dimension of fibres of morphisms of varieties, so the semicontinuity of the fibre dimension has no statement there"}
Let $\varphi : X \to Y$ be a morphism of quasi-projective varieties. For $p \in X$ let $e(p)$ be the largest dimension of a component of the fibre $\varphi^{-1}(\varphi(p))$ that contains $p$. Let $m \ge 0$.

1. The set $\{ p \in X : e(p) \ge m \}$ is closed in $X$.
2. If $\varphi$ maps closed sets to closed sets, for example if $X$ is projective (@cor:mrat-image), then the set $\{ q \in Y : \dim \varphi^{-1}(q) \ge m \}$ is closed in $Y$.
:::

The proof is @exr:vdim-semicontinuous. For the map $(x, y) \mapsto (x, xy)$ we have $e(p) = 1$ on the line $x = 0$ and $e(p) = 0$ outside, so part 1 is visible in @fig:vdim-fibres. Part 2 fails for this map with $m = 0$, since its image is not closed.

::: check chk:vdim-fibres
1. Let $\varphi : \mathbb{A}^3 \to \mathbb{A}^2$, $\varphi(x, y, z) = (xy, z)$. Find the dimensions of all fibres and their components.
2. A dominant morphism goes from an irreducible surface to an irreducible curve. Can it have a fibre that is a finite set? Can it have an empty fibre?
3. Is the image of $\mathbb{A}^2 \to \mathbb{A}^2$, $(x, y) \mapsto (x, xy)$, a quasi-projective variety, that is, an open subset of a closed set?
:::
