---
title: Area forms and volume forms
---

Moser wrote his paper for volume forms. The method is easier there, because a segment between two positive volume forms consists of positive volume forms. Nothing has to be cut into short pieces.

::: theorem thm:darb-moser-volume (Moser's theorem on volume forms) {lean="none: Mathlib has no integration of forms on manifolds"}
Let $M$ be a closed connected oriented manifold of dimension $m \ge 1$. Let $\mu_0$ and $\mu_1$ be two volume forms on $M$ that are positive for this orientation. If $\int_M \mu_0 = \int_M \mu_1$, then there is an isotopy $\psi_t$ of $M$ with $\psi_1^*\mu_1 = \mu_0$.
:::

::: proof
Let $\mu_t = (1 - t)\mu_0 + t\mu_1$. On a positive basis of a tangent space both $\mu_0$ and $\mu_1$ are positive. So $\mu_t$ is a volume form for $0 \le t \le 1$, and because $M$ is compact also for $t$ in a slightly larger open interval. An $m$-form is closed, because there are no $(m+1)$-forms on $M$. The form $\mu_1 - \mu_0$ has the integral $0$, so $\mu_1 - \mu_0 = d\beta$ for an $(m-1)$-form $\beta$ by @thm:drc-top-cohomology. Let $X_t$ be the field with $i_{X_t}\mu_t = -\beta$. Since $M$ is compact, its flow is an isotopy $\psi_t$ (fact 3 of @sec:darb-moser), and $\psi_t^*\mu_t = \mu_0$ by @lem:darb-moser-equation.
:::

Here the isotopy satisfies the equation at all times. The step that $\mu_1 - \mu_0$ is exact is the only place where the total volume enters. G4 stated this step with a source [@lee2013, Chapter 17]. For $T^2$, for spheres and for closed orientable surfaces it has a proof there.

The converse is also true: if $\psi$ keeps the orientation and $\psi^*\mu_1 = \mu_0$, then the integrals agree. So a volume form on a closed connected oriented manifold has exactly one invariant, its total volume.

::: corollary cor:darb-surfaces (Area forms on surfaces) {lean="none: Mathlib has no integration of forms on manifolds"}
Let $(M, \omega)$ and $(M', \omega')$ be closed connected surfaces with area forms, each with the orientation of its form. There is a symplectomorphism from $M$ to $M'$ if and only if there is a diffeomorphism from $M$ to $M'$ that keeps the orientation and $\int_M \omega = \int_{M'} \omega'$.
:::

::: proof
A symplectomorphism keeps the orientations and the areas (@thm:stk-integral-well-defined). For the converse let $f \colon M \to M'$ be a diffeomorphism that keeps the orientation. Then $\omega$ and $f^*\omega'$ are two positive area forms on $M$ with the same integral. By @thm:darb-moser-volume there is a diffeomorphism $\psi$ of $M$ with $\psi^*(f^*\omega') = \omega$. So $f \circ \psi$ is a symplectomorphism.
:::

The classification of surfaces completes the picture. Each closed connected orientable surface is diffeomorphic to the sphere with $g$ handles for one $g \ge 0$, and it has a diffeomorphism that reverses the orientation. Both facts are stated here, see [@hirsch1976, Chapter 9]. So a closed connected surface with an area form is described up to a symplectomorphism by two numbers, the genus $g$ and the total area $A > 0$. This list is the classification of all closed connected symplectic manifolds of dimension $2$.

::: example ex:darb-ellipsoid (An ellipsoid and a sphere)
Let $c > 0$, and let $M$ be the ellipsoid $x^2 + y^2 + z^2/c^2 = 1$ with the area form that $\mathbb{R}^3$ gives. The map $(x, y, z) \mapsto (x, y, cz)$ is a diffeomorphism from $S^2$ to $M$, and it keeps the orientation of the outer normal. So $M$ is symplectomorphic to the round sphere with the same total area. This is false for metrics: a map that keeps distances cannot take the ellipsoid to a sphere, unless $c = 1$. For the ellipsoid the map is explicit. Let $S(z)$ be the area of the part of $M$ below the height $z$. Then send the point with the longitude $\theta$ and the height $z$ to the point of the sphere of radius $R$ with the same longitude and the height $S(z)/(2\pi R) - R$.
:::

For $n \ge 2$ the total volume is not the only invariant of a symplectic form. @ex:darb-s2xs2 has forms with the same volume $ab$ and different pairs $a, b$. On $\mathbb{R}^{2n}$ itself the linear maps of @sec:slin-opening show that keeping the volume is much weaker than keeping the form.

There is a version for a region with boundary. It asks for a map of a square with a given Jacobian determinant that does not move the boundary. The work is then in the choice of the primitive, which has to vanish near the boundary. @exr:darb-square builds it by hand, and @exr:darb-boundary shows that the class of the difference must be taken with compact supports.

The computer can follow the flow. The function below makes steps of the classical Runge-Kutta method for a density $f$ on the unit square. The path is $\mu_t = (f + t(1 - f))\,dx \wedge dy$, and $\beta = a\,dy - b\,dx$ is a primitive of $(1 - f)\,dx \wedge dy$. So the field is $-(a, b)/(f + t(1 - f))$, and the flow at the time $1$ has the determinant $f$.

```go file=examples/G16/moser/moser.go region=flow
// Map returns the image of (x, y) under Moser's flow at the time 1,
// computed with n steps of the classical Runge-Kutta method.
func Map(f, a, b Func, x, y float64, n int) (float64, float64) {
    field := func(t, x, y float64) (float64, float64) {
        m := f(x, y) + t*(1-f(x, y))
        return -a(x, y) / m, -b(x, y) / m
    }
    h := 1 / float64(n)
    for k := 0; k < n; k++ {
        t := float64(k) * h
        u1, v1 := field(t, x, y)
        u2, v2 := field(t+h/2, x+h/2*u1, y+h/2*v1)
        u3, v3 := field(t+h/2, x+h/2*u2, y+h/2*v2)
        u4, v4 := field(t+h, x+h*u3, y+h*v3)
        x += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
        y += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
    }
    return x, y
}
```

::: check chk:darb-volume
1. Give a diffeomorphism from the torus $\mathbb{R}^2/\mathbb{Z}^2$ with the form $dx \wedge dy$ to the torus $\mathbb{R}^2/(2\mathbb{Z} \times \frac12\mathbb{Z})$ with the form $dx \wedge dy$ that keeps the forms.
2. Is $(S^2, \sigma)$ symplectomorphic to $(S^2, -\sigma)$?
3. Why does the proof of @thm:darb-moser-volume fail for two symplectic forms on a closed $4$-manifold with the same class?
:::
