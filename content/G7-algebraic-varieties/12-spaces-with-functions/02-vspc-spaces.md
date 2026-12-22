---
title: Spaces with functions
---

## The definition

On a quasi-projective variety, regularity is a local property. A restriction of a regular function is regular, regular functions on small open sets that agree can be glued, and $1/f$ is regular where $f$ has no zero. We now take these three facts as the definition.

::: definition def:vspc-space (Space with functions)
A **space with functions** is a topological space $X$ together with a set $\mathcal{O}_X(U)$ of functions $U \to k$ for each open set $U \subseteq X$. Each $\mathcal{O}_X(U)$ is a $k$-algebra with the sum and the product of functions, it contains the constants, and three conditions hold.

1. *Restriction.* If $f \in \mathcal{O}_X(U)$ and $V \subseteq U$ is open, then $f|_V \in \mathcal{O}_X(V)$.
2. *Local pieces.* If $U = \bigcup_i U_i$ with open sets $U_i$, and $f : U \to k$ is a function with $f|_{U_i} \in \mathcal{O}_X(U_i)$ for all $i$, then $f \in \mathcal{O}_X(U)$.
3. *Inverses.* If $f \in \mathcal{O}_X(U)$, then $D(f) = \{ p \in U : f(p) \ne 0 \}$ is open, and $1/f \in \mathcal{O}_X(D(f))$.

The elements of $\mathcal{O}_X(U)$ are the *regular functions* on $U$.
:::

A **morphism of spaces with functions** $\varphi : X \to Y$ is a continuous map with $f \circ \varphi \in \mathcal{O}_X(\varphi^{-1}(V))$ for all open $V \subseteq Y$ and all $f \in \mathcal{O}_Y(V)$. As before we write $\varphi^*f = f \circ \varphi$. Identity maps and composites of morphisms are morphisms. An isomorphism is a bijective morphism whose inverse is a morphism. By condition 2, a map is a morphism if its restrictions to the sets of an open cover of $X$ are morphisms.

::: figure fig:vspc-restriction {fig=g7-vspc-restriction width=0.8}
Regular functions on open sets of the line. Restriction goes from a large open set to a small one, and there are more functions on the small set. The functions $f_1$ on $U_1$ and $f_2$ on $U_2$ agree on $U_1 \cap U_2$, so they are the pieces of one function on $U_1 \cup U_2$.
:::

@fig:vspc-restriction shows the first two conditions. The examples that we know fit into the definition.

- *Quasi-projective varieties.* Let $X$ be quasi-projective with its regular functions (@def:mrat-regular). Conditions 1 and 2 hold since the definition speaks about neighbourhoods of points. If $f = G/H$ on an open set, then $1/f = H/G$ where $G \ne 0$, and with @lem:mrat-continuous this gives condition 3.
- *Subsets.* Let $X$ be a space with functions and $Z \subseteq X$ any subset, with the subspace topology. Let $\mathcal{O}_Z(W)$ be the set of the functions on $W$ that are, near each point of $W$, restrictions of regular functions on open sets of $X$. Then $Z$ is a space with functions. A map $T \to Z$ is a morphism exactly when it is a morphism to $X$, since functions on $Z$ are locally restrictions. For open $Z$ we have $\mathcal{O}_Z(W) = \mathcal{O}_X(W)$. This is the structure that we use on every open and every closed subset.
- *Continuous functions* on a topological space, with values in $\mathbb{R}$ in the place of $k$, satisfy the same three conditions. So do the differentiable functions on open subsets of $\mathbb{R}$. The definition describes the functions and does not say of what kind they are.

::: proposition prop:vspc-same-morphisms (The old morphisms)
Let $X$ and $Y$ be quasi-projective varieties and $\varphi : X \to Y$ a map. The following are equivalent.

1. $\varphi$ is a morphism of varieties in the sense of @def:mrat-morphism.
2. $\varphi$ is a morphism of the spaces with functions $X$ and $Y$.
3. For each $p \in X$ there are open neighbourhoods $U$ of $p$ and $V$ of $\varphi(p)$ with $\varphi(U) \subseteq V$, such that $V$ is isomorphic to a closed subset of some $\mathbb{A}^m$ and the $m$ coordinates of $\varphi : U \to V$ are regular functions on $U$.
:::

The proof is @exr:vspc-same-morphisms. In particular a quasi-projective variety is determined by its regular functions up to isomorphism, and the forms that defined them can be forgotten.

## Morphisms to an affine variety

An affine variety $Y$ in this section is a closed subset of some $\mathbb{A}^n$ with its regular functions. By @prop:mrat-to-affine, the morphisms from a quasi-projective variety to $Y$ are given by regular functions. The next proposition says the same for every space with functions. It is the reason for condition 3.

::: proposition prop:vspc-to-affine (Maps to an affine variety)
Let $X$ be a space with functions and $Y \subseteq \mathbb{A}^n$ an affine variety.

1. A map $\varphi = (\varphi_1, \dots, \varphi_n) : X \to Y$ is a morphism if and only if $\varphi_1, \dots, \varphi_n \in \mathcal{O}_X(X)$.
2. The map $\varphi \mapsto \varphi^*$ is a bijection from the morphisms $X \to Y$ to the homomorphisms of $k$-algebras $k[Y] \to \mathcal{O}_X(X)$.
:::

::: proof
1. The $\varphi_i$ are the pullbacks of the coordinates $y_i$. So they are regular if $\varphi$ is a morphism. Conversely, let all $\varphi_i$ be regular. For $g \in k[Y]$ the function $g \circ \varphi$ is a polynomial in the $\varphi_i$, so it is in $\mathcal{O}_X(X)$. The set $\varphi^{-1}(D(g)) = D(g \circ \varphi)$ is open by condition 3. The sets $D(g)$ are a basis of the topology of $Y$, so $\varphi$ is continuous. Now let $f \in \mathcal{O}_Y(V)$. By @thm:mrat-affine-regular, $V$ is covered by sets $D(h)$ with $h \in k[Y]$ on which $f = g/h^m$ for some $g \in k[Y]$. On $\varphi^{-1}(D(h)) = D(h \circ \varphi)$ the function $f \circ \varphi$ is the product of $g \circ \varphi$ and a power of $1/(h \circ \varphi)$. By condition 3 it is regular there, and by condition 2 it is regular on $\varphi^{-1}(V)$.
2. The coordinates of $\varphi$ are $\varphi^*(y_i)$, so $\varphi$ is determined by $\varphi^*$. Let $\alpha : k[Y] \to \mathcal{O}_X(X)$ be a homomorphism, and put $\varphi = (\alpha(y_1), \dots, \alpha(y_n))$. For a polynomial $g$ in $n$ variables we get $g \circ \varphi = \alpha(g|_Y)$. If $g$ vanishes on $Y$, then $g \circ \varphi = 0$. So $\varphi$ maps $X$ to $Y$. By part 1 it is a morphism, and $\varphi^* = \alpha$.
:::

::: pitfall pit:vspc-inverses (The third condition is needed)
Let $X$ be the line with the Zariski topology, and call only the polynomials regular, on every nonempty open set. Conditions 1 and 2 hold, since two polynomials that agree on a nonempty open set are equal. The identity of $k[t]$ is a homomorphism $k[\mathbb{A}^1] \to \mathcal{O}_X(X)$. But the identity map $X \to \mathbb{A}^1$ is not a morphism, since the function $1/t$ on $D(t)$ is not regular on $X$. Condition 3 excludes this $X$.
:::

::: check chk:vspc-spaces
1. Let $X$ be a set with the discrete topology, and let every function be regular. Are the three conditions true? Which maps between two such spaces are morphisms?
2. Let $X$ be a space with functions. Show that a regular function on $X$ is the same as a morphism $X \to \mathbb{A}^1$.
3. In the circle $S = V(x^2 + y^2 - 1) \subseteq \mathbb{A}^2$ let $Z$ be a set of three points. What are the regular functions on $Z$?
:::
