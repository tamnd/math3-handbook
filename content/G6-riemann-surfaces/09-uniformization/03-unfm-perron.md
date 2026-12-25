---
title: Perron's method
---

A Poisson modification raises a subharmonic function and makes it harmonic on one disc. Perron's idea is to take the upper envelope of a whole family that allows this step in every disc. The envelope cannot be raised any more, and it is harmonic.

## The theorem

::: definition def:unfm-perron-family (Perron family)
Let $W$ be a connected open subset of a Riemann surface. A **Perron family on a Riemann surface** is a nonempty set $\mathcal{F}$ of subharmonic functions on $W$ such that

1. if $u, v \in \mathcal{F}$, then $\max(u, v) \in \mathcal{F}$;
2. if $u \in \mathcal{F}$ and $B \subset W$ is a closed coordinate disc, then $u_B \in \mathcal{F}$.

Its *envelope* is the function $\sup \mathcal{F}$ with the value $\sup_{u \in \mathcal{F}} u(x) \in (- \infty, \infty]$ at $x$.
:::

::: lean def:unfm-perron-family
:::

::: theorem thm:unfm-perron (Perron's method) {lean="none: the proof needs the Poisson modification and the principle of Harnack, which Mathlib does not have"}
Let $\mathcal{F}$ be a Perron family on $W$. Then the envelope $\sup \mathcal{F}$ is harmonic on $W$, or it is $\infty$ at each point of $W$.
:::

::: proof
Let $s = \sup \mathcal{F}$, let $B \subset W$ be a closed coordinate disc, and let $x_0 \in \operatorname{int} B$. Choose $v_n \in \mathcal{F}$ with $v_n(x_0) \to s(x_0)$, and put
$$ w_n = \big( \max(v_1, \dots, v_n) \big)_B . $$
By @prop:unfm-poisson-modification, $w_n \in \mathcal{F}$, $v_n \leq w_n \leq s$ and $w_1 \leq w_2 \leq \cdots$, and $w_n$ is harmonic on $\operatorname{int} B$. By Harnack's principle (@thm:harm-harnack-principle), $w = \lim w_n$ is harmonic on $\operatorname{int} B$, or it is $\infty$ there. We have $w \leq s$ and $w(x_0) = s(x_0)$.

If $s(x_0) = \infty$, then $w = \infty$ on $\operatorname{int} B$, and so is $s$. Now let $s(x_0) < \infty$. Then $w$ is harmonic. We show that $w = s$ on $\operatorname{int} B$. Let $x_1 \in \operatorname{int} B$, and choose $v_n' \in \mathcal{F}$ with $v_n'(x_1) \to s(x_1)$. Put
$$ w_n' = \big( \max(v_1, \dots, v_n, v_1', \dots, v_n') \big)_B , \qquad w' = \lim w_n' . $$
As before $w_n \leq w_n' \leq s$, so $w \leq w' \leq s$, and $w'(x_1) = s(x_1)$. At $x_0$ all three are equal and finite. So $w'$ is harmonic, and $w' - w \geq 0$ is harmonic with the value $0$ at $x_0$. By @prop:unfm-maximum it is $0$ on $\operatorname{int} B$, so $w(x_1) = w'(x_1) = s(x_1)$.

So on $\operatorname{int} B$ the function $s$ is either harmonic or $\infty$ everywhere. The sets $\operatorname{int} B$ cover $W$. So $\{ s = \infty \}$ and $\{ s < \infty \}$ are open, and one of them is empty, since $W$ is connected.
:::

The proof is short because the family has many members. The second sequence is needed: the functions $w_n$ were chosen for the point $x_0$ only, and $w = s$ must be shown at the other points.

This is *Perron's method*. To find a harmonic function with a given property, take the subharmonic functions with a weaker form of the property. Check that they form a Perron family, bound them at one point, and study the envelope at the boundary.

## Potentials on parts of a surface

We use the method first for a boundary value problem. Let $X$ be a Riemann surface that is not compact, and let $D$ be the closed coordinate disc $\{ |z| \leq r \}$ of a chart whose image contains $\{ |z| \leq R \}$, with $R > r$. We look for a harmonic function that is $1$ on $\partial D$ and $0$ far away. The boundary far away must be tame, so we choose it well.

::: lemma lem:unfm-domains (Domains with a good boundary) {lean="none: the proof builds an exhaustion of the surface by domains bounded by coordinate discs, a covering construction that Mathlib does not have"}
Let $X$ be a noncompact Riemann surface and $K \subset X$ compact. There are a connected open set $\Omega \supseteq K$ with compact closure and closed coordinate discs $B_1, \dots, B_k$ that do not meet $\Omega$, such that $\varnothing \neq \partial \Omega \subseteq \partial B_1 \cup \dots \cup \partial B_k$.
:::

::: proof
Cover $K$ by finitely many closed coordinate discs and join them by paths. This gives a connected compact set $K' \supseteq K$. The interiors of finitely many closed coordinate discs cover $K'$. Let $V$ be their union, an open set with compact closure. The set $\partial V$ is compact and does not meet $K'$, so finitely many closed coordinate discs $B_i \subset X \setminus K'$ have interiors that cover $\partial V$. Let $\Omega$ be the component of the open set $O = V \setminus (B_1 \cup \dots \cup B_k)$ that contains $K'$.

Its closure is compact. Since $X$ is connected and not compact, $\Omega \neq X$ has a boundary point. Let $x \in \partial \Omega$. No point of $\Omega$ is in the open set $\operatorname{int} B_i$, so $x \notin \operatorname{int} B_i$ for each $i$. So $x \notin \partial V$, and $x \in V$. If $x \in O$, then the component of $O$ that contains $x$ is open and meets $\Omega$, so it is $\Omega$, which is false since $x \notin \Omega$. So $x \in B_i \setminus \operatorname{int} B_i$ for some $i$.
:::

::: lemma lem:unfm-potential (The potential of a disc) {lean="none: the proof uses the method of Perron and the exhaustion by good domains, which Mathlib does not have"}
Let $X$, $D$ and $R$ be as above, and let $\Omega$ be as in @lem:unfm-domains for a compact set that contains $\{ |z| \leq R \}$. There is exactly one continuous function $\omega_\Omega$ on $\bar{\Omega} \setminus \operatorname{int} D$ that is harmonic on $\Omega \setminus D$, $1$ on $\partial D$ and $0$ on $\partial \Omega$. On $\Omega \setminus D$ its values are between $0$ and $1$. If $\Omega'$ is a second such set and $\Omega \subseteq \Omega'$, then $\omega_\Omega \leq \omega_{\Omega'}$ on $\Omega \setminus D$.
:::

::: proof
The set $W = \Omega \setminus D$ is connected, since a part of a path inside $\{ |z| < R \}$ can be moved into the ring $r < |z| < R$. Let $\mathcal{F}$ be the set of the subharmonic $v \leq 1$ on $W$ with $\limsup_{x \to y} v(x) \leq 0$ for each $y \in \partial \Omega$. It contains $0$. By @prop:unfm-max-subharmonic and @prop:unfm-poisson-modification it is a Perron family, since $v_B = v$ off the compact set $B$ and $v_B \leq 1_B = 1$. So $\omega = \sup \mathcal{F}$ is harmonic on $W$, with $0 \leq \omega \leq 1$.

*At $\partial D$.* The function
$$ v(z) = \max \Big( 0, \; 1 - \frac{\log(|z|/r)}{\log(R/r)} \Big) \text{ for } |z| < R , \qquad v = 0 \text{ elsewhere} , $$ {#eq:unfm-inner-barrier}
is continuous on $W$. It is subharmonic by the local test, since at the points with $|z| = R$ it has the value $0$ and is not negative nearby. So $v \in \mathcal{F}$ and $v \leq \omega \leq 1$, and $\omega(x) \to 1$ as $x$ tends to $\partial D$.

*At $\partial \Omega$.* Let $y \in \partial \Omega$ lie on $\partial B_i$, where $B_i = \{ |\zeta| \leq \rho \}$ in a chart $\zeta$. For $\rho' > \rho$ close to $\rho$ the disc $\{ |\zeta| \leq \rho' \}$ is in the chart and does not meet $D$. On $A = \Omega \cap \{ \rho < |\zeta| < \rho' \}$ the function $b = \log(|\zeta|/\rho) / \log(\rho'/\rho)$ is harmonic and positive. A boundary point of $A$ is in $\partial \Omega$, or it is in $\Omega$ with $|\zeta| = \rho'$, where $b = 1$. So for $v \in \mathcal{F}$ the comparison principle gives $v \leq b$ on $A$. Then $0 \leq \omega \leq b$ on $A$, and $\omega(x) \to 0$ as $x \to y$.

Uniqueness and $\omega_\Omega \leq \omega_{\Omega'}$ follow from the comparison principle on $W$. The function $\omega$ is not constant, so by @prop:unfm-maximum it does not take the values $0$ and $1$ on $W$.
:::

@fig:unfm-perron shows the family for a disc $\Omega$ in the plane, where $\omega_\Omega$ is a multiple of a logarithm.

::: figure fig:unfm-perron {fig=g6-unfm-perron width=0.85}
Perron's method for $\Omega = \mathbb{D}$ and $D = \{ |z| \leq \frac{1}{5} \}$ on the real axis. The three dashed curves are members of the family, the functions of @eq:unfm-inner-barrier with $R = 0.35$, $0.5$ and $0.7$. The solid curve is the envelope $\omega_\Omega = - \log |z| / \log 5$.
:::

Now let $\Omega$ grow. By @def:rsurf-riemann-surface, $X$ has a countable base, so it is the union of compact sets $K_1 \subset K_2 \subset \cdots$ (@lem:pou-compact-exhaustion). Apply @lem:unfm-domains first to $K_1 \cup \{ |z| \leq R \}$, and then in turn to $K_{n + 1} \cup \bar{\Omega}_n$. This gives sets $\Omega_1 \subset \Omega_2 \subset \cdots$ with $\bar{\Omega}_n \subset \Omega_{n + 1}$ and $\bigcup \Omega_n = X$. We fix such an *exhaustion*. By @lem:unfm-potential the functions $\omega_{\Omega_n}$ increase and are at most $1$. By Harnack's principle in coordinate discs, their limit
$$ \omega = \lim_{n \to \infty} \omega_{\Omega_n} $$ {#eq:unfm-omega}
is harmonic on $X \setminus D$, with $0 < \omega \leq 1$. Since $\omega_{\Omega_1} \leq \omega \leq 1$, it is continuous on $X \setminus \operatorname{int} D$ with the value $1$ on $\partial D$. An increasing sequence of continuous functions with a continuous limit converges uniformly on compact sets (@prop:nsp-dini). So the convergence in @eq:unfm-omega is uniform on compact subsets of $X \setminus \operatorname{int} D$.

The proofs of @thm:unfm-perron and of the comparison principle do not use the countable base of $X$. So Perron's method gives the harmonic function that @exr:rsurf-rado asks for. Let $\mathcal{F}$ be the set of the subharmonic $v \leq r$ on $X \setminus D$ with $\limsup_{x \to y} v(x) \leq \operatorname{Re} z(y)$ for each $y \in \partial D$. It is a Perron family that contains $-r$, so its envelope $u$ is harmonic with $|u| \leq r$. Take $C$ with $C \log(R/r) \geq R + r$. Then $\max(-r, \operatorname{Re} z - C \log(|z|/r))$ for $|z| < R$, continued by $-r$, is in $\mathcal{F}$. By the comparison principle on the ring $r < |z| < R$, each $v \in \mathcal{F}$ is at most $\operatorname{Re} z + C \log(|z|/r)$ there. So $u$ has the boundary values $\operatorname{Re} z$ on $\partial D$, and it is not constant.

## Perron's method on a grid

The method also works as an algorithm. Take a grid of squares over a bounded plane region, with the value $0$ at the outer points. For Green's function with a pole at a grid point $c$ we want a function $g$ whose value at each inner point other than $c$ is the mean of the four neighbours. Around a pole like $- \log |z|$ the flux through a closed curve is $2 \pi$, so on the grid the four differences $g(c) - g(\text{neighbour})$ should have the sum $2 \pi$. That is, $g(c)$ is the mean of its neighbours plus $\frac{\pi}{2}$.

::: algorithm alg:unfm-discrete-perron (Discrete Perron method for Green's function) {lean="none: the proof that the grid iteration converges to the Green function needs a discrete maximum principle, which Mathlib does not have"}
Input: an even number $n$, a test that says which points of the square $[-1, 1]^2$ are in the region, and a tolerance. The region contains $0$. A grid point is an inner point if it is in the region and not on the edge of the square. Output: approximate values of Green's function with the pole $0$ at the points of the grid with step $2/n$, and the number of sweeps.

1. Start with the value $0$ at each point.
2. Visit the inner points in order. Replace each value by the mean of the four neighbouring values, plus $\frac{\pi}{2}$ at the centre.
3. Repeat step 2 until no value rises by more than the tolerance.
:::

```go file=examples/G6/uniformize/uniformize.go region=perron
// Green works on the grid of (n+1) x (n+1) points of the square [-1, 1]^2,
// with the pole at the centre; n must be even. A point is inner if inside
// says so and it is not on the edge of the square. Green returns the values
// and the number of sweeps. No value changes by more than tol in the last one.
func Green(n int, inside func(x, y float64) bool, tol float64) ([][]float64, int) {
    h := 2 / float64(n)
    v := make([][]float64, n+1)
    var inner [][2]int
    for i := range v {
        v[i] = make([]float64, n+1)
        for j := range v[i] {
            if 0 < i && i < n && 0 < j && j < n && inside(float64(i)*h-1, float64(j)*h-1) {
                inner = append(inner, [2]int{i, j})
            }
        }
    }
    for sweep := 1; ; sweep++ {
        move := 0.0
        for _, p := range inner {
            i, j := p[0], p[1]
            m := (v[i-1][j] + v[i+1][j] + v[i][j-1] + v[i][j+1]) / 4
            if i == n/2 && j == n/2 {
                m += math.Pi / 2
            }
            move = max(move, m-v[i][j])
            v[i][j] = m
        }
        if move <= tol {
            return v, sweep
        }
    }
}
```

Call a grid function $v$ low if at each inner point it is at most the new value of step 2. The function $0$ is low. A step raises one value of a low function, and the new function is again low, since the other means do not go down. The equations for $g$ have a solution. For if the terms $\frac{\pi}{2}$ are left out, a solution has its maximum and its minimum at outer points, so it is $0$. A square linear system with this property is always solvable. The solution $g$ has its least value at an outer point too, since at an inner point it is at least the mean of its neighbours. So $g \geq 0$. If $v \leq g$ before a step, then $v \leq g$ after it, since the mean of $v$ is at most that of $g$. So the values rise and are bounded, and they converge to a solution of the equations, which is $g$. This is a discrete copy of the proof above.

The limit $g$ is close to Green's function for a small step, but we have not proved an error bound. For the unit disc we compare with $- \log |z|$. At $|z| = \frac{1}{2}$ on the axis the value should be $\log 2 = 0.6931$. The tests find the errors $0.0256$, $0.0147$ and $0.0081$ for $n = 20$, $40$ and $80$. For $n = 200$ and the tolerance $10^{-7}$ the program needs $28594$ sweeps and the error is $0.0032$. In these runs the error falls roughly like the step of the grid. The circle passes between the grid points, so a zero boundary value is imposed at a wrong place, up to one step away.

::: check chk:unfm-perron
1. Let $\mathcal{F}$ be the set of all subharmonic functions on $\mathbb{D}$ that are at most $5$. What is $\sup \mathcal{F}$?
2. Is the set of all subharmonic functions on $W$ a Perron family? What is its envelope?
3. Find $\omega_\Omega$ for $\Omega = \{ |z| < \rho \}$ and $D = \{ |z| \leq r \}$ in $\mathbb{C}$, and its limit as $\rho \to \infty$.
:::
