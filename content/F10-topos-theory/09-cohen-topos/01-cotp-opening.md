---
title: Conditions decide statements
---

We want a subset $X$ of $\mathbb{N}$ that is new: it differs from each subset that we already have. We cannot write $X$ down. Instead we describe it by finite pieces of information. A *condition* is a finite partial function $p$ from $\mathbb{N}$ to $\{0, 1\}$. It says that $n \in X$ when $p(n) = 1$, and that $n \notin X$ when $p(n) = 0$. A condition $q$ *extends* $p$ if $q \supseteq p$ as sets of pairs, so $q$ says all that $p$ says and possibly more. We write $q \le p$, so that a smaller condition carries more information. The empty condition $\varnothing$ says nothing, and it is the top of the order.

## Forcing a statement

Take the statement "$7 \in X$". The condition $\{7 \mapsto 1\}$ forces it: every extension of this condition still says that $7 \in X$. The condition $\{7 \mapsto 0\}$ forces "$7 \notin X$". The condition $\{3 \mapsto 1\}$ decides neither. But each of its extensions can be extended once more to decide the statement: add $7 \mapsto 1$ or $7 \mapsto 0$. @fig:cotp-opening shows these three cases.

So the set of conditions that decide "$7 \in X$" is *dense*: below each condition there is one in the set. Many statements have this property. Let $A \subseteq \mathbb{N}$ be an old set, given in advance. The conditions that make $X$ differ from $A$ form a dense set. Indeed, a condition $q$ is finite, so it misses some $n$. Then add $n \mapsto 0$ if $n \in A$ and $n \mapsto 1$ if $n \notin A$. The extension says that $n$ lies in exactly one of $X$ and $A$.

## Truth values from conditions

Forcing in F9 picks a filter of conditions that meets every dense set, and it builds a model from it. This chapter takes another road. It keeps all the conditions at once and uses them as the stages of a topos. A statement $\phi$ then has a truth value: the set of conditions that force $\phi$. A down-set of conditions is a truth value when it has the property of "not not". If the set is dense below $p$, then $p$ is in the set already. Section 8.8 found exactly this topology on a poset.

In this topos, $X$ is an object, the generic subobject. "$7 \in X$" is not true at the stage $\varnothing$, and it is not false there. But "$7 \in X$ or $7 \notin X$" is true, because the deciding conditions are dense. "$X$ differs from $A$" is true for each old $A$. The logic is Boolean, and it is the logic of the forcing relation.

## The plan of the chapter

Take not one new set but a family of them, one for each member of a set $B$. Let $B$ be larger than the set of the real numbers. Then the topos has more subsets of $\mathbb{N}$ than its own copy of $\mathcal{P}(\mathbb{N})$ has members. Sections 9.4 to 9.6 prove that the continuum hypothesis fails there, in the internal form of Section 9.2. Section 9.7 uses a second poset of conditions to make the hypothesis hold. These toposes are not well-pointed, so they are not models of ETCS. Section 9.8 repairs this with a filterquotient, and Section 9.9 gets two models of ETCS, one with the hypothesis and one without.

ETCS has no axiom of replacement, so these models say nothing about ZFC directly. F9 proves the independence of the continuum hypothesis from ZFC with countable models and names. The table in Section 9.9 matches its tools with the tools of this chapter.

::: check chk:cotp-opening
Which of the conditions $\{2 \mapsto 1\}$, $\{2 \mapsto 1, 5 \mapsto 0\}$ and $\{5 \mapsto 1\}$ force "$2 \in X$ and $5 \notin X$"? Which force its negation? Find an extension of $\{5 \mapsto 1\}$ that forces the statement "$2 \in X$ or $5 \notin X$".
:::
