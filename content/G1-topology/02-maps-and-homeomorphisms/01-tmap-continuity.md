---
title: Continuity
---

Throughout this chapter, $X$, $Y$ and $Z$ are topological spaces (@def:tsp-topology), and a map $f \colon X \to Y$ is any function. For $V \subseteq Y$ the preimage is $f^{-1}(V) = \{ x \in X : f(x) \in V \}$. Preimages keep unions, intersections and complements: $f^{-1}(\bigcup_i V_i) = \bigcup_i f^{-1}(V_i)$, $f^{-1}(\bigcap_i V_i) = \bigcap_i f^{-1}(V_i)$ and $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$.

::: definition def:tmap-continuous (Continuous map)
A map $f \colon X \to Y$ is **continuous** when $f^{-1}(V)$ is open in $X$ for each open set $V$ of $Y$.
:::

::: lean def:tmap-continuous
:::

When $X$ and $Y$ are metric spaces with their metric topologies, this is the continuity of N3, by @thm:mcont-open-preimage, the theorem on continuity by open sets. So each map that N3 proves continuous, such as a polynomial in the coordinates on $\mathbb{R}^n$, is continuous here.

::: example ex:tmap-sierpinski (Maps on the Sierpiński space)
Let $S = \{ 0, 1 \}$ be the [[sierpinski-space]], with the open sets $\varnothing$, $\{ 1 \}$ and $S$. Of the four maps $S \to S$, the identity and the two constants are continuous. The map that exchanges $0$ and $1$ is not: the preimage of the open set $\{ 1 \}$ is $\{ 0 \}$, which is not open.
:::

Two more cases need no work. If $X$ has the discrete topology, each map $X \to Y$ is continuous, since each set of $X$ is open. If $Y$ has the indiscrete topology, each map $X \to Y$ is continuous, since the preimages of $\varnothing$ and $Y$ are $\varnothing$ and $X$. The identity map from $(X, \mathcal{T})$ to $(X, \mathcal{T}')$ is continuous exactly when each $\mathcal{T}'$-open set is $\mathcal{T}$-open, that is, when $\mathcal{T}$ is finer than $\mathcal{T}'$ (@def:tsp-finer).

N3 also defines continuity at one point. With neighbourhoods (@def:tsp-neighbourhood) in place of balls, the definition carries over.

::: definition def:tmap-continuous-at (Continuity at a point)
A map $f \colon X \to Y$ is continuous at $x \in X$ when for each neighbourhood $V$ of $f(x)$ there is a neighbourhood $U$ of $x$ with $f(U) \subseteq V$.
:::

::: lean def:tmap-continuous-at
:::

::: theorem thm:tmap-equivalent-forms (Forms of continuity)
For a map $f \colon X \to Y$ these statements are equivalent.

1. The map $f$ is continuous.
2. The preimage of each closed set of $Y$ is closed in $X$.
3. The map $f$ is continuous at each point of $X$.
4. For a basis $\mathcal{B}$ of the topology of $Y$ (@def:tsp-basis), each set $f^{-1}(B)$ with $B \in \mathcal{B}$ is open.
:::

::: proof
(1) and (2) are equivalent, since $f^{-1}(Y \setminus F) = X \setminus f^{-1}(F)$, and a set is closed exactly when its complement is open.

(1) implies (3). Let $V$ be a neighbourhood of $f(x)$. It contains an open set $W$ with $f(x) \in W$. Then $U = f^{-1}(W)$ is open and holds $x$, so it is a neighbourhood of $x$, and $f(U) \subseteq W \subseteq V$.

(3) implies (1). Let $V$ be open in $Y$ and let $x \in f^{-1}(V)$. Then $V$ is a neighbourhood of $f(x)$, so some neighbourhood $U$ of $x$ has $f(U) \subseteq V$. Choose an open $O_x$ with $x \in O_x \subseteq U$. Then $O_x \subseteq f^{-1}(V)$, and $f^{-1}(V)$ is the union of the open sets $O_x$, so it is open.

(1) implies (4), since each member of a basis is open. (4) implies (1): each open $V$ is a union $\bigcup_i B_i$ of members of $\mathcal{B}$, so $f^{-1}(V) = \bigcup_i f^{-1}(B_i)$ is open.
:::

::: lean thm:tmap-equivalent-forms
:::

Form (4) means that we need to test only a few open sets. For a map $f \colon X \to \mathbb{R}$, the open intervals form a basis, so $f$ is continuous when each $f^{-1}((a, b))$ is open. @exr:tmap-closure-image gives one more form: $f$ is continuous exactly when $f(\overline{A}) \subseteq \overline{f(A)}$ for each $A \subseteq X$ (@def:tsp-closure).

::: check chk:tmap-continuity
1. Let $X = \{ a, b \}$ with the open sets $\varnothing$, $\{ a \}$ and $X$. Which maps $X \to \mathbb{R}$ are continuous?
2. Show that each map from $\mathbb{R}$ with the cofinite topology to itself that is injective is continuous.
3. Show that $f \colon X \to Y$ is continuous at $x$ exactly when $f^{-1}(V)$ is a neighbourhood of $x$ for each neighbourhood $V$ of $f(x)$.
:::
