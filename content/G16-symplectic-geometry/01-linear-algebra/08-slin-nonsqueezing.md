---
title: No linear squeezing
---

We come back to the question of @sec:slin-opening. Can a linear map that keeps $\omega_0$ put the unit ball into a cylinder $Z(R)$ with $R < 1$? The answer is no. The proof uses two rows of the matrix and one inequality. After it we turn the theorem into a size of sets, which is an area.

An affine symplectic map is a map $z \mapsto Pz + b$ with $P \in \operatorname{Sp}(2n)$ and $b \in \mathbb{R}^{2n}$.

## Two rows of a symplectic matrix

::: theorem thm:slin-nonsqueezing (Linear non-squeezing) {lean="none: planned for the Lean file of this chapter"}
If an affine symplectic map of $\mathbb{R}^{2n}$ sends the ball $B^{2n}(r)$ into the cylinder $Z(R)$, then $r \le R$.
:::

::: proof
Let the map be $z \mapsto Pz + b$. Let $u$ and $v$ be the rows of $P$ for the coordinates $q_1$ and $p_1$. The coordinates $q_1$ and $p_1$ of $Pz + b$ are $\langle u, z \rangle + b_q$ and $\langle v, z \rangle + b_p$. By @eq:slin-matrix-tests the rows of $P$ form a symplectic basis, so $\omega_0(u, v) = 1$. Then
$$ 1 = \omega_0(u, v) = \langle J_0u, v \rangle \le |u|\,|v| , $$
and one of the two rows has the length $1$ at least. Suppose that $|u| \ge 1$; the other case is the same. Let $0 < s < r$. The points $su/|u|$ and $-su/|u|$ lie in the ball, and the coordinate $q_1$ of their images is $b_q + s|u|$ and $b_q - s|u|$. One of these numbers has the absolute value $s|u| \ge s$ at least. The image lies in $Z(R)$, so $s < R$. This holds for all $s < r$, and so $r \le R$.
:::

The condition cannot be weaker: for $r \le R$ the identity is such a map. The proof needs only $|\omega_0(u, v)| = 1$, so it also holds for maps with $P^*\omega_0 = -\omega_0$. The next statement measures the whole shadow.

::: proposition prop:slin-shadow (The area of the shadow) {lean="none: Mathlib has no statement on the area of a projected ball"}
Let $P \in \operatorname{Sp}(2n)$ with the rows $u$ and $v$ for $q_1$ and $p_1$. The projection of $P(B^{2n}(r))$ to the plane of $q_1$ and $p_1$ is the inside of an ellipse with the area
$$ \pi r^2\sqrt{|u|^2|v|^2 - \langle u, v \rangle^2} \ \ge\ \pi r^2 . $$ {#eq:slin-shadow}
Equality holds exactly if the plane spanned by $u$ and $v$ is a complex line, that is, if $J_0$ maps it to itself.
:::

::: proof
The projection is the image of the ball under $z \mapsto (\langle u, z \rangle, \langle v, z \rangle)$. This map is zero on the orthogonal complement of the plane $F$ of $u$ and $v$. So the image is that of the disc of radius $r$ in $F$. The map from $F$ to $\mathbb{R}^2$ multiplies areas by the root of the determinant of the matrix of the products $\langle u, u \rangle$, $\langle u, v \rangle$, $\langle v, v \rangle$. This is the formula for the area.

Let $w = v - \frac{\langle u, v \rangle}{|u|^2}u$ be the part of $v$ orthogonal to $u$. Then $|u|^2|v|^2 - \langle u, v \rangle^2 = |u|^2|w|^2$, and
$$ 1 = \omega_0(u, v) = \omega_0(u, w) = \langle J_0u, w \rangle \le |u|\,|w| . $$
Equality holds exactly if $w$ is a positive multiple of $J_0u$. In this case $F$ is spanned by $u$ and $J_0u$. Conversely, if $J_0$ maps $F$ to itself, then $J_0u \in F$ is orthogonal to $u$, so $w$ is a multiple of $J_0u$, and it is a positive one because $\langle J_0u, w \rangle = 1$.
:::

```go file=examples/G16/linear/linear.go region=shadow
// Shadow returns the area of the projection of P(B) to the plane of the
// coordinates i and j, where B is the ball of radius r.
func Shadow(p Mat, i, j int, r float64) float64 {
    u, v := p[i], p[j]
    d := Dot(u, u)*Dot(v, v) - Dot(u, v)*Dot(u, v)
    return math.Pi * r * r * math.Sqrt(d)
}
```

::: example ex:slin-shadows (The maps of the opening)
For $\operatorname{diag}(\frac13, 3, \frac13, 3)$ in the order $(q_1, p_1, q_2, p_2)$ the rows are multiples of the vectors of $q_1$ and $p_1$, and the area is $\pi$. For the map of @ex:slin-shear the rows are $u = (1, 0, 0, 1)$ and $v = (0, 0, 1, 0)$ in the order $(q_1, q_2, p_1, p_2)$. So $|u|^2 = 2$, $|v|^2 = 1$ and $\langle u, v \rangle = 0$, and the area is $\pi\sqrt2 = 4.443$.
:::

::: pitfall
The proposition is false for a plane that is not one of the planes of $q_j$ and $p_j$. The map $\operatorname{diag}(\frac13, 3, \frac13, 3)$ is symplectic, and its shadow of the unit ball on the plane of $q_1$ and $q_2$ has the area $\pi/9 = .349$. The rows for $q_1$ and $q_2$ satisfy $\omega_0(u, v) = 0$, and the inequality says nothing.
:::

## The linear width

How large a ball fits into a set, if we may move it by affine symplectic maps?

::: definition def:slin-linear-width (Linear symplectic width)
The **linear symplectic width** of a set $A \subseteq \mathbb{R}^{2n}$ is
$$ w_L(A) = \sup\{ \pi r^2 : \text{an affine symplectic map sends } B^{2n}(r) \text{ into } A \} . $$ {#eq:slin-width}
It is $0$ if no ball fits, and it can be $\infty$.
:::

We write the width as an area, not as a radius. The definition gives three rules at once. If $A \subseteq A'$, then $w_L(A) \le w_L(A')$. An affine symplectic map $\Phi$ gives $w_L(\Phi(A)) = w_L(A)$. If $c > 0$, then $w_L(cA) = c^2w_L(A)$, because $z \mapsto cP(z/c) + cb$ is again affine symplectic. By @thm:slin-nonsqueezing
$$ w_L(B^{2n}(r)) = \pi r^2 = w_L(Z(r)) , $$ {#eq:slin-width-ball}
since a ball in $B^{2n}(r)$ also lies in $Z(r)$. The cylinder has an infinite volume but a finite width. The larger set $\{ |q_1| < 1 \}$ has the width $\infty$: the map $q_1 \mapsto q_1/r$, $p_1 \mapsto rp_1$ puts $B^{2n}(r)$ into it for each $r$.

::: theorem thm:slin-width-ellipsoid (The width of an ellipsoid) {lean="none: rests on the theorem of Williamson"}
Let $E = \{ z : Q(z - c) < 1 \}$ with a positive definite form $Q$ and a center $c$, and let $r_1$ be the smallest number of $Q$ in @thm:slin-williamson. Then $w_L(E) = \pi r_1^2$.
:::

::: proof
A translation and a map in $\operatorname{Sp}(2n)$ bring $E$ to the set $\sum_j |z_j|^2/r_j^2 < 1$ and keep the width. Since $r_1 \le r_j$, this set contains $B^{2n}(r_1)$. It lies in $Z(r_1)$, because $|z_1|^2/r_1^2 < 1$ on it. The first rule and @eq:slin-width-ball give the claim.
:::

The ellipsoids of @ex:slin-half-axes with the half axes $1, 2, 3, 4$ have the widths $2\pi$ and $3\pi$, although they have the same volume. So the width depends on how the axes are paired. The number $r_1$ is an invariant of the ellipsoid by its definition, and now it has a meaning without coordinates: $r_1$ is the radius of the largest ball that fits. This also gives a new proof of $r_1 \le r_1'$ in @cor:slin-williamson-monotone. Chapter 11 looks for such sizes for all smooth symplectic maps.

::: check chk:slin-nonsqueezing
1. Find the area of the shadow of the unit ball under $q' = q + 3p$, $p' = p$ in $\mathbb{R}^2$, and explain the result.
2. Which radius has the largest ball that fits into $E(3\pi, 5\pi, 5\pi)$ by an affine symplectic map?
3. Find $w_L$ of the set $\{ q_1^2 + q_2^2 < 1 \}$ in $\mathbb{R}^4$.
:::
