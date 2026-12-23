---
title: All discs are alike
---

Cut a disc out of a sphere, near the north pole or near the equator, a small one or one with a strange shape. The rest is always a disc. This section proves a statement of this kind for each connected manifold, and then it uses it to add manifolds.

Let $D^n \subset \mathbb{R}^n$ be the closed unit ball. An embedded disc in an $n$-manifold $M$ is a smooth embedding $f \colon D^n \to M$. If $M$ is oriented, then $f$ preserves the orientation at all points of $D^n$ or at none.

## The disc theorem

::: lemma lem:tubn-gl (Paths of matrices) {lean="none: Mathlib has no statement on the components of the general linear group over the reals in this form"}
Let $n \geq 1$. For each real invertible $n \times n$ matrix $L$ there is a smooth path of invertible matrices from $L$ to $I$ if $\det L > 0$, and to $R = \operatorname{diag}(-1, 1, \dots, 1)$ if $\det L < 0$.
:::

::: proof
To add $c$ times one row to another row is to multiply by an elementary matrix. The same matrix with $tc$ in the place of $c$ gives a path to the identity. With such steps Gauss elimination changes $L$ to a diagonal matrix. A path of diagonal matrices changes the entries to $\pm 1$. Two entries $-1$ become $1$ by a rotation through the angle $\pi$ in their plane. So at most one $-1$ is left, and a rotation through the angle $\pi/2$ in a plane moves it to the first place. The determinant keeps its sign. Join the pieces with the step function $h$, and the path is smooth.
:::

::: theorem thm:tubn-disc (Disc theorem) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $M$ be a connected manifold without boundary of dimension $n \geq 1$, and let $f_0, f_1 \colon D^n \to M$ be smooth embeddings.

1. If $M$ is orientable, suppose that for an orientation of $M$ both maps preserve the orientation or both reverse it. Then there is an ambient isotopy $\Phi$ of $M$ with compact support and $\Phi_1 \circ f_0 = f_1$.
2. If $M$ is not orientable, such a $\Phi$ exists without any condition.

For a connected manifold $X$ with boundary the same holds for discs in $X \setminus \partial X$.
:::

This is the **disc theorem**. For $n = 0$ the manifold is one point, and there is nothing to prove.

::: proof
*Step 1: moving the centres.* Let $\widetilde{M}$ be the orientation double cover of @def:stk-orientation-cover. Its points are the pairs $(p, o)$ with an orientation $o$ of $T_pM$. An ambient isotopy $\Phi$ moves such a pair to $(\Phi_1(p), d\Phi_1(o))$. Call two pairs equivalent if an ambient isotopy with compact support moves one to the other.

Each class is open. Let $(p, o)$ be given, and let $\psi$ be a chart from a neighbourhood $O$ of $p$ onto $\mathbb{R}^n$ that is positive for $o$. For each $q \in O$ there is an ambient isotopy $\Phi$ with compact support in $O$ and $\Phi_1(p) = q$ (@lem:oint-move-points for the manifold $O$). The determinant of $d(\Phi_t)$ in the chart $\psi$ is never $0$, and it is $1$ for $t = 0$. So $d\Phi_1$ takes $o$ to the orientation of $T_qM$ for which $\psi$ is positive. These pairs form a neighbourhood of $(p, o)$ in $\widetilde{M}$.

The classes are open and disjoint, so each of them is also closed, and it is a union of components of $\widetilde{M}$. For $i = 0, 1$ let $o_i$ be the image of the standard orientation of $\mathbb{R}^n$ under $d(f_i)_{\mathbf{0}}$. If $M$ is not orientable, $\widetilde{M}$ is connected, so $(f_0(\mathbf{0}), o_0)$ and $(f_1(\mathbf{0}), o_1)$ are equivalent. If $M$ has an orientation, the pairs of this orientation form a copy of the connected manifold $M$, and so do the pairs of the opposite one. By the hypothesis both pairs lie in the same copy, so they are equivalent. Hence after an ambient isotopy we may suppose that $f_0(\mathbf{0}) = f_1(\mathbf{0}) = p$ and $o_0 = o_1$.

*Step 2: making the discs linear.* Let $\psi$ be a chart from a neighbourhood of $p$ onto $\mathbb{R}^n$ with $\psi(p) = \mathbf{0}$ that is positive for $o_0$. For small $r > 0$ the image $f_i(rD^n)$ lies in the domain of $\psi$. The maps $x \mapsto f_i(sx)$ with $s$ from $1$ to $r$ are an isotopy. The map $g(x) = \psi(f_i(rx))$ is an embedding of $D^n$ in $\mathbb{R}^n$ with $g(\mathbf{0}) = \mathbf{0}$. As in @lem:tubn-microscope, for $S = \{\mathbf{0}\}$, the maps $\tfrac1t g(tx)$ are an isotopy from $g$ to the linear map $L = dg_{\mathbf{0}}$. By the choice of $\psi$ we have $\det L > 0$, and @lem:tubn-gl gives an isotopy from $L$ to the identity. So $f_i$ is isotopic to $\psi^{-1}|_{D^n}$ for $i = 0$ and for $i = 1$.

*Step 3.* Hence $f_0$ and $f_1$ are isotopic. By @thm:tubn-isotopy-extension there is an ambient isotopy with $\Phi_1 \circ f_0 = f_1$.

*With a boundary.* The manifold $X \setminus \partial X$ is connected if $X$ is, since a path in $X$ can be pushed inside along a collar. Apply the theorem to it, and extend $\Phi$ by the identity.
:::

If $M$ is orientable, the condition is necessary, since an ambient isotopy preserves each orientation. In a Möbius band you can see part 2: move a small disc with a painted arrow once along the core. The disc comes back to its place, and its orientation is reversed.

::: corollary cor:tubn-disc-complement (Removing a disc) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $M$ be connected without boundary, of dimension $n \geq 1$. The manifold $M \setminus f(\operatorname{int} D^n)$ does not depend on the embedding $f \colon D^n \to M$, up to diffeomorphisms.
:::

::: proof
The image of $f$ is also the image of $f \circ R$, which has the other orientation. So we may choose the orientation of $f_1$ as in the theorem.
:::

For $M = S^n$ take a hemisphere as the image of $f$. The rest is the other hemisphere. So the complement of the interior of each embedded $n$-disc in $S^n$ is diffeomorphic to $D^n$.

## The connected sum

Let $M$ and $N$ be connected oriented $n$-manifolds without boundary. Cut a disc out of each of them, and glue the two boundary spheres. @fig:tubn-sum shows this for two surfaces.

::: figure fig:tubn-sum {fig=g9-tubn-sum width=1.0}
The connected sum of two surfaces. (a) Two tori, each of them without an open disc. (b) The boundary circles are glued, and with their collars they form a tube. The orange circles are the outer ends of the two collars. The result has genus $2$.
:::

::: definition def:tubn-connected-sum (Connected sum of smooth manifolds) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $n \geq 2$, and let $M$ and $N$ be connected oriented $n$-manifolds without boundary. Let $f \colon D^n \to M$ be an embedding that preserves the orientation, and $g \colon D^n \to N$ one that reverses it. The **connected sum of smooth manifolds** $M$ and $N$ is
$$ M \# N = \bigl( M \setminus f(\operatorname{int} D^n) \bigr) \cup_\varphi \bigl( N \setminus g(\operatorname{int} D^n) \bigr) , \qquad \varphi = g \circ f^{-1} \colon f(S^{n-1}) \to g(S^{n-1}) . $$ {#eq:tubn-connected-sum}
:::

The orientations fit. The sphere $f(S^{n-1})$ has one orientation as the boundary of $f(D^n)$ and the opposite one as the boundary of $M \setminus f(\operatorname{int} D^n)$, and the same holds for $g$. So on the boundaries of the two pieces $f$ reverses and $g$ preserves the orientation of $S^{n-1}$. Then $\varphi$ reverses the boundary orientations. By part 4 of @prop:tubn-gluing, $M \# N$ has an orientation that agrees with those of $M$ and $N$ on the two pieces.

::: theorem thm:tubn-connected-sum (Connected sums are well defined) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $n \geq 2$, and let $M$, $N$ and $P$ be connected oriented $n$-manifolds without boundary. All diffeomorphisms below preserve the orientations.

1. Up to a diffeomorphism, $M \# N$ does not depend on $f$, on $g$ and on the collars. It is connected.
2. $M \# N \cong N \# M$.
3. $(M \# N) \# P \cong M \# (N \# P)$.
4. $M \# S^n \cong M$.
:::

::: proof
*Part 1.* Let $f'$ and $g'$ be other embeddings. By @thm:tubn-disc there are diffeomorphisms $\alpha$ of $M$ and $\beta$ of $N$ with $\alpha \circ f = f'$ and $\beta \circ g = g'$. So $\alpha$ sends $M \setminus f(\operatorname{int} D^n)$ to $M \setminus f'(\operatorname{int} D^n)$, and $\beta$ does the same in $N$. Moreover $\varphi' \circ \alpha = g' \circ f'^{-1} \circ \alpha = g' \circ f^{-1} = \beta \circ \varphi$ on $f(S^{n-1})$. Part 2 of @prop:tubn-isotopic-gluing gives a diffeomorphism of the sums, and it preserves the orientations since $\alpha$ and $\beta$ do. For the collars use part 3 of @prop:tubn-gluing, whose map preserves the orientation too. By @prop:trnv-complement the manifold $M$ without the point $f(\mathbf{0})$ is connected, and the punctured disc can be pushed out to its boundary. So both pieces are connected, and they meet.

*Part 2.* For $N \# M$ use the embeddings $g \circ R$ in $N$ and $f \circ R$ in $M$, with the reflection $R$. They have the right orientations. The gluing map is $f \circ R \circ (g \circ R)^{-1} = \varphi^{-1}$. So both sums are the same space.

*Part 3.* By part 1 we may choose the disc of $M \# N$ that is removed for the sum with $P$ inside the piece $N \setminus g(D^n)$. In the same way we choose the disc of $N \# P$ for the sum with $M$ inside the part of $N$. Then both sides are $N$ without two disjoint open discs, with $M$ and $P$ without open discs glued to the two boundary spheres by the same maps.

*Part 4.* Let $\sigma$ be the reflection of $S^n$ that exchanges the hemispheres and fixes the equator. Let $g$ be a diffeomorphism from $D^n$ onto the lower hemisphere that reverses the orientation. Then $g^+ = \sigma \circ g$ maps $D^n$ onto the upper hemisphere, preserves the orientation, and agrees with $g$ on $S^{n-1}$. The manifold $M$ is the union of $X_1 = M \setminus f(\operatorname{int} D^n)$ and $f(D^n)$. By @cor:tubn-cut it is diffeomorphic to $X_1 \cup_{\mathrm{id}} f(D^n)$. Take the identity of $X_1$ and $\beta = g^+ \circ f^{-1} \colon f(D^n) \to S^n \setminus g(\operatorname{int} D^n)$. On $f(S^{n-1})$ we have $\varphi = g \circ f^{-1} = \beta$. So part 2 of @prop:tubn-isotopic-gluing says that $X_1 \cup_{\mathrm{id}} f(D^n)$ and $M \# S^n$ are diffeomorphic.
:::

*Two checks in low dimensions.* For $n = 2$ the sum of a surface of genus $g$ and one of genus $g'$ has genus $g + g'$. For $n = 1$ @eq:tubn-connected-sum still makes sense for two circles, and it gives a circle: two arcs glued at both ends. But for $M = N = \mathbb{R}$ it gives two lines, since a line without an open interval has two pieces. The definition asks for $n \geq 2$ for this reason.

## What the orientations do

Write $-N$ for $N$ with the opposite orientation. The sums $M \# N$ and $M \# (-N)$ can be different manifolds, even if we forget the orientations.

::: proposition prop:tubn-sum-homology (Cohomology of a connected sum) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $M$ and $N$ be compact connected oriented manifolds without boundary of dimension $n \geq 2$. There are maps $c_M \colon M \# N \to M$ and $c_N \colon M \# N \to N$ of degree $1$ such that
$$ H^k(M) \oplus H^k(N) \to H^k(M \# N) , \qquad (x, y) \mapsto c_M^*x + c_N^*y $$ {#eq:tubn-sum-cohomology}
is an isomorphism for $0 < k < n$. If the degrees of $x$ and $y$ are positive, then $c_M^*x \smile c_N^*y = 0$. If $n = 2m$, then the [[intersection-form|intersection form]] of $M \# N$ is the orthogonal sum of $Q_M$ and $Q_N$.
:::

::: proof
Let $B$ be the seam. Let $c_M$ be the identity on $M \setminus f(\operatorname{int} D^n)$ outside a collar of its boundary. On the collar it stretches the segments radially over the disc $f(D^n)$, so that $B$ goes to $f(\mathbf{0})$. The other piece goes to $f(\mathbf{0})$ too. Define $c_N$ in the same way. Then $(c_M, c_N)$ is a map from $M \# N$ onto the wedge $M \vee N$, in which $f(\mathbf{0})$ and $g(\mathbf{0})$ are one point. It sends $B$ to this point and is injective outside $B$. So it is the quotient map $M \# N \to (M \# N)/B \cong M \vee N$. A regular value of $c_M$ outside of $f(D^n)$ and the collar has one preimage, with the sign $+1$. So $c_M$ has degree $1$.

The seam has a bicollar, so the pair is good. By @prop:exc-good-pair-quotient and the exact sequence of the pair, in its form for cohomology, the sequence
$$ \tilde{H}^{k-1}(B) \to \tilde{H}^k(M \vee N) \to \tilde{H}^k(M \# N) \to \tilde{H}^k(B) $$ {#eq:tubn-sum-sequence}
is exact. Here $B$ is a sphere of dimension $n - 1$. For $0 < k < n - 1$ both ends are $0$. For $k = n - 1$ the left end is $0$, and the sequence goes on with
$$ H^{n-1}(M \# N) \to H^{n-1}(B) \cong \mathbb{Z} \to H^n(M \vee N) \cong \mathbb{Z}^2 \to H^n(M \# N) \cong \mathbb{Z} \to 0 . $$ {#eq:tubn-sum-top}
The kernel of a homomorphism from $\mathbb{Z}^2$ onto $\mathbb{Z}$ is isomorphic to $\mathbb{Z}$. So the image of the second map is infinite, this map is injective, and the first map is $0$. Hence @eq:tubn-sum-cohomology is an isomorphism for $0 < k < n$.

The product $c_M^*x \smile c_N^*y$ comes from a product on $M \vee N$, and its restrictions to $M$ and to $N$ are $x \smile 0$ and $0 \smile y$. So it is $0$. For $x, x' \in H^m(M)$ the degree gives
$$ \langle c_M^*x \smile c_M^*x', [M \# N] \rangle = \langle x \smile x', [M] \rangle . $$ {#eq:tubn-sum-form}
The same holds for $N$, and mixed products are $0$.
:::

::: example ex:tubn-forms (Three manifolds of dimension 4)
Let $x \in H^2(\mathbb{C}P^2)$ be a generator. With the complex orientation $\langle x \smile x, [\mathbb{C}P^2] \rangle = 1$, and with the opposite orientation the value is $-1$. So @prop:tubn-sum-homology and the cross product for $S^2 \times S^2$ (@prop:cup-cross-ring) give the matrices

| manifold | $\mathbb{C}P^2 \# \mathbb{C}P^2$ | $\mathbb{C}P^2 \# (-\mathbb{C}P^2)$ | $S^2 \times S^2$ |
| --- | --- | --- | --- |
| intersection form | $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ | $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ | $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ |
| values $Q(a, a)$ | $u^2 + v^2$ | $u^2 - v^2$ | $2uv$ |

All three manifolds are simply connected: removing a ball does not change the group of a manifold of dimension $4$ (@prop:trnv-complement), and then the theorem of Seifert and van Kampen applies. All three have the same cohomology groups. The first form has values of one sign only, and the other two have both signs. The third form has only even values $Q(a, a)$, and the second one has the value $1$. A homotopy equivalence preserves the form up to a sign, so no two of the three manifolds are homotopy equivalent. In particular $M \# N$ and $M \# (-N)$ can differ.
:::

If one of the two manifolds is not orientable, the choice disappears. Let $M$ be connected and not orientable, and let $f$ and $g$ be any embeddings. A change of $g$ to $g \circ R$ has the same effect on $\varphi = g \circ f^{-1}$ as a change of $f$ to $f \circ R$. By part 2 of @thm:tubn-disc this changes $M \# N$ by a diffeomorphism only. So $M \# N$ is well defined without orientations if $M$ or $N$ is not orientable, and the proofs of parts 2 to 4 of @thm:tubn-connected-sum still work. In part 3, if $M$ is not orientable and $N$ and $P$ are, choose orientations of $N$ and $P$ first.

::: example ex:tubn-rp2-sum (Two projective planes)
A closed tube of a line in $\mathbb{R}P^2$ is a Möbius band, by @prop:mint-one-sided. The rest is a disc: in the coordinates $[x, y, z]$ the line $z = 0$ has the closed tube $z^2 \leq x^2 + y^2$, and its complement is $x^2 + y^2 < z^2$. So $\mathbb{R}P^2$ without an open disc is a closed Möbius band. Hence $\mathbb{R}P^2 \# \mathbb{R}P^2$ consists of two Möbius bands, glued along their boundary circles. By @exr:tubn-two-discs each diffeomorphism of a circle is isotopic to a rotation or a reflection of $S^1$. All of these extend to the Möbius band. By @prop:tubn-isotopic-gluing the sum is the double of the Möbius band, and this is the Klein bottle (@exr:tubn-double-mobius). G5 proves the same in @prop:cw-klein-rp2 with polygons, up to a homeomorphism.
:::

::: check chk:tubn-discs
1. In the proof of @thm:tubn-disc, where do we use that $M$ is connected?
2. Let $f \colon D^2 \to \mathbb{R}^2$ be the inclusion and $f_1 = f \circ R$. Is there an ambient isotopy of $\mathbb{R}^2$ from $f$ to $f_1$? Is there one of the images $f(D^2)$ and $f_1(D^2)$?
3. What is the intersection form of the sum of three copies of $\mathbb{C}P^2$ and one copy of $-\mathbb{C}P^2$?
4. Show that $\mathbb{R}^n \# \mathbb{R}^n$ is diffeomorphic to $S^{n-1} \times \mathbb{R}$, for $n \geq 2$.
:::
