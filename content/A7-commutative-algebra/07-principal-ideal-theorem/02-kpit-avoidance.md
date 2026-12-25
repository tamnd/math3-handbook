---
title: Prime avoidance and height
---

Rings are commutative with $1$. The proofs of this chapter often need an element of an ideal that lies outside finitely many primes. The **prime avoidance lemma** says when one exists.

::: proposition prop:kpit-avoidance (Prime avoidance)
Let $\mathfrak{p}_1, \dots, \mathfrak{p}_n$ be prime ideals of a ring $A$, and $I$ an ideal with $I \subseteq \mathfrak{p}_1 \cup \dots \cup \mathfrak{p}_n$. Then $I \subseteq \mathfrak{p}_i$ for some $i$. Equivalently, if $I \not\subseteq \mathfrak{p}_i$ for every $i$, then some $a \in I$ lies in none of the $\mathfrak{p}_i$.
:::

::: proof
We prove the second form by induction on $n$. For $n = 1$ there is nothing to prove. Let $n \ge 2$, and suppose that $I \not\subseteq \mathfrak{p}_i$ for every $i$. By induction, applied to the $n - 1$ primes other than $\mathfrak{p}_i$, there is $a_i \in I$ that lies in no $\mathfrak{p}_j$ with $j \neq i$. If some $a_i$ lies outside $\mathfrak{p}_i$ too, we are done. Otherwise $a_i \in \mathfrak{p}_i$ for every $i$. Put
$$ a = a_1 + a_2 a_3 \cdots a_n \in I . $$
The product $a_2 \cdots a_n$ lies outside the prime $\mathfrak{p}_1$, since no factor lies in it, while $a_1 \in \mathfrak{p}_1$. So $a \notin \mathfrak{p}_1$. For $j \ge 2$ the product lies in $\mathfrak{p}_j$ and $a_1$ does not, so $a \notin \mathfrak{p}_j$.
:::

::: lean prop:kpit-avoidance
:::

The proof uses that the $\mathfrak{p}_i$ are prime. For ideals that are not prime the statement fails (@exr:kpit-avoidance-fails). @fig:kpit-avoidance shows the two cases.

::: figure fig:kpit-avoidance {fig=a7-kpit-avoidance width=0.75}
Prime avoidance. An ideal $I$ that lies in the union of three primes lies in one of them. In (a) $I$ lies in none of the three, so it is not inside their union: some element $a$ of $I$ avoids them all. In (b) $I$ lies in $\mathfrak{p}_2$.
:::

## The height of an ideal

Chapter 1 defined the height of a prime as the supremum of the lengths of the chains of primes that end at it (@def:prsp-height, @fig:kpit-height). We extend it to all ideals.

::: figure fig:kpit-height {fig=a7-kpit-height width=0.6}
The height of a prime $\mathfrak{p}$. A chain $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \mathfrak{p}_2 = \mathfrak{p}$ that ends at $\mathfrak{p}$ has length $2$, the number of steps. The chain $\mathfrak{p}_0' \subsetneq \mathfrak{p}$ on the left has length $1$. The height is the largest such length.
:::

::: definition def:kpit-ideal-height (Height of an ideal)
Let $I$ be an ideal of a ring $A$. The **height of an ideal** $I$ is
$$ \operatorname{ht}(I) = \inf \{ \operatorname{ht}(\mathfrak{p}) : \mathfrak{p} \text{ prime}, \ I \subseteq \mathfrak{p} \} , $$
a number $0, 1, 2, \dots$ or $\infty$. For $I = A$ the set is empty, and $\operatorname{ht}(A) = \infty$.
:::

::: lean def:kpit-ideal-height
:::

If $\mathfrak{p} \subseteq \mathfrak{q}$ are primes, a chain that ends at $\mathfrak{p}$ extends by $\mathfrak{q}$ when $\mathfrak{p} \neq \mathfrak{q}$, so $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{q})$. Hence for a prime $I$ the definition gives the height of @def:prsp-height. Every prime that contains $I$ contains a prime minimal over $I$, by @prop:prsp-minimal-exist. So the infimum may be taken over the minimal primes of $I$. For a proper ideal the infimum is a minimum, as a nonempty set of values $0, 1, \dots, \infty$ has a least element. In a Noetherian ring there are finitely many minimal primes over $I$ (@thm:prsp-components and the remarks after it).

::: example ex:kpit-two-components (Two components)
In $P = k[x, y, z]$ over a field $k$, the ideal $I = (xy, xz)$ equals $(x) \cap (y, z)$. Its minimal primes are $(x)$, of height $1$, and $(y, z)$, of height $2$, by @cor:nlst-polynomial-dimension and @prop:nlst-catenary. So $\operatorname{ht}(I) = 1$. The zero set is a plane and a line, and the height sees the larger component.
:::

For monomial ideals of $k[x_1, \dots, x_n]$ the minimal primes can be read off. A prime that contains a monomial contains one of its variables. So a prime $\mathfrak{p} \supseteq I$ contains the prime $(T)$, where $T$ is the set of variables in $\mathfrak{p}$, and $T$ meets every generator. The minimal primes of $I$ are thus the ideals $(T)$ for the least such sets $T$. The ideal $(T)$ is prime, and its quotient is a polynomial ring in $n - |T|$ variables. So $\operatorname{ht}((T)) = n - (n - |T|) = |T|$ by @eq:nlst-height-dim.

::: algorithm alg:kpit-monomial-height (Minimal primes of a monomial ideal)
Input: monomials $m_1, \dots, m_r$ of $k[x_1, \dots, x_n]$. Output: the minimal primes of $I = (m_1, \dots, m_r)$, and $\operatorname{ht}(I)$.

1. Run through the sets $T$ of variables in order of size. Keep $T$ when it contains a variable of every $m_j$ and no kept set lies inside it.
2. Output the primes $(T)$ for the kept sets, and the least size of a kept set as $\operatorname{ht}(I)$.

If some $m_j = 1$, then $I$ is the whole ring, no set is kept, and the height is $\infty$. The algorithm tries all $2^n$ sets, so it suits only a small number $n$ of variables.
:::

```go file=examples/A7/height/height.go region=monomial-height
supp := make([]uint, len(gens)) // the variables of each generator, as a bit mask
for g, e := range gens {
    for i, a := range e {
        if a > 0 {
            supp[g] |= 1 << i
        }
    }
}
masks := make([]uint, 0, 1<<n)
for s := uint(0); s < 1<<n; s++ {
    masks = append(masks, s)
}
sort.SliceStable(masks, func(i, j int) bool { return bits.OnesCount(masks[i]) < bits.OnesCount(masks[j]) })
var found []uint
for _, s := range masks { // the sets of variables by size
    covers := true
    for _, g := range supp {
        if g&s == 0 { // the prime of s does not contain this generator
            covers = false
            break
        }
    }
    minimal := true
    for _, t := range found {
        if t&s == t { // a smaller prime lies inside
            minimal = false
            break
        }
    }
    if covers && minimal {
        found = append(found, s)
    }
}
```

The tests in `examples/A7/height/height_test.go` find the minimal primes $(x)$ and $(y, z)$ of @ex:kpit-two-components, and height $2$ for $(xy, yz, xz)$.

## Height and dimension

The inequality of @prop:prsp-height-dim holds for every ideal.

::: proposition prop:kpit-height-dim (Height and dimension)
For every proper ideal $I$ of a ring $A$,
$$ \operatorname{ht}(I) + \dim A/I \le \dim A . $$ {#eq:kpit-height-dim}
:::

::: proof
A chain $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_s$ of primes of $A/I$ comes from a chain $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_s$ of primes of $A$ that contain $I$. Then $\dim A/\mathfrak{p}_0 \ge s$ and $\operatorname{ht}(I) \le \operatorname{ht}(\mathfrak{p}_0)$. By @prop:prsp-height-dim, $\operatorname{ht}(I) + s \le \operatorname{ht}(\mathfrak{p}_0) + \dim A/\mathfrak{p}_0 \le \dim A$. Take the supremum over all chains.
:::

::: lean prop:kpit-height-dim
:::

In an affine domain $A$ over a field equality holds. Indeed, @eq:nlst-height-dim gives $\operatorname{ht}(\mathfrak{p}) = \dim A - \dim A/\mathfrak{p}$ for every prime. Every chain of primes of $A/I$ starts at a prime that contains a minimal prime $\mathfrak{p}$ of $I$. So $\dim A/I$ is the largest $\dim A/\mathfrak{p}$, and $\operatorname{ht}(I)$ is the smallest $\operatorname{ht}(\mathfrak{p})$, over these $\mathfrak{p}$. In other rings the inequality can be strict. In $A = k[x, y, z]/(xy, xz)$ the maximal ideal $\mathfrak{m} = (x - 1, y, z)$ lies on the line of @ex:kpit-two-components and not on the plane. So $\operatorname{ht}(\mathfrak{m}) = 1$ and $\dim A/\mathfrak{m} = 0$, while $\dim A = 2$.

::: check chk:kpit-avoidance
1. In $k[x, y]$, find an element of $(x, y)$ that lies in none of the primes $(x)$, $(y)$ and $(x + y)$.
2. Find the height of the ideal $(x^2, xy)$ of $k[x, y]$.
:::
