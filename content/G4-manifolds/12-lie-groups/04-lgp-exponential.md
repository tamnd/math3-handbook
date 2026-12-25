---
title: The exponential map
---

On $\mathrm{GL}_n(\mathbb{R})$ the left-invariant field of $A$ is $A^L(g) = gA$. Its integral curve through $I$ solves $\gamma' = \gamma A$ with $\gamma(0) = I$, and the [[matrix-exponential|matrix exponential]] of @def:matrix-exponential gives the solution $\gamma(t) = e^{tA}$, defined for all $t$. It satisfies $e^{(s + t)A} = e^{sA} e^{tA}$, so it is a homomorphism from $(\mathbb{R}, +)$ into the group. On the affine group, the integral curve of $E_1 + E_2$ through $(1, 0)$ is $(e^t, e^t - 1)$ (@fig:lgp-left-invariant), and @eq:lgp-affine gives $(e^s, e^s - 1)(e^t, e^t - 1) = (e^{s + t}, e^{s + t} - 1)$. This section shows that each left-invariant field behaves in this way.

::: definition def:lgp-one-parameter-subgroup (One-parameter subgroup)
A **one-parameter subgroup** of a Lie group $G$ is a smooth map $\gamma \colon \mathbb{R} \to G$ that is a homomorphism, $\gamma(s + t) = \gamma(s) \gamma(t)$.
:::

::: lean def:lgp-one-parameter-subgroup
:::

The name is traditional: the subgroup is the map, not its image. On $S^1$ the maps $t \mapsto e^{ict}$ are one-parameter subgroups, and on $T^2$ the maps $t \mapsto (e^{iat}, e^{ibt})$. For an irrational $b/a$ the image of the second is dense in $T^2$ (@prop:sie-dense-line).

::: theorem thm:lgp-exponential (One-parameter subgroups) {lean="none: the statement uses maximal integral curves, which this library has not defined yet"}
Let $G$ be a Lie group, let $v \in \mathfrak{g}$, and let $\gamma_v$ be the maximal integral curve of $v^L$ with $\gamma_v(0) = e$.

1. The field $v^L$ is complete, and its flow is $\theta_t(g) = g \gamma_v(t)$, the right translation by $\gamma_v(t)$.
2. The curve $\gamma_v$ is a one-parameter subgroup with $\gamma_v'(0) = v$. Each one-parameter subgroup $\gamma$ equals $\gamma_v$ for $v = \gamma'(0)$.
:::

::: proof
1. By @thm:vff-integral-curves, $\gamma_v$ is defined on an interval $(-\varepsilon, \varepsilon)$. For $g \in G$ the curve $t \mapsto g \gamma_v(t) = L_g(\gamma_v(t))$ has the velocity $d(L_g) \, v^L(\gamma_v(t)) = v^L(g \gamma_v(t))$, since $v^L$ is left-invariant. So it is an integral curve of $v^L$ through $g$, defined on the same interval for every $g$. Suppose that the maximal integral curve $c$ through some $g$ is defined only up to a time $b < \infty$. Take $t_0 \in (b - \varepsilon, b)$. Then $t \mapsto c(t_0) \gamma_v(t - t_0)$ is an integral curve through $c(t_0)$ at the time $t_0$ that lives up to $t_0 + \varepsilon > b$, which contradicts maximality. The same works for negative times. So $v^L$ is complete, and its integral curve through $g$ is $g \gamma_v(t)$.
2. Fix $s$. The curves $t \mapsto \gamma_v(s + t)$ and $t \mapsto \gamma_v(s) \gamma_v(t)$ are both integral curves of $v^L$ through $\gamma_v(s)$, the first by a shift of time and the second by 1. By uniqueness, $\gamma_v(s + t) = \gamma_v(s) \gamma_v(t)$. Conversely, let $\gamma$ be a one-parameter subgroup with $\gamma'(0) = v$. Differentiate $\gamma(t + s) = L_{\gamma(t)} \gamma(s)$ in $s$ at $s = 0$: $\gamma'(t) = d(L_{\gamma(t)})_e \, v = v^L(\gamma(t))$. So $\gamma$ is an integral curve of $v^L$ through $e$, and $\gamma = \gamma_v$.
:::

The flow of a left-invariant field is a right translation. This is no accident: right translations commute with left translations, and the left translations are the maps that the field does not see.

::: definition def:lgp-exponential (Exponential map) {lean="none: Mathlib has no exponential map of a Lie group"}
The **exponential map of a Lie group** $G$ is the map $\exp \colon \mathfrak{g} \to G$, $\exp(v) = \gamma_v(1)$.
:::

For $s \in \mathbb{R}$ the curve $t \mapsto \gamma_v(st)$ is a one-parameter subgroup with velocity $sv$ at $0$. So $\gamma_{sv}(t) = \gamma_v(st)$ by the theorem, and $\exp(tv) = \gamma_v(t)$: the one-parameter subgroups are the curves $t \mapsto \exp(tv)$.

::: proposition prop:lgp-exp-local (Properties of the exponential map) {lean="none: the statement uses the exponential map of a Lie group, which this library has not defined yet"}
1. The map $\exp$ is smooth, and $d\exp_0 \colon \mathfrak{g} \to T_eG$ is the identity. So $\exp$ maps a neighbourhood of $0$ in $\mathfrak{g}$ diffeomorphically onto a neighbourhood of $e$.
2. If $H$ is a matrix Lie group and $A \in \mathfrak{h}$, then $\exp(A) = e^A$. In particular $e^{tA} \in H$ for all $t$.
:::

::: proof
1. On $G \times \mathfrak{g}$ let $\Xi(g, v) = \big( v^L(g), 0 \big)$. It is smooth, since $v^L(g) = dm\big( (g, 0), (e, v) \big)$ depends smoothly on $(g, v)$. By @thm:lgp-exponential its integral curves are $t \mapsto (g \gamma_v(t), v)$, defined for all $t$. By @thm:vff-fundamental-flows its flow $\Theta$ is smooth, so $\exp(v) = \mathrm{pr}_1 \Theta_1(e, v)$ is smooth. Next, $d\exp_0(v) = \frac{d}{dt}\big|_{t = 0} \exp(tv) = \gamma_v'(0) = v$. The inverse function theorem (@thm:tgt-inverse-function) gives the rest.
2. The left-invariant field of $A$ on $H$ is $\iota$-related to $A^L$ on $\mathrm{GL}_n(\mathbb{R})$ (proof of @prop:lgp-commutator). So its integral curve through $I$ is an integral curve of $A^L$ in $\mathrm{GL}_n(\mathbb{R})$ through $I$, which is $e^{tA}$.
:::

We write $\log$ for the inverse of $\exp$ near $e$, defined on a neighbourhood of $e$. By part 1 it is smooth with $d\log_e$ the identity, so in a matrix group $\log(g) = (g - I) + O(\lVert g - I \rVert^2)$.

## Rotations

In $SO(3)$ the exponential map has a closed form.

::: proposition prop:lgp-rodrigues (Rodrigues' formula) {lean="none: this library has not stated it yet"}
For a unit vector $\mathbf{n}$ and $t \in \mathbb{R}$, with $K = \hat{\mathbf{n}}$,
$$ \exp(tK) = e^{tK} = I + \sin t \, K + (1 - \cos t) \, K^2 = R(\mathbf{n}, t) . $$ {#eq:lgp-rodrigues}
So $\exp \colon \mathfrak{so}(3) \to SO(3)$ is onto, and the one-parameter subgroups of $SO(3)$ are the rotations $t \mapsto R(\mathbf{n}, ct)$ about a fixed axis at a constant speed $c$.
:::

::: proof
For $\mathbf{x} \in \mathbb{R}^3$, $K^2 \mathbf{x} = \mathbf{n} \times (\mathbf{n} \times \mathbf{x}) = (\mathbf{n} \cdot \mathbf{x}) \mathbf{n} - \mathbf{x}$. So $K^2 = \mathbf{n}\mathbf{n}^{\mathsf{T}} - I$, and $K^3 = K\mathbf{n}\mathbf{n}^{\mathsf{T}} - K = -K$, since $K\mathbf{n} = \mathbf{0}$. Then $K^{2m+1} = (-1)^m K$ and $K^{2m+2} = (-1)^m K^2$, and the series of @def:matrix-exponential splits:
$$ e^{tK} = I + \Big( t - \frac{t^3}{3!} + \frac{t^5}{5!} - \cdots \Big) K + \Big( \frac{t^2}{2!} - \frac{t^4}{4!} + \cdots \Big) K^2 = I + \sin t \, K + (1 - \cos t) \, K^2 . $$
This is $R(\mathbf{n}, t)$ of @eq:smf-rodrigues, the rotation by $t$ about $\mathbf{n}$. Each rotation is some $R(\mathbf{n}, \theta)$ by @lem:smf-axis, so $\exp$ is onto. Each element of $\mathfrak{so}(3)$ is $cK$ for a unit $\mathbf{n}$, and $\exp(t cK) = R(\mathbf{n}, ct)$.
:::

Chapter 1 met this formula as @eq:smf-rodrigues, a rotation with a given axis and angle. Now it is the exponential of the skew matrix $\theta \hat{\mathbf{n}}$, so each rotation lies on a one-parameter subgroup. The formula is **Rodrigues' formula** [@rodrigues1840]. In the ball of @prop:smf-so3-ball the point $\mathbf{v}$ stands for $R(\mathbf{v}/\lVert \mathbf{v} \rVert, \lVert \mathbf{v} \rVert) = \exp(\hat{\mathbf{v}})$, so the ball is the image of $\exp$ on the vectors of length at most $\pi$. A one-parameter subgroup runs along a diameter, leaves the ball at a boundary point and comes back at the opposite point, which stands for the same rotation (@fig:lgp-exponential).

::: figure fig:lgp-exponential {fig=g4-lgp-exponential width=1.0}
One-parameter subgroups of $SO(3)$ in the ball of radius $\pi$ of @prop:smf-so3-ball. (a) Three subgroups $t \mapsto \exp(t\hat{\mathbf{n}})$, each a diameter through the centre $I$, run from $t = -\pi$ to $t = \pi$. (b) The subgroup $R(\mathbf{n}, t)$ for $t \in [0, 2\pi]$, which reaches the boundary at $t = \pi$, jumps to the opposite point, the same rotation, and returns to the centre.
:::

The exponential map is onto for every compact connected Lie group, a theorem that needs a Riemannian metric on the group and is beyond this chapter [@hall2015]. For the torus $T^n$ it is the map $(t_1, \dots, t_n) \mapsto (e^{it_1}, \dots, e^{it_n})$, which is onto, and a homomorphism since $T^n$ is abelian.

## A group where exp is not onto

For noncompact groups $\exp$ can miss elements, even in a connected group.

::: proposition prop:lgp-sl2-not-onto (The exponential map of SL(2, R) is not onto) {lean="none: this library has not stated it yet"}
For each $X \in \mathfrak{sl}(2, \mathbb{R})$, $\operatorname{tr} e^X \ge -2$, with equality only if $e^X = -I$. So the matrix
$$ g = \begin{pmatrix} -2 & 0 \\ 0 & -1/2 \end{pmatrix} \in SL(2, \mathbb{R}) $$
is not $\exp(X)$ for any $X \in \mathfrak{sl}(2, \mathbb{R})$.
:::

::: proof
A $2 \times 2$ matrix with trace $0$ satisfies $X^2 = -\det(X) I$ by the Cayley-Hamilton theorem. Let $\delta = -\det X$, so $X^2 = \delta I$, and sum the series in three cases. If $\delta = \mu^2 > 0$, the even and odd powers give $e^X = \cosh\mu \, I + \frac{\sinh\mu}{\mu} X$, of trace $2\cosh\mu \ge 2$. If $\delta = 0$, then $e^X = I + X$, of trace $2$. If $\delta = -\omega^2 < 0$, then $e^X = \cos\omega \, I + \frac{\sin\omega}{\omega} X$, of trace $2\cos\omega \ge -2$. Equality needs $\cos\omega = -1$, so $\sin\omega = 0$ and $e^X = -I$. The matrix $g$ has the trace $-5/2 < -2$.
:::

The group $SL(2, \mathbb{R})$ is connected, so by @lem:lgp-generated the image of $\exp$ still generates it. Here $g = (-I) \operatorname{diag}(2, 1/2) = \exp(\pi F') \exp\big( (\ln 2) H \big)$ with $F' = E - F$ and $H$ of @eq:lgp-sl2-brackets, a product of two exponentials. @fig:lgp-sl2 shows the gap.

::: figure fig:lgp-sl2 {fig=g4-lgp-sl2 width=1.0}
The image of $\exp$ in $SL(2, \mathbb{R})$. (a) The trace of $e^X$ against $\delta = -\det X$ for $X \in \mathfrak{sl}(2, \mathbb{R})$: $2\cos\sqrt{-\delta}$ for $\delta < 0$ and $2\cosh\sqrt{\delta}$ for $\delta > 0$. The curve never goes below $-2$, and the band of traces below $-2$ is missed. (b) The diagonal matrices $\operatorname{diag}(x, 1/x)$ of $SL(2, \mathbb{R})$, a hyperbola in the plane of $(x, 1/x)$. The branch $x > 0$ is $\exp$ of the diagonal matrices of trace $0$. On the branch $x < 0$ only the point $-I$ is an exponential, and $g$ is marked.
:::

## Computing the exponential

A1 computed $e^A$ by scaling and squaring (@alg:expm). The package `examples/G4/liegroup` uses the same method to test the formulas of this section in floating point.

::: algorithm alg:lgp-exp (The exponential of a matrix in a Lie algebra)
Input: a square matrix $A$, for example in $\mathfrak{so}(3)$ or $\mathfrak{sl}(2, \mathbb{R})$.

1. Choose the least $s \ge 0$ for which $B = A/2^s$ has the row-sum norm at most $\frac{1}{2}$.
2. Sum the Taylor series of $e^B$ to the term $B^{18}/18!$.
3. Square the result $s$ times.

Output: $e^A$, with a relative error near the rounding error of the squarings.
:::

```go file=examples/G4/liegroup/liegroup.go region=exp
// Exp returns e^A by scaling and squaring: it halves A until its norm is at most 1/2, sums the Taylor series
// of the small matrix to 18 terms, and squares the result as many times as it halved.
func Exp(a Mat) Mat {
    n := len(a)
    s := 0
    for nm := Norm(a); nm > 0.5; nm /= 2 {
        s++
    }
    b := Comb(math.Ldexp(1, -s), a, 0, a)
    sum, term := Identity(n), Identity(n)
    for k := 1; k <= 18; k++ {
        term = Comb(1/float64(k), Mul(term, b), 0, b)
        sum = Comb(1, sum, 1, term)
    }
    for i := 0; i < s; i++ {
        sum = Mul(sum, sum)
    }
    return sum
}
```

The tests compare `Exp` of $\hat{\mathbf{w}}$ with @eq:lgp-rodrigues for $200$ random $\mathbf{w}$ with entries in $[-6, 6]$, and find agreement to $10^{-11}$. They check that the results are orthogonal with determinant $1$, so that $\exp$ maps $\mathfrak{so}(3)$ into $SO(3)$. For $500$ random $X \in \mathfrak{sl}(2, \mathbb{R})$ they confirm that no $e^X$ has a trace of at most $-2$ unless it is $-I$, as @prop:lgp-sl2-not-onto says. They also check $e^{A + B} = e^A e^B$ for two commuting matrices, and its failure for $E$ and $F$, which do not commute.

::: check chk:lgp-exponential
1. Compute $\exp$ of $\begin{pmatrix} t & 0 \\ 0 & -t \end{pmatrix}$ and of $\begin{pmatrix} 0 & t \\ 0 & 0 \end{pmatrix}$ in $SL(2, \mathbb{R})$.
2. Find the one-parameter subgroup of the affine group with velocity $v_2 = \partial/\partial b$ at $(1, 0)$.
3. Is $\begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix} \in SL(2, \mathbb{R})$ an exponential? Use the proof of @prop:lgp-sl2-not-onto.
:::
