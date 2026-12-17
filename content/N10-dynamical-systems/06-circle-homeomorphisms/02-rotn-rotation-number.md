---
title: The rotation number
---

A rotation $R_\alpha$ moves every point by $\alpha$. A circle homeomorphism moves different points by different amounts, but Poincaré found that it has a mean rotation all the same, the same for every orbit. This section proves that the mean exists, computes it with a bound on the error, and shows that it does not change under conjugacy and depends continuously on the map.

## The mean displacement

Let $F$ be a lift of a circle homeomorphism. The point $x$ is carried by $F^n(x) - x$ in $n$ steps, so $(F^n(x) - x)/n$ is its mean displacement per step. The first observation is that two points never drift apart by a whole turn.

::: lemma lem:rotn-displacement (Displacements stay close)
For all $x, y \in \mathbb{R}$ and $n \ge 0$,
$$ \big| (F^n(x) - x) - (F^n(y) - y) \big| < 1 . $$
:::

::: proof
Both displacements have the period $1$ in their argument, so we may assume $y \le x < y + 1$. Since $F^n$ increases, $F^n(y) \le F^n(x) < F^n(y + 1) = F^n(y) + 1$. So $F^n(x) - F^n(y)$ and $x - y$ both lie in $[0, 1)$, and their difference lies in $(-1, 1)$.
:::

::: theorem thm:rotn-rotation-number (The rotation number exists)
Let $F$ be a lift of a circle homeomorphism. The limit
$$ \rho(F) = \lim_{n \to \infty} \frac{F^n(x) - x}{n} $$ {#eq:rotn-rotation-number}
exists for every $x \in \mathbb{R}$, and it does not depend on $x$. For all $x$ and all $n \ge 1$,
$$ |F^n(x) - x - n \rho(F)| < 1 . $$ {#eq:rotn-error}
Moreover $\rho(F + k) = \rho(F) + k$ for every integer $k$.
:::

::: proof
Let $M_n$ and $m_n$ be the largest and the least value of the displacement $F^n(x) - x$. They exist, because the displacement is continuous with the period $1$, and $M_n - m_n < 1$ by @lem:rotn-displacement. For $n, k \ge 1$,
$$ F^{n + k}(x) - x = \big( F^n(F^k(x)) - F^k(x) \big) + \big( F^k(x) - x \big) , $$
so $M_{n + k} \le M_n + M_k$ and $m_{n + k} \ge m_n + m_k$. The sequence $(M_n)$ is subadditive and $(m_n)$ is superadditive.

We show that $M_n/n$ tends to $\rho^+ = \inf_k M_k/k$. The infimum is finite, since $M_k \ge m_k \ge k m_1$. Fix $k$ and write $n = jk + r$ with $0 \le r < k$. Subadditivity gives $M_n \le j M_k + M_r$, with $M_0 = 0$. Divide by $n$ and let $n \to \infty$. Then $j/n \to 1/k$, and $M_r$ takes finitely many values, so $\limsup M_n/n \le M_k/k$. As $k$ is arbitrary, $\limsup M_n/n \le \rho^+ \le \liminf M_n/n$. In the same way $m_n/n$ tends to $\rho^- = \sup_k m_k/k$.

Since $0 \le M_n - m_n < 1$, the two limits are equal; call them $\rho(F)$. Then $m_n \le n\rho(F) \le M_n$ for each $n$, by the infimum and the supremum. The displacement $F^n(x) - x$ lies in $[m_n, M_n]$ too, an interval of length less than $1$, which proves @eq:rotn-error. Divide @eq:rotn-error by $n$ to get the limit @eq:rotn-rotation-number for every $x$. Finally, $(F + k)^n(x) = F^n(x) + nk$ by @lem:rotn-lift, which gives $\rho(F + k) = \rho(F) + k$.
:::

The lifts of $f$ differ by integers, and so do their limits. So the class of $\rho(F)$ modulo $1$ depends only on $f$.

::: definition def:rotn-rotation-number (Rotation number)
The **rotation number** of a circle homeomorphism $f$ is the point $\rho(f) = \pi(\rho(F)) \in \mathbb{S}$, where $F$ is any lift of $f$. The real number $\rho(F)$ is the *translation number* of the lift.
:::

We often write $\rho(f)$ as the number in $[0, 1)$ that represents it. The rotation $R_\alpha$ has $\rho(R_\alpha) = \alpha \bmod 1$, since $F^n(x) - x = n\alpha$ for the lift $F(x) = x + \alpha$. For the lift $x + 0.2 + 0.1 \sin 2\pi x$ of @fig:rotn-lift, the displacement lies in $[0.1, 0.3]$ at each step, so $\rho$ lies in $[0.1, 0.3]$ as well. A circle homeomorphism with a fixed point $p$ has $\rho(f) = 0$: a lift has $F(p) = p + k$, and then $F^n(p) = p + nk$, so $\rho(F) = k$.

@fig:rotn-subadditive shows the band of @eq:rotn-error. The displacements of three points grow at the same slope, inside a strip of width $2$ around the line $n\rho$.

::: figure fig:rotn-subadditive {fig=n10-rotn-subadditive panels=2 width=1.0}
The displacements of the lift $F_{\omega, K}$ of @eq:rotn-arnold with $\omega = 0.3$ and $K = 0.8$, whose rotation number is $\rho = 0.2813$. (a) The displacement $F^n(x) - x$ for $x = 0$, $\frac13$ and $\frac23$ and $0 \le n \le 30$, inside the band $|y - n\rho| < 1$ (shaded). (b) The ratios $M_n/n$ and $m_n/n$ of the largest and the least displacement, for $1 \le n \le 60$. They tend to $\rho$ from above and from below, and $M_n - m_n < 1$.
:::

## Computing the rotation number

The bound @eq:rotn-error makes the definition into an algorithm with a guaranteed error. One orbit suffices, and the integer parts of $F^n(0)$ can be kept apart from the fractional parts, since $F(y + j) = F(y) + j$.

::: algorithm alg:rotn-number (The rotation number from one orbit)
1. input: a lift $F$ of a circle homeomorphism and a number $n \ge 1$ of steps
2. $x \leftarrow 0$, $m \leftarrow 0$
3. repeat $n$ times: $y \leftarrow F(x)$, $j \leftarrow \lfloor y \rfloor$, $m \leftarrow m + j$, $x \leftarrow y - j$
4. return the estimate $r = (m + x)/n$ and the bound $1/n$, with $|r - \rho(F)| < 1/n$
:::

After step 3 we have $m + x = F^n(0)$, so the error bound is @eq:rotn-error with $x = 0$. The function `Number` of the Go package `rotation` follows the algorithm.

```go file=examples/N10/rotation/rotation.go region=number
x, m := 0.0, 0.0
for k := 0; k < n; k++ {
    y := f(x)
    j := math.Floor(y)
    m += j
    x = y - j
}
// Now F^n(0) = m + x, and |F^n(0) - n rho| < 1.
return (m + x) / float64(n), 1 / float64(n)
```

The bound $1/n$ cannot be improved in general, but an orbit can tell more. If the algorithm meets a point $x$ with $F^q(x) = x + p$, then $\rho(F) = p/q$ exactly, as for a fixed point above. A program working in floating point can only find such a point approximately; @sec:rotn-staircase finds the parameters with a periodic orbit in another way.

## Conjugacy and continuity

The rotation number does not see a change of coordinates on the circle.

::: proposition prop:rotn-conjugacy (Conjugate maps have the same rotation number)
Let $f$ and $h$ be circle homeomorphisms. Then $\rho(h \circ f \circ h^{-1}) = \rho(f)$.
:::

::: proof
Let $F$ and $H$ be lifts of $f$ and $h$. Then $G = H \circ F \circ H^{-1}$ is a lift of $g = h \circ f \circ h^{-1}$, and $G^n = H \circ F^n \circ H^{-1}$. The functions $H(x) - x$ and $H^{-1}(x) - x$ are continuous with the period $1$, so they are bounded by a constant $C$. Let $y = H^{-1}(x)$. Then
$$ |G^n(x) - F^n(x)| \le |H(F^n(y)) - F^n(y)| + |F^n(y) - F^n(x)| \le C + |y - x| + 1 \le 2C + 1 , $$
where the middle step uses @lem:rotn-displacement in the form $|F^n(y) - F^n(x)| < |y - x| + 1$. Divide by $n$ and let $n \to \infty$: the limits of $(G^n(x) - x)/n$ and $(F^n(x) - x)/n$ agree.
:::

So the rotation number is a conjugacy invariant. Two rotations $R_\alpha$ and $R_\beta$ with $\alpha \not\equiv \beta$ are not conjugate by any circle homeomorphism. They can be conjugate by a reflection, which changes $\rho$ into $-\rho$ (@exr:rotn-rotations-conjugate). The Prüfer map of @sec:rotn-homeomorphisms has a rotation number that counts the zeros: a solution of the periodic equation has, on average, $\rho(F)$ zeros per period.

The rotation number also behaves well when the map changes. We measure the distance of two lifts by $\| F - G \| = \sup_x |F(x) - G(x)|$, which is finite since $F - G$ has the period $1$.

::: proposition prop:rotn-continuity (Monotonicity and continuity)
Let $F$ and $G$ be lifts of circle homeomorphisms.

1. If $F(x) \le G(x)$ for all $x$, then $\rho(F) \le \rho(G)$.
2. For every $\varepsilon > 0$ there is a $\delta > 0$ such that $\| F - G \| < \delta$ implies $|\rho(F) - \rho(G)| < \varepsilon$.
:::

::: proof
1. If $F^k(x) \le G^k(x)$, then $F^{k + 1}(x) = F(F^k(x)) \le F(G^k(x)) \le G(G^k(x))$, since $F$ increases. So $F^n \le G^n$ for all $n$, and the limits @eq:rotn-rotation-number at $x = 0$ satisfy $\rho(F) \le \rho(G)$.
2. Choose $n$ with $3/n < \varepsilon$. The map $F$ is uniformly continuous on $\mathbb{R}$, since $F(x) - x$ is continuous with the period $1$. We show by induction on $j$ that for every $\eta > 0$ there is a $\delta > 0$ such that $\| F - G \| < \delta$ implies $|G^j(0) - F^j(0)| < \eta$. For $j = 0$ there is nothing to prove. For the step, write
$$ |G^{j}(0) - F^{j}(0)| \le |G(G^{j-1}(0)) - F(G^{j-1}(0))| + |F(G^{j-1}(0)) - F(F^{j-1}(0))| . $$
The first term is less than $\| F - G \|$. Choose $\eta' > 0$ with $|F(a) - F(b)| < \eta/2$ whenever $|a - b| < \eta'$. If $\delta \le \eta/2$ and $\delta$ also works for $j - 1$ and $\eta'$, both terms are less than $\eta/2$. Take $\eta = 1$ and $j = n$. With @eq:rotn-error for $F$ and for $G$,
$$ |n\rho(F) - n\rho(G)| \le |n\rho(F) - F^n(0)| + |F^n(0) - G^n(0)| + |G^n(0) - n\rho(G)| < 3 , $$
so $|\rho(F) - \rho(G)| < 3/n < \varepsilon$.
:::

For the Arnold family, $F_{\omega, K}$ increases with $\omega$, and $\| F_{\omega, K} - F_{\omega', K'} \| \le |\omega - \omega'| + |K - K'|/2\pi$. So the function $(\omega, K) \mapsto \rho(F_{\omega, K})$ is continuous, and it is nondecreasing in $\omega$. Mathlib defines the translation number of a monotone lift as `CircleDeg1Lift.translationNumber`, and it proves the invariance under conjugacy as `CircleDeg1Lift.translationNumber_conj_eq`.

::: check chk:rotn-rotation-number
1. Find $\rho(F)$ for the lift $F(x) = x + 3.25$, and the rotation number of the circle map it defines.
2. A lift has $F^{100}(0) = 41.7$. In what interval does $\rho(F)$ lie?
3. Show that $\rho(F^k) = k \rho(F)$ for every $k \ge 1$.
:::
