---
title: Action-angle variables
---

We have angles on each torus and actions across the tori. We shift the angles on each torus so that both together become canonical coordinates [@arnold1989, §50].

## The theorem

::: theorem thm:larn-action-angle (Action-angle variables) {lean="none: the proof needs a smooth family of invariant tori and closed forms on it, which Mathlib does not have"}
Let $F_1, \dots, F_n$ be integrals in involution of $H$ on $(N, \omega)$, and let $\mathcal{T}$ be a compact regular component of $M_{f^0}$. There are an open set $W \supseteq \mathcal{T}$, an open set $D \subseteq \mathbb{R}^n$ and a diffeomorphism $(\varphi, I) \colon W \to T^n \times D$ such that
$$ \omega = \sum_{j = 1}^nd\varphi_j \wedge dI_j , $$ {#eq:larn-canonical}
$I$ is a function of $F$, and $H$ is a function $E(I)$ of $I$. If $\omega = -d\lambda$ on $N$, one can take for $I_j$ the actions @eq:larn-action-integral. In these coordinates Hamilton's equations are
$$ I_j' = 0 , \qquad \varphi_j' = \nu_j(I) = \frac{\partial E}{\partial I_j}(I) , $$ {#eq:larn-equations}
with the solutions $I = \text{const}$, $\varphi(t) = \varphi(0) + t\nu(I)$.
:::

::: proof
Let $\Psi \colon T^n \times B \to W$ be the family of @lem:larn-neighbor-tori, with angles that we write $\tilde\varphi$.

*A primitive near the torus.* The form $\Psi^*\omega$ is closed, and it vanishes on $T^n \times \{f^0\}$ by @prop:larn-lagrangian. The identity of $T^n \times B$ is homotopic to the map $(\tilde\varphi, f) \mapsto (\tilde\varphi, f^0)$, since $B$ is a ball. By @thm:drc-homotopy-invariance the class of $\Psi^*\omega$ is the class of its pullback under this map, which is $0$. So $\omega = -d\lambda$ on $W$ for some $\lambda$. On $T^*Q$ we take $\lambda = \sum p_i\,dq^i$.

*The coordinates $(\tilde\varphi, I)$.* By @lem:larn-actions-independent the map $f \mapsto I(f)$ is a local diffeomorphism. After we make $B$ smaller it is a diffeomorphism onto an open set $D$, and we can choose $B$ such that $D$ is a ball. So $(\tilde\varphi, I)$ are coordinates on $W$. By the same lemma the field $\partial_{\tilde\varphi_j}$ in these coordinates is the Hamiltonian field of $I_j$. So $\omega(\partial_{\tilde\varphi_j}, w) = dI_j(w)$ for all $w$, and
$$ \omega = \sum_jd\tilde\varphi_j \wedge dI_j + \beta , \qquad \beta = \sum_{i < j}\beta_{ij}\,dI_i \wedge dI_j . $$ {#eq:larn-before-shift}

*The shift.* Since $d\omega = 0$, we have $d\beta = 0$. The part of $d\beta$ with $d\tilde\varphi_k \wedge dI_i \wedge dI_j$ is $\partial\beta_{ij}/\partial\tilde\varphi_k$. So $\beta$ depends only on $I$, and it is a closed form on the ball $D$. By @thm:drc-poincare-lemma, $\beta = d\alpha$ with $\alpha = \sum_js_j(I)\,dI_j$. Put $\varphi_j = \tilde\varphi_j + s_j(I)$. Then
$$ \sum_jd\varphi_j \wedge dI_j = \sum_jd\tilde\varphi_j \wedge dI_j + d\alpha = \omega . $$
On each torus the angles are only shifted by constants, so $(\varphi, I)$ is again a diffeomorphism onto $T^n \times D$.

*The equations.* $H$ is constant on each torus: $dH = \omega(X_H, \cdot)$ vanishes on its tangent vectors by claim 4 of @prop:larn-commuting and @prop:larn-lagrangian. So $H = E(I)$, and @eq:larn-equations are Hamilton's equations in canonical coordinates, with $\varphi$ as position and $I$ as momentum.
:::

::: definition def:larn-action-angle (Action-angle variables) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Coordinates $(\varphi, I)$ as in @thm:larn-action-angle, with angles $\varphi_j$ modulo $2\pi$, are **action-angle variables** near $\mathcal{T}$. The $I_j$ are the **action variables** and the $\varphi_j$ are the **angle variables**.
:::

The new angles agree with the angles of @thm:larn-liouville-arnold on each torus, up to a constant. So the frequencies in @eq:larn-equations are the old ones, now as functions of $I$. Two motions on nearby tori have a distance that grows at most linearly in $t$, since $\varphi(t) = \varphi(0) + t\nu(I)$. Exponential growth, as in @fig:lagm-chaos, does not occur inside $W$.

How unique are they? Let $(\varphi', I')$ be other action-angle variables on $W$ whose tori $I' = \text{const}$ are the same. Then $I'$ is a function of $I$, and the flow of $I'_j$ moves $\varphi$ by $s\,\partial I'_j/\partial I_k$. At $s = 2\pi$ it is the identity, so all $\partial I'_j/\partial I_k$ are integers. By continuity they are constant for connected $D$. So $I' = CI + \text{const}$ with an integer matrix $C$. By symmetry $C^{-1}$ is an integer matrix too, and $C \in \mathrm{GL}_n(\mathbb{Z})$.

::: example ex:larn-oscillator-variables (The oscillator)
Let $n = 1$ and $H = \frac12(p^2 + \nu^2q^2)$ with $\nu > 0$. The level $H = E$ is an ellipse with the half axes $\sqrt{2E}/\nu$ and $\sqrt{2E}$. Its area is $2\pi E/\nu$, so
$$ I = \frac E\nu , \qquad E(I) = \nu I , \qquad q = \sqrt{\frac{2I}\nu}\sin\varphi , \quad p = \sqrt{2I\nu}\cos\varphi . $$ {#eq:larn-oscillator}
By @ex:cano-polar and the canonical map $(q, p) \mapsto (q/\sqrt\nu, \sqrt\nu\,p)$ we have $dq \wedge dp = d\varphi \wedge dI$. The frequency $dE/dI = \nu$ does not depend on $I$. The function $I$ is smooth at the origin, but $\varphi$ is not defined there. The origin is not a regular point.
:::

## A generating function

Classical books find the angles from a function $S$. This is the method of Chapter 9 (@def:hjac-generating-function and @prop:hjac-separation).

::: proposition prop:larn-generating (The angles from $S$) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $N = T^*Q$, and let $x \in W$ be a point near which $(q, I) = (q^1, \dots, q^n, I_1, \dots, I_n)$ are coordinates of $N$. Near $x$ there is a smooth function $S(q, I)$ with
$$ p_i = \frac{\partial S}{\partial q^i} , \qquad \varphi_j = \frac{\partial S}{\partial I_j} . $$ {#eq:larn-generating}
For fixed $I$, the differences of $S$ are the integrals $\int p\,dq$ along curves on the torus.
:::

::: proof
Near $x$ the angles have smooth values in $\mathbb{R}$. By @eq:larn-canonical, $d\bigl( \sum p_i\,dq^i + \sum\varphi_j\,dI_j \bigr) = -\omega + \omega = 0$. So this form is $dS$ near $x$. We read off the partial derivatives in the coordinates $(q, I)$. For $dI = 0$ we get $dS = \sum p_i\,dq^i$.
:::

Along the whole curve $\gamma_j$ the function $S$ grows by $2\pi I_j$, by @eq:larn-action-integral. So $S$ has many values on the torus. Its derivatives $\varphi_j$ grow by $2\pi$, as they should.

::: pitfall pit:larn-folds (The positions are not coordinates on the whole torus)
A torus has folds over $Q$: the points where the projection to $Q$ is not a local diffeomorphism. For $n = 1$ they are the turning points. There $q$ is not a coordinate on the torus. The function $S(q)$ has two branches that meet there, and $\partial^2S/\partial q^2$ is not bounded. So a proof of @thm:larn-action-angle that uses only $S$ has a gap at the folds. The proof above does not use $q$.
:::

## The period of one degree of freedom

::: corollary cor:larn-period (Period and action) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $n = 1$, and let the regular component of $H = E$ be a closed curve for each $E$ in an open interval, in a smooth family. Let $I(E)$ be its action, with $\gamma$ oriented along the motion. Then the period is
$$ T(E) = 2\pi\,\frac{dI}{dE}(E) . $$ {#eq:larn-period}
:::

You prove this in @exr:larn-period. In particular $dI/dE > 0$ here, so $E(I)$ has the derivative $\nu = 2\pi/T \ne 0$. For the oscillator $I = E/\nu$ gives $T = 2\pi/\nu$. For curves around a minimum of $H$ the same relation holds for the area: $T$ is the rate at which the enclosed area grows with the energy.

@fig:larn-action-angle shows the action-angle variables of the pendulum. Lines of constant $\varphi$ divide each period into equal times.

::: figure fig:larn-action-angle {fig=c8-larn-action-angle width=0.95}
The pendulum inside its separatrix. (a) Five levels with equal steps of $I$, and twelve curves $\varphi = \text{const}$. All cells of a ring have the same area. (b) The same curves in the plane of $\varphi$ and $I$. The motion follows the horizontal lines, more slowly for larger $I$. The dashed line is the separatrix, $I = 8/\pi$.
:::

## The action on a computer

For $H = p^2/(2m) + U(q)$ with turning points $a < b$ the action is $\frac1\pi\int_a^b\sqrt{2m(E - U)}\,dq$. The integrand has infinite slope at the ends. The substitution in step 3 removes this.

::: algorithm alg:larn-action (Action of a level curve)
1. input: $m > 0$, $U$, $E$, the turning points $a < b$ with $U(a) = U(b) = E$, $U < E$ between them, $U'(a) \ne 0$, $U'(b) \ne 0$, and a number $n \ge 1$ of nodes
2. put $J = 0$
3. for $j = 0, \dots, n - 1$: put $s = (j + \frac12)\pi/n$ and $q = \frac{a + b}2 - \frac{b - a}2\cos s$
4. in the same step compute $p = \sqrt{2m\max(0, E - U(q))}$, and add $p\,\frac{b - a}2\sin s$ to $J$
5. return $J/n$
:::

```go file=examples/C8/actionangle/actionangle.go region=action
c, d := (a+b)/2, (b-a)/2
sum := 0.0
for j := 0; j < n; j++ {
    s := (float64(j) + 0.5) * math.Pi / float64(n)
    q := c - d*math.Cos(s)
    p := math.Sqrt(math.Max(0, 2*m*(e-u(q))))
    sum += p * d * math.Sin(s)
}
return sum / float64(n)
```

The integrand in $s$ extends to a smooth function of period $2\pi$. This is why the midpoint rule is so good here. The maximum with $0$ protects against a negative number from rounding errors in $a$ and $b$. If $U'(a) = 0$, as on a separatrix, the turning point is not reached in finite time. The integral still exists, but the rule converges more slowly.

::: algorithm alg:larn-frequency (Period from the action)
1. input: a function $E \mapsto I(E)$ for one family of closed curves, an energy $E$, and a step $h > 0$ such that $E - h$ and $E + h$ belong to the family
2. compute $I_+ = I(E + h)$ and $I_- = I(E - h)$
3. return $T = 2\pi(I_+ - I_-)/(2h)$
:::

```go file=examples/C8/actionangle/actionangle.go region=frequency
return 2 * math.Pi * (action(e+h) - action(e-h)) / (2 * h)
```

The error is about $\frac{2\pi}6h^2I'''(E)$, plus rounding errors of the size $10^{-16}/h$. For a period we need no motion and no clock, only two areas. Near a separatrix $I'''$ is large, and $h$ must be small against the distance from it.

::: check chk:larn-angles
1. Let $n = 1$ and $E(I) = I + I^2$ for $I > 0$. Find the period as a function of $E$.
2. For $E(I) = \nu_1I_1 + \nu_2I_2$ use the new angles $\varphi' = (\varphi_1 + \varphi_2, \varphi_2)$. Find $I'$ and $E(I')$.
3. A particle of mass $m$ moves freely between two walls at the distance $\ell$. Find $I(E)$ from the area, and check @eq:larn-period.
:::
