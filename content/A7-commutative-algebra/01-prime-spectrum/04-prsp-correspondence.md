---
title: Ideals and closed sets
---

The map $I \mapsto V(I)$ sends ideals to closed sets, and it reverses inclusions. Different ideals can give the same closed set, as $V(I) = V(\operatorname{rad}(I))$ shows. To go back, take the elements that vanish on a set of points. For a subset $Y$ of $\operatorname{Spec} A$ put
$$ I(Y) = \bigcap_{\mathfrak{p} \in Y} \mathfrak{p} = \{ f \in A : f \in \mathfrak{p} \text{ for every } \mathfrak{p} \in Y \} , $$ {#eq:prsp-ideal-of-set}
with $I(\emptyset) = A$. As an intersection of primes, $I(Y)$ is a radical ideal. If $Y \subseteq Y'$, then $I(Y') \subseteq I(Y)$.

::: theorem thm:prsp-correspondence (Radical ideals and closed sets)
Let $A$ be a ring.

1. For every ideal $I$ of $A$, $I(V(I)) = \operatorname{rad}(I)$.
2. For every subset $Y$ of $\operatorname{Spec} A$, $V(I(Y))$ is the closure of $Y$.
3. The maps $I \mapsto V(I)$ and $Y \mapsto I(Y)$ are inverse bijections between the radical ideals of $A$ and the closed subsets of $\operatorname{Spec} A$. Both reverse inclusions.
:::

::: lean thm:prsp-correspondence
:::

Part 1 is @cor:prsp-radical-primes in new words, since $I(V(I))$ is the intersection of the primes that contain $I$. The proof of parts 2 and 3 is @exr:prsp-correspondence. Part 3 says that a radical ideal is fixed by the points where it vanishes, and a closed set by the elements that vanish on it. @fig:prsp-correspondence shows five radical ideals of $k[x, y]$ and their closed sets.

::: figure fig:prsp-correspondence {fig=a7-prsp-correspondence width=0.95}
Left: the radical ideals $(0) \subsetneq (xy) \subsetneq (x) \subsetneq (x, y) \subsetneq (1)$ of $k[x, y]$. Right: their closed sets, drawn by their real points, from the whole plane through the two axes, the line $x = 0$ and the origin to the empty set. Larger ideals give smaller sets.
:::

::: example ex:prsp-closure-point (The closure of a point)
For one point, $I(\{\mathfrak{p}\}) = \mathfrak{p}$, so part 2 gives
$$ \overline{\{\mathfrak{p}\}} = V(\mathfrak{p}) = \{ \mathfrak{q} \in \operatorname{Spec} A : \mathfrak{p} \subseteq \mathfrak{q} \} . $$ {#eq:prsp-closure-point}
So $\mathfrak{q}$ lies in the closure of $\mathfrak{p}$ exactly when $\mathfrak{q} \supseteq \mathfrak{p}$. The larger prime is the more special point. In $\operatorname{Spec}\mathbb{Z}$ the closure of $(0)$ is the whole space, and each $(p)$ is closed. In $\operatorname{Spec}\mathbb{Z}[x]$ the closure of $(p)$ is the fibre $V(p)$, and the closure of $(x^2 + 1)$ is the curve of @fig:prsp-opening, with all its closed points.
:::

The point $\{\mathfrak{p}\}$ is closed exactly when $V(\mathfrak{p}) = \{\mathfrak{p}\}$, that is, when no prime is larger than $\mathfrak{p}$. If $\mathfrak{p}$ is maximal, this holds. If $\mathfrak{p}$ is not maximal, it lies in a maximal ideal $\mathfrak{m} \ne \mathfrak{p}$ (A4, @prop:rquo-maximal-exists), and $\mathfrak{m} \in V(\mathfrak{p})$. So the closed points of $\operatorname{Spec} A$ are the maximal ideals. Every nonempty closed set $V(I)$ contains a closed point, since $I$ lies in a maximal ideal.

## Products and idempotents

Let $A$ and $B$ be rings and $C = A \times B$ their product (A4, @def:rcrt-product-ring). Put $e = (1, 0)$, so that $1 - e = (0, 1)$ and $e(1 - e) = 0$. A prime of $C$ contains $e(1 - e) = 0$, so it contains exactly one of $e$ and $1 - e$, since $e + (1 - e) = 1$. Now $1 - e$ generates $0 \times B$, and $C/(0 \times B) \cong A$. By @prop:prsp-functorial the primes that contain $1 - e$ form a copy of $\operatorname{Spec} A$, the primes $\mathfrak{p} \times B$. In the same way $V(e)$ is a copy of $\operatorname{Spec} B$. So
$$ \operatorname{Spec}(A \times B) = V(1 - e) \cup V(e) , \qquad V(1 - e) \cap V(e) = \emptyset . $$ {#eq:prsp-spec-product}
Both parts are closed, and as complements of each other both are open. So the spectrum of a product is the disjoint union of the two spectra.

The converse runs through the idempotents (A4, @def:rng-idempotent). A ring with an idempotent $e \neq 0, 1$ is a product $A/(1 - e) \times A/(e)$ of two nonzero rings (A4, @prop:rcrt-idempotent-split), so its spectrum falls into two pieces. The next proposition says that every splitting of the spectrum comes from an idempotent.

::: proposition prop:prsp-idempotents (Idempotents and the pieces of the spectrum)
Let $A$ be a ring. The map $e \mapsto V(1 - e)$ is a bijection from the idempotents of $A$ to the subsets of $\operatorname{Spec} A$ that are both open and closed. So for $A \neq 0$, $\operatorname{Spec} A$ is connected, that is, it is not the union of two disjoint nonempty closed sets, exactly when $0$ and $1$ are the only idempotents of $A$.
:::

::: lean prop:prsp-idempotents
:::

The set $V(1 - e)$ is the set $D(e)$, since a prime contains exactly one of $e$ and $1 - e$. So it is open and closed. The proof that every open and closed set arises once is @exr:prsp-idempotents. Its main step uses the Chinese remainder theorem (A4, @thm:rcrt-crt).

::: example ex:prsp-z12-idempotents (The two pieces of $\operatorname{Spec}\mathbb{Z}/12$)
The idempotents of $\mathbb{Z}/12$ are $0, 1, 4, 9$ (A4, @prop:rcrt-idempotents-zn). The element $4$ is $0$ modulo $2$ and $1$ modulo $3$. So $4 \in (2)$ and $4 \notin (3)$, and $D(4) = \{(3)\}$. In the same way $D(9) = \{(2)\}$, and $D(0) = \emptyset$, $D(1) = \operatorname{Spec}\mathbb{Z}/12$. These are the four open and closed sets of the two-point space with the discrete topology. They match $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$.
:::

The spectrum does not see the nilpotents: $A$ and $A/\operatorname{nil}(A)$ have the same spectrum (@exr:prsp-dual-numbers), as $\mathbb{Z}/12$ and $\mathbb{Z}/6$ do. Chapter 2 attaches to each point a local ring, which sees them.

::: check chk:prsp-correspondence
1. Find the closure of the point $(x - y)$ in $\operatorname{Spec}\mathbb{C}[x, y]$. Does it contain $(x - 1, y - 1)$?
2. Find the radical ideal of $\mathbb{Z}$ that matches the closed set $\{(2), (5)\}$.
3. Find the idempotents of $\mathbb{Z}/30$ and the open and closed sets of $\operatorname{Spec}\mathbb{Z}/30$.
:::
