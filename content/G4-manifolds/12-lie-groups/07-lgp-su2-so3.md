---
title: SU(2) and SO(3)
---

Identify $\mathbb{R}^3$ with the pure quaternions $v = bi + cj + dk$, those with real part $0$. For a unit quaternion $q$ the map $v \mapsto q v \bar{q}$ turns out to be a rotation. Take $q = i$. Then $i \, i \, \bar{i} = i$, while $i \, j \, \bar{i} = -ij i = -k i = -j$ and $i \, k \, \bar{i} = -iki = ji = -k$. So $q = i$ gives the rotation by $\pi$ about the $i$-axis. For $q = (1 + i)/\sqrt{2}$ the same computation gives $j \mapsto k$ and $k \mapsto -j$, the rotation by $\pi/2$ about the $i$-axis. The angle of the rotation is twice the angle of $q$ from $1$, and this half-angle is the source of everything in this section.

For pure quaternions $v$ and $w$ the product rules @eq:lgp-hamilton give
$$ vw = -\, v \cdot w + v \times w , $$ {#eq:lgp-pure-product}
where the dot and the cross are those of $\mathbb{R}^3$. In particular $v^2 = -\lVert v \rVert^2$, and $vw = -wv$ when $v \perp w$. A quaternion $p$ is pure exactly when $\bar{p} = -p$, and $\overline{pq} = \bar{q} \, \bar{p}$.

::: theorem thm:lgp-su2-so3 (The double cover of SO(3)) {lean="none: the proof is long and is left to a later pass"}
For a unit quaternion $q \in S^3$ let $\rho(q)(v) = q v \bar{q}$ for pure $v$.

1. $\rho(q) \in SO(3)$, and $q \mapsto \rho(q)$ is a Lie group homomorphism $\rho \colon S^3 \to SO(3)$.
2. For a pure unit quaternion $\mathbf{n}$ and $\theta \in \mathbb{R}$, $\rho(q)$ is the rotation $R(\mathbf{n}, \theta)$ for $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} \, \mathbf{n}$.
3. $\rho$ is onto, and its kernel is $\{1, -1\}$.
4. $d\rho_1(w) = 2\hat{w}$ for pure $w$. So $\rho$ is a local diffeomorphism, and it induces a diffeomorphism from $S^3 / \{\pm 1\} = \mathbb{R}P^3$ onto $SO(3)$.
:::

::: proof
1. If $v$ is pure, then $\overline{q v \bar{q}} = q \bar{v} \bar{q} = -q v \bar{q}$, so $\rho(q)(v)$ is pure, and $\rho(q)$ is linear. Since $|q v \bar{q}| = |q| \, |v| \, |\bar{q}| = |v|$, $\rho(q)$ is orthogonal. Further $\rho(pq)(v) = pq v \bar{q} \bar{p} = \rho(p) \rho(q) (v)$, and the entries of $\rho(q)$ are quadratic polynomials in the coordinates of $q$, so $\rho$ is a smooth homomorphism into $O(3)$. The function $q \mapsto \det \rho(q)$ is continuous on the connected $S^3$ with values $\pm 1$, and it is $1$ at $q = 1$. So $\rho(q) \in SO(3)$.
2. Write $c = \cos\frac{\theta}{2}$ and $s = \sin\frac{\theta}{2}$. Since $q$ commutes with $\mathbf{n}$, $\rho(q)(\mathbf{n}) = q \bar{q} \mathbf{n} = \mathbf{n}$. Let $v \perp \mathbf{n}$ be pure. Then $v \mathbf{n} = -\mathbf{n} v$, so $v \bar{q} = v(c - s\mathbf{n}) = (c + s\mathbf{n}) v = qv$. Hence
$$ \rho(q)(v) = q^2 v = (c^2 - s^2 + 2cs \, \mathbf{n}) v = \cos\theta \, v + \sin\theta \, \mathbf{n} \times v , $$
by @eq:lgp-pure-product with $\mathbf{n} \cdot v = 0$. This is the rotation by $\theta$ about $\mathbf{n}$ in the plane $\mathbf{n}^{\perp}$.
3. Each rotation is some $R(\mathbf{n}, \theta)$ by @lem:smf-axis, so $\rho$ is onto by 2. If $\rho(q) = I$, then $qv = vq$ for each pure $v$. With $q = a + bi + cj + dk$, the relation $qi = iq$ gives $c = d = 0$, and $qj = jq$ gives $b = 0$. So $q = a = \pm 1$.
4. For pure $w$ the curve $q(t) = (1 + tw)/|1 + tw|$ has $q(t) = 1 + tw + O(t^2)$, so $\rho(q(t))(v) = v + t(wv - vw) + O(t^2) = v + 2t \, w \times v + O(t^2)$ by @eq:lgp-pure-product. So $d\rho_1(w) = 2\hat{w}$, which is one to one. Both spaces have dimension $3$, so $d\rho_1$ is an isomorphism. From $\rho \circ L_q = L_{\rho(q)} \circ \rho$, $d\rho_q$ is an isomorphism for each $q$, and $\rho$ is a local diffeomorphism by @thm:tgt-inverse-function. By 3, $\rho(p) = \rho(q)$ exactly when $p = \pm q$. So $\rho$ induces a bijection from $\mathbb{R}P^3 = S^3/\{\pm 1\}$ onto $SO(3)$, which is a local diffeomorphism, so a diffeomorphism.
:::

The homomorphism $\rho$ is the **double cover of SO(3)**, or the spin double cover. In the matrices of @eq:lgp-quaternion-matrix it is a homomorphism $SU(2) \to SO(3)$, and part 4 says that its derivative sends the basis $X_k$ of $\mathfrak{su}(2)$ in @sec:lgp-lie-algebra to $A_k$. So the Lie algebra isomorphism $\mathfrak{su}(2) \cong \mathfrak{so}(3)$ found there is the derivative of a map of groups that is not an isomorphism. Part 4 also gives a second proof of @prop:smf-so3-ball (@fig:lgp-su2 draws the cover). In the ball of radius $\pi$, the point $\theta \mathbf{n}$ is $\rho(q)$ for $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$. So the ball is the image of the closed upper half of $S^3$, where the real part is at least $0$, with the boundary points glued in pairs.

::: figure fig:lgp-su2 {fig=g4-lgp-su2 width=1.0}
The double cover $\rho \colon S^3 \to SO(3)$. (a) The great circle $q(\theta) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} k$ of $S^3$, drawn in the stereographic image of $S^3$ from the point $-i$, with $q$ and $-q$ marked in the same colour. Both map to the same rotation. (b) The squaring map of a circle: the angle $\frac{\theta}{2}$ of $q$ on the inner circle against the angle $\theta$ of $\rho(q)$ on the outer circle. As $\theta$ runs once around the outer circle, the inner point runs halfway, from $1$ to $-1$.
:::

The rotation $R(\mathbf{n}, \theta)$ comes back to $I$ at $\theta = 2\pi$, but its lift $q(\theta) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ arrives at $-1$. It needs $\theta = 4\pi$ to return to $1$. This is the root of spin in quantum mechanics, where the states of an electron live on $SU(2)$ rather than on $SO(3)$.

## Computing the cover

The matrix of $\rho(q)$ for $q = a + bi + cj + dk$ comes from @eq:lgp-pure-product by expanding $q e_j \bar{q}$ for $e_1, e_2, e_3 = i, j, k$:
$$ \rho(q) = \begin{pmatrix} a^2 + b^2 - c^2 - d^2 & 2(bc - ad) & 2(bd + ac) \\ 2(bc + ad) & a^2 - b^2 + c^2 - d^2 & 2(cd - ab) \\ 2(bd - ac) & 2(cd + ab) & a^2 - b^2 - c^2 + d^2 \end{pmatrix} . $$ {#eq:lgp-rotation-matrix}
The entries are quadratic, so $q$ and $-q$ give the same matrix, as part 3 says. Graphics programs store rotations as unit quaternions for this reason: a product of rotations costs one quaternion product, and rounding errors are undone by dividing by $|q|$.

::: algorithm alg:lgp-su2-so3 (The rotation of a unit quaternion)
Input: a unit quaternion $q = a + bi + cj + dk$.

1. For $j = 1, 2, 3$ let $e_j$ be the $j$-th of $i, j, k$.
2. Compute $v = q e_j \bar{q}$ with two Hamilton products.
3. Put the $i, j, k$ coordinates of $v$ in column $j$.

Output: the matrix @eq:lgp-rotation-matrix of $\rho(q)$.
:::

```go file=examples/G4/liegroup/liegroup.go region=su2so3
// Quat is the quaternion a + b i + c j + d k.
type Quat [4]float64

// QMul returns the Hamilton product pq, with i^2 = j^2 = k^2 = ijk = -1.
func QMul(p, q Quat) Quat {
    return Quat{
        p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
        p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
        p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
        p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
    }
}

// Conj returns the conjugate a - b i - c j - d k.
func Conj(q Quat) Quat { return Quat{q[0], -q[1], -q[2], -q[3]} }

// RotationOf returns the matrix of the map v -> q v q* on the pure quaternions, for a unit quaternion q. Its
// column j is q e_j q*, where e_1, e_2, e_3 are i, j, k.
func RotationOf(q Quat) Mat {
    r := Zero(3)
    for j := 0; j < 3; j++ {
        var e Quat
        e[j+1] = 1
        v := QMul(QMul(q, e), Conj(q))
        for i := 0; i < 3; i++ {
            r[i][j] = v[i+1]
        }
    }
    return r
}
```

The tests check, for random unit quaternions, that `RotationOf(q)` is orthogonal with determinant $1$, that $q$ and $-q$ give the same matrix, and that $\rho(pq) = \rho(p) \rho(q)$. For one axis and angle they also compare `RotationOf` of $\cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ with @eq:lgp-rodrigues for $\theta\mathbf{n}$, which is part 2 of @thm:lgp-su2-so3 in floating point.

## A loop that does not shrink

Let $\gamma(t) = R(e_3, t)$ for $t \in [0, 2\pi]$, a loop in $SO(3)$ at $I$, and let $\gamma^2$ be the loop $R(e_3, t)$ for $t \in [0, 4\pi]$, which runs twice around. To compare them we lift paths through $\rho$. For $g \in SO(3)$ choose $q_g$ with $\rho(q_g) = g$, and let
$$ V_g = \{ A \in SO(3) : \operatorname{tr}(g^{-1}A) > -1 \} , $$
the rotations $g \, R(\mathbf{n}, \theta)$ with $|\theta| < \pi$. On $V_I$ we write down an inverse of $\rho$. For $A \in V_I$ let $s(A) = a + bi + cj + dk$, where
$$ a = \tfrac{1}{2}\sqrt{1 + \operatorname{tr} A} , \qquad (b, c, d) = \frac{(A_{32} - A_{23}, \; A_{13} - A_{31}, \; A_{21} - A_{12})}{4a} . $$ {#eq:lgp-section}
Since $\operatorname{tr} A > -1$ on $V_I$, $a > 0$ there, and $s$ is continuous. For $q = a + bi + cj + dk$ in $S^3$, @eq:lgp-rotation-matrix gives $\operatorname{tr} \rho(q) = 3a^2 - b^2 - c^2 - d^2 = 4a^2 - 1$. Its entries also give $\rho(q)_{32} - \rho(q)_{23} = 4ab$, $\rho(q)_{13} - \rho(q)_{31} = 4ac$ and $\rho(q)_{21} - \rho(q)_{12} = 4ad$. So if $\rho(q) = A \in V_I$, then $a \ne 0$, and $s(A)$ is $q$ if $a > 0$ and $-q$ if $a < 0$. As $\rho$ is onto, $\rho \circ s$ is the identity of $V_I$, and $\rho^{-1}(V_I)$ is the disjoint union of $s(V_I)$, where $a > 0$, and $-s(V_I)$, where $a < 0$. Since $\rho(q_g q) = g \rho(q)$, the preimage $\rho^{-1}(V_g)$ is $q_g \rho^{-1}(V_I)$, the disjoint union of the open sets $\pm q_g \, s(V_I)$. On each of them $\rho$ is a continuous bijection onto $V_g$ with the continuous inverse $A \mapsto \pm q_g \, s(g^{-1}A)$.

::: lemma lem:lgp-lifting (Lifting through the double cover) {lean="none: this library has not stated it yet"}
Let $K$ be $[a, b]$ or a rectangle $[a, b] \times [c, d]$, let $f \colon K \to SO(3)$ be continuous, let $k_0$ be a corner of $K$, and let $\rho(q_0) = f(k_0)$. Then there is exactly one continuous $\tilde{f} \colon K \to S^3$ with $\rho \circ \tilde{f} = f$ and $\tilde{f}(k_0) = q_0$.
:::

::: proof
Uniqueness: if $\tilde{f}_1$ and $\tilde{f}_2$ are two such lifts, then $\tilde{f}_2(k) = \pm \tilde{f}_1(k)$ at each $k$ by part 3 of @thm:lgp-su2-so3. The sets where $\tilde{f}_2 = \tilde{f}_1$ and where $\tilde{f}_2 = -\tilde{f}_1$ are closed, disjoint and cover $K$. As $K$ is connected and the first contains $k_0$, it is all of $K$. Existence: the sets $f^{-1}(V_g)$ form an open cover of the compact $K$. It has a Lebesgue number $\lambda > 0$: each ball in $K$ of radius $\lambda$ lies in one member. If not, there are $k_m \in K$ for which the ball of radius $1/m$ about $k_m$ lies in no member. A subsequence converges to some $k$, which lies in a member $f^{-1}(V_g)$ with a ball of radius $r$, and this ball contains the ball about $k_m$ once $1/m < r/2$ and $|k_m - k| < r/2$. Now cut $K$ into small intervals or squares of diameter less than $\lambda$, and take them in order, row by row from the corner $k_0$. Each piece $Q$ has $f(Q) \subseteq V_g$ for some $g$, and meets the union of the earlier pieces in a connected set, or only in $k_0$ for the first piece. On $Q$ let $\tilde{f} = \pm q_g \, s(g^{-1} f)$, with the sign that agrees with the earlier lift at one point of the meeting set. By uniqueness on that connected set it agrees on all of it, and the pieces fit into a continuous lift.
:::

::: proposition prop:lgp-loop (The loop of rotations by $2\pi$) {lean="none: the proof needs the lemma on lifting through the double cover, which this library has not stated yet"}
1. The loop $\gamma$ is not homotopic to the constant loop at $I$ relative to its endpoints.
2. The loop $\gamma^2$ is homotopic to the constant loop at $I$ relative to its endpoints.
:::

::: proof
1. By @thm:lgp-su2-so3 the lift of $\gamma$ with $\tilde{\gamma}(0) = 1$ is $\tilde{\gamma}(t) = \cos\frac{t}{2} + \sin\frac{t}{2} k$, and $\tilde{\gamma}(2\pi) = -1$. Suppose that $H \colon [0, 2\pi] \times [0, 1] \to SO(3)$ is a homotopy (@def:fsp-homotopy) from $\gamma$ to the constant loop relative to $\{0, 2\pi\}$, which means that $H(0, u) = H(2\pi, u) = I$ for all $u$. Lift it by @lem:lgp-lifting with $\tilde{H}(0, 0) = 1$. On the edge $t = 0$, $H = I$, so $\tilde{H}(0, u) \in \{\pm 1\}$, and it is the constant $1$, since the edge is connected. On the edge $u = 0$, $\tilde{H}$ lifts $\gamma$ from $1$, so it is $\tilde{\gamma}$, and $\tilde{H}(2\pi, 0) = -1$. In the same way $\tilde{H}(2\pi, u) = -1$ for all $u$. On the edge $u = 1$, $\tilde{H}$ lifts the constant loop from $1$, so it is the constant $1$ by uniqueness, and $\tilde{H}(2\pi, 1) = 1$. This contradicts $\tilde{H}(2\pi, 1) = -1$.
2. The lift of $\gamma^2$ from $1$ is $\tilde{\delta}(t) = \cos\frac{t}{2} + \sin\frac{t}{2} k$ for $t \in [0, 4\pi]$, a closed great circle that misses the point $i$. A stereographic chart $\sigma$ of @sec:smf-examples, composed with a rotation of $\mathbb{R}^4$ that moves $i$ to the north pole, maps $S^3 \setminus \{i\}$ homeomorphically onto $\mathbb{R}^3$. The straight-line homotopy $G(t, u) = (1 - u)\,\sigma(\tilde{\delta}(t)) + u\,\sigma(1)$ in $\mathbb{R}^3$ joins $\sigma \circ \tilde{\delta}$ to the constant $\sigma(1)$. Its endpoints stay fixed, since $\tilde{\delta}(0) = \tilde{\delta}(4\pi) = 1$ gives $G(0, u) = G(4\pi, u) = \sigma(1)$. Then $\rho \circ \sigma^{-1} \circ G$ is the homotopy we want in $SO(3)$, with the value $I$ at both ends.
:::

In the language of G5, the fundamental group of $SO(3)$ has two elements, and $\gamma$ is the one that is not trivial. The belt trick shows part 2 with a belt. Fix one end of a belt and turn the other end through $2\pi$ about the belt's line: the twist cannot be undone by moving the free end around without turning it. Turn it through $4\pi$ and the twist can be undone. The cross-sections of the belt form a path in $SO(3)$ from $I$, and the moves of the free end form a homotopy. @fig:lgp-belt draws the homotopy of the proof as a belt.

::: figure fig:lgp-belt {fig=g4-lgp-belt width=1.0}
The belt trick. (a) Two belts with one end fixed and the other turned about the belt's line, through $2\pi$ and through $4\pi$. The cross-section at the height $t$ is turned by $R(e_3, 2\pi t)$ or $R(e_3, 4\pi t)$. (b) Three stages of the homotopy of @prop:lgp-loop part 2, applied to the $4\pi$ belt. At each stage the cross-section at the height $t$ is turned by the rotation $\rho \circ \sigma^{-1} \circ G$, and in the last stage the belt is flat.
:::

::: check chk:lgp-su2-so3
1. Find the rotation $\rho(q)$ for $q = (1 + j)/\sqrt{2}$, and check it with @eq:lgp-rotation-matrix.
2. Which unit quaternions give the rotation by $\pi$ about $\mathbf{n}$? Which give the identity?
3. Let $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$. Show that $q = \exp(\frac{\theta}{2}\mathbf{n})$, where $\exp$ is the exponential map of $S^3 = SU(2)$, and that $\rho(\exp(\frac{\theta}{2}\mathbf{n})) = \exp(\theta\hat{\mathbf{n}})$, as part 1 of @thm:lgp-homomorphism predicts.
:::
