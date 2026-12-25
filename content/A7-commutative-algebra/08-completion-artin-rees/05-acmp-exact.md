---
title: Exactness of completion
---

An $A$-linear map $f : M \to L$ sends $I^nM$ into $I^nL$. So it induces maps $M/I^nM \to L/I^nL$ and a map $\hat f : \hat{M} \to \hat{L}$ of the completions. Does completion keep exact sequences? A limit of surjective maps need not be surjective, so we first look at inverse limits.

::: lemma lem:acmp-limit (Exact sequences of towers)
For each $n \ge 0$ let $0 \to P_n \to Q_n \to R_n \to 0$ be an exact sequence of abelian groups. Let the three families be inverse systems, with maps that commute with the maps of the sequences. If every map $P_{n+1} \to P_n$ is surjective, then
$$ 0 \to \varprojlim P_n \to \varprojlim Q_n \to \varprojlim R_n \to 0 $$
is exact.
:::

::: proof
We may take $P_n \subseteq Q_n$. The kernel of $\varprojlim Q_n \to \varprojlim R_n$ consists of the sequences $(q_n)$ with $q_n \in P_n$ for all $n$, so it is $\varprojlim P_n$. For the surjectivity, let $(r_n) \in \varprojlim R_n$. We build $q_n \in Q_n$ over $r_n$ step by step. Take any $q_0$ over $r_0$. Given $q_n$, choose any $q' \in Q_{n+1}$ over $r_{n+1}$. Its image in $Q_n$ lies over $r_n$, so it differs from $q_n$ by an element $p \in P_n$. Lift $p$ to $p' \in P_{n+1}$ and correct $q'$ by $p'$. The new element $q_{n+1}$ lies over $r_{n+1}$ and maps to $q_n$.
:::

::: lean lem:acmp-limit
:::

::: theorem thm:acmp-exact (Completion is exact)
Let $I$ be an ideal of a ring $A$ and $0 \to N \to M \to L \to 0$ an exact sequence of $A$-modules.

1. The map $\hat{M} \to \hat{L}$ is surjective.
2. If $A$ is Noetherian and $M$ is finitely generated, then $0 \to \hat{N} \to \hat{M} \to \hat{L} \to 0$ is exact.
:::

::: proof
We may take $N \subseteq M$ and $L = M/N$. Then $I^nL = (I^nM + N)/N$, and the kernel of the surjection $M/I^nM \to L/I^nL$ is $(I^nM + N)/I^nM \cong N/(N \cap I^nM)$. So for each $n$ the sequence
$$ 0 \to N/(N \cap I^nM) \to M/I^nM \to L/I^nL \to 0 $$ {#eq:acmp-level-n}
is exact. The maps $N/(N \cap I^{n+1}M) \to N/(N \cap I^nM)$ are surjective, so @lem:acmp-limit applies. Its last map is $\hat{M} \to \hat{L}$, which proves part 1. The kernel of this map is $\varprojlim N/(N \cap I^nM)$.

For part 2, the filtration $(N \cap I^nM)$ of $N$ is stable by @thm:acmp-artin-rees. By @prop:acmp-same-topology it differs from $(I^nN)$ by a bounded shift, so by @lem:acmp-compare the natural map $\hat{N} \to \varprojlim N/(N \cap I^nM)$ is an isomorphism.
:::

::: lean thm:acmp-exact
:::

An exact sequence $N \to M \to L$ of finitely generated modules over a Noetherian ring stays exact too. Cut it into short exact sequences at the image of $N$ in $M$ and the image of $M$ in $L$.

Part 2 needs finite generation. For $\mathbb{Z} \subset \mathbb{Q}$ and $I = (p)$, the completion of $\mathbb{Z}$ is $\mathbb{Z}_p$, but $p^n\mathbb{Q} = \mathbb{Q}$ gives the completion $0$ for $\mathbb{Q}$. So the map $\mathbb{Z}_p \to 0$ of the completions is not injective.

## Completion as a tensor product

The module $\hat{M}$ is a module over $\hat{A}$. The bilinear map $(a, m) \mapsto a \cdot \iota(m)$, with $\iota : M \to \hat{M}$ the natural map, gives a natural $\hat{A}$-linear map
$$ \alpha_M : \hat{A} \otimes_A M \to \hat{M} . $$ {#eq:acmp-tensor-map}

::: proposition prop:acmp-tensor (Completion as a tensor product)
Let $I$ be an ideal of a ring $A$ and $M$ a finitely generated $A$-module. Then $\alpha_M$ is surjective. If $A$ is Noetherian, then $\alpha_M$ is an isomorphism, so $\hat{M} \cong \hat{A} \otimes_A M$.
:::

::: proof
Both sides of @eq:acmp-tensor-map commute with finite direct sums, and $\alpha_A$ is the isomorphism $\hat{A} \otimes_A A \cong \hat{A}$. So $\alpha_F$ is an isomorphism for $F = A^r$. Choose a surjection $F \to M$ with kernel $K$, and consider the diagram
$$ \begin{array}{ccccccc} \hat{A} \otimes K & \to & \hat{A} \otimes F & \to & \hat{A} \otimes M & \to & 0 \\ \downarrow & & \downarrow & & \downarrow & & \\ \hat{K} & \to & \hat{F} & \to & \hat{M} & \to & 0 \end{array} $$
whose vertical maps are $\alpha_K$, $\alpha_F$ and $\alpha_M$. It commutes, since $\alpha$ is natural. The map $\hat{F} \to \hat{M}$ is onto by part 1 of @thm:acmp-exact, and $\alpha_F$ is onto. So $\alpha_M$ is onto.

Let $A$ be Noetherian. Then $K$ is finitely generated, so $\alpha_K$ is onto by the first part. The upper row is exact by A6, @thm:tnsm-right-exact, and the lower row by @thm:acmp-exact. Let $z \in \hat{A} \otimes M$ with $\alpha_M(z) = 0$, and lift $z$ to $w \in \hat{A} \otimes F$. Then $\alpha_F(w)$ maps to $0$ in $\hat{M}$, so it is the image of an element of $\hat{K}$. This element is $\alpha_K(u)$ for some $u \in \hat{A} \otimes K$. The image $w'$ of $u$ in $\hat{A} \otimes F$ has $\alpha_F(w') = \alpha_F(w)$, so $w' = w$. Then $z$ is the image of $u$ under two maps of an exact sequence, and $z = 0$.
:::

::: lean prop:acmp-tensor
:::

::: example ex:acmp-quotient (Completing a quotient ring)
Let $A$ be Noetherian and $J$ an ideal of $A$. With $M = A/J$ the proposition gives $\widehat{A/J} \cong \hat{A} \otimes_A A/J \cong \hat{A}/J\hat{A}$, by A6, @thm:tnsm-quotient. Take $A = k[x, y]$, $I = (x, y)$ and $J = (y^2 - x^2(1 + x))$, the node. By @prop:acmp-power-series its completion at the origin is $k[[x, y]]/(y^2 - x^2(1 + x))$. Let $2 \neq 0$ in $k$. By @sec:acmp-hensel the ring $k[[x]]$ contains a power series $w$ with $w^2 = 1 + x$ and constant term $1$. So
$$ y^2 - x^2(1 + x) = (y - xw)(y + xw) $$
in $k[[x, y]]$. Neither factor lies in the ideal, since each has order $1$ and the nonzero elements of the ideal have order at least $2$. The node is one curve, and $k[x, y]/J$ is a domain. Its completion is not a domain, since it sees the two branches at the origin.
:::

Let $A$ be Noetherian and $N \to M$ an injective map of finitely generated modules. By @thm:acmp-exact and @prop:acmp-tensor the map $\hat{A} \otimes_A N \to \hat{A} \otimes_A M$ is injective. Chapter 12 extends this to all modules: $\hat{A}$ is a flat $A$-module in the sense of A6, @def:injf-flat.

::: check chk:acmp-exact
1. Find the completion of $\mathbb{Z}/12$ at $I = (2)$, and check it with $\mathbb{Z}_2 \otimes \mathbb{Z}/12$.
2. Complete the sequence $0 \to \mathbb{Z} \xrightarrow{\ 5\ } \mathbb{Z} \to \mathbb{Z}/5 \to 0$ at $(5)$ and at $(3)$.
3. Where does the proof of part 2 of @thm:acmp-exact use that $A$ is Noetherian?
:::
