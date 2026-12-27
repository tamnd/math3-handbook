---
title: A surface of least area
---

Let $S$ be the surface $w = z^2$ over the disc $|z| \le 1$. We write it as the image of $u(z) = (z, z^2)$. This section computes its area in three ways. The first uses the metric, the second does not, and the third looks only at the boundary.

## Three computations

**First.** Let $z = s + it$. The partial derivatives of $u$ are $u_s = (1, 2z)$ and $u_t = (i, 2iz)$, so $u_t = iu_s$. The vectors $v$ and $iv$ are orthogonal and have the same length. So a small square of the disc goes to a small square, larger by the factor $|u_s|^2 = 1 + 4|z|^2$ in area. Hence
$$ \operatorname{area}(S) = \int_{|z| < 1} (1 + 4|z|^2) \, ds \, dt = \pi + 2\pi = 3\pi . $$ {#eq:jhol-parabola-area}

**Second.** Integrate the form $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$ over $S$. The first term gives the area of the shadow of $S$ in the plane of $z$, which is $\pi$. The second gives the area of the shadow in the plane of $w$. This shadow is the unit disc, and $z \mapsto z^2$ covers it twice, so the term is $2\pi$. The sum is $3\pi$ again, and no length was measured.

This is no accident. We have $\omega_0(u_s, u_t) = \omega_0(u_s, iu_s) = |u_s|^2$, and this is the factor of the first computation.

**Third.** The form $\omega_0$ is the derivative of $\alpha = \frac12\sum_k (q_k \, dp_k - p_k \, dq_k)$. By the theorem of Stokes the integral is that of $\alpha$ over the boundary curve $\theta \mapsto (e^{i\theta}, e^{2i\theta})$. On a circle $re^{ik\theta}$ the form $\frac12(q \, dp - p \, dq)$ is $\frac12kr^2 \, d\theta$. So the integral is $\int_0^{2\pi} \frac12(1 + 2) \, d\theta = 3\pi$.

The third computation says more than the first two. The boundary curve determines $\int \omega_0$, so *each* compact oriented surface with this boundary curve has $\int \omega_0 = 3\pi$. For $S$ this number is the area. We prove in @sec:jhol-minimal that for an arbitrary surface it is at most the area. This gives the promise of the introduction: each other compact oriented surface with the same boundary has at least the area $3\pi$.

The same computations work for the graph of $z^k$ over the unit disc, for each integer $k \ge 1$. The area is
$$ \int_{|z| < 1} (1 + k^2|z|^{2k - 2}) \, ds \, dt = (1 + k)\pi . $$ {#eq:jhol-graph-area}

The program below integrates $|u'|^2$ over a ring $a < |z| < b$. Its test finds $(1 + k)\pi$ for $k \le 6$ up to $10^{-6}$. The function `norm2` is the sum of the squares $|u_j'|^2$, and `circle` integrates over a circle.

```go file=examples/G16/curves/curves.go region=curve
// Curve is a map u from the complex plane to C^n. It returns u(z) and the derivative u'(z).
type Curve func(z complex128) (u, du []complex128)

// Area is the integral of u*omega_0 over the ring a < |z| < b. The density of a holomorphic curve is |u'|^2.
func Area(u Curve, a, b float64) float64 {
    density := func(z complex128) float64 {
        _, du := u(z)
        return norm2(du)
    }
    return simpson(a, b, steps, func(r float64) float64 { return r * circle(r, density) })
}
```

## What was used

A soap film has least area too, but only among the surfaces close to it. Another surface with the same boundary, far from the film, can have less area. For $S$ no compact oriented surface does better, near or far. Which property of $z^2$ is responsible?

We did not use that $z^2$ is a polynomial, and not even that $z$ and $w$ are complex coordinates. We used that each tangent plane of $S$ contains with a vector $v$ also the vector $iv$, and that $\omega_0(v, iv) = |v|^2$. These two facts speak of one point at a time. So they make sense on a manifold $M$ with a symplectic form $\omega$ if each tangent space has a linear map $J$ with $J^2 = -1$ and if $\omega(v, Jv)$ is the square of a length. We need such a $J$ in each tangent space, and it must depend smoothly on the point. We do not need complex coordinates on $M$.

The price is that the equation $u_t = Ju_s$ is no longer linear, since $J$ depends on the point $u(s, t)$. Power series do not solve it in general. What remains is the link between area and symplectic form, and it is strong enough for the results of this chapter.

::: check chk:jhol-opening
1. Find the area of the graph of $z^k$ over the disc $|z| < R$.
2. Let $S'$ be the graph of $\bar z^2$ over the unit disc, with the orientation of the disc. Find its area and $\int_{S'} \omega_0$. Why are they different?
3. Does @eq:jhol-parabola-area give the area of the part of the surface $w = z^2$ in the unit ball of $\mathbb{C}^2$?
:::
