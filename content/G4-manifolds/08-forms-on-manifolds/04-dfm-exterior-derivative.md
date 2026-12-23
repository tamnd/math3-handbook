---
title: The exterior derivative
---

On an open set of $\mathbb{R}^n$, N2 defined the exterior derivative by its formula in coordinates (@def:exterior-derivative):
$$ d\Big( \sum_I \omega_I \, dx^I \Big) = \sum_I d\omega_I \wedge dx^I = \sum_I \sum_{j=1}^n \frac{\partial \omega_I}{\partial x^j} \, dx^j \wedge dx^I . $$ {#eq:dfm-d-coordinates}
On $\mathbb{R}^3$ it gives the gradient, the curl and the divergence. On a manifold we would like to use the same formula in a chart, and this section shows that two charts give the same result, by a description of $d$ that names no chart.

## Three examples in $\mathbb{R}^3$

Take $f = x^2 y + z$. Then
$$ df = 2xy \, dx + x^2 \, dy + dz , \qquad d(df) = (2x - 2x) \, dx \wedge dy = 0 , $$
since the terms with $dx \wedge dz$ and $dy \wedge dz$ have the coefficient $0$. For the work form $-y \, dx + x \, dy$ of the rotation field, $d(-y \, dx + x \, dy) = -dy \wedge dx + dx \wedge dy = 2 \, dx \wedge dy$. For the form $\Phi = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ of @eq:dfm-area-form-r3,
$$ d\Phi = dx \wedge dy \wedge dz + dy \wedge dz \wedge dx + dz \wedge dx \wedge dy = 3 \, dx \wedge dy \wedge dz . $$ {#eq:dfm-d-phi}
@fig:dfm-table places these three computations in one table with the operations of vector calculus.

::: figure fig:dfm-table {fig=g4-dfm-table width=1.0}
The exterior derivative on $\mathbb{R}^3$. The top row is the chain $\Omega^0 \to \Omega^1 \to \Omega^2 \to \Omega^3$ of the forms on $\mathbb{R}^3$, with $d$ on each arrow and the gradient, the curl and the divergence under it. Each lower row follows one form along the chain. The first is the function $x^2 y + z$, with $d$ of its differential $0$. The second is the work form $-y \, dx + x \, dy$ of the rotation field, with $d$ of it $2 \, dx \wedge dy$, the flux form of the curl $(0, 0, 2)$. The third is the flux form $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ of the position field, with $d$ of it $3 \, dx \wedge dy \wedge dz$.
:::

## The exterior derivative on a manifold

On a manifold, $d$ is fixed by three of its properties.

::: theorem thm:dfm-exterior-derivative (Existence and uniqueness of d) {lean="none: Mathlib has the exterior derivative only for forms on normed spaces"}
Let $M$ be a smooth manifold. There are unique linear maps $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$, for $k \ge 0$, such that:

1. for a function $f$, $df$ is the differential of $f$;
2. for $\alpha \in \Omega^k(M)$ and $\beta \in \Omega^l(M)$, $d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \, \alpha \wedge d\beta$;
3. for a function $f$, $d(df) = 0$.

In each chart, $d$ is given by @eq:dfm-d-coordinates.
:::

::: proof
Let $d$ be a family of linear maps with the three properties. First, $d$ is local: if $\omega = 0$ on an open set $U$, then $d\omega = 0$ on $U$. For $p \in U$, take a bump function $\psi$ that is $1$ near $p$ and supported in $U$ (@def:pou-bump). Then $\psi \omega = 0$, so $\omega = (1 - \psi) \omega$. By property 2 with $k = 0$, $d\omega = d(1 - \psi) \wedge \omega + (1 - \psi) \, d\omega$. Both terms vanish at $p$, since $\omega_p = 0$ and $\psi(p) = 1$.

Next, $d$ obeys @eq:dfm-d-coordinates in each chart $(U, (x^i))$. Fix $p \in U$ and a bump function $\psi$ as above. The functions $\psi x^i$ and $\psi \omega_I$, extended by $0$, are smooth on $M$. The form $\tilde{\omega} = \sum_I (\psi \omega_I) \, d(\psi x^{i_1}) \wedge \dots \wedge d(\psi x^{i_k})$ equals $\omega$ near $p$, so $d\omega = d\tilde{\omega}$ near $p$. By properties 2 and 3 and an induction on $k$, $d\big( dg^1 \wedge \dots \wedge dg^k \big) = 0$ for functions $g^j$. Then property 2 gives $d\big( f \, dg^1 \wedge \dots \wedge dg^k \big) = df \wedge dg^1 \wedge \dots \wedge dg^k$. Near $p$, $\psi = 1$, so $(d\omega)_p = \sum_I (d\omega_I)_p \wedge dx^I|_p$. This proves the uniqueness.

For the existence, define $d_U$ on $\Omega(U)$ in each chart by @eq:dfm-d-coordinates. It has the three properties on $U$, by @eq:tgt-df-coordinates, the product rule of N2 (@prop:df-d-product) and the symmetry of the second partial derivatives. For a second chart $V$, $d_U$ and $d_V$ both have the three properties on $U \cap V$, so they agree there by the uniqueness, applied to the manifold $U \cap V$. So $(d\omega)_p = (d_U \omega)_p$ for any chart $U$ at $p$ is well defined. It is smooth, and it has the three properties, since they can be checked in charts.
:::

::: definition def:dfm-exterior-derivative (Exterior derivative) {lean="none: Mathlib has the exterior derivative only for forms on normed spaces"}
The **exterior derivative on a manifold** $M$ is the family of maps $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ of @thm:dfm-exterior-derivative.
:::

The rule $d(df) = 0$ extends to all forms.

::: theorem thm:dfm-dd-zero (d after d is zero) {lean="none: Mathlib has the exterior derivative only for forms on normed spaces"}
For every $k$-form $\omega$ on $M$, $d(d\omega) = 0$.
:::

::: proof
Work in a chart, where $d\omega = \sum_I d\omega_I \wedge dx^I$. By property 2, $d(d\omega) = \sum_I \big( d(d\omega_I) \wedge dx^I - d\omega_I \wedge d(dx^I) \big)$. The first term is $0$ by property 3. For the second, $d(dx^I) = 0$ by property 2 and $d(dx^i) = 0$.
:::

On $\mathbb{R}^n$ property 3 is the symmetry $\partial_i \partial_j f = \partial_j \partial_i f$ of the second derivatives, as in the proof of @thm:d-squared-zero.

## d commutes with pullback

There is a second reason why the formula does not depend on the chart. A change of charts is a diffeomorphism $\tau$ between open sets of $\mathbb{R}^n$, and the components in the two charts are related by the pullback $\tau^*$. N2 proved that pullback commutes with $d$ (@thm:pullback-commutes-d), so the formula in one chart pulls back to the formula in the other. The same holds for all smooth maps of manifolds.

::: theorem thm:dfm-pullback-d (Pullback commutes with d) {lean="none: Mathlib has the exterior derivative only for forms on normed spaces"}
Let $F \colon M \to N$ be smooth and $\omega \in \Omega^k(N)$. Then $F^*(d\omega) = d(F^*\omega)$.
:::

::: proof
Both sides are local, so we may work in charts, with $\omega = \sum_I \omega_I \, dy^I$. By @eq:dfm-pullback-coordinates, $F^*\omega = \sum_I (\omega_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k}$. Each $dF^i$ is $d$ of a function, so the product rule and @thm:dfm-dd-zero give
$$ d(F^*\omega) = \sum_I d(\omega_I \circ F) \wedge dF^{i_1} \wedge \dots \wedge dF^{i_k} = \sum_I F^*(d\omega_I) \wedge F^*(dy^I) = F^*(d\omega) , $$
by rules 4 and 2 of @sec:dfm-pullback.
:::

For the inclusion $\iota \colon S \to M$ of a submanifold, the theorem says $d(\iota^*\omega) = \iota^*(d\omega)$: to differentiate the restriction of a form, differentiate first and then restrict. For example, the area form of $S^2$ is $\omega = \iota^*\Phi$, and $d\omega = \iota^*(3 \, dx \wedge dy \wedge dz)$ by @eq:dfm-d-phi. This is $0$, since there are no nonzero $3$-forms on a surface.

## Gradient, curl and divergence

On $\mathbb{R}^3$, a vector field $\mathbf{F} = (F_1, F_2, F_3)$ gives a $1$-form and a $2$-form, its work form and its flux form:
$$ \omega_{\mathbf{F}} = F_1 \, dx + F_2 \, dy + F_3 \, dz , \qquad \Phi_{\mathbf{F}} = F_1 \, dy \wedge dz + F_2 \, dz \wedge dx + F_3 \, dx \wedge dy . $$
Write $\mathrm{vol} = dx \wedge dy \wedge dz$. The form $\Phi$ of @eq:dfm-area-form-r3 is the flux form of the position field.

::: proposition prop:dfm-grad-curl-div (Gradient, curl and divergence) {lean="none: this library has not stated it yet"}
For a function $f$ and a vector field $\mathbf{F}$ on an open set of $\mathbb{R}^3$,
$$ df = \omega_{\nabla f} , \qquad d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}} , \qquad d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol} . $$ {#eq:dfm-grad-curl-div}
So $d \circ d = 0$ says that $\operatorname{curl} \nabla f = 0$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
:::

::: proof
The three formulas are @eq:df-grad-curl-div of N2, from @eq:dfm-d-coordinates. Then $\Phi_{\operatorname{curl} \nabla f} = d\omega_{\nabla f} = d(df) = 0$, and $(\operatorname{div} \operatorname{curl} \mathbf{F}) \, \mathrm{vol} = d\Phi_{\operatorname{curl} \mathbf{F}} = d(d\omega_{\mathbf{F}}) = 0$, by @thm:dfm-dd-zero.
:::

The table of @fig:dfm-table is this proposition. N2 drew the same chain in @fig:df-forms-table. The forms make sense on every manifold, while the vector fields need $\mathbb{R}^3$, with its metric and its orientation.

## A formula without coordinates

The value of $d\omega$ on two vector fields has a formula with no chart in it.

::: proposition prop:dfm-invariant-formula (The invariant formula) {lean="none: the statement uses the exterior derivative on a manifold, which this library has not defined yet"}
For a $1$-form $\omega$ and vector fields $X$ and $Y$ on $M$,
$$ d\omega(X, Y) = X\big( \omega(Y) \big) - Y\big( \omega(X) \big) - \omega([X, Y]) . $$ {#eq:dfm-invariant-formula}
:::

::: proof
Both sides are additive in $\omega$ and local, and near each point $\omega$ is a sum of forms $f \, dg$, with $g$ a coordinate. So take $\omega = f \, dg$. Then $d\omega = df \wedge dg$, and the left side is $(Xf)(Yg) - (Yf)(Xg)$. On the right, $\omega(Y) = f \, Yg$ and $\omega(X) = f \, Xg$, so the right side is
$$ (Xf)(Yg) + f \, X(Yg) - (Yf)(Xg) - f \, Y(Xg) - f \, [X, Y]g . $$
The bracket @eq:vff-bracket cancels the two terms with second derivatives of $g$.
:::

The last two terms on the right are not $C^\infty(M)$-linear in $X$, but their sum is, so the whole right side is. For $\omega = d\theta$ on $T^2$ and the constant fields $X = \partial_\theta$ and $Y = \partial_\varphi$, all three terms are $0$. For a $k$-form the same idea gives
$$ d\omega(X_0, \dots, X_k) = \sum_{i} (-1)^i X_i\big( \omega(\dots, \widehat{X_i}, \dots) \big) + \sum_{i < j} (-1)^{i+j} \omega([X_i, X_j], \dots, \widehat{X_i}, \dots, \widehat{X_j}, \dots) , $$ {#eq:dfm-invariant-general}
with the same proof on the forms $f \, dg^1 \wedge \dots \wedge dg^k$.

## The exterior derivative by computer

In the representation of @alg:dfm-exterior-algebra, $d$ is a loop over the terms and the coordinates.

::: algorithm alg:dfm-d (The exterior derivative of polynomial forms)
Input: a $k$-form $\omega = \sum_I \omega_I \, dx^I$ on $\mathbb{R}^n$ with polynomial coefficients; a polynomial vector field $X$.

1. For $d\omega$: for each term $\omega_I \, dx^I$ and each $i \notin I$, add $\pm \partial \omega_I / \partial x^i$ to the coefficient of $I \cup \{i\}$, with the sign of $dx^i \wedge dx^I$ from step 1 of @alg:dfm-exterior-algebra.
2. For $i_X \omega$: each term $\omega_I \, dx^{i_1} \wedge \dots \wedge dx^{i_k}$ gives the terms $(-1)^{r-1} \omega_I X^{i_r}$ of the sets $I \setminus \{i_r\}$, by @eq:dfm-interior-covectors.
3. For $\mathcal{L}_X \omega$: each term gives $(X\omega_I) \, dx^I$, plus the forms with the factor $dx^{i_r}$ replaced by $dX^{i_r}$, by the product rule and $\mathcal{L}_X dx^i = dX^i$ (@prop:tlie-lie-d).

Output: $d\omega$, $i_X \omega$ and $\mathcal{L}_X \omega$.
:::

```go file=examples/G4/forms/forms.go region=d
// Diff returns the 1-form df = sum_i (∂f/∂x_i) dx_i on R^n.
func Diff(n int, f Poly) Form {
    out := NewForm(n, 1)
    for i := 0; i < n; i++ {
        out.Plus(1<<i, f.Deriv(i))
    }
    return out
}

// D returns dw = sum_I df_I ∧ dx^I, the exterior derivative in coordinates.
func (w Form) D() Form {
    out := NewForm(w.N, w.K+1)
    for I, f := range w.C {
        for i := 0; i < w.N; i++ {
            if s := wedgeSign(1<<i, I); s != 0 {
                out.Plus(I|1<<i, f.Deriv(i).Scale(int64(s)))
            }
        }
    }
    return out
}

// Interior returns i_X w for the field X with the components X[0], ..., X[n-1]: the term f dx^I with
// I = {i_1 < ... < i_k} gives sum_r (-1)^(r-1) f X^{i_r} dx^{I minus i_r}.
func (w Form) Interior(X []Poly) Form {
    out := NewForm(w.N, w.K-1)
    for I, f := range w.C {
        s := int64(1)
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                out.Plus(I&^(1<<i), f.Mul(X[i]).Scale(s))
                s = -s
            }
        }
    }
    return out
}

// Lie returns L_X w from the product rule, without d i_X + i_X d: the term f dx^{i_1} ∧ ... ∧ dx^{i_k} gives
// (Xf) dx^I plus the sum over r of f dx^{i_1} ∧ ... ∧ dX^{i_r} ∧ ... ∧ dx^{i_k}, since L_X dx^i = d(X^i).
func (w Form) Lie(X []Poly) Form {
    out := NewForm(w.N, w.K)
    for I, f := range w.C {
        Xf := Poly{}
        for i := 0; i < w.N; i++ {
            Xf = Xf.Add(X[i].Mul(f.Deriv(i)))
        }
        out.Plus(I, Xf)
        for r := 0; r < w.N; r++ {
            if I&(1<<r) == 0 {
                continue
            }
            term := Fn(w.N, f)
            for i := 0; i < w.N; i++ {
                switch {
                case i == r:
                    term = term.Wedge(Diff(w.N, X[i]))
                case I&(1<<i) != 0:
                    term = term.Wedge(NewForm(w.N, 1).Plus(1<<i, Const(1)))
                }
            }
            out = out.Add(term)
        }
    }
    return out
}
```

The arithmetic is exact, so the tests check identities, not approximations. On $200$ random forms on $\mathbb{R}^4$ of the degrees $0$ to $3$, with coefficients of degree up to $4$, $d(d\omega)$ is the zero form. On $100$ random pairs the product rule of property 2 holds, with its sign. On $20$ random polynomial maps $F \colon \mathbb{R}^3 \to \mathbb{R}^4$, @thm:dfm-pullback-d holds, and $F^*$ keeps the wedge. On $30$ random $1$-forms and pairs of fields on $\mathbb{R}^3$, @eq:dfm-invariant-formula holds. A test also confirms the three formulas of @prop:dfm-grad-curl-div for a random field.

::: check chk:dfm-exterior-derivative
1. Compute $d(xy \, dz)$ and $d(d(xy \, dz))$ on $\mathbb{R}^3$.
2. Let $\omega = x \, dy$ on $\mathbb{R}^2$, $X = \partial_x$ and $Y = x \, \partial_y$. Compute both sides of @eq:dfm-invariant-formula.
3. Use @thm:dfm-pullback-d to compute $d$ of the form $\eta = \iota^*(x \, dy)$ on $S^1$ in two ways.
:::
