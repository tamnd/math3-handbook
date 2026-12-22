---
title: Isolated and embedded components
---

The radicals of a minimal decomposition are fixed, but the pieces need not be. In @sec:pdec-opening the piece $(x)$ never changed, while the piece at the origin moved. The difference lies in the order of the radicals: $(x)$ is minimal among them, and $(x, y)$ is not.

## Isolated and embedded primes

::: definition def:pdec-embedded-prime (Isolated and embedded primes)
Let $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ be a minimal primary decomposition, with $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. The prime $\mathfrak{p}_i$ is *isolated* if no other $\mathfrak{p}_j$ lies inside it. Otherwise it is an **embedded prime** of $I$, and $\mathfrak{q}_i$ is an *embedded component*.
:::

::: definition def:pdec-isolated-component (Isolated primary component)
In the setting of @def:pdec-embedded-prime, the piece $\mathfrak{q}_i$ is an **isolated primary component** of $I$ when $\mathfrak{p}_i$ is isolated.
:::

By @thm:pdec-first-uniqueness both notions depend only on $I$. The isolated primes have a description that does not mention the decomposition at all.

::: proposition prop:pdec-isolated-minimal (Isolated primes are minimal primes)
If $I$ has a minimal primary decomposition, then its isolated primes are exactly the primes minimal over $I$. Then $\operatorname{rad}(I)$ is the intersection of the isolated primes, and the components of $V(I)$ are the sets $V(\mathfrak{p}_i)$ for the isolated $\mathfrak{p}_i$.
:::

::: proof
Each $\mathfrak{p}_i$ contains $I$. A prime $\mathfrak{p} \supseteq I$ contains the product $\mathfrak{q}_1 \cdots \mathfrak{q}_r \subseteq I$, so it contains some $\mathfrak{q}_i$ and hence $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. So every prime over $I$ contains some $\mathfrak{p}_i$. If $\mathfrak{p}$ is minimal over $I$, it equals that $\mathfrak{p}_i$, which is then isolated. If $\mathfrak{p}_i$ is isolated and $\mathfrak{p} \subseteq \mathfrak{p}_i$ is a prime over $I$, then $\mathfrak{p} \supseteq \mathfrak{p}_j$ for some $j$. So $\mathfrak{p}_j \subseteq \mathfrak{p}_i$, and $j = i$, so $\mathfrak{p} = \mathfrak{p}_i$. The rest follows from @cor:prsp-radical-primes and @cor:prsp-minimal-components.
:::

Over a Noetherian ring this is the case $M = A/I$ of @thm:pdec-ass-supp, since the isolated primes are the minimal elements of $\operatorname{Ass}(A/I)$. A radical ideal of a Noetherian ring has no embedded primes. By @eq:prsp-radical-minimal it is the intersection of its minimal primes, and that is a minimal primary decomposition, so its associated primes are the minimal primes.

## The second uniqueness theorem

Localization at an isolated prime throws away every other piece.

::: theorem thm:pdec-second-uniqueness (Second uniqueness theorem)
Let $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ be a minimal primary decomposition, and let $\mathfrak{p}_i$ be isolated. Let $\iota : A \to A_{\mathfrak{p}_i}$ be the localization map. Then
$$ \mathfrak{q}_i = \iota^{-1}(I A_{\mathfrak{p}_i}) = \{ a \in A : sa \in I \text{ for some } s \notin \mathfrak{p}_i \} . $$ {#eq:pdec-isolated}
So the isolated components depend only on $I$.
:::

::: proof
Put $S = A \setminus \mathfrak{p}_i$. For $j \neq i$, the prime $\mathfrak{p}_j$ does not lie in $\mathfrak{p}_i$, since $\mathfrak{p}_i$ is isolated and the radicals are distinct. Pick $s \in \mathfrak{p}_j \setminus \mathfrak{p}_i$. Some power $s^n$ lies in $\mathfrak{q}_j \cap S$, so $S^{-1}\mathfrak{q}_j = A_{\mathfrak{p}_i}$ by @lem:lclz-ideals. Localization keeps finite intersections (@prop:lclz-operations), so
$$ I A_{\mathfrak{p}_i} = S^{-1}\mathfrak{q}_1 \cap \dots \cap S^{-1}\mathfrak{q}_r = S^{-1}\mathfrak{q}_i . $$
If $a/1 \in S^{-1}\mathfrak{q}_i$, then $ta \in \mathfrak{q}_i$ for some $t \in S$, as for @def:pdec-symbolic-power. No power of $t$ lies in $\mathfrak{q}_i$, so $a \in \mathfrak{q}_i$. Hence $\iota^{-1}(S^{-1}\mathfrak{q}_i) = \mathfrak{q}_i$. The same computation with $I$ in place of $\mathfrak{q}_i$ gives the second form of @eq:pdec-isolated.
:::

The proof uses no chain condition. @exr:pdec-second-uniqueness extends the theorem from one isolated prime to a set of primes closed under going down. For $I = (x^2, xy)$ and $\mathfrak{p} = (x)$, the element $s = y$ lies outside $(x)$, and $y \cdot x = xy \in I$. So $x \in \iota^{-1}(I A_{(x)})$, and @eq:pdec-isolated gives the component $(x)$ in every decomposition.

For a prime $\mathfrak{p}$, the ideal $\mathfrak{p}^n$ has the single minimal prime $\mathfrak{p}$. So in every minimal primary decomposition of $\mathfrak{p}^n$ the $\mathfrak{p}$-primary component is isolated, and it equals $\iota^{-1}(\mathfrak{p}^n A_{\mathfrak{p}}) = \mathfrak{p}^{(n)}$. This is the sense in which the symbolic power is the $\mathfrak{p}$-primary part of $\mathfrak{p}^n$. On the cone of @prop:pdec-power-not-primary, $\mathfrak{p}^2 = \mathfrak{p}^{(2)} \cap \mathfrak{m}^2$ with $\mathfrak{p}^{(2)} = (x)$.

## Embedded components move

At an embedded prime $\mathfrak{p}_i$, localization keeps the pieces at the primes inside $\mathfrak{p}_i$ as well. For $I = (x^2, xy)$ and $\mathfrak{m} = (x, y)$, nothing is thrown away, since $(x) \subseteq \mathfrak{m}$: $I A_{\mathfrak{m}} = (x) A_{\mathfrak{m}} \cap (x^2, y) A_{\mathfrak{m}}$. The piece at the origin is then not fixed, and @eq:pdec-opening-a gives infinitely many choices when $k$ is infinite.

The choices are not arbitrary. For any $\mathfrak{p}_i$, put $S = A \setminus \mathfrak{p}_i$ and let $\mathfrak{q}_i$ be a component at $\mathfrak{p}_i$. The argument of the proof shows that $\iota^{-1}(I A_{\mathfrak{p}_i})$ is the intersection of the $\mathfrak{q}_j$ with $\mathfrak{p}_j \subseteq \mathfrak{p}_i$, so it depends only on $I$. For $(x^2, xy)$ at $(x, y)$ it is $I$ itself, and every choice of $\mathfrak{q}_2$ must satisfy $(x) \cap \mathfrak{q}_2 = I$.

## The geometric reading

Over a Noetherian ring, @prop:pdec-isolated-minimal turns a decomposition into a picture.

1. The isolated primes are the generic points of the irreducible components of $V(I)$. Their components are fixed, and each one records how $I$ looks near the generic point of its component.
2. An embedded prime is a closed irreducible set $V(\mathfrak{p}_i)$ that lies inside a component. It adds no points to $V(I)$. It records extra conditions that $I$ imposes along $V(\mathfrak{p}_i)$, such as a derivative at the origin.
3. The radicals, isolated and embedded, are the associated primes of $A/I$, so they depend only on $I$. The embedded components are not fixed. They have a fixed radical, and they meet the other pieces in a fixed ideal.

@fig:pdec-dictionary sums up the dictionary. In @sec:pdec-opening the line $x = 0$ is a component with the generic point $(x)$, and the origin is an embedded point. On the cone the doubled line is a component, and the vertex is an embedded point.

::: figure fig:pdec-dictionary {fig=a7-pdec-dictionary width=0.95}
The dictionary between algebra and geometry for $I = (x^2, xy)$. A primary component $\mathfrak{q}_i$ becomes a piece of $V(I)$ with extra structure. An associated prime is the generic point of that piece. An isolated prime gives an irreducible component, here the line $x = 0$. An embedded prime gives an embedded point, here the origin.
:::

::: check chk:pdec-embedded
1. Find the isolated and embedded primes of $(x^2, xy)$ and of $(xy)$ in $k[x, y]$.
2. Use @eq:pdec-isolated to find the $(x)$-primary component of $(x^3, x^2 y)$.
3. Why has $(12)$ no embedded primes in $\mathbb{Z}$?
:::
