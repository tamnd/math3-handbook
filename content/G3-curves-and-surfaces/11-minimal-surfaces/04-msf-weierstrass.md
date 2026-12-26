---
title: The Weierstrass-Enneper formulas
---

The coordinates of a minimal surface in isothermal coordinates are harmonic, and harmonic functions in the plane are the real parts of complex functions. This section turns this into a recipe: two polynomials $f$ and $g$ with complex coefficients give a minimal surface. Every member of the family of the catenoid and the helicoid comes from one surface by a turn of a complex phase.

## Three complex derivatives

We identify the point $(u, v)$ of the plane with $z = u + iv \in \mathbb{C}$. For a chart $\mathbf{x} = (x_1, x_2, x_3)$ let
$$ \phi_k = \frac{\partial x_k}{\partial u} - i\,\frac{\partial x_k}{\partial v} , \qquad k = 1, 2, 3 . $$ {#eq:msf-phi}
Then $\sum_k \phi_k^2 = \lVert \mathbf{x}_u \rVert^2 - \lVert \mathbf{x}_v \rVert^2 - 2i\langle \mathbf{x}_u, \mathbf{x}_v \rangle = E - G - 2iF$ and $\sum_k \lvert \phi_k \rvert^2 = E + G$. So
$$ \mathbf{x} \text{ is isothermal} \iff \phi_1^2 + \phi_2^2 + \phi_3^2 = 0 , \qquad \text{and then } \lambda^2 = \tfrac12 \big( \lvert \phi_1 \rvert^2 + \lvert \phi_2 \rvert^2 + \lvert \phi_3 \rvert^2 \big) . $$ {#eq:msf-isotropic}

The polynomials of $z$ are the simplest source of harmonic functions. Let $P(z) = \sum_n c_n z^n$ with $c_n \in \mathbb{C}$, and let $P'$ be its derivative, computed term by term. In the variables $u$ and $v$ the chain rule gives $\partial_u z^n = n z^{n-1}$ and $\partial_v z^n = i n z^{n-1}$, so
$$ \partial_u P = P' , \qquad \partial_v P = iP' , \qquad \Delta P = P'' + i^2 P'' = 0 . $$ {#eq:msf-polynomial}
Write $P = A + iB$ with $A$ and $B$ real. Then $A$ and $B$ are harmonic, and the first two equations say $A_u + iB_u = P'$ and $A_v + iB_v = iP'$. So $A_u = \operatorname{Re} P'$ and $A_v = -\operatorname{Im} P'$, that is
$$ \frac{\partial A}{\partial u} - i \frac{\partial A}{\partial v} = P' . $$
So for $\mathbf{x} = \operatorname{Re}(P_1, P_2, P_3)$ the numbers $\phi_k$ of @eq:msf-phi are $P_k'$.

## The formulas

::: definition def:msf-weierstrass-data (Weierstrass data)
**Weierstrass data** are two polynomials $f$ and $g$ with complex coefficients, with $f \ne 0$. Their surface is $\mathbf{x} = \operatorname{Re}(\Phi_1, \Phi_2, \Phi_3)$, where $\Phi_k$ is the polynomial with $\Phi_k(0) = 0$ and $\Phi_k' = \phi_k$ for
$$ \phi_1 = \tfrac12 f \, (1 - g^2) , \qquad \phi_2 = \tfrac{i}{2} f \, (1 + g^2) , \qquad \phi_3 = f g . $$ {#eq:msf-weierstrass}
:::

::: lean def:msf-weierstrass-data
:::

::: theorem thm:msf-weierstrass (The Weierstrass-Enneper formulas) {lean="none: this library has only the first fundamental form at one point, not that the surface is minimal and not its normal"}
Let $(f, g)$ be Weierstrass data with the surface $\mathbf{x}$. Then
$$ E = G = \lambda^2 = \tfrac14 \lvert f \rvert^2 \big( 1 + \lvert g \rvert^2 \big)^2 , \qquad F = 0 . $$
So $\mathbf{x}$ is regular exactly at the points with $f(z) \ne 0$. There it is minimal, and its unit normal is
$$ N = \frac{1}{1 + \lvert g \rvert^2} \big( 2\operatorname{Re} g, \ 2\operatorname{Im} g, \ \lvert g \rvert^2 - 1 \big) . $$ {#eq:msf-normal}
:::

::: proof
By @eq:msf-polynomial the $\phi_k$ of @eq:msf-phi for $\mathbf{x}$ are those of @eq:msf-weierstrass. Their squares add up to
$$ \tfrac14 f^2 \big( (1 - g^2)^2 - (1 + g^2)^2 \big) + f^2 g^2 = \tfrac14 f^2 \cdot (-4g^2) + f^2 g^2 = 0 . $$
So $\mathbf{x}$ is isothermal by @eq:msf-isotropic, with
$$ 2\lambda^2 = \tfrac14 \lvert f \rvert^2 \big( \lvert 1 - g^2 \rvert^2 + \lvert 1 + g^2 \rvert^2 \big) + \lvert f \rvert^2 \lvert g \rvert^2 = \tfrac12 \lvert f \rvert^2 \big( 1 + \lvert g \rvert^4 \big) + \lvert f \rvert^2 \lvert g \rvert^2 , $$
since $\lvert 1 - w \rvert^2 + \lvert 1 + w \rvert^2 = 2 + 2\lvert w \rvert^2$. This is the formula for $\lambda^2$, which is $0$ exactly where $f = 0$. The coordinates of $\mathbf{x}$ are real parts of polynomials, so they are harmonic, and $\mathbf{x}$ is minimal by @thm:msf-harmonic.

For the normal, let $\mathbf{n} = (2\operatorname{Re} g, 2\operatorname{Im} g, \lvert g \rvert^2 - 1)$ and put $\phi = (\phi_1, \phi_2, \phi_3)$. With $\operatorname{Re} g + i\operatorname{Im} g = g$ and $\operatorname{Re} g - i\operatorname{Im} g = \bar g$,
$$ \sum_k n_k \phi_k = f \big( (1 - g^2)\operatorname{Re} g + i(1 + g^2)\operatorname{Im} g + (\lvert g \rvert^2 - 1) g \big) = f \big( g - g^2 \bar g + \lvert g \rvert^2 g - g \big) = 0 . $$
The real and the imaginary parts of this sum are $\langle \mathbf{n}, \mathbf{x}_u \rangle$ and $-\langle \mathbf{n}, \mathbf{x}_v \rangle$. So $\mathbf{n}$ is normal to the surface, and $\lVert \mathbf{n} \rVert = 1 + \lvert g \rvert^2$. For the sign, the third coordinate of $\mathbf{x}_u \times \mathbf{x}_v$ is
$$ \operatorname{Re}\phi_2 \operatorname{Im}\phi_1 - \operatorname{Re}\phi_1 \operatorname{Im}\phi_2 = \operatorname{Im}\big( \phi_1 \bar\phi_2 \big) = \tfrac14 \lvert f \rvert^2 \big( \lvert g \rvert^4 - 1 \big) = \lambda^2 \, \frac{\lvert g \rvert^2 - 1}{1 + \lvert g \rvert^2} , $$
which is the third coordinate of $\lambda^2 \mathbf{n}/\lVert \mathbf{n} \rVert$. This fixes the sign where $\lvert g \rvert \ne 1$. If $g$ is not constant, these points are dense, and the sign holds everywhere by continuity. If $g$ is constant, the surface lies in a plane, and a direct computation of $\mathbf{x}_u \times \mathbf{x}_v$ gives the sign.
:::

The normal @eq:msf-normal is the point of the unit sphere whose stereographic projection @eq:rsf-stereo is $g(z)$, by @eq:rsf-stereo-inverse. So $g$ is the Gauss map, read in the stereographic chart, and $f$ fixes the size of the surface.

::: example ex:msf-enneper-data (Enneper's surface from $f = 1$, $g = z$)
For $f = 1$ and $g = z$ the derivatives are $\phi = \big( \frac12(1 - z^2), \frac{i}{2}(1 + z^2), z \big)$, so
$$ \Phi_1 = \tfrac12 \Big( z - \frac{z^3}{3} \Big) , \qquad \Phi_2 = \tfrac{i}{2} \Big( z + \frac{z^3}{3} \Big) , \qquad \Phi_3 = \tfrac12 z^2 . $$
With $z^3 = u^3 - 3uv^2 + i(3u^2 v - v^3)$ the real parts are
$$ \mathbf{x}(u, v) = \tfrac12 \Big( u - \frac{u^3}{3} + uv^2, \ -v + \frac{v^3}{3} - u^2 v, \ u^2 - v^2 \Big) . $$
This is half of the map of @def:msf-enneper at the point $(u, -v)$. So the data $(1, z)$ give Enneper's surface at half its size, and $\lambda = \frac12(1 + u^2 + v^2)$. We drew @fig:msf-enneper from these formulas.
:::

## The algorithm

The package `minimal` computes the surface of polynomial data. It stores a polynomial as the list of its complex coefficients, forms the products of @eq:msf-weierstrass, and integrates term by term.

::: algorithm alg:msf-weierstrass (Minimal surfaces from polynomial data)
Input: the coefficients of the polynomials $f$ and $g$, a point $(u, v)$ and an angle $t$.

1. Form the polynomials $\phi_1$, $\phi_2$, $\phi_3$ of @eq:msf-weierstrass.
2. Replace $c_n z^n$ by $c_n z^{n+1}/(n + 1)$ in each, to get $\Phi_1$, $\Phi_2$, $\Phi_3$.
3. Return $\operatorname{Re}\big( e^{it} \Phi_k(u + iv) \big)$ for $k = 1, 2, 3$, with each polynomial evaluated by Horner's rule.
:::

::: lean alg:msf-weierstrass
:::

```go file=examples/G3/minimal/minimal.go region=weierstrass
// Weierstrass returns the antiderivatives Phi_1, Phi_2, Phi_3 with Phi_k(0) = 0 of
// phi_1 = f(1 - g^2)/2, phi_2 = i f(1 + g^2)/2 and phi_3 = f g, for polynomial data f and g.
func Weierstrass(f, g Poly) [3]Poly {
    one := Poly{1}
    g2 := g.Mul(g)
    phi := [3]Poly{
        f.Mul(Add(0.5, one, -0.5, g2)),
        f.Mul(Add(0.5i, one, 0.5i, g2)),
        f.Mul(g),
    }
    var out [3]Poly
    for k, p := range phi {
        q := make(Poly, len(p)+1)
        for j, c := range p {
            q[j+1] = c / complex(float64(j+1), 0)
        }
        out[k] = q
    }
    return out
}

// Patch returns the surface x(u, v) = Re(e^{it} Phi(u + iv)) of the associate family of the data with the
// antiderivatives Phi. The value t = 0 gives the surface of the data.
func Patch(phi [3]Poly, t float64) surface.Patch {
    rot := cmplx.Exp(complex(0, t))
    return func(u, v float64) Vec {
        z := complex(u, v)
        var x Vec
        for k := range phi {
            x[k] = real(rot * phi[k].Eval(z))
        }
        return x
    }
}
```

The tests check the result against @def:msf-enneper for the data $(1, z)$. For the data $f = 1 + z^2$ and $g = z^2$ they compute $H$ by central differences with the step $10^{-4}$ on the square $[-0.8, 0.8]^2$, for $t = 0$, $0.4$, $\pi/2$ and $2$. The largest value of $\lvert H \rvert$ is $1.6 \cdot 10^{-7}$, the size of the error of the differences, and $E$, $F$, $G$ agree with @thm:msf-weierstrass to $10^{-7}$.

## The associate family

The angle $t$ of @alg:msf-weierstrass multiplies each $\phi_k$ by $e^{it}$. This keeps both sums of @eq:msf-isotropic, so it gives a new minimal surface with the same $\lambda$. The surface with $t = \pi/2$ is the [conjugate surface]{.idx}, and the whole family is the **associate family**. It exists for every minimal surface, not only for polynomial data.

::: proposition prop:msf-associate-family (The associate family) {lean="none: this library has only that the first fundamental form stays the same at one point, not the existence of the conjugate chart"}
Let $\mathbf{x} \colon B \to \mathbb{R}^3$ be a minimal chart with isothermal coordinates on an open disc $B$. Then there is a minimal chart $\mathbf{x}^*$ on $B$ with $\phi^* = i\phi$ in the notation of @eq:msf-phi, unique up to a translation. For each $t$ the map
$$ \mathbf{x}_t = \cos t \, \mathbf{x} + \sin t \, \mathbf{x}^* $$
is minimal and isothermal with the same $\lambda$ as $\mathbf{x}$, and it has the same unit normal $N(u, v)$. So the maps $\mathbf{x}(u, v) \mapsto \mathbf{x}_t(u, v)$ are local isometries.
:::

::: proof
Each coordinate $x_k$ is harmonic by @thm:msf-harmonic, so the field $(\partial_v x_k, -\partial_u x_k)$ on $B$ is closed: $\partial_v \partial_v x_k = \partial_u(-\partial_u x_k)$. By @thm:poincare-lemma it has a potential $x^*_k$, unique up to a constant, with $\partial_u x^*_k = \partial_v x_k$ and $\partial_v x^*_k = -\partial_u x_k$. Then
$$ \phi^*_k = \partial_v x_k + i\,\partial_u x_k = i\big( \partial_u x_k - i\,\partial_v x_k \big) = i\phi_k , $$
and $\Delta x^*_k = \partial_u\partial_v x_k - \partial_v\partial_u x_k = 0$. The map $\mathbf{x}_t$ has $\phi_t = (\cos t + i\sin t)\phi = e^{it}\phi$ and harmonic coordinates. Both sums of @eq:msf-isotropic are the same for $\phi_t$ and $\phi$, so $\mathbf{x}_t$ is isothermal with the same $\lambda$, and it is minimal by @thm:msf-harmonic.

For the normal, write $\phi = \mathbf{a} + i\mathbf{b}$ with real vectors $\mathbf{a} = \mathbf{x}_u$ and $\mathbf{b} = -\mathbf{x}_v$. The cross product, extended to complex vectors by the same formula, gives $\phi \times \bar\phi = -2i \, \mathbf{a} \times \mathbf{b}$, so
$$ \mathbf{x}_u \times \mathbf{x}_v = -\mathbf{a} \times \mathbf{b} = -\tfrac{i}{2} \, \phi \times \bar\phi . $$
For $\phi_t = e^{it}\phi$ the factor $e^{it} e^{-it} = 1$ drops out, so $\mathbf{x}_{t,u} \times \mathbf{x}_{t,v} = \mathbf{x}_u \times \mathbf{x}_v$. The last claim follows from @thm:ffm-isometry-criterion.
:::

For polynomial data the conjugate surface is the surface of the data $(if, g)$, and $\mathbf{x}_t$ is the surface of $(e^{it} f, g)$. For the catenoid $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ the numbers @eq:msf-phi are
$$ \phi^{\mathbf c} = \big( -\cosh v\sin u - i\sinh v\cos u , \ \cosh v\cos u - i\sinh v\sin u , \ -i \big) . $$
The helicoid $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$ has $\phi^{\mathbf h} = (\sinh v\cos u - i\cosh v\sin u, \ \sinh v\sin u + i\cosh v\cos u, \ 1)$, and a comparison term by term shows $\phi^{\mathbf h} = i\phi^{\mathbf c}$. So the helicoid is the conjugate surface of the catenoid, and @eq:ffm-family is its associate family. It is in @fig:msf-associate.

::: figure fig:msf-associate {fig=g3-msf-associate width=1.0}
The associate family $\mathbf{x}_t = \cos t\,\mathbf{c} + \sin t\,\mathbf{h}$ from the catenoid ($t = 0$) to the helicoid ($t = \pi/2$), on $0 \le u \le 2\pi$ and $\lvert v \rvert \le 1$. The same curve $v = 0.6$ is drawn on each surface. It has the same length on all of them, and the normal along it is the same.
:::

::: check chk:msf-weierstrass
1. Find the surface of the data $f = 2$, $g = 0$.
2. Find the conjugate surface of the surface of question 1.
3. Show that $\phi = (1, i, 0)$ satisfies @eq:msf-isotropic, and find a chart with these $\phi_k$.
:::
