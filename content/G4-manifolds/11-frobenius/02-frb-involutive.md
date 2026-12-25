---
title: Involutive distributions
---

The horizontal planes have the frame $\partial/\partial x$, $\partial/\partial y$, and the bracket of these two fields is $0$. The planes $\ker(dz - y \, dx)$ have the frame $X$, $Y$ of @eq:frb-contact-frame. By @eq:vff-bracket-coordinates, $[X, Y] = DY \, X - DX \, Y = -\partial/\partial z$, since $Y$ is constant and $X$ grows by $\partial/\partial z$ along $Y$. The bracket points out of the planes. This section shows that this is the obstruction.

## Integral manifolds

::: definition def:frb-integral-manifold (Integral manifold)
Let $\mathcal{D}$ be a distribution on $M$. An **integral manifold** of $\mathcal{D}$ is an immersed submanifold $S \subseteq M$ (@def:sie-immersed-submanifold) with $T_pS = \mathcal{D}_p$ at each $p \in S$.
:::

::: lean def:frb-integral-manifold
:::

Here $T_pS$ is the image of the tangent space of $S$ under the differential of the inclusion. The planes $z = c$ are integral manifolds of $\ker dz$, and the spheres about $0$ are integral manifolds of the planes $p^\perp$. For a field of lines, the images of the integral curves of a local frame are integral manifolds.

::: definition def:frb-integrable (Integrable distribution)
A distribution $\mathcal{D}$ on $M$ is an **integrable distribution** when each point of $M$ lies in an integral manifold of $\mathcal{D}$.
:::

::: lean def:frb-integrable
:::

::: definition def:frb-involutive (Involutive distribution)
A distribution $\mathcal{D}$ on $M$ is **involutive** when for each open set $U$ and any two fields $X$, $Y$ that lie in $\mathcal{D}$ on $U$, the bracket $[X, Y]$ lies in $\mathcal{D}$ on $U$.
:::

::: lean def:frb-involutive
:::

It suffices to test a local frame $X_1, \dots, X_k$ near each point. Each field in $\mathcal{D}$ is $\sum_i f^i X_i$ near the point. By part 3 of @thm:vff-bracket-jacobi,
$$ [f X_i, g X_j] = fg \, [X_i, X_j] + f \, (X_i g) \, X_j - g \, (X_j f) \, X_i , $$
and the last two terms lie in $\mathcal{D}$. So $\mathcal{D}$ is involutive when each $[X_i, X_j]$ lies in $\mathcal{D}$. For the planes $\ker(dz - y \, dx)$ the bracket $-\partial/\partial z$ does not, so they are not involutive. For the planes $p^\perp$ the brackets of rotation fields are rotation fields, by @eq:vff-rotation-brackets, so they are involutive.

::: theorem thm:frb-integrable-involutive (Integrable implies involutive) {lean="none: this library has distributions, integral manifolds and involutive distributions, but not this result"}
Each integrable distribution is involutive.
:::

::: proof
Let $X$ and $Y$ lie in $\mathcal{D}$ on $U$, let $p \in U$, and let $S$ be an integral manifold through $p$ with the inclusion $\iota$. By the rank theorem (@thm:sie-rank-theorem) there are charts $(V, (s^i))$ of $S$ at $p$ and $(W, (x^i))$ of $M$ at $p$ in which $\iota(s^1, \dots, s^k) = (s^1, \dots, s^k, 0, \dots, 0)$. Shrink them so that $\iota(V) \subseteq U \cap W$.

On $\iota(V)$ the field $X$ is tangent to $S$, so its components $X^{k+1}, \dots, X^n$ are $0$ there. So $\tilde{X} = \sum_{i \le k} X^i(s, 0) \, \partial/\partial s^i$ is a smooth field on $V$ with $d\iota(\tilde{X}) = X \circ \iota$. That is, $\tilde{X}$ is $\iota$-related to $X$, and in the same way some $\tilde{Y}$ is $\iota$-related to $Y$. By part 4 of @thm:vff-bracket-jacobi, $[\tilde{X}, \tilde{Y}]$ is $\iota$-related to $[X, Y]$. So $[X, Y]_p = d\iota_p\big( [\tilde{X}, \tilde{Y}]_p \big) \in T_pS = \mathcal{D}_p$.
:::

So the planes $\ker(dz - y \, dx)$ have no integral manifold through any point, which @sec:frb-plane-fields proved by hand. @fig:frb-bracket-gap compares the two cases with the gap of four flows of @prop:vff-bracket-gap. For the contact frame the four flows from $0$ give exactly $(0, 0, -t^2) = t^2 [X, Y]$.

::: figure fig:frb-bracket-gap {fig=g4-frb-bracket-gap width=1.0}
The gap of four flows. (a) The rotation fields $L_z$ and $L_x$ lie in the planes $p^\perp$. Their four flows from a point of the unit sphere stay on the sphere, and the gap is nearly tangent to it. (b) The fields $X$ and $Y$ of @eq:frb-contact-frame. The flows of $X$, $Y$, $-X$, $-Y$ for the time $t$ from $0$ end at $(0, 0, -t^2)$, straight below the start and off every surface through $0$ tangent to $X$ and $Y$.
:::

## The test with forms

::: proposition prop:frb-form-criterion (The criterion of the forms) {lean="none: the statement uses the exterior derivative on a manifold, which this library has not defined yet"}
Let $M$ have dimension $n \ge 2$, and let $\theta$ be a $1$-form on $M$ with no zero. Then $\ker\theta$ is involutive if and only if $\theta \wedge d\theta = 0$. This holds if and only if, near each point, $d\theta = \beta \wedge \theta$ for a $1$-form $\beta$.
:::

::: proof
Let $X$ and $Y$ lie in $\ker\theta$. By the invariant formula @eq:dfm-invariant-formula,
$$ d\theta(X, Y) = X\big( \theta(Y) \big) - Y\big( \theta(X) \big) - \theta([X, Y]) = -\theta([X, Y]) . $$
Each vector of $\ker\theta_p$ is the value at $p$ of a field in $\ker\theta$, a combination with constant coefficients of the frame @eq:frb-kernel-frame. So $\ker\theta$ is involutive if and only if $d\theta_p$ vanishes on $\ker\theta_p \times \ker\theta_p$ at each $p$.

The rest is linear algebra at one point. Choose a basis $e_1, \dots, e_n$ of $T_pM$ with $e_1, \dots, e_{n-1}$ in $\ker\theta_p$, and let $e^1, \dots, e^n$ be the dual basis, scaled so that $\theta_p = e^n$. Write
$$ d\theta_p = \sum_{i < j < n} c_{ij} \, e^i \wedge e^j + \sum_{i < n} b_i \, e^i \wedge e^n . $$
Then $d\theta_p$ vanishes on $\ker\theta_p$ exactly when all $c_{ij} = 0$. Also $\theta_p \wedge d\theta_p = \sum_{i < j < n} c_{ij} \, e^n \wedge e^i \wedge e^j$, and these $3$-covectors are independent. So $\theta \wedge d\theta = 0$ at $p$ exactly when all $c_{ij} = 0$. Then $d\theta = \beta \wedge \theta$ with $\beta = \sum b_i e^i$, and a local frame instead of a basis makes $\beta$ smooth. Conversely $d\theta = \beta \wedge \theta$ gives $\theta \wedge d\theta = 0$.
:::

On a $3$-manifold $\theta \wedge d\theta$ is a multiple of a volume form in a chart, so the test is one equation.

::: definition def:frb-contact-form (Contact form) {lean="none: the definition uses the exterior derivative on a manifold, which this library has not defined yet"}
A $1$-form $\theta$ on a $3$-manifold is a **contact form** when $\theta \wedge d\theta \ne 0$ at each point. Its field of planes $\ker\theta$ is then a **contact structure**.
:::

By the proof of @prop:frb-form-criterion a contact structure is as far from involutive as possible, since $d\theta(X, Y) = -\theta([X, Y])$ at each point. No two fields in $\ker\theta$ have their bracket in $\ker\theta$ at a point where they are independent. On a manifold of dimension $2m + 1$ the condition is $\theta \wedge (d\theta)^m \ne 0$.

::: proposition prop:frb-contact (The contact planes) {lean="none: this library has not stated it yet"}
The $1$-form $\theta = dz - y \, dx$ on $\mathbb{R}^3$ is a contact form, with $\theta \wedge d\theta = dx \wedge dy \wedge dz$. So $\ker\theta$ is not involutive, and no surface is tangent to it near any point. The plane field $\mathcal{H}$ of @ex:frb-four-fields on $S^3$ is not involutive either.
:::

::: proof
$d\theta = -dy \wedge dx = dx \wedge dy$. Then $\theta \wedge d\theta = dz \wedge dx \wedge dy - y \, dx \wedge dx \wedge dy = dx \wedge dy \wedge dz$, since moving $dz$ past two factors does not change the sign. @prop:frb-form-criterion and @thm:frb-integrable-involutive give the rest for $\ker\theta$.

On $S^3$, the fields $X_2 = A\mathbf{x}$ and $X_3 = B\mathbf{x}$ are linear, with $A$ and $B$ the matrices of the left products by $j$ and by $k$. For linear fields $[A\mathbf{x}, B\mathbf{x}] = (BA - AB)\mathbf{x}$, by @eq:vff-bracket-coordinates. Here $BA - AB$ is the product by $kj - jk = -2i$. So $[X_2, X_3] = -2X_1$, which is orthogonal to $\mathcal{H}$.
:::

The test is exact arithmetic for polynomial data, and the package `examples/G4/frobenius` runs it with the forms of Chapter 8.

::: algorithm alg:frb-involutive (Involutivity of a plane field on $\mathbb{R}^3$)
Input: a $1$-form $\theta$ on $\mathbb{R}^3$ with polynomial coefficients and no zero; or two polynomial fields $X$, $Y$ that are independent on a dense open set.

1. For the form, compute $d\theta$ and $\theta \wedge d\theta$ with exact integer coefficients.
2. For the fields, compute $[X, Y] = DY \, X - DX \, Y$ and the polynomial $\det(X, Y, [X, Y])$.

Output: involutive when $\theta \wedge d\theta = 0$, or when the determinant is the zero polynomial.
:::

```go file=examples/G4/frobenius/frobenius.go region=involutive
// PField is a vector field on R^n with polynomial components.
type PField []forms.Poly

// Bracket returns the Lie bracket [X, Y] = DY X - DX Y of two polynomial fields, with exact integer arithmetic.
func Bracket(X, Y PField) PField {
    out := make(PField, len(X))
    for i := range X {
        s := forms.Poly{}
        for j := range X {
            s = s.Add(Y[i].Deriv(j).Mul(X[j]))
            s = s.Add(X[i].Deriv(j).Mul(Y[j]).Scale(-1))
        }
        out[i] = s
    }
    return out
}

// Det3 returns the determinant of the 3 x 3 matrix with the columns X, Y and Z, a polynomial on R^3.
func Det3(X, Y, Z PField) forms.Poly {
    term := func(a, b, c forms.Poly) forms.Poly { return a.Mul(b).Mul(c) }
    d := term(X[0], Y[1], Z[2]).Add(term(Y[0], Z[1], X[2])).Add(term(Z[0], X[1], Y[2]))
    d = d.Add(term(Z[0], Y[1], X[2]).Scale(-1)).Add(term(X[0], Z[1], Y[2]).Scale(-1))
    return d.Add(term(Y[0], X[1], Z[2]).Scale(-1))
}

// FieldsInvolutive reports whether the plane field spanned by X and Y on R^3 is involutive: [X, Y] lies in the
// span of X and Y wherever they are independent, which for polynomials means that det(X, Y, [X, Y]) is 0.
func FieldsInvolutive(X, Y PField) bool {
    return len(Det3(X, Y, Bracket(X, Y))) == 0
}

// ThetaDTheta returns the 3-form theta ∧ d theta of a 1-form theta on R^3.
func ThetaDTheta(theta forms.Form) forms.Form {
    return theta.Wedge(theta.D())
}

// FormInvolutive reports whether the plane field ker theta of a nowhere zero 1-form theta on R^3 is involutive,
// by the criterion theta ∧ d theta = 0.
func FormInvolutive(theta forms.Form) bool {
    return len(ThetaDTheta(theta).C) == 0
}
```

The tests confirm $\theta \wedge d\theta = dx \wedge dy \wedge dz$ for $\theta = dz - y \, dx$, and $[X, Y] = -\partial/\partial z$ for its frame. The fields $(-y, x, 0)$ and $(-z, 0, x)$, tangent to the spheres, pass the test.

::: check chk:frb-involutive
1. Is the distribution spanned by $\partial/\partial x$ and $\partial/\partial y + x \, \partial/\partial z$ on $\mathbb{R}^3$ involutive?
2. Compute $\theta \wedge d\theta$ for $\theta = dz - x \, dy$.
3. Let $f$ have no zero. Show that $\theta = f \, dz$ satisfies $\theta \wedge d\theta = 0$, and explain this without computing.
:::
