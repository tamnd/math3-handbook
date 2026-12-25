---
title: The degree of a map
---

The map $z \mapsto z^2$ of the unit circle wraps it twice around itself. It pulls the angle form back to twice itself: $F^*d\theta = 2 \, d\theta$. So $\int_{S^1} F^*d\theta = 2 \int_{S^1} d\theta$. A regular value has two preimages, and at both the map keeps the direction of turning. @fig:drc-degree shows both counts. This section defines the degree of a map by the integral, and proves that it is the signed count of preimages.

::: figure fig:drc-degree {fig=g4-drc-degree width=1.0}
A map of the circle of degree $2$. (a) The graph of a lift $\theta \mapsto f(\theta)$ of a map $F \colon S^1 \to S^1$ with $f(2\pi) = f(0) + 4\pi$. The horizontal lines at the levels $q$ and $q + 2\pi$ of a regular value meet the graph four times, three times going up ($+1$) and once going down ($-1$). (b) The same map drawn on the circle, with the four preimages of $q$ and their signs, which add up to $2$.
:::

## The degree by integration

Let $M$ and $N$ be compact connected oriented manifolds of dimension $n \ge 1$ without boundary, and let $F \colon M \to N$ be smooth. By @thm:drc-top-cohomology, the integrals identify $H^n(M)$ and $H^n(N)$ with $\mathbb{R}$. Then $F^* \colon H^n(N) \to H^n(M)$ is a linear map $\mathbb{R} \to \mathbb{R}$, that is, the multiplication by a number.

::: definition def:drc-degree (Degree) {lean="none: the definition uses the integral of a form over a manifold, which this library has not defined yet"}
The **degree of a smooth map** $F \colon M \to N$ as above is the real number $\deg F$ with
$$ \int_M F^*\omega = \deg F \int_N \omega \quad \text{for each } n\text{-form } \omega \text{ on } N . $$ {#eq:drc-degree}
:::

The definition uses part 1 of @thm:drc-top-cohomology, including the step that we did not prove. For $M = N = S^n$ this step holds by @thm:drc-spheres, so the antipodal map, the hairy ball theorem and the fundamental theorem of algebra do not depend on it. Three properties follow from the definition. First, $\deg(G \circ F) = \deg G \cdot \deg F$. Second, a diffeomorphism has the degree $1$ if it preserves the orientation and $-1$ if it reverses it, by @thm:stk-integral-well-defined. Third, smoothly homotopic maps have the same degree, by @thm:drc-homotopy-invariance.

## The signed count

::: proposition prop:drc-degree-count (Degree as a count) {lean="none: the statement uses the degree of a smooth map, which this library has not defined yet"}
Let $q \in N$ be a regular value of $F$. Then $F^{-1}(q)$ is finite, and
$$ \deg F = \sum_{p \in F^{-1}(q)} \operatorname{sign} \det dF_p , $$ {#eq:drc-degree-count}
where the sign is $+1$ if $dF_p$ maps positive bases to positive bases and $-1$ otherwise. In particular $\deg F$ is an integer, and $\deg F = 0$ if $F$ is not onto.
:::

::: proof
At each $p \in F^{-1}(q)$ the map $dF_p$ is an isomorphism, so $F$ is a diffeomorphism near $p$ by the inverse function theorem. So the preimage is discrete, and it is finite since it is closed in the compact $M$. Let $F^{-1}(q) = \{p_1, \dots, p_m\}$. As in @lem:pou-stack, there is a connected open $V \ni q$ with $F^{-1}(V) = U_1 \sqcup \dots \sqcup U_m$, where $F$ maps each $U_i$ diffeomorphically onto $V$. Shrink $V$ so that each $F|_{U_i}$ preserves or reverses the orientation, with the sign $\epsilon_i$ of $\det dF_{p_i}$. Take an $n$-form $\omega$ with support in $V$ and $\int_N \omega = 1$, a bump function times a positive form of a chart. Then $F^*\omega$ has support in $F^{-1}(V)$, and by @thm:stk-integral-well-defined
$$ \int_M F^*\omega = \sum_{i=1}^m \int_{U_i} (F|_{U_i})^*\omega = \sum_{i=1}^m \epsilon_i \int_V \omega = \sum_{i=1}^m \epsilon_i . $$
If $F$ is not onto, a point outside the image is a regular value with no preimage.
:::

By Sard's theorem (@thm:pou-sard) regular values exist. So each smooth map has an integer degree, and the sum @eq:drc-degree-count does not depend on the regular value. The count modulo $2$ is the degree modulo $2$ of Chapter 4 (@def:pou-mod2-degree): $\deg_2 F \equiv \deg F \pmod 2$. The degree keeps the signs that the count modulo $2$ forgets.

For a map $F$ of $S^1$ to itself with a lift $f \colon \mathbb{R} \to \mathbb{R}$, $F^*d\theta = f'(\theta) \, d\theta$, and $\deg F = \frac{1}{2\pi}(f(2\pi) - f(0))$. This is the degree of a circle map of N10. On $S^2$, use the stereographic chart from the north pole to write a map as a function of a complex variable. The map $z \mapsto z^n$, with $\infty \mapsto \infty$, has $n$ preimages of each value $w \ne 0$. Its real derivative is the multiplication by $n z^{n-1}$, with the determinant $|n z^{n-1}|^2 > 0$. So its degree is $n$. The map $z \mapsto \bar{z}^n$ has the degree $-n$.

::: algorithm alg:drc-degree (The degree of a map of $S^2$ by counting preimages)
Input: a smooth map $F$ of $S^2$ to itself, as a function of $z$ in the stereographic chart; a regular value $w$ with no preimage at the north pole.

1. Run Newton's method for $F(z) = w$ in $\mathbb{R}^2$ from a grid of starting points on circles of radii from $0.03$ to $40$.
2. Keep the solutions that converge, and count two solutions as one when they agree to $10^{-7}$.
3. At each solution, compute $\det dF$ by central differences, and add its sign.

Output: the sum of the signs, which is $\deg F$ by @eq:drc-degree-count, and the list of preimages.
:::

```go file=examples/G4/cohomology/cohomology.go region=degree
// Degree is the degree of a smooth map of S^2 to itself, given in the stereographic chart from the north pole as a
// map F of the complex plane. The value w must be regular, with no preimage at the pole. Newton's method runs from
// a polar grid of starting points; solutions closer than 1e-7 count once. Each solution adds the sign of det dF.
func Degree(F func(complex128) complex128, w complex128) (int, []complex128) {
    var roots []complex128
    for r := 0.03; r < 40; r *= 1.25 {
        for k := 0; k < 36; k++ {
            start := cmplx.Rect(r, 2*math.Pi*(float64(k)+0.5)/36)
            z, ok := newton(F, w, start)
            if ok && !near(roots, z) {
                roots = append(roots, z)
            }
        }
    }
    deg := 0
    for _, z := range roots {
        if JacobianDet(F, z) > 0 {
            deg++
        } else {
            deg--
        }
    }
    return deg, roots
}
```

The same chart is used on both sides of $F$, so its own sign cancels, and the sign of $\det dF$ in the chart is the sign in @eq:drc-degree-count. The tests check $z^n$ and $\bar{z}^n$ for $n \le 6$, a cubic polynomial, the map $z^2 + 1/z$ of degree $3$, and the antipodal map, $z \mapsto -1/\bar{z}$ in the chart. Newton's method may miss a solution in principle, so the method is a check, not a proof.

## The antipodal map and the hairy ball

::: proposition prop:drc-antipodal (The antipodal map) {lean="none: the statement uses the degree of a smooth map, which this library has not defined yet"}
The antipodal map $a(x) = -x$ of $S^n$ has the degree $(-1)^{n+1}$.
:::

::: proof
The reflection $r_i$ that changes the sign of the coordinate $x^i$ is a diffeomorphism of $S^n$ that reverses the orientation. Take the regular value $q$ with $q^i > 0$ and its one preimage $r_i(q)$. So $\deg r_i = -1$. Since $a = r_1 \circ \dots \circ r_{n+1}$, the product rule gives $\deg a = (-1)^{n+1}$.
:::

::: proposition prop:drc-hairy-ball (Hairy ball theorem) {lean="none: Mathlib has no hairy ball theorem"}
The sphere $S^n$ has a vector field without zeros if and only if $n$ is odd.
:::

::: proof
For $n = 2m - 1$ odd, $X(x) = (-x^2, x^1, -x^4, x^3, \dots, -x^{2m}, x^{2m-1})$ is tangent to $S^n$, since $x \cdot X(x) = 0$, and $|X(x)| = 1$. Conversely, let $X$ be a vector field on $S^n$ without zeros, and let $v(x) = X(x)/|X(x)|$, a unit vector orthogonal to $x$. Then
$$ H(x, t) = \cos(\pi t) \, x + \sin(\pi t) \, v(x) $$
has $|H(x, t)| = 1$, so it is a smooth homotopy in $S^n$ from the identity to the antipodal map. So $\deg a = \deg \mathrm{id} = 1$, and $(-1)^{n+1} = 1$ by @prop:drc-antipodal. So $n$ is odd.
:::

For $n = 2$ this is the **hairy ball theorem for even spheres** in its first case: each vector field on $S^2$ has a zero. @fig:drc-hairy-ball shows a field with one zero and the homotopy that a field without zeros would give. The proof uses no index theory, unlike the proof of G3 (@thm:ggb-hairy-ball).

::: figure fig:drc-hairy-ball {fig=g4-drc-hairy-ball width=1.0}
The hairy ball. (a) The image on $S^2$ of a constant field of the plane under the inverse of the stereographic projection from the north pole. Its flow lines are circles through the north pole, and it vanishes only there, with the index $2$. (b) On $S^1$ the unit field $v(x)$ has no zeros, and the arcs $t \mapsto \cos(\pi t) \, x + \sin(\pi t) \, v(x)$ carry each point to its antipode. On $S^2$ such a homotopy would make the antipodal map, of degree $-1$, homotopic to the identity.
:::

## Two applications

::: proposition prop:drc-fundamental-algebra (Fundamental theorem of algebra)
Each complex polynomial $p(z) = z^n + c_{n-1} z^{n-1} + \dots + c_0$ with $n \ge 1$ has a root.
:::

::: proof
For $t \in \mathbb{R}$ let $p_t(z) = z^n + t(c_{n-1} z^{n-1} + \dots + c_0)$, with $p_t(\infty) = \infty$. In the chart $u = 1/z$ near $\infty$ on both sides, $p_t$ is $u \mapsto u^n / (1 + t c_{n-1} u + \dots + t c_0 u^n)$, which is smooth in $(u, t)$ near $u = 0$. So $(z, t) \mapsto p_t(z)$ is a smooth homotopy of maps of $S^2$ from $z^n$ to $p$, and $\deg p = n \ge 1$. If $p$ had no root, it would miss the value $0$, and its degree would be $0$ by @prop:drc-degree-count.
:::

::: lean prop:drc-fundamental-algebra
:::

The second application is the Gauss map. Let $M \subset \mathbb{R}^{n+1}$ be a compact connected hypersurface with the outward normal $N \colon M \to S^n$ (@thm:stk-jordan-brouwer). The pullback of the volume form of $S^n$ by $N$ is the Gauss-Kronecker curvature $K$ times the volume form of $M$. So @eq:drc-degree gives
$$ \int_M K \, dV = \deg N \cdot \operatorname{Vol}(S^n) . $$ {#eq:drc-gauss-map}
The total curvature is an integer multiple of the volume of the sphere. For a surface in $\mathbb{R}^3$, @sec:drc-link-g3 identifies the integer.

::: check chk:drc-degree
1. Find the degree of $z \mapsto z^2 \bar{z}^3$ on $S^1$ from a lift.
2. Show that a map $S^n \to S^n$ of degree $2$ is onto, and give a map of degree $0$ that is onto.
3. Use @eq:drc-gauss-map to find $\deg N$ for the unit sphere $S^2 \subset \mathbb{R}^3$.
:::
