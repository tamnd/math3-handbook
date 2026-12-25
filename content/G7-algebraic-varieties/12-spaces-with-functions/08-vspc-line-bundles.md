---
title: Line bundles
---

A form of degree $d$ is not a function on $\mathbb{P}^n$, because $F(cx) = c^dF(x)$. But on each page $x_i \ne 0$ the quotient $F/x_i^d$ is a function. On the overlap of two pages the two functions differ by the factor $(x_j/x_i)^d$. So a form is a function whose value changes by a known rule when we turn the page.

## Transition functions

::: definition def:vspc-line-bundle (Line bundle) {lean="none: Mathlib has no varieties as spaces with functions with morphisms between them, so algebraic line bundles have no statement there"}
Let $X$ be a variety. An **algebraic line bundle** on $X$ is a variety $\mathcal{L}$ with a morphism $\pi : \mathcal{L} \to X$ such that each fibre $\mathcal{L}_p = \pi^{-1}(p)$ is a vector space over $k$ of dimension $1$. In addition there must be a finite cover of $X$ by nonempty open sets $U_i$ and isomorphisms $\Phi_i : \pi^{-1}(U_i) \to U_i \times \mathbb{A}^1$ that map each $\mathcal{L}_p$ linearly onto $\{ p \} \times k$.

A *section* of $\mathcal{L}$ is a morphism $s : X \to \mathcal{L}$ with $\pi \circ s = \mathrm{id}_X$. An isomorphism of line bundles on $X$ is an isomorphism of varieties that maps $\mathcal{L}_p$ linearly onto $\mathcal{L}'_p$ for each $p$.
:::

On $U_i \cap U_j$ we have
$$ \Phi_i \circ \Phi_j^{-1}(p, v) = (p, g_{ij}(p) \, v) $$ {#eq:vspc-transition}
with a function $g_{ij}$ without zeros. It is regular, since $g_{ij}(p)$ is the second coordinate of the image of $(p, 1)$. The $g_{ij}$ are the *transition functions*, and they satisfy
$$ g_{ii} = 1 , \qquad g_{ij} \, g_{jl} = g_{il} \quad \text{on } U_i \cap U_j \cap U_l . $$ {#eq:vspc-cocycle}
A section $s$ is given on $U_i$ by a regular function $s_i$, with $\Phi_i(s(p)) = (p, s_i(p))$. So sections of $\mathcal{L}$ are the families of $s_i \in \mathcal{O}_X(U_i)$ with
$$ s_i = g_{ij} \, s_j \quad \text{on } U_i \cap U_j . $$ {#eq:vspc-section}
They form a vector space over $k$. The *trivial* bundle $X \times \mathbb{A}^1$ has all $g_{ij} = 1$, and its sections are the regular functions on $X$.

::: proposition prop:vspc-transition (Bundles from transition functions) {lean="none: Mathlib has no algebraic line bundles on varieties, so bundles from transition functions have no statement there"}
Let $U_1, \dots, U_r$ be a cover of the variety $X$ by nonempty open sets.

1. Regular functions $g_{ij}$ without zeros on $U_i \cap U_j$ with @eq:vspc-cocycle are the transition functions of a line bundle.
2. The line bundles with the transition functions $g_{ij}$ and $g_{ij}'$ are isomorphic if and only if there are regular functions $h_i$ without zeros on $U_i$ with $g_{ij}' = h_i \, g_{ij} \, h_j^{-1}$ for all $i, j$.
:::

::: proof
1. Glue the varieties $U_j \times \mathbb{A}^1$ by $\varphi_{ji}(p, v) = (p, g_{ij}(p)v)$ from the page $j$ to the page $i$. The condition @eq:vspc-triple is @eq:vspc-cocycle. By part 2 of @thm:vspc-gluing the projections to $U_j$ give a morphism $\pi : \mathcal{L} \to X$. The linear structure on a fibre does not depend on the page. $\mathcal{L}$ is separated by the argument that we used for $\tilde{X}$ in @thm:vspc-normalization: over each $U_i$ the space $U_i \times \mathbb{A}^1$ is separated, and $X$ is separated.
2. An isomorphism $\theta$ is given on $U_i$ by $\Phi_i' \circ \theta \circ \Phi_i^{-1}(p, v) = (p, h_i(p)v)$ with a regular function $h_i$ without zeros. From $\Phi_i' \circ \Phi_j'^{-1} = (\Phi_i' \theta \Phi_i^{-1})(\Phi_i \Phi_j^{-1})(\Phi_j' \theta \Phi_j^{-1})^{-1}$ we read off the formula. Conversely, functions $h_i$ with this formula define maps on the pages that agree on the overlaps.
:::

Any two line bundles on $X$ have a common cover: intersect the sets of the two covers. On a common cover the products $g_{ij}g_{ij}'$ satisfy @eq:vspc-cocycle again, and they define the *tensor product* $\mathcal{L} \otimes \mathcal{L}'$. By part 2 its class does not depend on the choices. The classes form a group: the trivial bundle is the unit, and $g_{ij}^{-1}$ gives the inverse. This is the **Picard group of a variety** $X$, written $\operatorname{Pic}(X)$.

## The bundles on projective space

::: definition def:vspc-twist (The bundle $\mathcal{O}(d)$)
Let $n \ge 1$ and $d \in \mathbb{Z}$. The line bundle $\mathcal{O}(d)$ on $\mathbb{P}^n$ has the cover by the sets $U_i = \{ x_i \ne 0 \}$ and the transition functions $g_{ij} = (x_j/x_i)^d$.
:::

::: lean def:vspc-twist
:::

On $\mathbb{P}^1$ with $t = x_1/x_0$ and $s = 1/t$ the only transition function that we need is $g_{01} = t^d$. A section of $\mathcal{O}(1)$ is a pair of polynomials with $s_0(t) = t \, s_1(1/t)$. So $s_0(t) = a + bt$ and $s_1(s) = as + b$, and there are two independent sections. If $(a, b) \ne (0, 0)$, the section has exactly one zero, the point $[b : -a]$.

::: proposition prop:vspc-sections (Sections are forms) {lean="none: this library has only the gluing rule for the sections from forms, not the isomorphism"}
Let $n \ge 1$ and $d \in \mathbb{Z}$. For $F \in S_d$ the functions $s_i = F/x_i^d$ are a section of $\mathcal{O}(d)$ on $\mathbb{P}^n$, and this gives an isomorphism from $S_d$ to the space of the sections. In particular $\mathcal{O}(d)$ has no section except $0$ if $d < 0$.
:::

::: proof
The functions $F/x_i^d$ are regular on $U_i$, and they satisfy @eq:vspc-section. If all are $0$, then $F = 0$. Conversely, let $(s_i)$ be a section. In the field $k(x_0, \dots, x_n)$ we have $x_i^ds_i = x_i^d(x_j/x_i)^ds_j = x_j^ds_j$. So $F = x_i^ds_i$ does not depend on $i$. The regular functions on $U_i$ are the quotients of a form by a power of $x_i$ of the same degree. So $F$ is a quotient of a polynomial by a power of $x_0$, and also one by a power of $x_1$. Since $x_0$ and $x_1$ are different primes of the unique factorization domain $S$, $F$ is a polynomial. It is homogeneous of degree $d$, so $F \in S_d$, and $F = 0$ if $d < 0$.
:::

For $n = 1$ the space has dimension $d + 1$ for $d \ge 0$. A section of $\mathcal{O}(d)$ that is not $0$ has $d$ zeros, counted with multiplicity (@fig:vspc-bundles).

::: figure fig:vspc-bundles {fig=g7-vspc-bundles width=0.95}
Sections of $\mathcal{O}(1)$ and $\mathcal{O}(2)$ on $\mathbb{P}^1$, on both pages, with real points. Above, $s_0 = 1 - t$ and $s_1 = s - 1$ have the common zero $t = s = 1$. Below, $s_0 = t - t^2$ and $s_1 = s - 1$.
:::

We can count the sections a second time, without the proposition. Let the page $U_0$ carry a polynomial $\sum p_et^e$ and the page $U_1$ a polynomial $\sum q_es^e$, both of degree at most $M$. The rule $s_0(t) = t^ds_1(1/t)$ is a system of linear equations for the coefficients: the power $t^e$ gives $p_e = q_{d - e}$, where a coefficient with an index outside $0, \dots, M$ is $0$.

::: algorithm alg:vspc-sections (Sections from the transition function)
Input: $d$, a bound $M \ge d$ with $M \ge 0$, and a prime $p$. Write one equation over $\mathbb{F}_p$ for each power of $t$ that occurs. Return the dimension $2(M + 1) - r$ of the space of the solutions, where $r$ is the rank of the system.
:::

```go file=examples/G7/gluing/gluing.go region=sections
var rows [][]int
for e := min(0, d-M); e <= max(M, d); e++ { // the power t^e
    row := make([]int, 2*(M+1))
    if 0 <= e && e <= M {
        row[e] = 1 // the coefficient p_e
    }
    if i := d - e; 0 <= i && i <= M {
        row[M+1+i] = p - 1 // minus the coefficient q_i
    }
    rows = append(rows, row)
}
return 2*(M+1) - rank(rows, p)
```

With $M = 10$ and $p = 7$ the program returns $d + 1 = \dim S_d$ for $0 \le d \le 6$, and $0$ for $-6 \le d < 0$.

## Line bundles on a curve

Let $C$ be a smooth projective curve and $D$ a divisor on $C$. Let $u$ be a uniformizer at $p \in C$. Then $D$ is the divisor of $u^{n_p(D)}$ near $p$, where $n_p(D)$ is the coefficient of $p$ in $D$: remove the finitely many other zeros and poles of $u$ and points of $D$. So there are a finite open cover $U_i$ and nonzero $f_i \in k(C)$ with $\operatorname{div} f_i = D$ on $U_i$. The $f_i$ are the *local equations* of $D$. The function $f_i/f_j$ has order $0$ at every point of $U_i \cap U_j$, so it is regular there without zeros. The line bundle $\mathcal{O}(D)$ has the transition functions
$$ g_{ij} = \frac{f_i}{f_j} . $$ {#eq:vspc-divisor-bundle}
Its sections are the space $L(D)$ of Chapter 8. Indeed, $s_i = g_{ij}s_j$ means that $f = s_i/f_i$ is the same element of $k(C)$ for all $i$, and $s_i = ff_i$ is regular on $U_i$ exactly when $\operatorname{div} f + D \ge 0$ on $U_i$.

::: theorem thm:vspc-picard (Line bundles are divisor classes) {lean="none: Mathlib has no algebraic line bundles on smooth projective curves and no map from divisors to them, so this isomorphism has no statement there"}
Let $C$ be a smooth projective curve. The map $D \mapsto \mathcal{O}(D)$ induces an isomorphism of groups $\operatorname{Cl}(C) \to \operatorname{Pic}(C)$.
:::

::: proof
*Well defined, and a homomorphism.* Two systems of local equations of $D$ can be compared on a common cover. There $f_i' = h_if_i$ with $h_i$ regular without zeros, so $g_{ij}' = h_ig_{ij}h_j^{-1}$, and the bundles are isomorphic. If $f_i$ and $e_i$ are local equations of $D$ and $E$, then $f_ie_i$ are local equations of $D + E$. So $\mathcal{O}(D + E) \cong \mathcal{O}(D) \otimes \mathcal{O}(E)$.

*The kernel.* If $D = \operatorname{div} f$, then we can take $f_i = f$ for all $i$, and $\mathcal{O}(D)$ is trivial. Conversely, let $\mathcal{O}(D)$ be trivial. Then $1 = h_i(f_i/f_j)h_j^{-1}$ with regular functions $h_i$ without zeros on $U_i$. So $h_if_i = h_jf_j$ is one element $f \in k(C)$ for all $i$, and $\operatorname{div} f = \operatorname{div} f_i = D$ on $U_i$. So $D$ is principal. This shows that the map is defined on $\operatorname{Cl}(C)$ and injective.

*Surjective.* Let $\mathcal{L}$ have the transition functions $g_{ij}$ for the cover $U_1, \dots, U_r$. Since $C$ is irreducible, all intersections are nonempty, and the $g_{ij}$ are nonzero elements of $k(C)$. Put $f_i = g_{i1}$. By @eq:vspc-cocycle $g_{ij}f_j = g_{ij}g_{j1} = g_{i1} = f_i$ on a nonempty open set, so in $k(C)$. Hence $f_i/f_j = g_{ij}$ has no zeros and no poles on $U_i \cap U_j$, and $\operatorname{div} f_i = \operatorname{div} f_j$ there. So there is one divisor $D$ with $D = \operatorname{div} f_i$ on $U_i$ for all $i$. The bundle $\mathcal{O}(D)$ has the transition functions $f_i/f_j = g_{ij}$, and $\mathcal{O}(D) \cong \mathcal{L}$.
:::

On $\mathbb{P}^1$ let $D = d \, q$ with $q = [0 : 1]$, the point $x_0 = 0$. Local equations are $f_0 = 1$ on $U_0$ and $f_1 = (x_0/x_1)^d$ on $U_1$. So $f_0/f_1 = (x_1/x_0)^d$, and $\mathcal{O}(D) = \mathcal{O}(d)$. By @prop:cdiv-line-classes every divisor on $\mathbb{P}^1$ is equivalent to such a $D$. So every line bundle on $\mathbb{P}^1$ is isomorphic to exactly one $\mathcal{O}(d)$, and $\operatorname{Pic}(\mathbb{P}^1) \cong \mathbb{Z}$. The same holds for $\mathbb{P}^n$ with $n \ge 1$ (@exr:vspc-picard-pn).

::: check chk:vspc-line-bundles
1. A section of $\mathcal{O}(3)$ on $\mathbb{P}^1$ has $s_0 = t^2 - t$ on the first page. Find $s_1$. What are the zeros of the section?
2. Show that $\mathcal{O}(d) \otimes \mathcal{O}(e) \cong \mathcal{O}(d + e)$.
3. A line bundle has a section without zeros. Show that it is trivial.
:::
