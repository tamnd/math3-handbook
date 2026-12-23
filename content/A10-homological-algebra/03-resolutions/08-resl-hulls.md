---
title: Injective hulls
---

## Essential extensions

We look for the smallest injective module that contains a given module $M$. Let $R$ be a ring. All modules are left $R$-modules.

::: definition def:resl-essential (Essential extension, injective hull) {lean="none: Mathlib has no injective hulls of modules"}
Let $M$ be a submodule of $E$. The module $E$ is an **essential extension** of $M$ when $X \cap M \neq 0$ for every submodule $X \neq 0$ of $E$. An **injective hull** of $M$ is an essential extension of $M$ that is an injective module.
:::

::: lemma lem:resl-essential (Three forms) {lean="none: the proof is long and is left to a later pass"}
Let $M \subseteq E$ be modules. The following are equivalent.

1. $E$ is an essential extension of $M$.
2. For each $e \in E$ with $e \neq 0$ there is an $r \in R$ with $re \in M$ and $re \neq 0$.
3. Every homomorphism $g\colon E \to X$ that is one to one on $M$ is one to one.

If $E$ is an essential extension of $M$ and $E'$ is one of $E$, then $E'$ is one of $M$.
:::

::: proof
*1 implies 2.* Apply 1 to $X = Re$. *2 implies 3.* If $e \in \ker g$ is not $0$, take $r$ from 2. Then $re \in M$ is not $0$ and $g(re) = 0$. *3 implies 1.* Let $X \cap M = 0$. Then $E \to E/X$ is one to one on $M$, so it is one to one and $X = 0$. The last statement follows from 1: for $X \neq 0$ in $E'$ first $X \cap E \neq 0$, and then $X \cap E \cap M \neq 0$.
:::

For example, $\mathbb{Q}$ is an essential extension of $\mathbb{Z}$, since $b \cdot \tfrac{a}{b} = a$. No injective module $M$ has an essential extension $E \neq M$: we have $E = M \oplus X$ by @prop:injf-injective-forms, and $X \cap M = 0$.

## The hull

::: theorem thm:resl-hull (Existence and uniqueness of the injective hull) {lean="none: the proof needs injective hulls of modules, which Mathlib does not have"}
Let $M$ be a module.

1. $M$ has an injective hull.
2. Let $E$ be an injective hull of $M$, and let $M \subseteq I$ with $I$ injective. There is a homomorphism $E \to I$ that is the identity on $M$. Every such homomorphism is one to one, and its image is a direct summand of $I$.
3. Two injective hulls $E$ and $E'$ of $M$ are isomorphic by an isomorphism that is the identity on $M$.
:::

::: proof
*Part 1.* Choose an injective module $J$ that contains $M$ (@thm:injf-enough-injectives). Consider the submodules of $J$ that are essential extensions of $M$. The union of a chain of them is one again, by form 2 of @lem:resl-essential. So by Zorn's lemma there is a maximal one, $E$. We show that $E$ is a direct summand of $J$.

By Zorn's lemma there is also a submodule $N \subseteq J$ that is maximal with $N \cap E = 0$. The map $E \to J/N$ is one to one, and we claim that $J/N$ is an essential extension of its image. A nonzero submodule of $J/N$ is $N'/N$ with $N' \supsetneq N$. By the choice of $N$ there is $e \neq 0$ in $N' \cap E$, and its image is a nonzero element of $N'/N$ and of the image of $E$.

Since $J$ is injective, the inclusion $E \to J$ extends to $g\colon J/N \to J$. It is one to one on the image of $E$, so it is one to one by form 3 of @lem:resl-essential. Then $g(J/N) \subseteq J$ is an essential extension of $E$, and so of $M$. Since $E$ is maximal, $g(J/N) = E$. The composite $J \to J/N \xrightarrow{g} E$ is the identity on $E$. So $E$ is a direct summand of $J$, and it is injective.

*Part 2.* The inclusion $M \to I$ extends to $E$, because $I$ is injective. Any extension is one to one on $M$, so it is one to one on $E$. Its image is injective, so it is a direct summand (@prop:injf-injective-forms).

*Part 3.* Part 2 gives $h\colon E \to E'$, one to one, with $E' = h(E) \oplus X$. Now $X \cap M \subseteq X \cap h(E) = 0$. Since $E'$ is an essential extension of $M$, $X = 0$ and $h$ is an isomorphism.
:::

We write $E(M)$ for an injective hull of $M$. By part 2 it is a smallest injective module that contains $M$. The isomorphism in part 3 is not unique, as the next example shows.

::: example ex:resl-hulls (Hulls of abelian groups)
1. $E(\mathbb{Z}) = \mathbb{Q}$, since $\mathbb{Q}$ is divisible and an essential extension of $\mathbb{Z}$. In the same way the hull of a principal ideal domain, as a module over itself, is its field of fractions.
2. Let $p$ be a prime. The Prüfer group $\mathbb{Z}(p^\infty)$ is divisible, and its proper subgroups are the $H_k \cong \mathbb{Z}/p^k$ in a chain (@prop:injf-prufer). So each nonzero subgroup contains $H_1$. Hence $E(\mathbb{Z}/p) = \mathbb{Z}(p^\infty)$, and this is also the hull of every $\mathbb{Z}/p^k$ with $k \geq 1$. @fig:resl-hull shows the case $p = 2$.
3. Multiplication by $3$ is an automorphism of $\mathbb{Z}(2^\infty)$: it is an automorphism of each $H_k$. It is the identity on $H_1 = \{0, \tfrac12\}$, but not on $H_2$. So there is more than one isomorphism of the hull of $\mathbb{Z}/2$ over $\mathbb{Z}/2$.
:::

::: figure fig:resl-hull {fig=a10-resl-hull width=0.95}
The injective hull of $\mathbb{Z}/2$ as a chain of cyclic groups. The dots of $H_k$ are the multiples of $1/2^k$ modulo $1$. The colored dots are $H_1 \cong \mathbb{Z}/2$, and every nonzero subgroup contains them.
:::

## Minimal injective resolutions

An injective resolution $I$ of $M$ is a *minimal injective resolution* when $I^0$ is an injective hull of $M$ and each $I^n$ with $n \geq 1$ is an injective hull of the image of $I^{n-1} \to I^n$. We get one by $I^0 = E(M)$, $I^1 = E(I^0/M)$, and so on.

::: proposition prop:resl-minimal-injective (Every resolution contains the minimal one) {lean="none: the statement uses injective hulls of modules, which Mathlib does not have"}
Let $I$ be a minimal injective resolution of $M$, and let $J$ be any injective resolution of $M$. Then $J \cong I \oplus T$ with a contractible complex $T$ of injective modules. In particular two minimal injective resolutions of $M$ are isomorphic, and the length of $I$ is $\operatorname{id} M$.
:::

@exr:resl-minimal-summand asks for the proof.

::: example ex:resl-minimal-injective (Two minimal resolutions)
The resolution $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ is minimal: $\mathbb{Q}$ is the hull of $\mathbb{Z}$, and $\mathbb{Q}/\mathbb{Z}$ is injective, so it is its own hull. The minimal resolution of $\mathbb{Z}/2$ is $0 \to \mathbb{Z}/2 \to \mathbb{Z}(2^\infty) \xrightarrow{2} \mathbb{Z}(2^\infty) \to 0$. The resolution $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ of @ex:resl-z-injective is the sum of this one and the complexes $\mathbb{Z}(p^\infty) \xrightarrow{2} \mathbb{Z}(p^\infty)$ for the odd primes $p$. On these, multiplication by $2$ is an isomorphism, so they are contractible.
:::

A *projective cover* of $M$ is an epi $f\colon P \to M$ from a projective module, such that no submodule $X \neq P$ has $f(X) = M$. This is dual to form 3 of @lem:resl-essential. The group $\mathbb{Z}/2$ has no projective cover over $\mathbb{Z}$, and only special rings give one to every module (@exr:resl-perfect).

::: check chk:resl-hulls
1. What is the injective hull of $\mathbb{Z}/12$ over $\mathbb{Z}$?
2. Is $\mathbb{Q}/\mathbb{Z}$ an injective hull of the direct sum of the $\mathbb{Z}/p$ over all primes $p$?
3. Is $\mathbb{R}$ an injective hull of $\mathbb{Z}$?
:::
