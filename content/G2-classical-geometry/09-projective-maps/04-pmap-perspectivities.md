---
title: Perspectivities and projectivities
---

A painter who draws a line of fence posts projects them from the eye onto the canvas. The same operation in the plane moves the points of one line to another line through a fixed centre.

::: definition def:pmap-perspectivity (Perspectivity)
Let $\ell$ and $m$ be distinct lines of a projective plane, and $O$ a point on neither. The **perspectivity** from $\ell$ to $m$ with centre $O$ maps each point $X$ of $\ell$ to the point $OX \cap m$.
:::

::: lean def:pmap-perspectivity
:::

The perspectivity is a bijection, and its inverse is the perspectivity from $m$ to $\ell$ with the same centre. It fixes the point $\ell \cap m$.

::: proposition prop:pmap-perspectivity-projective (Perspectivities are projective) {lean="none: the proof is long and is left to a later pass"}
In $\mathbf{P}^2(F)$, every perspectivity is a projective map of lines. So it keeps the cross ratio.
:::

::: proof
Let $\ell = \mathbf{P}(U)$, $m = \mathbf{P}(W)$ and $O = [o]$. Since $O$ is on neither line, $F^3 = U \oplus Fo = W \oplus Fo$. Let $\pi \colon F^3 \to W$ be the projection along $Fo$. Its restriction to $U$ is linear, and it is injective, because its kernel $Fo$ meets $U$ only in $0$. So it is a linear bijection $T \colon U \to W$. For $u \in U$, the vector $Tu = u - so$ lies in the span of $o$ and $u$, and in $W$. So $[Tu] = OX \cap m$ for $X = [u]$. The cross ratio is kept by @thm:pmap-cross-ratio-invariant.
:::

So the cross ratio of the four points in @fig:pmap-cross-ratio depends only on the four lines through $O$. It is the cross ratio of the four lines, as points of the dual plane.

::: figure fig:pmap-cross-ratio {fig=g2-pmap-cross-ratio width=0.65}
Four lines through $O$ meet the line $\ell$ at $A$, $B$, $C$, $D$ and the line $m$ at $A'$, $B'$, $C'$, $D'$. The perspectivity with centre $O$ maps one set of points onto the other, so $(A, B; C, D) = (A', B'; C', D')$.
:::

::: definition def:pmap-projectivity (Projectivity)
A **projectivity** from a line $\ell$ to a line $m$ is a product of finitely many perspectivities $\ell = \ell_0 \to \ell_1 \to \dots \to \ell_k = m$.
:::

::: lean def:pmap-projectivity
:::

By @prop:pmap-perspectivity-projective each projectivity is a projective map of lines. The converse comes after the next theorem, which is @thm:pmap-frame for a line.

::: theorem thm:pmap-three-points (Three points fix a map of lines) {lean="none: the proof needs the theorem that frames fix projective maps, which this library has not stated yet"}
Let $A$, $B$, $C$ be distinct points of a line $\ell$, and $A'$, $B'$, $C'$ distinct points of a line $m$. There is exactly one projective map $\varphi \colon \ell \to m$ with $\varphi(A) = A'$, $\varphi(B) = B'$ and $\varphi(C) = C'$. For each $X$ on $\ell$, $\varphi(X)$ is the point $X'$ with $(A', B'; C', X') = (A, B; C, X)$.
:::

::: proof
Three distinct points of a line form a projective frame of the line. The proof of @thm:pmap-frame with $n = 1$ gives a linear bijection $T$ that maps them to $A'$, $B'$, $C'$, and shows that $T$ is unique up to a factor. The second statement follows from @thm:pmap-cross-ratio-invariant, since the cross ratio fixes the fourth point.
:::

In particular, a projective map of a line onto itself that fixes three points is the identity.

::: theorem thm:pmap-perspectivity-product (Projective maps as products of perspectivities) {lean="none: the proof is long and is left to a later pass"}
Let $F$ have at least four elements. A projective map $\varphi \colon \ell \to m$ between distinct lines of $\mathbf{P}^2(F)$ is a product of two perspectivities. A projective map of a line onto itself is a product of three.
:::

::: proof
Let $X_0 = \ell \cap m$. A line has at least five points, so we can choose distinct points $A$, $B$, $C$ on $\ell$ with $A, B, C \ne X_0$ and with images $A' = \varphi(A)$, $B'$, $C'$ different from $X_0$.

Let $P = A'B \cap AB'$ and $Q = A'C \cap AC'$, and let $n$ be the line $PQ$, as in @fig:pmap-perspectivity. The point $P$ is not $A$, since the line $A'B$ meets $\ell$ only at $B$. The lines $AP = AB'$ and $AQ = AC'$ are distinct, so $A$ is not on $n$. In the same way $A'$ is not on $n$. Let $\pi_1$ be the perspectivity from $\ell$ to $n$ with centre $A'$, and $\pi_2$ the one from $n$ to $m$ with centre $A$.

Then $\pi_1(B) = A'B \cap n = P$, and $\pi_2(P) = AP \cap m = AB' \cap m = B'$. In the same way $C$ goes to $Q$ and then to $C'$. The point $A$ goes to $A'A \cap n$, and then to the point of $m$ on the line $AA'$, which is $A'$. So $\pi_2 \circ \pi_1$ agrees with $\varphi$ at $A$, $B$, $C$, and @thm:pmap-three-points gives $\pi_2 \circ \pi_1 = \varphi$.

For $\varphi \colon \ell \to \ell$, take a perspectivity $\pi \colon \ell \to m$ to another line. Then $\varphi \circ \pi^{-1} \colon m \to \ell$ is a product of two perspectivities, and $\varphi = (\varphi \circ \pi^{-1}) \circ \pi$.
:::

::: figure fig:pmap-perspectivity {fig=g2-pmap-perspectivity width=0.8}
The proof of @thm:pmap-perspectivity-product. The perspectivity from $A'$ maps $B$ and $C$ on $\ell$ to $P$ and $Q$ on $n$. The perspectivity from $A$ maps $P$ and $Q$ to $B'$ and $C'$ on $m$.
:::

So the projectivities between lines are exactly the projective maps of lines. Von Staudt defined them in a third way, as the bijections of lines that keep harmonic quadruples, and showed that for real lines all three definitions agree [@staudt1847].

::: check chk:pmap-perspectivities
1. A perspectivity from $\ell$ to $m$ fixes the point $\ell \cap m$. Is every projective map from $\ell$ to $m$ that fixes $\ell \cap m$ a perspectivity? Try @exr:pmap-perspectivity-fixed.
2. On the real line, find the projective map that sends $0, 1, \infty$ to $1, \infty, 0$.
3. Let $(A, B; C, D) = -1$. How many projective maps of the line fix $A$ and $B$ and swap $C$ and $D$?
:::
