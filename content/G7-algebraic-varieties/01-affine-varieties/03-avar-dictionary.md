---
title: The dictionary
---

In the plane we know three kinds of irreducible closed sets: the plane, irreducible curves and points. The polynomial ring $k[x, y]$ has three kinds of prime ideals: $(0)$, the ideals $(f)$ with $f$ irreducible, and the maximal ideals $(x - a, y - b)$ (A7, @ex:nlst-plane-primes). @fig:avar-dictionary puts the two lists side by side. This section proves that the lists always match, for every affine variety.

::: figure fig:avar-dictionary {fig=g7-avar-dictionary width=0.95}
The plane, the curve $y^2 = x^3 + x^2$ and the point $(3, 6)$ on it, drawn by real points, beside their ideals in $k[x, y]$. From top to bottom the sets get smaller and the ideals get larger.
:::

## Two facts from algebra

The ideal of a set of points can be larger than the ideal that we started with: $V(x^2) = V(x)$ in $\mathbb{A}^1$. The [[radical-of-ideal|radical]] describes the difference. As $k$ is algebraically closed, the strong [[hilbert-nullstellensatz|Nullstellensatz]] (A7, @thm:nlst-strong) says that for every ideal $J$ of $k[x_1, \dots, x_n]$,
$$ I(V(J)) = \operatorname{rad}(J) = \{ f : f^N \in J \text{ for some } N \geq 1 \} . $$ {#eq:avar-nullstellensatz}
So if $f$ vanishes at every common zero of $J$, then a power of $f$ lies in $J$. In particular $V(J) = \emptyset$ forces $1 \in J$.

The [[coordinate-ring|coordinate ring]] of a variety $X \subseteq \mathbb{A}^n$ is
$$ k[X] = k[x_1, \dots, x_n]/I(X) $$ {#eq:avar-coordinate-ring}
(A7, @def:nlst-coordinate-ring). Two polynomials have the same class exactly when they have the same values on $X$. So $k[X]$ is the ring of the functions $X \to k$ that are given by polynomials, and an element of it has a value $f(p)$ at each $p \in X$. We call its elements the polynomial functions on $X$. The classes of $x_1, \dots, x_n$ are the coordinate functions, and we write them $x_1, \dots, x_n$ again. If $f^N$ is $0$ on $X$, then $f$ is $0$ on $X$, so $k[X]$ is reduced.

For the nodal cubic $C$ of @sec:avar-opening, $k[C] = k[x, y]/(y^2 - x^3 - x^2) \cong k[t^2 - 1, t^3 - t]$ by @prop:avar-node-ring.

## The theorem

We can speak of zero sets and ideals inside $X$, with $k[X]$ in place of the polynomial ring. For an ideal $J$ of $k[X]$ and a subset $Y$ of $X$ put
$$ V(J) = \{ p \in X : f(p) = 0 \text{ for all } f \in J \} , \qquad I_X(Y) = \{ f \in k[X] : f(q) = 0 \text{ for all } q \in Y \} . $$ {#eq:avar-relative}
For a point $p \in X$ let $\mathfrak{m}_p = I_X(\{p\})$, the kernel of the evaluation $k[X] \to k$, $f \mapsto f(p)$. Since $k[X]/\mathfrak{m}_p \cong k$ is a field, $\mathfrak{m}_p$ is a maximal ideal.

::: theorem thm:avar-dictionary (The dictionary of an affine variety) {lean="none: this library has only the radical and the maximal ideals for the whole affine space, not the dictionary of a general affine variety"}
Let $X \subseteq \mathbb{A}^n$ be an affine variety.

1. For every ideal $J$ of $k[X]$, $I_X(V(J)) = \operatorname{rad}(J)$. The maps $J \mapsto V(J)$ and $Y \mapsto I_X(Y)$ are inverse bijections between the radical ideals of $k[X]$ and the closed subvarieties of $X$. Both reverse inclusions.
2. A closed subvariety $Y$ is irreducible exactly when $I_X(Y)$ is a prime ideal.
3. The map $p \mapsto \mathfrak{m}_p$ is a bijection from the points of $X$ to the maximal ideals of $k[X]$.
4. For a closed subvariety $Y$ of $X$, restriction of functions gives $k[X]/I_X(Y) \cong k[Y]$.
:::

::: proof
Let $P = k[x_1, \dots, x_n]$, and let $\pi : P \to k[X]$ be the quotient map. For $X = \mathbb{A}^n$ the parts 1 to 3 are A7, @thm:nlst-strong and @prop:nlst-varieties. We carry them over to $X$.

1. Let $J$ be an ideal of $k[X]$. The ideal $\pi^{-1}(J)$ contains $I(X)$, and it has the same zeros as $J$. So $V(J)$ is closed. By @eq:avar-nullstellensatz a polynomial $F$ vanishes on $V(J)$ exactly when $F^N \in \pi^{-1}(J)$ for some $N \geq 1$, that is, when $\pi(F)^N \in J$. This proves $I_X(V(J)) = \operatorname{rad}(J)$. For radical $J$ this is $J$. Every $I_X(Y)$ is radical, since $f^N = 0$ on $Y$ gives $f = 0$ on $Y$. Now let $Y$ be a closed subset of $X$. Then $I_X(Y) = \pi(I(Y))$ has the same zeros in $X$ as $I(Y)$, so $V(I_X(Y)) = V(I(Y)) = Y$. So the maps are inverse. A larger ideal has fewer zeros, and fewer functions vanish on a larger set.

2. Since $\pi^{-1}(I_X(Y)) = I(Y)$, the map $\pi$ induces an isomorphism $P/I(Y) \cong k[X]/I_X(Y)$. So $I_X(Y)$ is prime exactly when $I(Y)$ is prime. By A7, @prop:nlst-varieties this holds exactly when $Y$ is irreducible.

3. The preimage under $\pi$ gives a bijection from the maximal ideals of $k[X]$ to the maximal ideals of $P$ that contain $I(X)$. The maximal ideals of $P$ are the ideals $I(\{p\})$ with $p \in \mathbb{A}^n$, one for each point. Such an ideal contains $I(X)$ exactly when $p \in V(I(X)) = X$, and then it is $\pi^{-1}(\mathfrak{m}_p)$.

4. In part 2 the ring $P/I(Y)$ is $k[Y]$, and the inverse of the isomorphism is the restriction of functions.
:::

The theorem has a short form:

| Geometry of $X$ | Algebra of $k[X]$ |
| --- | --- |
| a point $p$ | a maximal ideal $\mathfrak{m}_p$ |
| a closed subvariety $Y$ | a radical ideal $I_X(Y)$ |
| an irreducible closed subvariety | a prime ideal |
| $Y \cap Z$ | $\operatorname{rad}(I_X(Y) + I_X(Z))$ |
| $Y \cup Z$ | $I_X(Y) \cap I_X(Z)$ |
| $X$ is irreducible | $k[X]$ is a domain |

The row for $Y \cap Z$ holds since $V(I_X(Y) + I_X(Z)) = Y \cap Z$. The radical is needed there, as the next example shows.

::: example ex:avar-tangent-lost (What the dictionary forgets)
Let $Y = V(y - x^2)$ be a parabola and $Z = V(y)$ its tangent line at the origin. Then $Y \cap Z = \{(0, 0)\}$. The ideal $I(Y) + I(Z) = (y - x^2, y) = (x^2, y)$ is not radical, and its radical is $(x, y)$. The line $V(y - x)$ meets the parabola in $(0, 0)$ and $(1, 1)$. There $(y - x^2, y - x) = (x^2 - x, y - x)$ is a radical ideal (@exr:avar-two-points).

In both cases $k[x, y]/(I(Y) + I(Z))$ has dimension $2$ over $k$. So the ideal still counts two common points, and the set of points does not. Chapter 7 makes this count exact.
:::

## Curves in the plane

For $X = \mathbb{A}^2$ the theorem turns the list of the primes of $k[x, y]$ into a list of sets. Every irreducible closed subset of $\mathbb{A}^2$ is the plane, a curve $V(f)$ with $f$ irreducible, or a point.

Let $Z \neq V(f)$ be a closed subset of an irreducible curve $V(f)$. There is a $g \in I(Z)$ that $f$ does not divide, so $Z \subseteq V(f, g)$ is finite by @prop:avar-plane-closed. So an irreducible plane curve has the cofinite topology, as the affine line has.

## The spectrum

A7 attached to every ring $A$ the space $\operatorname{Spec} A$ of its prime ideals. Its closed points are the maximal ideals (A7, @sec:prsp-correspondence). So for $A = k[X]$ the closed points are the points of $X$. The topologies match too.

::: proposition prop:avar-closed-points (A variety as the closed points of a spectrum) {lean="none: Mathlib has the closed points of PrimeSpectrum, but not the homeomorphism from an affine variety as a set of points onto them"}
Let $X$ be an affine variety. The map $\mu : X \to \operatorname{Spec} k[X]$, $p \mapsto \mathfrak{m}_p$, is a homeomorphism from $X$ onto the subspace of the closed points of $\operatorname{Spec} k[X]$. The map $Z \mapsto \mu^{-1}(Z)$ is a bijection from the closed subsets of $\operatorname{Spec} k[X]$ to the closed subsets of $X$.
:::

::: proof
By @thm:avar-dictionary, $\mu$ is a bijection from $X$ to the set $M$ of the maximal ideals, which are the closed points. A closed subset of $\operatorname{Spec} k[X]$ is the set $\mathcal{V}(J)$ of the primes that contain an ideal $J$. For $p \in X$,
$$ \mu(p) \in \mathcal{V}(J) \iff J \subseteq \mathfrak{m}_p \iff f(p) = 0 \text{ for all } f \in J \iff p \in V(J) . $$ {#eq:avar-closed-match}
So $\mu^{-1}(\mathcal{V}(J)) = V(J)$, and $\mu$ is continuous. The closed set $V(J)$ of $X$ has the image $\mathcal{V}(J) \cap M$, which is closed in $M$. So $\mu : X \to M$ is a homeomorphism.

The radical ideals $J$ correspond to the sets $\mathcal{V}(J)$ by A7, @thm:prsp-correspondence, and to the sets $V(J)$ by @thm:avar-dictionary. So $\mathcal{V}(J) \mapsto V(J)$ is a bijection.
:::

The spectrum has more points than $X$: one point $I_X(Y)$ for each irreducible closed subvariety $Y$ with more than one point. The spectrum of $k[C]$ is the curve $C$ and one generic point. In this book the points of a variety are its closed points.

::: check chk:avar-dictionary
1. Let $X = V(y - x^2) \subseteq \mathbb{A}^2$ and $p = (1, 1)$. Show that $\mathfrak{m}_p \subseteq k[X]$ is generated by one element.
2. Is the ideal $(x^2 + y^2)$ of $\mathbb{C}[x, y]$ prime? Answer with algebra and with the variety.
3. Which closed subsets of the line $\mathbb{A}^1$ belong to the ideals $(x^3 - x^2)$, $(0)$ and $(1)$ of $k[x]$? Which of the ideals are radical?
:::
