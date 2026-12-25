---
title: The spaces L(D)
---

## Functions with bounded poles

::: definition def:cdiv-space (The space $L(D)$)
Let $D$ be a divisor on a curve $C$. The **Riemann-Roch space of a curve** $C$ for $D$ is
$$ L(D) = \{ f \in k(C) : f = 0 \ \text{or} \ \operatorname{div} f + D \ge 0 \} , $$ {#eq:cdiv-space}
and $l(D) = \dim_k L(D)$.
:::

::: lean def:cdiv-space
:::

So $f \in L(D)$ means $\operatorname{ord}_p f \ge -n_p(D)$ for all $p$. A positive coefficient of $D$ allows a pole up to this order. A negative coefficient demands a zero. By @eq:cdiv-order-rules $L(D)$ is a vector space over $k$.

On $\mathbb{P}^1$ the space $L(n[\infty])$ consists of the polynomials of degree at most $n$, so $l(n[\infty]) = n + 1$ for $n \ge 0$. On every curve $L(0) = k$, since a function without poles is constant. If $\deg D < 0$, then $L(D) = 0$: a nonzero $f \in L(D)$ would give $0 = \deg \operatorname{div} f \ge -\deg D > 0$.

::: lemma lem:cdiv-one-step (One more point) {lean="none: this library has only the inclusion of the two spaces, not the bounds for the dimension"}
For every divisor $D$ and every point $p$ we have $L(D) \subseteq L(D + p)$ and $l(D) \le l(D + p) \le l(D) + 1$.
:::

::: proof
Let $n = n_p(D)$, and let $t$ be a uniformizer at $p$. For $f \in L(D + p)$ the function $t^{n + 1}f$ is regular at $p$. The map $f \mapsto (t^{n + 1}f)(p)$ from $L(D + p)$ to $k$ is linear. Its kernel consists of the $f$ with $\operatorname{ord}_p f \ge -n$, so it is $L(D)$.
:::

::: proposition prop:cdiv-bound (An upper bound) {lean="none: the Lean files state the step from D to D + p for L(D), but the bound by deg D + 1 needs the dimension of L(D + p)/L(D) at most 1, which needs the residue field at p equal to k"}
If $\deg D \ge -1$, then $l(D) \le \deg D + 1$. In particular $l(D)$ is finite for every divisor $D$.
:::

The proof is @exr:cdiv-bound. The line has equality for all these $D$. Every other curve has a smaller $l(D)$ for some $D$, for example $l(p) = 1$ for each point (@cor:cdiv-one-pole).

If $D - E = \operatorname{div} h$, then $f \mapsto fh$ is an isomorphism $L(D) \to L(E)$, since $\operatorname{div}(fh) + E = \operatorname{div} f + D$. So $l(D)$ depends only on the class of $D$.

## A table for the cubic

::: example ex:cdiv-cubic-table (Bases of $L(nO)$)
Let $C$ be the curve $y^2 = x^3 - x$, with $\operatorname{char} k \ne 2$. By Section 8.1 a function with no pole outside $O$ is $A(x) + B(x)y$, and its pole order at $O$ is the larger one of $2 \deg A$ and $2\deg B + 3$. So $L(nO)$ has a basis of monomials $x^i$ and $x^iy$.

| $n$ | Basis of $L(nO)$ | $l(nO)$ |
| --- | --- | --- |
| $0$ | $1$ | $1$ |
| $1$ | $1$ | $1$ |
| $2$ | $1, x$ | $2$ |
| $3$ | $1, x, y$ | $3$ |
| $4$ | $1, x, y, x^2$ | $4$ |
| $5$ | $1, x, y, x^2, xy$ | $5$ |
| $6$ | $1, x, y, x^2, xy, x^3$ | $6$ |

The seven monomials $1, x, y, x^2, xy, x^3, y^2$ all lie in $L(6O)$. This space has dimension $6$, so there is a linear relation between them. It is the equation $y^2 = x^3 - x$ of the curve.
:::

In @exr:cdiv-genus-one-cubic we turn this around: from the dimensions $l(nO) = n$ we find the equation of a cubic. The same count works for all curves $y^2 = h(x)$ of @ex:cdiv-hyperelliptic-model with $\deg h = 2m + 1$.

::: algorithm alg:cdiv-rr-basis (Basis of $L(nO)$ for $y^2 = h(x)$)
Input: the odd degree $e = 2m + 1$ of a polynomial $h$ with only simple roots, and $n \ge 0$. Output: a basis of $L(nO)$, ordered by the pole order at $O$.

1. List the functions $x^i$ with $i \ge 0$ and $2i \le n$.
2. List the functions $x^iy$ with $i \ge 0$ and $2i + e \le n$.
3. Sort both lists together by the pole orders $2i$ and $2i + e$.
:::

```go file=examples/G7/divisors/divisors.go region=basis
// Monomial is the function x^I y^J, with J = 0 or 1.
type Monomial struct{ I, J, Pole int }

// Basis returns a basis of L(nO) for y^2 = h(x) with deg h = e odd. The
// functions are ordered by the order of their pole at O.
func Basis(e, n int) []Monomial {
    var r []Monomial
    for j := 0; j <= 1; j++ {
        for i := 0; 2*i+e*j <= n; i++ {
            r = append(r, Monomial{i, j, 2*i + e*j})
        }
    }
    sort.Slice(r, func(a, b int) bool { return r[a].Pole < r[b].Pole })
    return r
}
```

The functions without a pole outside $O$ are the $A(x) + B(x)y$, since $k[x, y]/(y^2 - h)$ is the coordinate ring of the affine part. The listed functions have different pole orders, so they are linearly independent, and the leading terms of $A$ and $B$ cannot cancel. This proves that the output is a basis. The pole orders that occur are all even numbers and all odd numbers from $2m + 1$ on. The $m$ odd numbers $1, 3, \dots, 2m - 1$ are missing, and
$$ l(nO) = n + 1 - m \qquad \text{for } n \ge 2m . $$ {#eq:cdiv-hyperelliptic-count}
For $m = 2$ the dimensions are $1, 1, 2, 2, 3, 4, 5$ for $n = 0, \dots, 6$. The tests of the program check these numbers in a second way. They compute the rank of the matrix of the values of all $x^iy^j$ with $2i + ej \le n$ and $j \le 3$ at more than $n$ points over $\mathbb{F}_{101}$. A function in $L(nO)$ with more than $n$ zeros is $0$, so this rank is $l(nO)$.

## Linear systems and maps

Let $l(D) \ge 1$. Each nonzero $f \in L(D)$ gives the effective divisor $\operatorname{div} f + D$, and it gives all effective divisors in the class of $D$. Two functions give the same divisor if and only if they differ by a constant factor. So the set
$$ |D| = \{ E \ge 0 : E \sim D \} $$ {#eq:cdiv-linear-system}
is a projective space of dimension $l(D) - 1$. It is the *complete linear system* of $D$. A point $p$ that lies in every divisor of $|D|$ is a *base point* of $|D|$. By the definition of $L(D - p)$ this means $L(D - p) = L(D)$. So $|D|$ has no base point if and only if $l(D - p) = l(D) - 1$ for every $p \in C$.

A basis $f_0, \dots, f_r$ of $L(D)$ gives the rational map
$$ \varphi_D : C \to \mathbb{P}^r , \qquad p \mapsto [f_0(p) : \dots : f_r(p)] , $$ {#eq:cdiv-map}
which is a morphism by @prop:cdiv-extend. Another basis changes it by a projective transformation. Its image does not lie in a hyperplane, since the $f_i$ are linearly independent.

Suppose that $|D|$ has no base point. Let $p \in C$, $n = n_p(D)$, and let $t$ be a uniformizer at $p$. The functions $g_i = t^nf_i$ are regular at $p$, and they are not all $0$ at $p$. So $\varphi_D = [g_0 : \dots : g_r]$ near $p$. For a linear form $\sum a_iX_i \ne 0$ and $f = \sum a_if_i$ we have $\operatorname{ord}_p \sum a_ig_i = \operatorname{ord}_p f + n$. Hence
$$ \text{the hyperplane } \sum a_iX_i = 0 \text{ cuts out the divisor } \operatorname{div} f + D \text{ of } |D| . $$ {#eq:cdiv-hyperplanes}

::: example ex:cdiv-maps (Three maps)
For $D = d[\infty]$ on $\mathbb{P}^1$ and $d \ge 1$ the map is $t \mapsto [1 : t : \dots : t^d]$, and the image is the rational normal curve of degree $d$. On $y^2 = x^3 - x$ the divisor $2O$ gives $[1 : x]$, a map of degree $2$ to $\mathbb{P}^1$. The divisor $3O$ gives $[1 : x : y]$. This is the plane cubic itself, and the divisors of $|3O|$ are its line sections.
:::

When is $\varphi_D$ an isomorphism onto its image? Two things can go wrong. Two points can have the same image, and the map can have derivative $0$ at a point, as $t \mapsto (t^2, t^3)$ at $0$.

::: lemma lem:cdiv-closed-embedding (Test for an embedding) {lean="none: Mathlib has no morphisms from a smooth projective curve to P^r and no criterion for isomorphisms of curves, so this test has no statement there"}
Let $\varphi : C \to \mathbb{P}^r$ be an injective morphism. Suppose that for each $p \in C$ there is a rational function $g$ on $\mathbb{P}^r$ that is regular at $\varphi(p)$ and has $\operatorname{ord}_p(\varphi^*g) = 1$. Then $C' = \varphi(C)$ is a smooth projective curve, and $\varphi : C \to C'$ is an isomorphism.
:::

::: proof
The image $C'$ is closed (@cor:mrat-image) and irreducible. All fibres of $\varphi : C \to C'$ are single points, so $\varphi$ is a finite morphism (@prop:vdim-finite-fibres). Each point of $C'$ has an affine open neighbourhood $V \subseteq C'$ such that $\varphi^{-1}(V)$ is affine and $B = k[\varphi^{-1}(V)]$ is a finitely generated module over $A = k[V]$. Since $\varphi$ is surjective, $A \to B$ is injective, and we regard $A$ as a subring of $B$. We show $A = B$.

Let $q \in V$, let $\mathfrak{m}$ be its maximal ideal in $A$, and let $p$ be the point over $q$. As in the proof of @thm:cdiv-degree, the maximal ideals of $B_{\mathfrak{m}}$ belong to the points over $q$. There is only one, so $B_{\mathfrak{m}} = \mathcal{O}_{C,p}$. The function $\varphi^*g$ of the hypothesis is a uniformizer at $p$, so $g(q) = 0$ and $\varphi^*g \in \mathfrak{m}A_{\mathfrak{m}}$. Hence $\mathfrak{m}B_{\mathfrak{m}}$ is the maximal ideal of $\mathcal{O}_{C,p}$, and $B_{\mathfrak{m}}/\mathfrak{m}B_{\mathfrak{m}} = k$. This gives $B_{\mathfrak{m}} = A_{\mathfrak{m}} + \mathfrak{m}B_{\mathfrak{m}}$. By Nakayama's lemma (A6, @thm:jrad-nakayama) $B_{\mathfrak{m}} = A_{\mathfrak{m}}$.

So the module $B/A$ is $0$ after localization at every maximal ideal of $A$, and it is $0$ (A7, @prop:lclz-exact-local). Then $\varphi : \varphi^{-1}(V) \to V$ is an isomorphism. These sets $V$ cover $C'$, and $\varphi$ is bijective, so $\varphi^{-1}$ is a morphism. The curve $C'$ is smooth and of dimension $1$, since it is isomorphic to $C$.
:::

::: proposition prop:cdiv-embedding (Embeddings by $|D|$) {lean="none: Mathlib has no maps phi_D of a curve to projective space given by L(D), so the embedding by a linear system has no statement there"}
Let $D$ be a divisor on $C$ with
$$ l(D - p - q) = l(D) - 2 \qquad \text{for all } p, q \in C , \text{ also for } p = q . $$ {#eq:cdiv-embedding}
Then $|D|$ has no base point, and $\varphi_D$ is an isomorphism from $C$ onto a smooth projective curve in $\mathbb{P}^r$ with $r = l(D) - 1$. Its hyperplane sections have degree $\deg D$.
:::

The proof is @exr:cdiv-embedding. The condition for $p \ne q$ separates points, and the condition for $p = q$ separates directions. On the cubic, $2O$ does not satisfy it: if $p = (a, b)$ and $q = (a, -b)$, then $2O - p - q \sim 0$, and $l(2O - p - q) = 1 = l(2O) - 1$. For $3O$ the condition is $l(E) = 1$ for every divisor $E$ of degree $1$. Section 8.7 gives this at once.

::: check chk:cdiv-spaces
1. On $\mathbb{P}^1$ find a basis of $L(2[0] - [1] + [\infty])$.
2. On $y^2 = x^3 - x$ find $L(3O - (0, 0))$ and a basis of $L(4O - 2 \, (0, 0))$.
3. Which points are base points of $|O|$ and of $|3O|$ on this cubic?
:::
