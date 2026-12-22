---
title: Hyperplanes and interpolation
---

This section uses duality for two concrete tasks. The first is to describe the solution set of a linear system as an intersection of kernels of functionals. The second is to fit a polynomial through given values and to integrate it. Both come down to one fact: a basis of $V^{*}$ has a dual basis in $V$.

## Hyperplanes

N2 defines a [[hyperplane>|hyperplane]] through the origin of $\mathbb{R}^n$ as the set of the solutions of one equation $a \cdot x = 0$ with $a \neq 0$. In the language of this chapter, it is the kernel of a nonzero functional. That description works in every vector space.

::: proposition prop:dual-hyperplane (Hyperplanes are kernels of functionals)
Let $H$ be a subspace of $V$. Then $H$ is the kernel of a nonzero functional exactly when $H$ has codimension 1. Two nonzero functionals have the same kernel exactly when each is a nonzero multiple of the other.
:::

::: proof
If $\varphi \neq 0$, then $V / \ker \varphi \cong F$, as @sec:dual-functionals showed, so $\ker \varphi$ has codimension 1. Conversely, if $V/H$ has dimension 1, pick an isomorphism $\lambda \colon V/H \to F$. With the quotient map $q \colon V \to V/H$, the functional $\varphi = \lambda \circ q$ is nonzero and has kernel $H$.

Let $\varphi$ and $\psi$ be nonzero with the same kernel $H$, and pick $v$ with $\varphi(v) \neq 0$. Then $v \notin H$, and $V = H + Fv$ since $H$ has codimension 1. The functional $\psi - \frac{\psi(v)}{\varphi(v)} \varphi$ is zero on $H$ and on $v$, so it is zero. Here $\psi(v) \neq 0$, because $v \notin \ker \psi$.
:::

::: lean prop:dual-hyperplane
:::

Now take $m$ functionals $\varphi_1, \dots, \varphi_m$ on a space $V$ of dimension $n$. The solution set of the homogeneous system
$$ \varphi_1(v) = 0, \quad \dots, \quad \varphi_m(v) = 0 $$
is the intersection of the kernels, the common zero set $Z(U)$ of the span $U$ of the $\varphi_i$. By the proof of @prop:dual-annihilator-match, its dimension is $n - \dim U$. In words: each equation that is independent of the earlier ones cuts the dimension by 1. Equations that are combinations of earlier ones cut nothing. This is rank-nullity again, seen from the side of the equations.

::: example ex:dual-two-planes (Two planes meet in a line)
In $\mathbb{R}^3$ take $\varphi_1 = x - z$ and $\varphi_2 = y - z$. They are independent, so the system $\varphi_1 = \varphi_2 = 0$ has a solution set of dimension $3 - 2 = 1$. It is the line spanned by $(1, 1, 1)$, which lies in both kernels. Adding the equation $x - y = 0$ changes nothing, since $x - y = \varphi_1 - \varphi_2$. @fig:dual-hyperplanes-meet draws the two planes and their line.
:::

::: figure fig:dual-hyperplanes-meet {fig=a2-dual-hyperplanes-meet width=0.55}
The kernels of $\varphi_1 = x - z$ and $\varphi_2 = y - z$ are two planes through the origin of $\mathbb{R}^3$. They meet in the line spanned by $(1, 1, 1)$, the solution set of the two equations.
:::

The line is $Z(U)$ for the plane $U$ of functionals spanned by $\varphi_1$ and $\varphi_2$. Since $x - z = (x - y) + (y - z)$, this $U$ is the annihilator $L^0$ of @ex:dual-annihilator-line, and indeed $Z(L^0) = L$.

## Lagrange interpolation as a dual basis

Let $\mathcal{P}_n$ be the space of polynomials over $F$ of degree at most $n$. It has dimension $n + 1$. Fix $n + 1$ distinct nodes $t_0, \dots, t_n$ in $F$. The evaluations $\operatorname{ev}_{t_0}, \dots, \operatorname{ev}_{t_n}$ are $n + 1$ functionals on $\mathcal{P}_n$. If they form a basis of $\mathcal{P}_n^{*}$, then by @thm:dual-double-dual they are the dual basis of exactly one basis of $\mathcal{P}_n$: polynomials $l_0, \dots, l_n$ with $l_i(t_j) = \delta_{ij}$. Such polynomials are easy to write down:
$$ l_i(x) = \prod_{k \neq i} \frac{x - t_k}{t_i - t_k} . $$ {#eq:dual-lagrange}
The product has $n$ factors of degree 1, so $l_i$ lies in $\mathcal{P}_n$. At $x = t_i$ each factor is 1. At another node $t_j$ the factor with $k = j$ is 0.

::: definition def:dual-lagrange-basis (Lagrange basis)
The polynomials $l_0, \dots, l_n$ of @eq:dual-lagrange form the **Lagrange basis** of $\mathcal{P}_n$ for the nodes $t_0, \dots, t_n$.
:::

::: lean def:dual-lagrange-basis
:::

::: proposition prop:dual-lagrange (Lagrange interpolation)
Let $t_0, \dots, t_n$ be distinct elements of $F$. The polynomials $l_0, \dots, l_n$ form a basis of $\mathcal{P}_n$, and the evaluations $\operatorname{ev}_{t_0}, \dots, \operatorname{ev}_{t_n}$ form its dual basis. Hence for every $p$ in $\mathcal{P}_n$ and every functional $\Lambda$ on $\mathcal{P}_n$
$$ p = \sum_{i=0}^{n} p(t_i) \, l_i , \qquad \Lambda = \sum_{i=0}^{n} \Lambda(l_i) \, \operatorname{ev}_{t_i} . $$ {#eq:dual-lagrange-expansions}
:::

::: proof
The $l_i$ are independent: if $\sum_i c_i l_i = 0$, evaluate at $t_j$ to get $c_j = 0$. They are $n + 1$ independent vectors in a space of dimension $n + 1$, so they form a basis. The equations $\operatorname{ev}_{t_j}(l_i) = l_i(t_j) = \delta_{ij}$ say that the evaluations are the dual basis. The two formulas are @eq:dual-expansions for this pair of bases.
:::

::: lean prop:dual-lagrange
:::

The first formula of @eq:dual-lagrange-expansions is the interpolation theorem of S17 (@thm:rft-interpolation), now over any field. Given values $y_0, \dots, y_n$, the polynomial $\sum_i y_i l_i$ is the only one in $\mathcal{P}_n$ with these values at the nodes. The proof here needs no uniqueness argument with roots: uniqueness is the independence of the evaluations. @fig:dual-lagrange-basis shows the Lagrange basis for the nodes 0, 1, 2, 3.

::: figure fig:dual-lagrange-basis {fig=a2-dual-lagrange-basis width=0.85}
The Lagrange basis of $\mathcal{P}_3$ for the nodes 0, 1, 2, 3. The cubic $l_i$ takes the value 1 at the node $i$ and 0 at the other three nodes. For example $l_0 = 1 - \frac{11}{6} x + x^2 - \frac{1}{6} x^3$.
:::

The program computes the coefficients of each $l_i$ by multiplying out the product @eq:dual-lagrange, over any field of Chapter 1. Each $l_i$ costs about $n^2$ field operations.

::: algorithm alg:dual-lagrange (Lagrange basis and quadrature weights)
1. for $i = 0, \dots, n$
2. | set $p = 1$ and $d = 1$
3. | for each $k \neq i$
4. | | replace $p$ by $p \cdot (x - t_k)$ and $d$ by $d \cdot (t_i - t_k)$
5. | set $l_i = p / d$
6. | set the weight $w_i = \Lambda(l_i)$ for the functional $\Lambda$ to be written in the evaluations
7. return $l_0, \dots, l_n$ and $w_0, \dots, w_n$
:::

```go file=examples/A2/dual/dual.go region=lagrange
for i := 0; i < n; i++ {
    p := []E{f.One()} // the product of (x - t_k) over k != i
    den := f.One()    // the product of (t_i - t_k) over k != i
    for k := 0; k < n; k++ {
        if k == i {
            continue
        }
        q := make([]E, len(p)+1)
        for j := range q {
            q[j] = f.Zero()
        }
        for j, c := range p { // q = p * (x - t_k)
            q[j+1] = f.Add(q[j+1], c)
            q[j] = f.Add(q[j], f.Neg(f.Mul(t[k], c)))
        }
        p = q
        den = f.Mul(den, f.Add(t[i], f.Neg(t[k])))
    }
    inv := f.Inv(den) // nonzero, since the nodes are distinct
    for j := range p {
        p[j] = f.Mul(inv, p[j])
    }
    l[i] = p
}
```

## Quadrature rules

The second formula of @eq:dual-lagrange-expansions says that every functional on $\mathcal{P}_n$ is a combination of the evaluations at the nodes. Take for $\Lambda$ the integral over $[a, b]$, on real polynomials. Then
$$ \int_a^b p(x) \, dx = \sum_{i=0}^{n} w_i \, p(t_i) , \qquad w_i = \int_a^b l_i(x) \, dx , $$ {#eq:dual-quadrature}
for every $p$ of degree at most $n$. A formula of this form is a quadrature rule. The weights $w_i$ are the coordinates of the integral in the dual basis of evaluations, so they exist and are unique.

::: example ex:dual-simpson (Simpson's rule)
Take $[a, b] = [0, 1]$ and the nodes $0, \frac12, 1$. Then $l_0 = 2(x - \frac12)(x - 1)$, $l_1 = -4x(x - 1)$ and $l_2 = 2x(x - \frac12)$. Their integrals are
$$ w_0 = 2 \Big( \frac13 - \frac34 + \frac12 \Big) = \frac16 , \qquad w_1 = -4 \Big( \frac13 - \frac12 \Big) = \frac23 , \qquad w_2 = \frac16 , $$
the last by symmetry. So
$$ \int_0^1 p(x) \, dx = \frac{p(0) + 4p(\frac12) + p(1)}{6} $$
for every $p$ of degree at most 2. This is [[simpson-rule>|Simpson's rule]] of N1. @fig:dual-simpson shows that it is exact on a cubic too.
:::

The rule is exact on cubics too, for a reason that duality makes plain. The cubic $c(x) = x(x - \frac12)(x - 1)$ is 0 at all three nodes, so the rule gives 0 for it. Its integral is $\frac14 - \frac12 + \frac14 = 0$ as well. The polynomials of degree at most 2 together with $c$ span $\mathcal{P}_3$, and both sides of the rule are linear. So the rule is exact on $\mathcal{P}_3$. On $x^4$ it fails: the rule gives $\frac{0 + 4/16 + 1}{6} = \frac{5}{24}$, while the integral is $\frac15$.

::: figure fig:dual-simpson {fig=a2-dual-simpson width=0.8}
A cubic $g = \frac12 + 3x - 6x^2 + \frac72 x^3$ and the parabola $p$ that agrees with $g$ at $0$, $\frac12$ and $1$. The difference $g - p$ is a multiple of $x(x - \frac12)(x - 1)$, whose integral over $[0, 1]$ is 0. So the shaded area under $g$ equals the area under $p$, and Simpson's rule gives both.
:::

The figure shows this for one cubic. The tests of the Go package check the weights $\frac16, \frac23, \frac16$, the exactness on $1, x, x^2, x^3$, and the value $\frac{5}{24}$ for $x^4$, all in exact rational arithmetic.

::: pitfall pit:dual-equal-nodes (More nodes do not always help)
@eq:dual-quadrature is exact on $\mathcal{P}_n$ for any $n + 1$ distinct nodes. It is tempting to take many evenly spaced nodes. For large $n$ some weights become negative and large, and rounding errors in the values $p(t_i)$ are then multiplied by large numbers. Practical rules use few nodes on many short intervals, or nodes placed with care, as in the Gauss rules of a level 3 exercise.
:::

::: check chk:dual-interpolation
1. Find the Lagrange basis of $\mathcal{P}_1$ for the nodes 0 and 1, and write $p(x) = 3 + 5x$ in it.
2. Write the functional $p \mapsto p(2)$ on $\mathcal{P}_1$ as a combination of $\operatorname{ev}_0$ and $\operatorname{ev}_1$.
3. Find the weights of the rule $\int_0^1 p = w_0 p(0) + w_1 p(1)$ that is exact on $\mathcal{P}_1$. Which rule of N1 is it?
:::
