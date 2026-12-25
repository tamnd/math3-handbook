---
title: A gallery
---

## Eight affine schemes

@fig:aff-gallery draws eight spectra, and the table gives their points. In it $R$ is a [[discrete-valuation-ring|discrete valuation ring]] with field of fractions $K$ and residue field $k_R$, for example $\mathbb{Z}_{(p)}$, and $k$ is a field.

::: figure fig:aff-gallery {fig=g13-aff-gallery width=0.95}
Eight spectra. A filled dot is a closed point, and a hollow dot is a point that is not closed. A wide bar at a point means that its stalk has nonzero nilpotent elements. In the last picture the lines go from a point to its specializations: the generic point of the plane, three of the infinitely many curves through the origin, and the origin.
:::

| ring | points | residue fields | nilpotent functions |
| --- | --- | --- | --- |
| $k$ | one | $k$ | only $0$ |
| $k[\varepsilon]$ | one | $k$ | all $b\varepsilon$ |
| $R$ | one closed, one open | $k_R$ and $K$ | only $0$ |
| $\mathbb{Z}$ | $(p)$ and $(0)$ | $\mathbb{F}_p$ and $\mathbb{Q}$ | only $0$ |
| $\mathbb{Z}[i]$ | $(\pi)$ and $(0)$ | finite fields and $\mathbb{Q}(i)$ | only $0$ |
| $\mathbb{Z}/12$ | two, both open and closed | $\mathbb{F}_2$ and $\mathbb{F}_3$ | $0$ and $6$ |
| $k[x] \times k$ | a line and one more point | those of the line, and $k$ | only $0$ |
| $k[x, y]_{(x, y)}$ | the origin, curves, the generic point | $k$, function fields of curves, $k(x, y)$ | only $0$ |

*A discrete valuation ring.* The primes are the maximal ideal and $(0)$. The open sets are $\varnothing$, $\{\eta\}$ and the whole space, with the rings $0$, $K$ and $R$. This space is a small piece of a smooth curve: one point $s$ and the generic point.

*The integers and the Gaussian integers.* Both rings are principal ideal domains, and the Gaussian primes $\pi$ are listed in @thm:ufd-gaussian-primes. A nonempty open set leaves out finitely many closed points. The stalk of $\operatorname{Spec}\mathbb{Z}$ at $(p)$ is $\mathbb{Z}_{(p)}$, and at $(0)$ it is $\mathbb{Q}$.

*An Artinian ring.* By @thm:rcrt-crt we have $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. The spectrum is two points, and each of them is open. Their rings are the stalks $\mathbb{Z}/4$ and $\mathbb{Z}/3$ (@prop:lclz-z12). In general an Artinian ring is a finite product of Artinian local rings (@thm:nart-structure). So its spectrum is a finite set with the discrete topology, and each point carries its local ring.

*A product.* The element $e = (1, 0)$ of $k[x] \times k$ is an idempotent, so the space is not connected (@prop:lrs-idempotents). It is the disjoint union of a line and a point, as you prove in @exr:aff-product for any two rings. For infinitely many nonempty affine schemes the disjoint union is not affine, because it is not quasi-compact.

*A plane near one point.* The primes of $A = k[x, y]_{(x, y)}$ are the primes of $k[x, y]$ inside $(x, y)$ (@thm:lclz-prime-correspondence). They are $(0)$, the primes $(f)$ with $f$ irreducible and $f(0, 0) = 0$, and $(x, y)$. So this space has one closed point, and every nonempty closed set contains it. The curves through the origin are there, but none of their other closed points.

## An open set that is not affine

Each basic open set $D(f)$ is an affine scheme. On the line over $k$ every open set is some $D(f)$, since all ideals are principal. Now let $U$ be the plane without the origin. It is the union of $D(x)$ and $D(y)$, since only the origin contains both $x$ and $y$ (@fig:aff-punctured). A rational function has its poles along a whole curve, and a curve does not fit into the origin. So we expect that all functions on $U$ are polynomials.

::: figure fig:aff-punctured {fig=g13-aff-punctured width=0.95}
The plane without the origin as the union of two basic open sets. On $D(x)$ the functions may have a power of $x$ as denominator, and on $D(y)$ a power of $y$. A function on the union is in both rings, and then it has no denominator.
:::

::: proposition prop:aff-punctured (The punctured plane is not affine) {lean="none: the proof is long and is left to a later pass"}
Let $k$ be a field, let $X = \operatorname{Spec} k[x, y]$, let $o$ be the point $(x, y)$, and let $U = X \setminus \{o\}$ with the sheaf $\mathcal{O}_U = \mathcal{O}_X|_U$.

1. The restriction $k[x, y] = \Gamma(X, \mathcal{O}_X) \to \Gamma(U, \mathcal{O}_U)$ is an isomorphism.
2. $U$ is not an affine scheme.
:::

::: proof
A prime that contains $x$ and $y$ is the maximal ideal $(x, y)$. So the closed set $\{o\}$ is $V(x, y)$, and $U = D(x) \cup D(y)$.

1. By the sheaf condition a function on $U$ is a pair of a function $g$ on $D(x)$ and a function $h$ on $D(y)$ with the same restriction to $D(xy)$. The ring $k[x, y]_{xy}$ has as a basis over $k$ the monomials $x^iy^j$ with $i, j \in \mathbb{Z}$. The subring $k[x, y]_x$ is spanned by the monomials with $j \ge 0$, and $k[x, y]_y$ by those with $i \ge 0$. So $g = h$ in $k[x, y]_{xy}$ lies in the span of the monomials with $i \ge 0$ and $j \ge 0$, and this is $k[x, y]$. Hence each function on $U$ is the restriction of a polynomial. Two polynomials with the same restriction are equal in $k[x, y]_{xy}$, which contains $k[x, y]$, so they are equal.

2. Suppose that $U$ is an affine scheme. The inclusion $j : U \to X$ is a morphism of affine schemes, and on global functions it is the restriction in part 1, an isomorphism. By @cor:aff-duality $j$ is an isomorphism, and then it is a bijection on points. But $o$ is not in $U$. This is a contradiction.
:::

The ring of functions of $U$ is the ring of the whole plane, and $\operatorname{Spec}$ of this ring puts the origin back: the canonical map $u_U$ of @cor:aff-canonical-map is the inclusion $U \to X$. In G7 the same argument showed that the punctured plane is not an affine variety (@prop:mrat-punctured). In @exr:aff-punctured-ring you do the same over an arbitrary ring $A$.

On an affine scheme, functions without a common zero generate the unit ideal. On $U$ the functions $x$ and $y$ have no common zero, but $1 = cx + dy$ has no solution with $c, d \in k[x, y]$. G14 measures this failure by cohomology groups.

::: check chk:aff-gallery
1. Find the points and the open sets of $\operatorname{Spec}\mathbb{Z}/30$ and of $\operatorname{Spec} k[x]/(x^2(x - 1))$. Where are the nonzero nilpotent functions?
2. Show that $\operatorname{Spec} k[x, y]$ without the closed set $V(xy)$ is affine, and find its ring.
3. Which ring do you get if you repeat part 1 of @prop:aff-punctured for the line, that is, for $D(x) \subseteq \operatorname{Spec} k[x]$?
4. Is the union of $D(2)$ and $D(3)$ in $\operatorname{Spec}\mathbb{Z}[x]$ an affine scheme?
:::
