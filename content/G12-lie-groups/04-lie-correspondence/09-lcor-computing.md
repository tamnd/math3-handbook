---
title: Computing a lift
---

A computer has a path only at finitely many points. We lift it step by step, and each step must be small enough. The package is `examples/G12/lifting`.

## The lift of a path of rotations

A rotation by less than $180°$ has $\operatorname{tr} A > -1$. On the open set $U$ of these rotations let $\sigma(A) = (a, b, c, d)$ be the unit quaternion of @eq:lgp-section, with
$$ a = \tfrac12\sqrt{1 + \operatorname{tr} A} , \qquad (b, c, d) = \frac{1}{4a}(A_{32} - A_{23}, \; A_{13} - A_{31}, \; A_{21} - A_{12}) . $$ {#eq:lcor-section}
It is the one of the two quaternions over $A$ with positive real part.

::: algorithm alg:lcor-lift (Lift of a path of rotations)
Input: rotations $A_0 = I, A_1, \dots, A_m$ such that each $A_{k-1}^TA_k$ has the trace greater than $-1$. Output: unit quaternions $q_0, \dots, q_m$ with $\rho(q_k) = A_k$.

1. Set $q_0 = 1$.
2. For $k = 1, \dots, m$ compute $s = \sigma(A_{k-1}^TA_k)$ and set $q_k = q_{k-1}s$.
3. Return $q_0, \dots, q_m$.
:::

::: proposition prop:lcor-lift-correct (The algorithm gives the lift) {lean="none: the statement uses the covering map from SU(2) onto SO(3), which this library has not defined yet"}
Let $A \colon [0, 1] \to SO(3)$ be a continuous path with $A(0) = I$, and let $\tilde A$ be its lift to $SU(2)$ from $1$. Let $0 = t_0 < \dots < t_m = 1$ be such that $\operatorname{tr}(A(t_{k-1})^TA(t)) > -1$ for $t_{k-1} \le t \le t_k$ and each $k$. Then @alg:lcor-lift with $A_k = A(t_k)$ gives $q_k = \tilde A(t_k)$. For each path there is such a subdivision.
:::

::: proof
Suppose that $q_{k-1} = \tilde A(t_{k-1})$. On $[t_{k-1}, t_k]$ the path $q_{k-1}\sigma(A(t_{k-1})^TA(t))$ is continuous, it starts at $q_{k-1}$, and $\rho$ maps it to $A(t_{k-1})A(t_{k-1})^TA(t) = A(t)$. So it is $\tilde A$ there, because lifts are unique (@prop:covr-unique-lift). The function $(s, t) \mapsto \operatorname{tr}(A(s)^TA(t))$ is uniformly continuous and is $3$ for $s = t$. So all sufficiently small steps are allowed.
:::

```go file=examples/G12/lifting/lifting.go region=lift
// Section returns the unit quaternion with positive real part over a rotation by less than 180 degrees.
func Section(m Mat3) (Quat, error) {
    t := 1 + m[0][0] + m[1][1] + m[2][2]
    if t < 1e-12 {
        return Quat{}, errStep
    }
    a := math.Sqrt(t) / 2
    return Quat{a, (m[2][1] - m[1][2]) / (4 * a), (m[0][2] - m[2][0]) / (4 * a), (m[1][0] - m[0][1]) / (4 * a)}, nil
}

// Lift returns the lift of a path of rotations that starts at the identity.
func Lift(path []Mat3) ([]Quat, error) {
    q := []Quat{{1, 0, 0, 0}}
    for k := 1; k < len(path); k++ {
        s, err := Section(TransposeMul(path[k-1], path[k]))
        if err != nil {
            return nil, err
        }
        q = append(q, QuatMul(q[k-1], s))
    }
    return q, nil
}
```

::: example ex:lcor-lift-turns (One turn and two turns)
Take the turns about the axis $\mathbf{e}_3$ in steps of $30°$. Each step gives $s = \cos 15° + \sin 15° \, k \approx 0.9659 + 0.2588k$. From $0°$ to $360°$ there are $12$ steps, and $q_{12} = s^{12} = \cos 180° + \sin 180° \, k = -1$. So the lift is a path from $1$ to $-1$. From $0°$ to $720°$ there are $24$ steps, and $q_{24} = 1$: the lift is closed.
:::

::: pitfall pit:lcor-coarse (Steps that are too long)
The algorithm cannot see a step that is too long. Take one turn in two steps of $180°$: then $\operatorname{tr} = -1$ and $\sigma$ is not defined. Take a turn by $450°$ in one step: the algorithm sees a turn by $90°$ and gives $\cos 45° + \sin 45° \, k$. The lift ends at $\cos 225° + \sin 225° \, k$, which is the negative.
:::

## The winding number in $SL(2, \mathbb{R})$

Let $g = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in SL(2, \mathbb{R})$ and let $g = R(\theta)P$ with $P$ symmetric and positive definite. For $P = \begin{pmatrix} x & y \\ y & z \end{pmatrix}$ a multiplication gives
$$ a + d = (x + z)\cos\theta , \qquad c - b = (x + z)\sin\theta . $$ {#eq:lcor-polar-angle}
Since $x + z > 0$, the angle $\theta$ of the polar factor is the angle of the vector $(a + d, c - b)$, which is never $0$. A closed path $\gamma$ in $SL(2, \mathbb{R})$ then gives a closed path in the plane without the origin. Let $w(\gamma)$ be the [[winding-number|winding number]] of this path around the origin.

By @thm:gsub-polar and @cor:gsub-components, $[\gamma] \mapsto w(\gamma)$ is the isomorphism $\pi_1(SL(2, \mathbb{R})) \cong \mathbb{Z}$ that takes the path of the turns from $0$ to $2\pi$ to $1$. So two closed paths at $I$ can be deformed into each other in $SL(2, \mathbb{R})$ exactly if they have the same winding number. By @prop:lcor-pi1-abelian
$$ w(t \mapsto \gamma(t)\delta(t)) = w(\gamma) + w(\delta) . $$ {#eq:lcor-winding-sum}

::: algorithm alg:lcor-winding (Winding number of a closed path)
Input: matrices $g_0, g_1, \dots, g_m = g_0$ in $SL(2, \mathbb{R})$, such that the angle $\theta$ changes by less than $\pi$ from each one to the next. Output: the winding number.

1. For each $k$ compute $z_k = (a + d) + i(c - b)$ from the entries of $g_k$.
2. Let $\delta_k$ be the argument of $z_k\bar z_{k-1}$ in $(-\pi, \pi)$.
3. Return $(\delta_1 + \dots + \delta_m)/(2\pi)$.
:::

```go file=examples/G12/lifting/lifting.go region=winding
// Winding returns the winding number of a closed path in SL(2, R).
func Winding(path []Mat2) (int, error) {
    sum, prev := 0.0, complex(0, 0)
    for k, g := range path {
        z := complex(g.A+g.D, g.C-g.B)
        if k > 0 {
            sum += cmplx.Phase(z * cmplx.Conj(prev))
        }
        prev = z
    }
    w := sum / (2 * math.Pi)
    if math.Abs(w-math.Round(w)) > 1e-6 {
        return 0, errors.New("lifting: the path is not closed")
    }
    return int(math.Round(w)), nil
}
```

::: example ex:lcor-winding (A path with two factors)
Let $D = \operatorname{diag}(3, \frac13)$ and $\gamma(t) = R(4\pi t) \, D R(-2\pi t)D^{-1}$ for $0 \le t \le 1$. The second factor can be deformed to $R(-2\pi t)$, if we move $D$ to $I$ through $\operatorname{diag}(s, 1/s)$. So @eq:lcor-winding-sum gives $w(\gamma) = 2 - 1 = 1$. @fig:lcor-winding shows the path. The algorithm with $24$ steps gives $1$ too.
:::

::: figure fig:lcor-winding {fig=g12-lcor-winding width=1.0}
(a) The points $\frac12(a + d, c - b)$ for the closed path of @ex:lcor-winding. They stay outside the open unit disc, because $(a + d)^2 + (c - b)^2 = (a - d)^2 + (b + c)^2 + 4$. (b) The angle $\theta$ along the path, lifted to $\mathbb{R}$. It goes from $0$ to $2\pi$, so the winding number is $1$, although the angle first decreases.
:::

::: check chk:lcor-computing
1. A path of rotations goes from $0°$ to $1080°$ about one axis. Where does its lift end?
2. Find the angle $\theta$ of the polar factor of $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$.
3. Let $\gamma$ be a closed path in $SL(2, \mathbb{R})$ that consists of symmetric positive definite matrices. What is its winding number?
:::
