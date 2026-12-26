---
title: Poisson brackets
---

Let $(N, \omega)$ be a symplectic manifold, for example $T^*Q$. Each smooth function $g$ on $N$ has a field $X_g$. We ask how another function $f$ changes along the flow of $X_g$.

## Definition and rules

::: definition def:cano-poisson-bracket (Poisson bracket) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
The **Poisson bracket** of two smooth functions $f$ and $g$ on $N$ is the smooth function
$$ \{f, g\} = \omega(X_f, X_g) . $$ {#eq:cano-bracket}
:::

Since $i_{X_f}\omega = df$, we have $\omega(X_f, X_g) = df(X_g)$. So
$$ \{f, g\} = df(X_g) = X_gf , $$ {#eq:cano-bracket-derivative}
the rate of change of $f$ along the flow of $g$. In canonical coordinates @eq:dfm-hamilton-equations gives
$$ \{f, g\} = \sum_{i = 1}^n \Bigl( \frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i} \Bigr) = (\nabla f)^{\mathsf T}J\,\nabla g . $$ {#eq:cano-bracket-coordinates}
In particular the coordinates themselves have the brackets
$$ \{q^i, q^j\} = 0 , \qquad \{p_i, p_j\} = 0 , \qquad \{q^i, p_j\} = \delta^i_j . $$ {#eq:cano-canonical-brackets}
Some books, such as [@landau1976, §42], use the opposite sign.

::: proposition prop:cano-bracket-rules (Rules for the bracket) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
For smooth functions $f, g, h$ on $N$:

1. the bracket is bilinear over $\mathbb{R}$, and $\{g, f\} = -\{f, g\}$;
2. $\{fg, h\} = f\{g, h\} + \{f, h\}g$, and $\{f, c\} = 0$ for a constant $c$;
3. if $F$ is smooth on an open set of $\mathbb{R}^k$ that contains the values of $(f_1, \dots, f_k)$, then
$$ \{F(f_1, \dots, f_k), h\} = \sum_{j = 1}^k \frac{\partial F}{\partial x_j}(f_1, \dots, f_k)\,\{f_j, h\} . $$ {#eq:cano-bracket-chain}
:::

You prove this in @exr:cano-bracket-rules. With rule 2 we can compute brackets of polynomials without derivatives. For example
$$ \{q^2, p^2\} = 2q\{q, p^2\} = 4qp . $$ {#eq:cano-square-bracket}

## A program for the bracket

For functions that are given by a program we use central differences.

::: algorithm alg:cano-bracket (The Poisson bracket at a point)
1. input: functions $f$ and $g$ of $z = (q, p) \in \mathbb{R}^{2n}$, a point $z$, and a step $d > 0$
2. for a function $f$ and an index $i$, let $\delta_if = \bigl( f(z + de_i) - f(z - de_i) \bigr)/(2d)$
3. set $s = 0$
4. for $i = 1, \dots, n$: add $\delta_if \cdot \delta_{n + i}g - \delta_{n + i}f \cdot \delta_ig$ to $s$
5. return $s$
:::

```go file=examples/C8/symplectic/symplectic.go region=bracket
n := len(z) / 2
diff := func(f Function, i int) float64 {
    a := append([]float64(nil), z...)
    b := append([]float64(nil), z...)
    a[i] += d
    b[i] -= d
    return (f(a) - f(b)) / (2 * d)
}
sum := 0.0
for i := 0; i < n; i++ {
    sum += diff(f, i)*diff(g, n+i) - diff(f, n+i)*diff(g, i)
}
return sum
```

For smooth functions the error is $O(d^2)$ in exact arithmetic, and rounding adds an error of the size $\varepsilon/d$ with the machine precision $\varepsilon$. If $f$ and $g$ are polynomials of degree at most $2$, central differences are exact, and only the rounding remains.

## The bracket of fields

::: proposition prop:cano-bracket-fields (Brackets of Hamiltonian fields) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
For smooth functions $f$ and $g$ on $N$,
$$ [X_f, X_g] = -X_{\{f, g\}} . $$ {#eq:cano-bracket-fields}
:::

::: proof
Let $Y$ be a smooth field. By @thm:dfm-hamiltonian-flow, $\mathcal{L}_{X_f}\omega = 0$. So @prop:tlie-product-rule, part 3, gives
$$ X_f\bigl( \omega(X_g, Y) \bigr) = \omega([X_f, X_g], Y) + \omega(X_g, [X_f, Y]) . $$
Here $\omega(X_g, \cdot) = dg$. So the first term is $X_f(Yg)$ and the last is $[X_f, Y]g = X_f(Yg) - Y(X_fg)$. Hence $\omega([X_f, X_g], Y) = Y(X_fg)$. By @eq:cano-bracket-derivative $X_fg = \{g, f\} = -\{f, g\}$. So $i_{[X_f, X_g]}\omega = -d\{f, g\}$, and this is the claim.
:::

The minus sign belongs to our two conventions, $i_{X_H}\omega = dH$ and $[X, Y]f = X(Yf) - Y(Xf)$. We test it on $f = \frac12q^2$ and $g = p$. Then $X_f = -q\,\partial_p$ and $X_g = \partial_q$, so $[X_f, X_g] = -[\partial_q, -q\,\partial_p] = \partial_p$. On the other side $\{f, g\} = q$ and $X_q = -\partial_p$.

By @prop:vff-bracket-gap the bracket of two fields is the gap of four flows. Start at $z$, follow $X_f$ for the time $s$, then $X_g$ for the time $s$, then $X_f$ for the time $-s$, and $X_g$ for the time $-s$. In a chart the last point is
$$ z + s^2[X_f, X_g](z) + O(s^3) = z - s^2X_{\{f, g\}}(z) + O(s^3) . $$ {#eq:cano-gap}

@fig:cano-commutator shows this for the pendulum, with a drift and a kick. For $f = \frac12p^2$ and $g = -\cos q$ we get $\{f, g\} = -p\sin q$, and the field $-X_{\{f, g\}} = (\sin q, -p\cos q)$.

::: figure fig:cano-commutator {fig=c8-cano-commutator width=1.0}
The gap of four flows for $f = \frac12p^2$ and $g = -\cos q$ from the point $(1, 0.8)$. (a) The legs for $s = 0.5$, in the order $X_f$, $X_g$, $X_{-f}$, $X_{-g}$. They do not close. (b) The gap divided by $s^2$ for five values of $s$. It tends to the vector $-X_{\{f, g\}}(1, 0.8) = (0.841, -0.432)$ (arrow).
:::

## Jacobi's identity

::: theorem thm:cano-jacobi-identity (Jacobi's identity) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
For smooth functions $f, g, h$ on $N$,
$$ \{f, \{g, h\}\} + \{g, \{h, f\}\} + \{h, \{f, g\}\} = 0 . $$ {#eq:cano-jacobi}
:::

You prove this in @exr:cano-jacobi. The identity says that $\{\cdot, h\}$ is also a derivation of the bracket. With antisymmetry it becomes
$$ \{\{f, g\}, h\} = \{\{f, h\}, g\} + \{f, \{g, h\}\} . $$ {#eq:cano-jacobi-derivation}

So the smooth functions on $N$ with the Poisson bracket form a real Lie algebra (@def:lgp-lie-algebra). The map $f \mapsto X_f$ reverses the bracket, by @eq:cano-bracket-fields. The map $f \mapsto -X_f$ keeps it. If $N$ is connected, the functions with $X_f = 0$ are the constants [@arnold1989, §40].

::: check chk:cano-poisson
1. Compute $\{q, H\}$ and $\{p, H\}$ for $H = \frac1{2m}p^2 + U(q)$. What do you recognize?
2. Compute $\{qp, q^ap^b\}$ for integers $a, b \ge 0$.
3. Let $f$ and $g$ be functions of $q$ only. Find $\{f, g\}$ and $\{f, p_ig\}$.
:::
