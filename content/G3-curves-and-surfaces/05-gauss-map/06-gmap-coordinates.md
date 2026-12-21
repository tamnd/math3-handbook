---
title: The forms in coordinates
---

The shape operator is defined without coordinates, but we compute it in a chart. This section writes its matrix in terms of $E$, $F$, $G$ and $e$, $f$, $g$. It finds the principal curvatures as the roots of a quadratic equation, and works out the surfaces of revolution and the torus.

## The Weingarten equations

In a chart $\mathbf{x}$, the vectors $\mathbf{N}_u$ and $\mathbf{N}_v$ lie in the tangent plane, so they are combinations of $\mathbf{x}_u$ and $\mathbf{x}_v$:
$$ \mathbf{N}_u = a_{11}\,\mathbf{x}_u + a_{21}\,\mathbf{x}_v , \qquad \mathbf{N}_v = a_{12}\,\mathbf{x}_u + a_{22}\,\mathbf{x}_v . $$ {#eq:gmap-weingarten}
The matrix $A = (a_{ij})$ is the matrix of $d\mathbf{N}_{\mathbf{p}}$ in the basis $\mathbf{x}_u$, $\mathbf{x}_v$, and $-A$ is the matrix of $W_{\mathbf{p}}$.

::: theorem thm:gmap-weingarten (The Weingarten equations)
With the matrices $M$ of @eq:ffm-matrix and $B$ of @eq:gmap-matrix,
$$ A = -M^{-1} B , $$
that is
$$ a_{11} = \frac{fF - eG}{EG - F^2} , \quad a_{12} = \frac{gF - fG}{EG - F^2} , \quad a_{21} = \frac{eF - fE}{EG - F^2} , \quad a_{22} = \frac{fF - gE}{EG - F^2} . $$
:::

::: proof
Take the inner products of @eq:gmap-weingarten with $\mathbf{x}_u$ and $\mathbf{x}_v$ and use @lem:gmap-second-form-coefficients:
$$ -e = \langle \mathbf{N}_u, \mathbf{x}_u \rangle = a_{11}E + a_{21}F , \qquad -f = \langle \mathbf{N}_u, \mathbf{x}_v \rangle = a_{11}F + a_{21}G , $$
$$ -f = \langle \mathbf{N}_v, \mathbf{x}_u \rangle = a_{12}E + a_{22}F , \qquad -g = \langle \mathbf{N}_v, \mathbf{x}_v \rangle = a_{12}F + a_{22}G . $$
These four equations say $MA = -B$. The matrix $M$ is invertible, with $M^{-1} = \frac{1}{EG - F^2}\begin{pmatrix} G & -F \\ -F & E \end{pmatrix}$, and multiplying out $-M^{-1}B$ gives the four entries.
:::

::: lean thm:gmap-weingarten
:::

The matrix $M^{-1}B$ of $W_{\mathbf{p}}$ need not be symmetric. The map is self-adjoint all the same, for the inner product $M$ of the coordinates, as @thm:gmap-self-adjoint says.

## Principal curvatures in a chart

A number $k$ is an eigenvalue of $M^{-1}B$ exactly when $\det(M^{-1}B - kI) = 0$, that is when $\det(B - kM) = 0$. Written out, this is the quadratic equation
$$ (EG - F^2)\,k^2 - (eG - 2fF + gE)\,k + (eg - f^2) = 0 . $$ {#eq:gmap-principal-equation}
Its roots are $k_1$ and $k_2$, so by Vieta
$$ k_1 k_2 = \frac{eg - f^2}{EG - F^2} , \qquad k_1 + k_2 = \frac{eG - 2fF + gE}{EG - F^2} . $$ {#eq:gmap-det-trace}
These are the [[determinant|determinant]] and the [[trace|trace]] of $W_{\mathbf{p}}$, and Chapter 6 makes them the two main invariants of a surface. Since $EG - F^2 > 0$, the point is elliptic, hyperbolic or parabolic as $eg - f^2$ is positive, negative or zero, provided $B \ne 0$.

A tangent vector $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v \ne \mathbf{0}$ is principal when $B\binom{a}{b} = k\,M\binom{a}{b}$ for some $k$. Since $M\binom{a}{b} \ne \mathbf{0}$, this holds when the two vectors $M\binom{a}{b}$ and $B\binom{a}{b}$ are parallel, that is
$$ (fE - eF)\,a^2 + (gE - eG)\,ab + (gF - fG)\,b^2 = 0 . $$ {#eq:gmap-lines-equation}
A curve $t \mapsto \mathbf{x}(u(t), v(t))$ is a line of curvature when $(a, b) = (u', v')$ solves @eq:gmap-lines-equation at each $t$. In the same way it is an asymptotic curve when
$$ e\,u'^2 + 2f\,u'v' + g\,v'^2 = 0 . $$ {#eq:gmap-asymptotic-equation}
When $F = f = 0$, the equation @eq:gmap-lines-equation becomes $(gE - eG)\,ab = 0$. So the coordinate curves are lines of curvature, with the principal curvatures $e/E$ along $\mathbf{x}_u$ and $g/G$ along $\mathbf{x}_v$.

## Surfaces of revolution and the torus

Here $e$, $f$, $g$ name the coefficients of the second form, so we write the profile curve of @eq:rsf-revolution as $(\varphi(v), \psi(v))$, with $\varphi > 0$ and unit speed, $\varphi'^2 + \psi'^2 = 1$.

::: example ex:gmap-revolution (A surface of revolution)
The chart $\mathbf{x}(u, v) = (\varphi(v)\cos u, \ \varphi(v)\sin u, \ \psi(v))$ has $E = \varphi^2$, $F = 0$, $G = 1$ by @prop:ffm-revolution. Its partial derivatives are $\mathbf{x}_u = (-\varphi\sin u, \varphi\cos u, 0)$ and $\mathbf{x}_v = (\varphi'\cos u, \varphi'\sin u, \psi')$, with
$$ \mathbf{x}_u \times \mathbf{x}_v = \varphi\,(\psi'\cos u, \ \psi'\sin u, \ -\varphi') , \qquad \mathbf{N} = (\psi'\cos u, \ \psi'\sin u, \ -\varphi') . $$
From $\mathbf{x}_{uu} = (-\varphi\cos u, -\varphi\sin u, 0)$, $\mathbf{x}_{uv} = (-\varphi'\sin u, \varphi'\cos u, 0)$ and $\mathbf{x}_{vv} = (\varphi''\cos u, \varphi''\sin u, \psi'')$,
$$ e = -\varphi\,\psi' , \qquad f = 0 , \qquad g = \varphi''\psi' - \varphi'\psi'' . $$
So the principal curvatures are $-\psi'/\varphi$ along the parallels and $\varphi''\psi' - \varphi'\psi''$ along the meridians. The second is minus the signed curvature of the profile curve in the $xz$-plane.
:::

The torus with $\varphi = A + R\cos v$ and $\psi = R\sin v$, $A > R > 0$, does not have a unit speed profile, so we compute it directly. Its chart normal is $\mathbf{N} = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$, the outward normal, and
$$ E = (A + R\cos v)^2 , \quad F = 0 , \quad G = R^2 , \qquad e = -\cos v\,(A + R\cos v) , \quad f = 0 , \quad g = -R . $$ {#eq:gmap-torus}
The principal curvatures are $-\cos v/(A + R\cos v)$ along the parallels and $-1/R$ along the meridians. Their product $\cos v / (R(A + R\cos v))$ has the sign of $\cos v$. So the outer half of the torus is elliptic, the inner half is hyperbolic, and the top and bottom circles $v = \pm\pi/2$ are parabolic, as @fig:gmap-point-types shows. The asymptotic curves of @fig:gmap-asymptotic solve @eq:gmap-asymptotic-equation, which here reads $\cos v\,(A + R\cos v)\,u'^2 + R\,v'^2 = 0$.

::: figure fig:gmap-point-types {fig=g3-gmap-point-types width=0.7}
The torus with $A = 2$ and $R = 0.8$. The outer half, dark, is elliptic; the inner half, light, is hyperbolic; the two circles where they meet are parabolic.
:::

## Principal curvatures by computer

::: algorithm alg:gmap-principal (Principal curvatures in a chart)
Input: a chart $\mathbf{x}$, a point $(u, v)$ and a step $h$.

1. Compute $E$, $F$, $G$ as in @alg:ffm-coefficients, and the chart normal $\mathbf{N}$.
2. Compute $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$, $\mathbf{x}_{vv}$ by central differences with the step $h$, and $e$, $f$, $g$ by @eq:gmap-efg.
3. Let $m = (eG - 2fF + gE)/(2(EG - F^2))$ and $d = (eg - f^2)/(EG - F^2)$, half the trace and the determinant of $M^{-1}B$. Return $k_{1,2} = m \pm \sqrt{\max(m^2 - d, 0)}$.
4. For the direction of $k_1$, take the larger row $(r, s)$ of $B - k_1 M$; the solution of $(B - k_1M)\binom{a}{b} = \mathbf{0}$ is $(a, b) = (s, -r)$. At an umbilic both rows vanish and every direction is principal. Return $a\,\mathbf{x}_u + b\,\mathbf{x}_v$ scaled to length $1$, and its cross product with $\mathbf{N}$.
:::

::: lean alg:gmap-principal
:::

```go file=examples/G3/surface/shape.go region=second
// SecondForm returns the coefficients e = <N, x_uu>, f = <N, x_uv> and g = <N, x_vv> of the second fundamental
// form at (u, v), with the unit normal N = x_u x x_v / |x_u x x_v| and the second partial derivatives by central
// differences with the step h. The errors are of order h^2 plus rounding errors of order 1e-16 / h^2, so h near
// 1e-4 is a good choice.
func SecondForm(x Patch, u, v, h float64) (e, f, g float64) {
    n, _, _ := Normal(x, u, v, h, 0)
    c := x(u, v)
    xuu := x(u+h, v).Add(x(u-h, v)).Sub(c.Scale(2)).Scale(1 / (h * h))
    xvv := x(u, v+h).Add(x(u, v-h)).Sub(c.Scale(2)).Scale(1 / (h * h))
    xuv := x(u+h, v+h).Sub(x(u+h, v-h)).Sub(x(u-h, v+h)).Add(x(u-h, v-h)).Scale(1 / (4 * h * h))
    return n.Dot(xuu), n.Dot(xuv), n.Dot(xvv)
}
```

```go file=examples/G3/surface/shape.go region=principal
// Principal returns the principal curvatures k1 >= k2 of x at (u, v) for the normal x_u x x_v, and unit principal
// directions d1 and d2 in R^3. The curvatures are the eigenvalues of M^{-1}B, where M and B are the matrices of
// the first and the second fundamental form, and a direction for k is a nonzero solution of (B - kM)c = 0. At an
// umbilic, where B = kM, every direction is principal, and d1 is x_u / |x_u|.
func Principal(x Patch, u, v, h float64) (k1, k2 float64, d1, d2 Vec) {
    E, F, G := FirstForm(x, u, v, h)
    e, f, g := SecondForm(x, u, v, h)
    det := E*G - F*F
    H := (e*G - 2*f*F + g*E) / (2 * det) // half the trace of M^{-1}B
    K := (e*g - f*f) / det               // the determinant of M^{-1}B
    r := math.Sqrt(math.Max(H*H-K, 0))
    k1, k2 = H+r, H-r
    xu, xv := Partials(x, u, v, h)
    n, _, _ := Normal(x, u, v, h, 0)
    // The two rows of B - k1 M. Each is orthogonal to the solution c, so c is the row turned by a right angle.
    a1, b1 := e-k1*E, f-k1*F
    a2, b2 := f-k1*F, g-k1*G
    if a2*a2+b2*b2 > a1*a1+b1*b1 {
        a1, b1 = a2, b2
    }
    if a1*a1+b1*b1 < 1e-18*(e*e+f*f+g*g+1) {
        d1 = xu.Scale(1 / xu.Norm())
    } else {
        w := xu.Scale(b1).Sub(xv.Scale(a1))
        d1 = w.Scale(1 / w.Norm())
    }
    return k1, k2, d1, n.Cross(d1)
}
```

The term $\max(m^2 - d, 0)$ guards against a small negative number from rounding near an umbilic, where $m^2 - d = ((k_1 - k_2)/2)^2$ is close to $0$. The second differences have errors of order $h^2$ from the formula and of order $10^{-16}/h^2$ from rounding, so $h = 10^{-4}$ balances them at about $10^{-8}$. The tests of the package check the unit sphere ($k_1 = k_2 = -1$) and the cylinder of radius $2$ ($0$ and $-1/2$, with the ruling as the first direction). They also check the torus of @eq:gmap-torus at five values of $v$, the saddle $z = xy$ ($\pm 1$) and an umbilic of the ellipsoid with the semi-axes $3$, $2$, $1$. All agree to $10^{-5}$ or better.

::: check chk:gmap-coordinates
1. Use @eq:gmap-principal-equation to find the principal curvatures of the cylinder $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ from $E$, $F$, $G$ and $e$, $f$, $g$.
2. On the torus @eq:gmap-torus, at which points is the normal curvature of the parallel equal to that of the meridian?
:::
