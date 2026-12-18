---
title: Clutching
---

The sphere $S^2$ is two discs glued along the equator. A bundle over each disc is a product, and the whole bundle is fixed by how the two products are glued along the equator. The gluing is a loop of matrices. This section reads the tangent bundle $TS^2$ in this way, and it proves @thm:vbd-ts2-nontrivial.

## Bundles from loops of matrices

Use the stereographic charts $\varphi_N$ on $S^2 \setminus \{ N \}$ and $\varphi_S$ on $S^2 \setminus \{ S \}$ of @eq:smf-stereographic. Their overlap $S^2 \setminus \{ N, S \}$ is a copy of $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ in the coordinate $\mathbf{u} = \varphi_N(p)$, and the equator is the circle $\lVert \mathbf{u} \rVert = 1$, on which $\varphi_S = \varphi_N$ by @eq:smf-inversion. We write points of $S^1$ as $\mathbf{u} = (\cos\theta, \sin\theta)$.

::: definition def:vbd-clutching (Clutching function)
A **clutching function** is a smooth map $c \colon S^1 \to \mathrm{GL}(k, \mathbb{R})$. The bundle $E_c$ over $S^2$ is the bundle of @thm:vbd-cocycle for the cover $S^2 \setminus \{ N \}$, $S^2 \setminus \{ S \}$ and the transition function
$$ g_{SN}(p) = c\Big( \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert} \Big) , \qquad \mathbf{u} = \varphi_N(p) \ne \mathbf{0} . $$ {#eq:vbd-clutching}
Conversely, if $E$ is a bundle of rank $k$ over $S^2$ with local trivializations over $S^2 \setminus \{ N \}$ and $S^2 \setminus \{ S \}$, the clutching function of $E$ is its transition function $g_{SN}$ on the equator.
:::

With two sets the cocycle condition only asks $g_{NS} = g_{SN}^{-1}$, so each smooth map $c$ gives a bundle. The constant loop $c = I$ gives the trivial bundle. For $k = 2$ the loops $R_m(\theta)$, the rotation by the angle $m\theta$ for an integer $m$, give bundles $E_{R_m}$ of rank $2$. For the tangent bundle with the coordinate trivializations, @eq:vbd-ts2-transition gives the clutching function
$$ c_{TS^2}(\theta) = I - 2\mathbf{u}\mathbf{u}^{\mathsf T} = \begin{pmatrix} -\cos 2\theta & -\sin 2\theta \\ -\sin 2\theta & \cos 2\theta \end{pmatrix} . $$ {#eq:vbd-ts2-clutching}
This is the reflection in the line orthogonal to $\mathbf{u}$. On the circle $\lVert \mathbf{u} \rVert = r$ the transition function is $r^{-2}$ times the same matrix.

## The winding number of a loop of matrices

For a loop $A \colon [0, 2\pi] \to \mathrm{GL}(2, \mathbb{R})$ with $A(0) = A(2\pi)$, the first column $A(\theta)\mathbf{e}_1$ is never $\mathbf{0}$. So it is a closed curve in $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. We call its [[winding-number|winding number]] round $\mathbf{0}$ the winding number $w(A)$ of the loop. The determinant of $A(\theta)$ is never $0$, so it keeps one sign along the loop.

::: example ex:vbd-winding-examples (Three winding numbers)
1. The rotation loop $R_m$ has the first column $(\cos m\theta, \sin m\theta)$, so $w(R_m) = m$, and $\det R_m = 1$.
2. The first column of @eq:vbd-ts2-clutching is $(-\cos 2\theta, -\sin 2\theta)$, the point at the angle $2\theta + \pi$. It goes twice round the origin, so $w(c_{TS^2}) = 2$, and $\det c_{TS^2} = -1$.
3. A constant loop has the winding number $0$.
:::

::: lemma lem:vbd-winding-homotopy (Deformations keep the winding number)
Let $A_s(\theta)$, for $0 \le s \le 1$ and $0 \le \theta \le 2\pi$, be invertible $2 \times 2$ matrices with $A_s(0) = A_s(2\pi)$, such that $A_s(\theta)$ and $\partial_\theta A_s(\theta)$ are continuous in $(s, \theta)$. Then $w(A_s)$ does not depend on $s$.
:::

::: proof
Let $\boldsymbol{\gamma}_s(\theta) = A_s(\theta)\mathbf{e}_1 = (x, y)$. By @eq:li-winding,
$$ w(A_s) = \frac{1}{2\pi} \int_0^{2\pi} \frac{x \, \partial_\theta y - y \, \partial_\theta x}{x^2 + y^2} \, d\theta . $$
The integrand is continuous on the compact rectangle $[0, 1] \times [0, 2\pi]$, since the denominator is never $0$. So it is uniformly continuous, and the integral is a continuous function of $s$. By @thm:winding-integer this function takes integer values. A continuous function from $[0, 1]$ to $\mathbb{Z}$ is constant, by the intermediate value theorem.
:::

::: proposition prop:vbd-clutching-degree (The clutching function of TS^2 turns twice)
The clutching function @eq:vbd-ts2-clutching of $TS^2$ has the winding number $2$ and the determinant $-1$. On each circle $\lVert \mathbf{u} \rVert = r$ the transition function $g_{SN}$ has the winding number $2$ too.
:::

::: proof
The first part is @ex:vbd-winding-examples. On the circle of radius $r$ the matrix is $r^{-2} c_{TS^2}(\theta)$, and the positive factor does not change the angle of the first column.
:::

@fig:vbd-clutching shows the two hemispheres with their coordinate frames, and the first column of $c_{TS^2}$ as it turns twice.

::: figure fig:vbd-clutching {fig=g4-vbd-clutching width=1.0}
(a) The sphere with the coordinate vector $\partial/\partial u^1$ of $\varphi_N$ (blue) and of $\varphi_S$ (orange) at twelve points of the equator. The two frames are glued by @eq:vbd-ts2-clutching. (b) The first column of $c_{TS^2}(\theta)$, drawn at the point $(\cos\theta, \sin\theta)$ for twelve values of $\theta$. It turns twice as the point goes once round.
:::

The computer reads the winding number from samples. The step of the angle from one sample to the next is taken in $(-\pi, \pi]$, and the steps are added.

::: algorithm alg:vbd-clutching (The winding number of a loop of matrices)
Input: a loop $A$ of invertible $2 \times 2$ matrices, and a number $n$ of samples.

1. For $j = 0, 1, \dots, n$, let $\theta_j = 2\pi j / n$ and let $\mathbf{a}_j$ be the first column of $A(\theta_j)$. Check that $\det A(\theta_j)$ has the sign of $\det A(0)$.
2. For $j = 1, \dots, n$, let $\delta_j$ be the angle from $\mathbf{a}_{j-1}$ to $\mathbf{a}_j$ in $(-\pi, \pi]$, computed as $\operatorname{atan2}$ of the cross product and the dot product.

Output: $w = \frac{1}{2\pi} \sum_j \delta_j$, and the sign of the determinant.
:::

```go file=examples/G4/bundle/bundle.go region=clutching
// Loop is a loop of invertible 2 by 2 matrices, a map of the angle t in [0, 2 pi] with Loop(2 pi) = Loop(0).
type Loop func(t float64) Mat2

// Det returns the determinant of A.
func Det(A Mat2) float64 { return A[0][0]*A[1][1] - A[0][1]*A[1][0] }

// ErrDet reports a loop whose determinant is 0 or changes its sign at a sample point.
var ErrDet = errors.New("bundle: the determinant vanishes or changes its sign along the loop")

// Winding returns the winding number of the loop A, sampled at the n angles 2 pi k/n, and the sign of its
// determinant. The determinant must keep one sign, so the loop stays in one of the two parts of GL(2, R). The winding
// number is the sum of the angle steps of the first column, each step taken in (-pi, pi], divided by 2 pi. It is
// correct when each true step is less than pi in size, which holds for n large enough.
func Winding(A Loop, n int) (w float64, sign int, err error) {
    col := func(t float64) Vec2 { M := A(t); return Vec2{M[0][0], M[1][0]} }
    d0 := Det(A(0))
    if d0 == 0 {
        return 0, 0, ErrDet
    }
    sum := 0.0
    prev := col(0)
    for k := 1; k <= n; k++ {
        t := 2 * math.Pi * float64(k) / float64(n)
        if Det(A(t))*d0 <= 0 {
            return 0, 0, ErrDet
        }
        c := col(t)
        sum += math.Atan2(prev[0]*c[1]-prev[1]*c[0], prev[0]*c[0]+prev[1]*c[1])
        prev = c
    }
    sign = 1
    if d0 < 0 {
        sign = -1
    }
    return sum / (2 * math.Pi), sign, nil
}

// TS2Clutching is the clutching map of TS^2 for the stereographic charts: the transition from North to South on the
// circle |u| = r, at the angle t. On the equator r = 1 it is the reflection I - 2 u u^T.
func TS2Clutching(r float64) Loop {
    return func(t float64) Mat2 { return InversionJacobian(Vec2{r * math.Cos(t), r * math.Sin(t)}) }
}

// Rotation returns the loop of rotations by the angle k t.
func Rotation(k float64) Loop {
    return func(t float64) Mat2 {
        c, s := math.Cos(k*t), math.Sin(k*t)
        return Mat2{{c, -s}, {s, c}}
    }
}
```

The test `TestWinding` finds $w = 2.000000000000$ with the determinant sign $-1$ for the transition function on the circles $r = 0.3$, $1$ and $2.5$, with $n = 100$. The method is correct when each true step of the angle is less than $\pi$. With $n = 3$ the true steps of $c_{TS^2}$ are $4\pi/3$, each read as $-2\pi/3$, and the output is $-1$. With $n = 5$ and $n = 8$ the output is $2$ again (@exr:vbd-compute).

## The tangent bundle of S^2 is not trivial

Now we prove @thm:vbd-ts2-nontrivial. Suppose that $X_1, X_2$ is a global frame of $TS^2$. On $S^2 \setminus \{ N \}$, write $X_j = \sum_i a_{ij} \, \partial/\partial u^i$ in the coordinates of $\varphi_N$. This gives a smooth map $a \colon S^2 \setminus \{ N \} \to \mathrm{GL}(2, \mathbb{R})$, with values in $\mathrm{GL}(2, \mathbb{R})$ since $X_1, X_2$ is a basis. In the same way the coordinates of $\varphi_S$ give a smooth map $b \colon S^2 \setminus \{ S \} \to \mathrm{GL}(2, \mathbb{R})$. On the overlap, the columns of $b$ are the columns of $a$ changed by $g_{SN}$, so $b = g_{SN} \, a$, and
$$ g_{SN}(p) = b(p) \, a(p)^{-1} , \qquad p \in S^2 \setminus \{ N, S \} . $$ {#eq:vbd-frame-split}
Now shrink the equator to the poles. For $0 \le s \le 1$ let
$$ A_s(\theta) = b\big( \varphi_S^{-1}((1 - s)\mathbf{u}) \big) \, a\big( \varphi_N^{-1}((1 - s)\mathbf{u}) \big)^{-1} , \qquad \mathbf{u} = (\cos\theta, \sin\theta) . $$
The point $\varphi_S^{-1}((1 - s)\mathbf{u})$ moves from the equator to $N$, where $b$ is defined, and $\varphi_N^{-1}((1 - s)\mathbf{u})$ moves to $S$, where $a$ is defined. So $A_s(\theta)$ is invertible and smooth in $(s, \theta)$. At $s = 0$ both points are the point $\mathbf{u}$ of the equator, and $A_0 = c_{TS^2}$ by @eq:vbd-frame-split. At $s = 1$ the loop $A_1(\theta) = b(N) \, a(S)^{-1}$ is constant. By @lem:vbd-winding-homotopy, $w(c_{TS^2}) = w(A_1) = 0$. This contradicts @prop:vbd-clutching-degree, so there is no global frame.

The same argument shows more. If a bundle over $S^2$ with trivializations over the two caps is trivial, its clutching function can be deformed to a constant loop, and its winding number is $0$. So $E_{R_m}$ is not trivial for $m \ne 0$. One can show that the isomorphism classes of oriented bundles of rank $2$ over $S^2$ correspond to the integers, through the winding number of a clutching function with positive determinant [@steenrod1951]. If we change the chart $\varphi_S$ by the reflection $(u^1, u^2) \mapsto (u^1, -u^2)$, the clutching function of $TS^2$ becomes a loop of rotations with the winding number $-2$ (@exr:vbd-clutching-ts2). The number $2$, up to the sign that the charts fix, is no accident: it is the Euler characteristic of $S^2$, which Chapter 10 meets again.

## Line bundles over the circle

The circle is two arcs glued at two places, and a line bundle over it is fixed by two signs. The next theorem says that there are only two line bundles over $S^1$.

::: theorem thm:vbd-line-bundles-circle (Line bundles over the circle)
Each smooth line bundle over $S^1$ is isomorphic to the cylinder $E_0$ or to the Möbius band $E_1$, and not to both.
:::

::: proof
Let $L$ be a line bundle over $S^1$. Each point has a neighbourhood over which $L$ is trivial. Fix $\eta = 0.1$. By compactness, for $m \ge 3$ large enough, $L$ is trivial over each open arc $I_j$ of the angles between $(2\pi(j - 1) - \eta)/m$ and $(2\pi j + \eta)/m$, for $j = 1, \dots, m$. Then $I_j$ meets only $I_{j-1}$ and $I_{j+1}$, with the indices taken modulo $m$, and each overlap $I_j \cap I_{j+1}$ is a short arc, which is connected. Fix local trivializations $\Phi_j$ over $I_j$.

The transition function $g_{j, j+1}$ is a continuous function on the connected arc $I_j \cap I_{j+1}$ with no zero, so it has a constant sign $\epsilon_j$. Let $\epsilon(L) = \epsilon_1 \cdots \epsilon_m$. Each other trivialization over $I_j$ has the form $\lambda_j \Phi_j$, where $\lambda_j$ has no zero on the arc $I_j$, so a constant sign. The new transition functions are $\lambda_j g_{j, j+1} / \lambda_{j+1}$. Each $\lambda_j$ enters the product twice, so $\epsilon(L)$ does not depend on the trivializations. An isomorphism $L \to L'$ carries trivializations of $L'$ to trivializations of $L$ with the same transition functions, so $\epsilon(L) = \epsilon(L')$.

Suppose that $\epsilon(L) = 1$. Change the sign of $\Phi_2$ if $\epsilon_1 = -1$, then of $\Phi_3$ if the new $\epsilon_2 = -1$, and so on up to $\Phi_m$. Then $\epsilon_1 = \dots = \epsilon_{m-1} = 1$, and $\epsilon_m = \epsilon(L) = 1$. Now all transition functions are positive. Let $\sigma_j = \Phi_j^{-1}(\cdot, 1)$ over $I_j$, and let $\psi_j$ be a smooth partition of unity on $S^1$ with $\operatorname{supp} \psi_j \subseteq I_j$, by @thm:pou-partition-exists. The section $s = \sum_j \psi_j \sigma_j$ is smooth. At a point $p \in I_l$, its value in the trivialization $\Phi_l$ is $\sum_j \psi_j(p) \, g_{lj}(p)$, a sum over the $j$ with $p \in I_j$. Each $g_{lj}(p)$ is positive and the $\psi_j(p)$ are not negative with the sum $1$, so this value is positive. So $s$ has no zero, and $L$ is trivial by @thm:vbd-frame-trivial.

For the Möbius band, take $\Phi_j$ from @eq:vbd-mobius-chart with the angles of $I_j$ in the interval above. On $I_j \cap I_{j+1}$ for $j < m$ both use the same angle, so $g_{j, j+1} = 1$. On $I_m \cap I_1$ the angle of $\Phi_1$ is the angle of $\Phi_m$ minus $2\pi$, and as in the proof of @prop:vbd-mobius, $g_{m, 1} = -1$. So $\epsilon(E_1) = -1$, while $\epsilon(E_0) = 1$, and the two bundles are not isomorphic.

Suppose that $\epsilon(L) = -1$. The bundle $\mathrm{Hom}(E_1, L)$ has the transition functions $g^L_{j, j+1} / g^{E_1}_{j, j+1}$, by @sec:vbd-constructions, with the signs $\epsilon_j(L) \, \epsilon_j(E_1)$. Their product is $(-1)(-1) = 1$, so $\mathrm{Hom}(E_1, L)$ is trivial, and it has a section $F$ with no zero. Then $F$ is a bundle homomorphism $E_1 \to L$ that is an isomorphism on each fibre, and an isomorphism by @lem:vbd-fibrewise-iso.
:::

So the sign product $\epsilon(L)$ is a complete invariant of line bundles over the circle. The tensor product of line bundles multiplies it, since the transition functions multiply. So $E_1 \otimes E_1 \cong E_0$ again, and the line bundles over $S^1$ form a group with two elements under $\otimes$. Chapter 9 meets this sign again, as the orientability of a bundle.

::: check chk:vbd-clutching
1. What is the winding number of the loop $\theta \mapsto \operatorname{diag}(e^{\cos\theta}, 1) \, R_3(\theta)$?
2. Find $\epsilon(L)$ for the line bundle over $S^1$ with the cover by three arcs and the transition signs $\epsilon_1 = -1$, $\epsilon_2 = -1$, $\epsilon_3 = 1$. Which bundle is it?
3. Show that $w(R_m R_l) = m + l$ for the rotation loops.
:::
