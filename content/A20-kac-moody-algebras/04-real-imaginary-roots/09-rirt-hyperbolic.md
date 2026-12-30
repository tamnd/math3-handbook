---
title: Beyond the affine case
---

For the hyperbolic matrix $(2, -3; -3, 2)$ the real and the imaginary roots have exact descriptions by one quadratic form. The multiplicities of the imaginary roots have no known closed formula.

Let $A = (2, -3; -3, 2)$, of hyperbolic type (@def:gcmx-hyperbolic). It is symmetric, so the standard form with $\varepsilon_1 = \varepsilon_2 = 1$ has $(\alpha_i \mid \alpha_j) = a_{ij}$. Write $(x, y) = x\alpha_1 + y\alpha_2$. Then
$$ ((x, y) \mid (x, y)) = 2q(x, y), \qquad q(x, y) = x^2 - 3xy + y^2 , $$ {#eq:rirt-hyperbolic-form}
and $r_1(x, y) = (3y - x, y)$, $r_2(x, y) = (x, 3x - y)$. If $x$ and $y$ are nonzero with opposite signs, then $q(x, y) \ge 1 + 1 + 3 = 5$.

## Real roots

The real roots are the $(x, y) \in \mathbb{Z}^2$ with $q(x, y) = 1$. Indeed, this set $S$ satisfies @lem:rirt-real-test: it contains $\alpha_1$ and $\alpha_2$; $W$ keeps $q$; a point of $S$ has no coordinates of opposite signs; and $(x, 0) \in S$ forces $x = \pm 1$.

Let $u_0 = 0$, $u_1 = 1$ and $u_{k+1} = 3u_k - u_{k-1}$, so $u_k = 0, 1, 3, 8, 21, 55, \dots$. These are the Fibonacci numbers $F_{2k}$. The positive real roots are the pairs $(u_k, u_{k+1})$ and $(u_{k+1}, u_k)$ with $k \ge 0$. First, $r_2(u_{k+1}, u_k) = (u_{k+1}, u_{k+2})$ and $r_1(u_k, u_{k+1}) = (u_{k+2}, u_{k+1})$, so all these pairs lie in $W\Pi$. Conversely let $(x, y)$ be a positive real root of height at least $2$, with $x < y$; the case $x > y$ is symmetric, and $x = y$ gives $q = -x^2$. The two solutions $y$ of $q(x, y) = 1$ have the sum $3x$, and the smaller one is $(3x - \sqrt{5x^2 + 4})/2 < x$. So $y$ is the larger one, and $r_2(x, y) = (x, 3x - y)$ has the second coordinate $(3x - \sqrt{5x^2 + 4})/2$, which lies in $[0, x)$. By induction on the height, $(x, 3x - y) = (u_{k+1}, u_k)$ for some $k$, so $(x, y) = (u_{k+1}, u_{k+2})$. The first eight positive real roots are
$$ (1, 0),\ (0, 1),\ (1, 3),\ (3, 1),\ (3, 8),\ (8, 3),\ (8, 21),\ (21, 8) . $$
@fig:rirt-fibonacci shows them on the hyperbola $q = 1$. The test `TestFibonacci` compares the real roots found by reflections up to height $3000$ with these pairs.

```go file=examples/A20/roots/roots_test.go region=fibonacci
h := 3000
re := RealRoots(hyp3, h)
want := map[string]bool{}
for k := 0; 2*k+2 < len(fib); k++ {
    x, y := fib[2*k], fib[2*k+2]
    if x+y <= h {
        want[Root{x, y}.key()] = true
        want[Root{y, x}.key()] = true
    }
}
if len(re) != len(want) {
    t.Errorf("%d real roots, want %d", len(re), len(want))
}
for _, v := range re {
    if !want[v.key()] || v[0]*v[0]-3*v[0]*v[1]+v[1]*v[1] != 1 {
        t.Errorf("unexpected real root %v", v)
    }
}
```

::: figure fig:rirt-fibonacci {fig=a20-rirt-fibonacci width=0.8}
The roots of $(2, -3; -3, 2)$. The real roots $(1, 0)$, $(0, 1)$, $(1, 3)$, $(3, 1)$, $(3, 8)$, $(8, 3)$ lie on the hyperbola $q = 1$. The positive imaginary roots up to height $12$ (small points) lie between the lines $q = 0$ (dashed), which have the slopes $(3 \pm \sqrt5)/2$.
:::

## Imaginary roots

Here $\mathcal{K}$ is the set of $(x, y)$ with $x, y \ge 1$, $2x \le 3y$ and $2y \le 3x$. The positive imaginary roots are the $(x, y) \in Q_+$ with $q(x, y) < 0$. Indeed, by @cor:rirt-imaginary-length an imaginary root has $q \le 0$, and $q(x, y) = 0$ has no solution other than $0$ in integers, since $x/y$ would be a rational root of $t^2 - 3t + 1$, and both roots of this polynomial are irrational. Conversely let $\gamma \in Q_+$ with $q(\gamma) < 0$. Then both coordinates are at least $1$. If $\gamma \notin \mathcal{K}$, some $\langle \gamma, \alpha_i^\vee \rangle > 0$, and $r_i\gamma$ has a smaller height, the same $q$, and one coordinate of $\gamma$. Since $q(r_i\gamma) < 0$, its coordinates do not have opposite signs, so $r_i\gamma \in Q_+$. After finitely many steps we reach $\mathcal{K}$, so $\gamma \in W\mathcal{K}$ is a root by @thm:rirt-imaginary.

The multiplicities come from the program of Chapter 2. The table lists all roots with $x \ge y \ge 1$ and height at most $12$; the values at $(y, x)$ are the same, by the symmetry of $A$.

| Root | $q$ | mult | Root | $q$ | mult |
| --- | --- | --- | --- | --- | --- |
| $(1, 1)$ | $-1$ | $1$ | $(5, 4)$ | $-19$ | $9$ |
| $(2, 1)$ | $-1$ | $1$ | $(5, 5)$ | $-25$ | $16$ |
| $(2, 2)$ | $-4$ | $1$ | $(6, 3)$ | $-9$ | $3$ |
| $(3, 1)$ | $1$ | $1$ | $(6, 4)$ | $-20$ | $9$ |
| $(3, 2)$ | $-5$ | $2$ | $(6, 5)$ | $-29$ | $23$ |
| $(3, 3)$ | $-9$ | $3$ | $(6, 6)$ | $-36$ | $39$ |
| $(4, 2)$ | $-4$ | $1$ | $(7, 3)$ | $-5$ | $2$ |
| $(4, 3)$ | $-11$ | $4$ | $(7, 4)$ | $-19$ | $9$ |
| $(4, 4)$ | $-16$ | $6$ | $(7, 5)$ | $-31$ | $27$ |
| $(5, 2)$ | $-1$ | $1$ | $(8, 3)$ | $1$ | $1$ |
| $(5, 3)$ | $-11$ | $4$ | $(8, 4)$ | $-16$ | $6$ |

The table leaves out the points with $q > 0$ and $q \neq 1$, such as $(4, 1)$, $(6, 2)$ and $(9, 3)$. The program finds the dimension $0$ at all of them. Roots in one $W$-orbit have the same multiplicity by @thm:rirt-weyl-roots, and the table shows several such pairs: $r_1(4, 2) = (2, 2)$, $r_1(6, 3) = (3, 3)$, $r_1(5, 3) = (4, 3)$, $r_1(8, 4) = (4, 4)$ and $r_1(7, 4) = (5, 4)$. In each $W$-orbit of imaginary roots the multiplicity is fixed by the element of $\mathcal{K}$, but $\mathcal{K}$ is infinite.

Carbone, Freyn and Lee state an open problem: find an effective closed formula for the dimensions of the imaginary root spaces of hyperbolic and other indefinite Kac-Moody algebras [@carbonefreynlee2014, p. 2]. No answer is known to us on 30 December 2026. A preprint of 2025 by Kleinschmidt, Malcha and Nicolai studies one hyperbolic algebra of rank $3$ up to level $5$, but it gives no closed formula [@kleinschmidtmalchanicolai2025].

::: check chk:rirt-hyperbolic
1. Find the next two positive real roots after $(21, 8)$ and $(8, 21)$.
2. Is $(9, 4)$ a root? If so, is it real or imaginary?
:::
