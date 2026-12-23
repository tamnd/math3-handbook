---
title: The splitting field of x⁴ − 2
---

The splitting field of $x^4 - 2$ over $\mathbb{Q}$ is the standard test of the fundamental theorem. Its group is the dihedral group of order 8, with ten subgroups, and four of these subgroups are not normal. This section finds all ten fields and checks part 3 of @thm:ftgt-fundamental on them.

## The group

Let $\delta = \sqrt[4]{2}$, the real positive root. The roots of $x^4 - 2$ are $\delta, i\delta, -\delta, -i\delta$, so the splitting field is $L = \mathbb{Q}(\delta, i)$. By @exr:splf-x4-minus-2 it has degree 8 over $\mathbb{Q}$: first $[\mathbb{Q}(\delta) : \mathbb{Q}] = 4$ by Eisenstein, then $i \notin \mathbb{Q}(\delta) \subset \mathbb{R}$. As a splitting field of a separable polynomial, $L$ is Galois over $\mathbb{Q}$ by @thm:ftgt-galois-equiv, and $\lvert G\rvert = 8$ for $G = \operatorname{Gal}(L/\mathbb{Q})$.

An automorphism sends $\delta$ to one of the four roots and $i$ to $\pm i$. That gives at most 8 choices, so each choice occurs. Let
$$ \sigma : \delta \mapsto i\delta, \ i \mapsto i, \qquad \tau : \delta \mapsto \delta, \ i \mapsto -i . $$
Then $\sigma$ has order 4 and $\tau$, complex conjugation, has order 2. On the generators, $\tau\sigma\tau(\delta) = \tau\sigma(\delta) = \tau(i\delta) = -i\delta = \sigma^{-1}(\delta)$, and both sides fix $i$. So $\tau\sigma\tau = \sigma^{-1}$, and $G$ is the dihedral group $D_4$ of @def:grp-dihedral, with elements $\sigma^k$ and $\sigma^k\tau$ for $0 \le k \le 3$.

The roots lie at the corners of a square in $\mathbb{C}$, and $G$ acts on them as the symmetries of that square (@fig:ftgt-x4-minus-2-square). The quarter turn is $\sigma$. The four reflections are $\tau$ and $\sigma^2\tau$, in the two axes, and $\sigma\tau$ and $\sigma^3\tau$, in the two diagonals.

::: figure fig:ftgt-x4-minus-2-square {fig=a5-ftgt-x4-minus-2-square width=0.6}
The four roots of $x^4 - 2$ at the corners of a square. The automorphism $\sigma$ turns the square a quarter turn. Complex conjugation $\tau$ reflects it in the real axis, $\sigma^2\tau$ in the imaginary axis, and $\sigma\tau$ and $\sigma^3\tau$ in the diagonals.
:::

For instance, $\sigma\tau(\delta) = \sigma(\delta) = i\delta$ and $\sigma\tau(i\delta) = \sigma(-i\delta) = \delta$. So $\sigma\tau$ swaps $\delta$ and $i\delta$, and it fixes their sum $(1 + i)\delta$.

## The ten fields

::: proposition prop:ftgt-d4 (The fields of Q(∜2, i)) {lean="none: the statement lists the intermediate fields of a concrete extension of Q, a computation Mathlib does not carry out"}
The group $D_4 = \langle\sigma, \tau\rangle$ has ten subgroups, and $L = \mathbb{Q}(\delta, i)$ has ten intermediate fields. They match as follows.

| order | subgroup $H$ | field $L^H$ | degree over $\mathbb{Q}$ | normal |
|---|---|---|---|---|
| 1 | $\{1\}$ | $L$ | 8 | yes |
| 2 | $\langle\sigma^2\rangle$ | $\mathbb{Q}(\sqrt 2, i)$ | 4 | yes |
| 2 | $\langle\tau\rangle$ | $\mathbb{Q}(\delta)$ | 4 | no |
| 2 | $\langle\sigma^2\tau\rangle$ | $\mathbb{Q}(i\delta)$ | 4 | no |
| 2 | $\langle\sigma\tau\rangle$ | $\mathbb{Q}((1 + i)\delta)$ | 4 | no |
| 2 | $\langle\sigma^3\tau\rangle$ | $\mathbb{Q}((1 - i)\delta)$ | 4 | no |
| 4 | $\langle\sigma^2, \tau\rangle$ | $\mathbb{Q}(\sqrt 2)$ | 2 | yes |
| 4 | $\langle\sigma\rangle$ | $\mathbb{Q}(i)$ | 2 | yes |
| 4 | $\langle\sigma^2, \sigma\tau\rangle$ | $\mathbb{Q}(i\sqrt 2)$ | 2 | yes |
| 8 | $D_4$ | $\mathbb{Q}$ | 1 | yes |

The last column says whether $H$ is normal in $D_4$, which by @thm:ftgt-fundamental is the same as $L^H$ being Galois over $\mathbb{Q}$.
:::

::: proof
The subgroups first. By Lagrange's theorem their orders are 1, 2, 4 or 8. Each element of order 2 gives one subgroup of order 2. These elements are $\sigma^2$ and the four reflections, so there are five such subgroups. A subgroup of order 4 is cyclic or a Klein four-group. The only elements of order 4 are $\sigma$ and $\sigma^3$, which give $\langle\sigma\rangle$. A Klein four-group consists of $1$ and three commuting elements of order 2. A reflection commutes with $\sigma^2$, which is central, and with the reflection in the perpendicular axis, and with nothing else of order 2. So the Klein four-groups are $\{1, \sigma^2, \tau, \sigma^2\tau\}$ and $\{1, \sigma^2, \sigma\tau, \sigma^3\tau\}$. With $\{1\}$ and $D_4$ that makes ten.

For the fields, it suffices to check that each listed field is fixed by $H$ and has degree $[G : H]$. Then it lies in $L^H$, and both have degree $[G : H]$ over $\mathbb{Q}$ by @thm:ftgt-fundamental. Take the five subgroups of order 2, of index 4. The generator $\sigma^2$ sends $\delta \mapsto -\delta$, so it fixes $\delta^2 = \sqrt 2$ and $i$. The field $\mathbb{Q}(\sqrt 2, i)$ has degree 4, since $i$ is not in the real field $\mathbb{Q}(\sqrt 2)$. The reflection $\tau$ fixes $\delta$, and $\sigma^2\tau$ fixes $i\delta$. As computed above, $\sigma\tau$ fixes $(1 + i)\delta$, and in the same way $\sigma^3\tau$ swaps $\delta$ and $-i\delta$ and fixes $(1 - i)\delta$. Each of $\delta$, $i\delta$, $(1 + i)\delta$, $(1 - i)\delta$ has an orbit of four elements under $G$, so it has degree 4 by @prop:ftgt-orbit-minpoly. The minimal polynomials are $x^4 - 2$ for the first two and $x^4 + 8$ for the others, since $((1 \pm i)\delta)^4 = (\pm 2i)^2 \cdot 2 = -8$.

For the subgroups of order 4, of index 2: $\sigma$ fixes $i$; $\sigma^2$ and $\tau$ fix $\sqrt 2 = \delta^2$; $\sigma^2$ and $\sigma\tau$ fix $i\sqrt 2 = i\delta^2$, since $\sigma\tau(\delta^2) = (i\delta)^2 = -\sqrt 2$ and $\sigma\tau(i) = -i$. Each of $i$, $\sqrt 2$, $i\sqrt 2$ has degree 2.

Last, normality. The subgroups of index 2 are normal, and so are $\{1\}$ and $D_4$. The center of $D_4$ is $\langle\sigma^2\rangle$, so it is normal. Conjugation by $\sigma$ gives $\sigma\tau\sigma^{-1} = \sigma^2\tau$ and $\sigma(\sigma\tau)\sigma^{-1} = \sigma^3\tau$, so the four reflection subgroups are not normal.
:::

@fig:ftgt-x4-minus-2-lattices draws the two lattices. The fifteen edges of the subgroup lattice turn into the fifteen edges of the field lattice. A subgroup of order 2 lies in exactly those subgroups of order 4 that contain it. For example, $\langle\tau\rangle$ lies only in $\langle\sigma^2, \tau\rangle$, so $\mathbb{Q}(\delta)$ contains exactly one quadratic field, $\mathbb{Q}(\sqrt 2)$. In contrast $\langle\sigma^2\rangle$ lies in all three subgroups of order 4, so $\mathbb{Q}(\sqrt 2, i)$ contains all three quadratic fields.

::: figure fig:ftgt-x4-minus-2-lattices {fig=a5-ftgt-x4-minus-2-lattices width=0.98}
The ten subgroups of $D_4$ (left) and the ten fields of $\mathbb{Q}(\sqrt[4]{2}, i)$ (right), with $\delta = \sqrt[4]{2}$. Each field sits in the place of its subgroup, and the edges are the inclusions of index 2. The six normal subgroups and the six fields that are Galois over $\mathbb{Q}$ are drawn in the accent colour.
:::

## Conjugate fields and quotients

The four fields that are not Galois come in two conjugate pairs. By @prop:ftgt-conjugate-fields, $\sigma$ maps the fixed field of $\langle\tau\rangle$ to that of $\sigma\langle\tau\rangle\sigma^{-1} = \langle\sigma^2\tau\rangle$. Indeed, $\sigma(\mathbb{Q}(\delta)) = \mathbb{Q}(\sigma(\delta)) = \mathbb{Q}(i\delta)$. In the same way $\sigma((1 + i)\delta) = (i - 1)\delta = -(1 - i)\delta$, so $\sigma$ maps $\mathbb{Q}((1 + i)\delta)$ to $\mathbb{Q}((1 - i)\delta)$. A field is Galois exactly when no automorphism moves it, and each of these four is moved.

The Galois subfields have their groups as quotients, by part 3 of @thm:ftgt-fundamental. For $E = \mathbb{Q}(\sqrt 2, i)$,
$$ \operatorname{Gal}(E/\mathbb{Q}) \cong D_4/\langle\sigma^2\rangle \cong V_4 , $$
since every element of $D_4$ squares into $\langle\sigma^2\rangle$. Restriction to $E$ sends $\sigma$ to the map $\sqrt 2 \mapsto -\sqrt 2$, $i \mapsto i$, and $\tau$ to $\sqrt 2 \mapsto \sqrt 2$, $i \mapsto -i$. For $\mathbb{Q}(i)$ the quotient $D_4/\langle\sigma\rangle$ has order 2, and restriction sends the coset $\tau\langle\sigma\rangle$ to complex conjugation on $\mathbb{Q}(i)$.

The fields of degree 4 also have groups over their own subfields. By @prop:ftgt-galois-over-intermediate, $L/E$ is Galois for every intermediate $E$, with group $\operatorname{Gal}(L/L^H) = H$. And $\mathbb{Q}(\delta)$ is Galois over $\mathbb{Q}(\sqrt 2)$, since $\langle\tau\rangle$ has index 2 in $\langle\sigma^2, \tau\rangle$ and so is normal in it. So a tower of Galois extensions $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\delta)$ need not be Galois over the bottom: normality of a subgroup is not transitive, and neither is being Galois.

## The lattice by machine

The package of @sec:ftgt-worked computes the whole correspondence for a group given as permutations of the roots.

::: algorithm alg:ftgt-lattice-pair (The subgroup and field lattices)
1. $S \gets$ all subgroups of $G$, by @alg:cos-all-subgroups
2. for each $H$ in $S$:
3. | find a generator $\beta$ of $L^H$ and $m_\beta$ by @alg:ftgt-fixed-generator
4. | mark $H$ as normal if $gHg^{-1} = H$ for every $g \in G$
5. $E \gets$ the pairs $H \subset H'$ in $S$ with no subgroup strictly between
6. return $S$ with the fields, and $E$, read upward for subgroups and downward for fields
:::

```go file=examples/A5/galois/galois.go region=pair
t := Table(G)
subs := subgroups.All(t) // alg:cos-all-subgroups of A3
out := make([]Field, len(subs))
for i, h := range subs {
    H := make([]perm.Perm, len(h))
    for j, k := range h {
        H[j] = G[k]
    }
    gen, m, _, err := FixedGenerator(G, H, roots, Candidates(len(roots)))
    if err != nil {
        return nil, nil, err
    }
    out[i] = Field{H: H, Normal: IsNormal(G, h), Gen: gen, Min: m}
}
return out, subgroups.Hasse(subs), nil
```

For $x^4 - 2$, with the roots numbered $\delta, i\delta, -\delta, -i\delta$, the generators are $\sigma = (0\,1\,2\,3)$ and $\tau = (1\,3)$. The tests of the package check the minimal polynomials for the nine nontrivial subgroups. Most are the ones in the table, but for $\langle\sigma^2\rangle$ the search finds $\sqrt 2 + i\sqrt 2$, a root of $x^4 + 16$, and for $\langle\sigma\rangle$ it finds $2i$. For the whole field it finds $(1 + 2i)\delta$, with minimal polynomial
$$ x^8 + 28x^4 + 2500 . $$
So $L = \mathbb{Q}((1 + 2i)\sqrt[4]{2})$, a primitive element as @thm:sepn-primitive-element promises.

::: check chk:ftgt-x4-minus-2
1. Which element of $D_4$ fixes $(1 - i)\delta$? What is its minimal polynomial over $\mathbb{Q}$?
2. List the intermediate fields of degree 2 over $\mathbb{Q}(\sqrt 2)$.
3. Why is $\mathbb{Q}(i\delta)$ not Galois over $\mathbb{Q}$? Name an automorphism that moves it.
:::
