---
title: The Hopf invariant
---

The homology of $S^3$ and $S^2$ lives in different degrees, so it cannot tell whether a map $S^3 \to S^2$ is nullhomotopic. Hopf found such a map that is not, and an integer that detects it. This section defines the integer by a cup square and computes it for the map $h$ of Hopf.

## The definition

Let $n \ge 2$ and let $f \colon S^{2n-1} \to S^n$ be a map. Attach a $2n$-cell to $S^n$ by $f$, and let $C_f = S^n \cup_f e^{2n}$. It is a CW complex with one cell in each of the dimensions $0$, $n$ and $2n$. Its cellular boundary maps are $0$, since $n \ge 2$, so $H^k(C_f) \cong \mathbb{Z}$ for $k = 0, n, 2n$ and $H^k(C_f) = 0$ otherwise. Let $a$ generate $H^n(C_f)$ and $b$ generate $H^{2n}(C_f)$.

::: definition def:cup-hopf-invariant (Hopf invariant) {lean="none: the definition uses singular cohomology, which Mathlib does not have"}
The **Hopf invariant** of $f$ is the integer $H(f)$ with
$$ a \smile a = H(f) \, b . $$ {#eq:cup-hopf}
:::

The sign of $b$ changes $H(f)$ to $- H(f)$, so $H(f)$ is defined up to sign. If $f$ and $f'$ are homotopic, then $C_f$ and $C_{f'}$ are homotopy equivalent by a map that is the identity on $S^n$ [@hatcher2002, Proposition 0.18], so $| H(f) | = | H(f') |$.

::: proposition prop:cup-hopf-basic (First properties) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 2$ and $f \colon S^{2n-1} \to S^n$.

1. If $n$ is odd, then $H(f) = 0$.
2. If $f$ is nullhomotopic, then $H(f) = 0$.
:::

::: proof
1. By @thm:cup-commutative, $a \smile a = (-1)^{n^2} a \smile a = - a \smile a$. So $2 H(f) b = 0$, and $H^{2n}(C_f) \cong \mathbb{Z}$ has no elements of order $2$.
2. By @prop:htpy-nullhomotopic-extends, $f$ extends to a map $F \colon D^{2n} \to S^n$. The identity on $S^n$ and $F$ on the cell give a map $r \colon C_f \to S^n$, continuous by @lem:cw-topology, with $r i = 1$ for the inclusion $i \colon S^n \to C_f$. By the sequence of the pair $(C_f, S^n)$, $i^*$ is an isomorphism in degree $n$, so $a = \pm r^* u$ for a generator $u$ of $H^n(S^n)$. Then $a \smile a = r^*(u \smile u) = 0$, since $H^{2n}(S^n) = 0$.
:::

So a map with $H(f) \ne 0$ is not nullhomotopic. For odd $n$ the invariant gives no information.

## The map of Hopf

Let $S^3 = \{ (z_1, z_2) \in \mathbb{C}^2 : |z_1|^2 + |z_2|^2 = 1 \}$, and identify $\mathbb{C}P^1$ with $S^2$ (@prop:cw-projective). The map of Hopf is
$$ h \colon S^3 \to \mathbb{C}P^1 , \qquad h(z_1, z_2) = [z_1 : z_2] . $$ {#eq:cup-hopf-map}
The fibre of $h$ over a point is the circle $\{ (\lambda z_1, \lambda z_2) : |\lambda| = 1 \}$. Any two fibres are linked circles in $S^3$, as @fig:cup-hopf-linking shows after a stereographic projection to $\mathbb{R}^3$.

::: figure fig:cup-hopf-linking {fig=g5-cup-hopf-linking width=0.85}
Fibres of $h \colon S^3 \to S^2$, drawn in $\mathbb{R}^3$ by the stereographic projection from a point of $S^3$. Each fibre is a circle, one of them through the point at infinity is the vertical axis, and any two fibres are linked once.
:::

::: theorem thm:cup-hopf-map (The map of Hopf) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
The space $C_h$ is $\mathbb{C}P^2$, and $H(h) = \pm 1$. So $h$ is not nullhomotopic.
:::

::: proof
By part 2 of @prop:cw-projective, $\mathbb{C}P^2$ is $\mathbb{C}P^1$ with a $4$-cell attached by the quotient map $S^3 \to \mathbb{C}P^1$, which is $h$. Its characteristic map sends $w \in D^4 \subseteq \mathbb{C}^2$ to $[w_1 : w_2 : \sqrt{1 - |w|^2}]$. So $C_h = \mathbb{C}P^2$. By @thm:cup-projective, $\alpha \smile \alpha$ generates $H^4(\mathbb{C}P^2)$ for the generator $\alpha$ of $H^2$. So $H(h) = \pm 1$, and $h$ is not nullhomotopic by @prop:cup-hopf-basic.
:::

Each map $S^3 \to S^2$ induces $0$ on all groups $\tilde{H}_k$, so homology cannot detect $h$. Hopf's own invariant was the linking number of the preimages of two points, which is $1$ for $h$ (@exr:cup-hopf1931).

## Adams's theorem

The same construction with the quaternions gives a map $S^7 \to S^4$ whose space $C_f$ is the quaternionic projective plane, and the octonions give a map $S^{15} \to S^8$. Both have the Hopf invariant $\pm 1$. For each even $n$ there is a map with the Hopf invariant $2$ [@hatcher2002, Section 4.B]. The invariant $1$ is rare: Adams proved that if $f \colon S^{2n-1} \to S^n$ has $H(f) = \pm 1$, then $n = 2$, $4$ or $8$ [@adams1960]. Its proof uses operations on cohomology finer than the cup product. A product $\mathbb{R}^m \times \mathbb{R}^m \to \mathbb{R}^m$ that is bilinear and has no zero divisors gives, for $m \ge 2$, a map $S^{2m-1} \to S^m$ of Hopf invariant $\pm 1$, by a construction of Hopf. So Adams's theorem implies that such products exist only for $m = 1, 2, 4, 8$, as for $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ and $\mathbb{O}$.

::: check chk:cup-hopf
1. Why does @def:cup-hopf-invariant need $n \ge 2$? Describe $C_f$ for a map $f \colon S^1 \to S^1$ of degree $d$.
2. Show that the fibre of $h$ through $(1, 0)$ is the circle $\{ (\lambda, 0) : |\lambda| = 1 \}$, and find the fibre through $(0, 1)$.
3. Use @prop:cup-hopf-basic to show that each map $S^5 \to S^3$ has the Hopf invariant $0$.
:::
