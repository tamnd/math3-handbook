---
title: Irreducible sets and generic points
---

Let $A = k[x, y]/(xy)$, the ring of the two axes. Its spectrum is the union of the two closed sets $V(\bar{x})$ and $V(\bar{y})$, the $y$-axis and the $x$-axis. A line does not break up in this way, and this section finds the difference in the primes.

::: definition def:prsp-irreducible (Irreducible space and irreducible component)
A topological space $X$ is an **irreducible topological space** if $X$ is not empty and $X$ is not the union of two closed subsets that both differ from $X$. A subset of $X$ is irreducible when it is irreducible with the topology of a subset. An **irreducible component** of $X$ is an irreducible subset that is contained in no larger irreducible subset.
:::

::: lean def:prsp-irreducible
:::

Taking complements, $X$ is irreducible exactly when $X \ne \emptyset$ and any two nonempty open sets of $X$ meet. Then every nonempty open set is dense. A single point is irreducible. The plane $\mathbb{R}^2$ with its usual topology is not irreducible, since two small disks miss each other.

Two facts serve the whole section.

1. If $Y$ is irreducible, so is its closure $\overline{Y}$. Indeed, let $\overline{Y} = F_1 \cup F_2$ with $F_1$ and $F_2$ closed. Then $Y = (Y \cap F_1) \cup (Y \cap F_2)$, so $Y$ lies in $F_1$, say, and then $\overline{Y} \subseteq F_1$.
2. The union of a nonempty chain $(Y_j)$ of irreducible subsets is irreducible. Let $\bigcup_j Y_j \subseteq F_1 \cup F_2$ with $F_1$ and $F_2$ closed. Each $Y_j$ lies in $F_1$ or in $F_2$. If some $Y_k \not\subseteq F_1$, then every $Y_j \supseteq Y_k$ lies in $F_2$, and every $Y_j \subseteq Y_k$ does too. So the union lies in $F_1$ or in $F_2$.

By fact 2 and Zorn's lemma, each irreducible subset lies in an irreducible component, so $X$ is the union of its components. By fact 1 each component is closed.

::: definition def:prsp-generic-point (Generic point)
Let $Z$ be a closed subset of a topological space. A point $z \in Z$ is a **generic point** of $Z$ if the closure of $\{z\}$ is $Z$.
:::

::: lean def:prsp-generic-point
:::

A set with a generic point is irreducible, by fact 1. In $\mathbb{R}^2$ only the single points have generic points. In a spectrum every irreducible closed set has one, and only one.

::: theorem thm:prsp-irreducible (Primes and irreducible closed sets)
Let $A$ be a ring. A closed subset $Z$ of $\operatorname{Spec} A$ is irreducible exactly when $Z = V(\mathfrak{p})$ for a prime ideal $\mathfrak{p}$. Then $\mathfrak{p} = I(Z)$, and $\mathfrak{p}$ is the only generic point of $Z$. So $\mathfrak{p} \mapsto V(\mathfrak{p})$ is a bijection from $\operatorname{Spec} A$ to the set of the irreducible closed subsets of $\operatorname{Spec} A$.
:::

::: proof
By @eq:prsp-closure-point, $V(\mathfrak{p})$ is the closure of the point $\mathfrak{p}$, so it is irreducible by fact 1, and $\mathfrak{p}$ is a generic point of it.

Conversely, let $Z$ be an irreducible closed set, and put $P = I(Z)$. Then $P \neq A$, since $Z \neq \emptyset$. Let $fg \in P$. Every point of $Z$ contains $fg$, so $Z \subseteq V(fg) = V(f) \cup V(g)$ by @prop:prsp-closed-sets. So $Z$ is the union of the closed sets $Z \cap V(f)$ and $Z \cap V(g)$. As $Z$ is irreducible, one of them is $Z$, say $Z \subseteq V(f)$. Then $f$ vanishes on $Z$, so $f \in P$. Thus $P$ is prime. Since $Z$ is closed, $Z = V(I(Z)) = V(P)$ by @thm:prsp-correspondence.

If $\mathfrak{q}$ is a generic point of $Z = V(\mathfrak{p})$, then $V(\mathfrak{q}) = V(\mathfrak{p})$. Both are radical ideals, so $\mathfrak{q} = \mathfrak{p}$ by @thm:prsp-correspondence. This proves the uniqueness and $\mathfrak{p} = I(Z)$, and the bijection follows.
:::

::: lean thm:prsp-irreducible
:::

So a point of $\operatorname{Spec} A$ is the same as an irreducible closed set. The point $(p)$ of $\operatorname{Spec}\mathbb{Z}[x]$ stands for the fibre over $p$, the point $(x^2 + 1)$ for the curve, and $(0)$ for the whole surface.

## Minimal primes

A prime ideal $\mathfrak{p}$ of $A$ is a **minimal prime ideal** if no prime ideal of $A$ is strictly contained in $\mathfrak{p}$. More generally, a prime is minimal over an ideal $I$ if it contains $I$ and no smaller prime contains $I$. The minimal primes over $I$ are the minimal primes of $A/I$, read back in $A$.

::: proposition prop:prsp-minimal-exist (Every prime contains a minimal prime)
Let $I$ be an ideal of $A$ and $\mathfrak{p}$ a prime that contains $I$. Then $\mathfrak{p}$ contains a prime that is minimal over $I$. In particular, every prime of $A$ contains a minimal prime of $A$.
:::

::: proof
Let $\Sigma$ be the set of the primes $\mathfrak{q}$ with $I \subseteq \mathfrak{q} \subseteq \mathfrak{p}$, ordered by reverse inclusion. It contains $\mathfrak{p}$. Let $(\mathfrak{q}_j)$ be a nonempty chain in $\Sigma$, and let $\mathfrak{q} = \bigcap_j \mathfrak{q}_j$. It contains $I$ and not $1$. Let $ab \in \mathfrak{q}$ with $a \notin \mathfrak{q}$, say $a \notin \mathfrak{q}_k$. Then $b \in \mathfrak{q}_k$, so $b$ lies in each $\mathfrak{q}_j \supseteq \mathfrak{q}_k$. Each $\mathfrak{q}_j \subseteq \mathfrak{q}_k$ does not contain $a$, so it contains $b$. Thus $b \in \mathfrak{q}$, and $\mathfrak{q}$ is prime. It is a bound for the chain in $\Sigma$. By Zorn's lemma, $\Sigma$ has a maximal element for the reverse order, a prime minimal over $I$ inside $\mathfrak{p}$.
:::

::: lean prop:prsp-minimal-exist
:::

::: corollary cor:prsp-minimal-components (Minimal primes and irreducible components)
The irreducible components of $\operatorname{Spec} A$ are the sets $V(\mathfrak{p})$ for the minimal primes $\mathfrak{p}$ of $A$, and their generic points are the minimal primes. In the same way, the irreducible components of $V(I)$ are the sets $V(\mathfrak{p})$ for the primes $\mathfrak{p}$ minimal over $I$.
:::

::: proof
The components are closed and irreducible, so each is $V(\mathfrak{p})$ for a prime $\mathfrak{p}$ by @thm:prsp-irreducible. Since $V(\mathfrak{p}) \subseteq V(\mathfrak{q})$ exactly when $\mathfrak{q} \subseteq \mathfrak{p}$, the set $V(\mathfrak{p})$ is maximal among the irreducible closed sets exactly when $\mathfrak{p}$ is minimal. Each irreducible set lies in its closure, which is irreducible. So the maximal irreducible sets are the maximal irreducible closed sets. For $V(I)$, apply this to $A/I$ with @prop:prsp-functorial.
:::

::: lean cor:prsp-minimal-components
:::

Since every prime contains a minimal one, @cor:prsp-radical-primes gives $\operatorname{nil}(A) = \bigcap \mathfrak{p}$ over the minimal primes $\mathfrak{p}$.

::: example ex:prsp-axes (The two axes)
Let $A = k[x, y]/(xy)$. Its primes are the images of the primes of $k[x, y]$ that contain $xy$, that is, the primes that contain $x$ or $y$. Every such prime contains $(x)$ or $(y)$, and both are prime. So the minimal primes of $A$ are $(\bar{x})$ and $(\bar{y})$. The components of $\operatorname{Spec} A$ are $V(\bar{x})$, the $y$-axis, and $V(\bar{y})$, the $x$-axis, with the generic points $(\bar{x})$ and $(\bar{y})$ (@fig:prsp-axes). The nilradical is $(x) \cap (y) = (xy)$ modulo $(xy)$, which is $0$, so $A$ is reduced.
:::

::: figure fig:prsp-axes {fig=a7-prsp-axes width=0.85}
$\operatorname{Spec} k[x, y]/(xy)$, drawn by its real points. It has two irreducible components, the $y$-axis $V(\bar{x})$ and the $x$-axis $V(\bar{y})$, with the generic points $(\bar{x})$ and $(\bar{y})$, drawn as clouds along the lines. They meet in the closed point $(\bar{x}, \bar{y})$.
:::

The same method works for every ideal generated by monomials. Let $I = (xy, xz)$ in $k[x, y, z]$. A prime contains $xy$ and $xz$ exactly when it contains $x$, or contains $y$ and $z$. So the minimal primes over $I$ are $(x)$ and $(y, z)$, a plane and a line, and $\operatorname{rad}(I) = (x) \cap (y, z) = (xy, xz)$.

## Minimal primes of a monomial ideal

Let $I$ be generated by monomials $m_1, \dots, m_r$ in $k[x_1, \dots, x_n]$, none of them $1$. The support of $m_j$ is the set of the variables that occur in it. For a set $T$ of variables, the ideal $(x_i : i \in T)$ is prime, since the quotient by it is a polynomial ring in the other variables, a domain.

A prime $\mathfrak{p}$ contains $m_j$ exactly when it contains a variable of the support of $m_j$. So if $\mathfrak{p} \supseteq I$, then the set $T$ of the variables in $\mathfrak{p}$ meets every support, and $(x_i : i \in T) \subseteq \mathfrak{p}$. Hence the minimal primes over $I$ are the ideals $(x_i : i \in T)$ for the sets $T$ that meet every support and are minimal with this property. These sets are the minimal vertex covers of the hypergraph whose edges are the supports.

::: algorithm alg:prsp-components (The minimal primes of a monomial ideal)
Input: the exponent vectors of monomials $m_1, \dots, m_r$ in $n$ variables. Output: the minimal primes over $I = (m_1, \dots, m_r)$, as sets $T$ of variables.

1. If some $m_j$ is $1$, return no primes, since $I = (1)$.
2. Compute the support of each $m_j$.
3. Run over the subsets $T$ of $\{1, \dots, n\}$ in order of size. Keep $T$ when it meets every support and contains no set kept before.
4. Return the kept sets.
:::

A smaller cover inside $T$ would come earlier, so the kept sets are the minimal covers. The run tests $2^n$ subsets, which suits small $n$. The program stores sets of variables as bit masks.

```go file=examples/A7/spec/spec.go region=components
var supports []uint
for _, m := range gens {
    var s uint // the variables that occur in the generator m
    for i, e := range m {
        if e > 0 {
            s |= 1 << i
        }
    }
    if s == 0 {
        return nil // a generator 1: the ideal is the whole ring
    }
    supports = append(supports, s)
}
var kept []uint
for size := 0; size <= n; size++ {
    for S := uint(0); S < 1<<n; S++ {
        if bits.OnesCount(S) != size {
            continue
        }
        covers := true // (x_i : i in S) contains every generator
        for _, s := range supports {
            if s&S == 0 {
                covers = false
                break
            }
        }
        smaller := false // S contains a cover found before, so its prime is not minimal
        for _, T := range kept {
            if T&S == T {
                smaller = true
                break
            }
        }
        if covers && !smaller {
            kept = append(kept, S)
        }
    }
}
```

The tests check $(xy, xz)$, $(xy)$, $(x^2, xy)$ and $(xy, yz, xz)$. The last has the three minimal primes $(x, y)$, $(x, z)$ and $(y, z)$, the three coordinate axes of space.

@fig:prsp-spec-plane collects the points of $\operatorname{Spec} k[x, y]$ for an algebraically closed field $k$: closed points, the generic points of irreducible curves, and the generic point $(0)$ of the plane. Chapter 6 proves that there are no other points.

::: figure fig:prsp-spec-plane {fig=a7-prsp-spec-plane width=0.85}
$\operatorname{Spec} k[x, y]$ for an algebraically closed field $k$. The closed points $(x - a, y - b)$ are the points of the plane. Each irreducible curve $f = 0$ has a generic point $(f)$, drawn as a cloud along it. The generic point $(0)$ of the plane lies in no proper closed set.
:::

::: pitfall
Real pictures can mislead. In $\mathbb{R}[x, y]$ the set $V(x^2 + y^2)$ is irreducible, with the generic point $(x^2 + y^2)$, but its only real point is the origin. It also contains closed points such as $(x - 1, y^2 + 1)$. And $V(x^2 + y^2 + 1)$ has no real points, yet it is not empty.
:::

::: check chk:prsp-irreducible
1. Is $\operatorname{Spec}\mathbb{Z}/12$ irreducible? Find its components.
2. Find the minimal primes over $(x^2 y, x y^3)$ in $k[x, y]$.
3. Find the generic point of $V(y - x^2)$ in $\operatorname{Spec}\mathbb{C}[x, y]$, and one closed point of it.
:::
