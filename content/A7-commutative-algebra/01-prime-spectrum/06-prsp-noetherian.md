---
title: Noetherian spaces
---

A Noetherian ring has no infinite strictly rising chain of ideals (A4, @def:noeth-noetherian-ring). Closed sets reverse inclusions, so on the spectrum this becomes a condition on falling chains of closed sets.

::: definition def:prsp-noetherian-space (Noetherian topological space)
A topological space $X$ is a **Noetherian topological space** if every descending chain $F_1 \supseteq F_2 \supseteq \dots$ of closed subsets of $X$ stops, that is, $F_n = F_{n + 1} = \dots$ for some $n$.
:::

::: lean def:prsp-noetherian-space
:::

As for rings, $X$ is Noetherian exactly when every nonempty set of closed subsets has a minimal element. Every subset of a Noetherian space is Noetherian, since a falling chain of closed sets $Y \cap F_n$ of $Y$ gives the falling chain $\overline{Y \cap F_n}$ in $X$, and $Y \cap \overline{Y \cap F_n} = Y \cap F_n$.

::: proposition prop:prsp-noetherian-space (The spectrum of a Noetherian ring)
If $A$ is a Noetherian ring, then $\operatorname{Spec} A$ is a Noetherian topological space.
:::

::: proof
Let $Z_1 \supseteq Z_2 \supseteq \dots$ be closed subsets of $\operatorname{Spec} A$. By @thm:prsp-correspondence, $I(Z_1) \subseteq I(Z_2) \subseteq \dots$ is a rising chain of ideals. It stops, as $A$ is Noetherian, and $Z_n = V(I(Z_n))$ since $Z_n$ is closed. So the chain of the $Z_n$ stops too.
:::

::: lean prop:prsp-noetherian-space
:::

The proof uses only rising chains of radical ideals, so the converse fails. Let $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$. Every prime contains each $x_i$, since $x_i^2 = 0$, so $\operatorname{Spec} A$ is the single point $(x_1, x_2, \dots)$ and is Noetherian. But the chain $(x_1) \subsetneq (x_1, x_2) \subsetneq \dots$ never stops, since setting $x_1 = \dots = x_n = 0$ shows $x_{n + 1} \notin (x_1, \dots, x_n)$.

::: theorem thm:prsp-components (A Noetherian space has finitely many components)
Let $X$ be a Noetherian topological space. Then $X$ is a union $Z_1 \cup \dots \cup Z_r$ of finitely many irreducible closed subsets. If no $Z_i$ lies in another $Z_j$, then $Z_1, \dots, Z_r$ are exactly the irreducible components of $X$.
:::

::: proof
The existence is the argument of A4, @prop:noeth-components, by Noetherian induction. Let $\mathcal{S}$ be the set of the closed subsets of $X$ that are not finite unions of irreducible closed sets. Suppose that $\mathcal{S}$ is not empty, and let $F$ be a minimal element. Then $F \neq \emptyset$, since $\emptyset$ is the empty union. And $F$ is not irreducible, so $F = F_1 \cup F_2$ with closed sets $F_1, F_2$ smaller than $F$. By minimality they are not in $\mathcal{S}$, so they are finite unions of irreducible closed sets, and so is $F$. This contradicts $F \in \mathcal{S}$.

Drop repeated sets, then each $Z_i$ that lies strictly in another. Let $Z$ be a component. Then $Z = (Z \cap Z_1) \cup \dots \cup (Z \cap Z_r)$, a union of closed subsets of $Z$. As $Z$ is irreducible, $Z \subseteq Z_i$ for some $i$, and $Z = Z_i$ since $Z$ is a component. Conversely, $Z_i$ lies in some component, which is some $Z_j$ by what we proved. Then $Z_i \subseteq Z_j$ gives $i = j$, so $Z_i$ is a component.
:::

::: lean thm:prsp-components
:::

With @cor:prsp-minimal-components and @prop:prsp-noetherian-space this gives a statement about rings. Let $A$ be a Noetherian ring and $I$ an ideal. The components of $V(I)$ match the primes minimal over $I$, and $V(I)$ is Noetherian as a subset of $\operatorname{Spec} A$. So $I$ has finitely many minimal primes $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ over it. In particular $A$ has finitely many minimal primes. Every prime that contains $I$ contains one of the $\mathfrak{p}_i$ by @prop:prsp-minimal-exist, so @cor:prsp-radical-primes gives
$$ \operatorname{rad}(I) = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r . $$ {#eq:prsp-radical-minimal}

For $I = (12)$ in $\mathbb{Z}$ this is $\operatorname{rad}(12) = (2) \cap (3)$. For $I = (xy, xz)$ in $k[x, y, z]$ it is $(x) \cap (y, z)$. Without the Noetherian condition there can be infinitely many minimal primes. In $\mathbb{F}_2^{\mathbb{N}}$, the product of countably many copies of $\mathbb{F}_2$, every element is idempotent. So a prime $\mathfrak{p}$ gives a domain in which every element is idempotent, which is $\mathbb{F}_2$. Thus every prime is maximal, and also minimal. The kernels of the projections are infinitely many of them.

## The link with varieties

A4 proved that every affine variety in $F^n$ is a finite union of irreducible varieties (A4, @prop:noeth-components). The point $a \in F^n$ gives the maximal ideal $(x_1 - a_1, \dots, x_n - a_n)$, which lies in $V(I)$ exactly when every $f \in I$ has $f(a) = 0$. Chapter 6 proves the Nullstellensatz. For algebraically closed $F$ it says that these ideals are all the maximal ideals. Then the variety is the set of the closed points of $V(I)$, and the two decompositions match.

The Noetherian condition gives quasi-compactness to every subset, not only to the whole space.

::: example ex:prsp-noetherian-compact (Open sets of Noetherian spectra)
Let $X$ be Noetherian, $Y \subseteq X$, and $Y \subseteq \bigcup_j U_j$ with open $U_j$. The finite unions of the $U_j$ have complements that form a nonempty set of closed sets, so one finite union $U$ is maximal among them. Then $U_j \subseteq U$ for each $j$, or else $U \cup U_j$ would be larger, so $Y \subseteq U$. Thus every subset of $X$ is quasi-compact. For a ring that is not Noetherian this fails. In $\operatorname{Spec} k[x_1, x_2, \dots]$ the open set $U = D(x_1) \cup D(x_2) \cup \dots$ is not quasi-compact. The point $(x_1, \dots, x_n)$ lies in $D(x_{n + 1}) \subseteq U$, but not in $D(x_1) \cup \dots \cup D(x_n)$.
:::

::: check chk:prsp-noetherian
1. Find the irreducible components of $\operatorname{Spec} k[x, y]/(x^2 y - y)$.
2. Find the minimal primes of $\mathbb{Z}/360$, and check that their intersection is the nilradical.
3. Is every finite topological space Noetherian?
:::
