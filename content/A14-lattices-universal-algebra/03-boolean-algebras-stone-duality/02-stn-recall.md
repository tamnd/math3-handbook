---
title: Boolean algebras again
---

F2 defined a Boolean algebra by operations $\vee$, $\wedge$, $a \mapsto a'$ and constants $0 \ne 1$ (@def:bool-algebra), and it derived the usual laws (@prop:bool-laws). By @prop:bool-ring the same structure is a commutative ring in which $aa = a$ for each $a$. This section puts the definition into the language of lattices and fixes one convention.

## Complemented distributive lattices

Let $B$ be a Boolean algebra. By @prop:bool-laws, the operations $\vee$ and $\wedge$ are associative, commutative, idempotent and satisfy the absorption laws, so $B$ is a lattice with $a \le b$ when $a \wedge b = a$. The lattice is distributive by @def:bool-algebra, and $0$ and $1$ are its least and largest elements. Each $a$ has the complement $a'$: $a \vee a' = 1$ and $a \wedge a' = 0$. Conversely, @exr:mdi-boolean shows that a bounded distributive lattice with $0 \ne 1$, in which each element has a complement, is a Boolean algebra. In a bounded distributive lattice an element has at most one complement (@prop:mdi-cancellation). So a Boolean algebra is the same thing as a complemented distributive lattice, and the complement is fixed by the lattice.

For the same reason, let a map $h$ between Boolean algebras keep $\vee$, $\wedge$, $0$ and $1$. Then $h(a')$ is a complement of $h(a)$, so $h(a') = h(a)'$. So a homomorphism of bounded lattices between Boolean algebras is a homomorphism in the sense of @def:bool-homomorphism, and conversely.

From here on the one-element algebra, with $0 = 1$, also counts as a Boolean algebra. It satisfies all laws of @def:bool-algebra but $0 \ne 1$. The results of F2 that this chapter uses are for algebras with $0 \ne 1$, and each proof below treats the one-element algebra on its own.

## Ultrafilters are prime filters

A filter of $B$ in the sense of @def:bool-filter is a filter of the lattice $B$ in the sense of @def:ltc-ideal. Indeed, a nonempty up-set contains $1$, and conversely. An ultrafilter is a proper filter that no other proper filter contains. Chapter 2 called a proper filter $F$ prime when $a \vee b \in F$ gives $a \in F$ or $b \in F$ (@def:mdi-prime). F2 proved the next equivalences as @prop:bool-ultrafilter-char. The new part is the language: (2) is the prime filter of Chapter 2, and (3) asks for exactly one of $a$ and $a'$.

::: proposition prop:stn-prime-ultrafilter (Prime filters are ultrafilters) {lean="none: Mathlib has Order.PFilter and Order.PFilter.IsPrime at commit fc4f59e577f, and its Ultrafilter is an ultrafilter of sets on a type; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $B$ be a Boolean algebra and let $F$ be a proper filter of $B$. These are equivalent:

1. $F$ is an ultrafilter;
2. $F$ is a prime filter;
3. for each $a \in B$, exactly one of $a$ and $a'$ lies in $F$.
:::

::: proof
Suppose (1), and let $a \vee b \in F$ with $a \notin F$. The set $G$ of the $x$ with $x \ge u \wedge a$ for some $u \in F$ is a filter. It contains $F$ and $a$, so $G \ne F$, and $G$ is not proper. So $u \wedge a = 0$ for some $u \in F$. Then $u \wedge (a \vee b) = (u \wedge a) \vee (u \wedge b) = u \wedge b$, and this element lies in $F$. Since $u \wedge b \le b$, also $b \in F$. This proves (2).

Suppose (2). Since $a \vee a' = 1 \in F$, the element $a$ or $a'$ lies in $F$. Both cannot lie in $F$, since then $0 = a \wedge a' \in F$. This proves (3).

Suppose (3), and let $G$ be a proper filter with $F \subseteq G$. If $a \in G \setminus F$, then $a' \in F \subseteq G$, so $0 = a \wedge a' \in G$, which is false. So $G = F$, and (1) holds.
:::

The one-element algebra has no proper filter, so it has no ultrafilter. Each principal filter $\mathord{\uparrow} p = \{x : x \ge p\}$ of an atom $p$ is an ultrafilter. Indeed, for each $a$ the element $p \wedge a$ is $0$ or $p$, so $p \le a$ or $p \le a'$. We call such ultrafilters *principal*. By @prop:mdi-two-element, the ultrafilters of $B$ are also the sets $f^{-1}(1)$ for the homomorphisms $f$ of $B$ onto $\{0, 1\}$.

Stone's representation theorem of F2 (@thm:bool-stone) sends $a$ to the set of the ultrafilters that contain $a$. By the ultrafilter lemma (@thm:bool-ultrafilter-lemma) its hypothesis holds for each Boolean algebra with $0 \ne 1$. So each such algebra is isomorphic to an algebra of sets. The next sections give the set of the ultrafilters a topology, and then they identify the image.

::: check chk:stn-recall

1. Find the ultrafilters of the power set of $\{1, 2, 3\}$.
2. In the ring of @prop:bool-ring, let $f \colon B \to \mathbb{Z}/2$ be a ring homomorphism with $f(1) = 1$. Which ultrafilter belongs to $f$?
:::
