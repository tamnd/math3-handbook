---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC.

::: exercise exr:fpos-fn32-size {level=1}
Show that $\operatorname{Fn}(3, 2)$ has 27 conditions. How many conditions does $\operatorname{Fn}(n, k)$ have?
:::

::: exercise exr:fpos-no-meet {level=1}
Draw a forcing poset with five elements in which two compatible conditions have no greatest common extension.
:::

::: exercise exr:fpos-even-size {level=1}
Show that the conditions with an even number of elements form a dense set in $\operatorname{Fn}(\omega, 2)$. Is the set open?
:::

::: exercise exr:fpos-minimal-conditions {level=1}
Let $\mathbb{P}$ be a finite forcing poset in which $p \le q$ and $q \le p$ give $p = q$. A condition is *minimal* if only itself extends it. Show that each dense set contains all minimal conditions, and that the minimal conditions form a dense set.
:::

::: exercise exr:fpos-minimal {level=2}
Let $p$ be a condition of a forcing poset $\mathbb{P}$.

1. Suppose that only $p$ itself extends $p$. Show that $\{q : p \le q\}$ is a filter that meets all dense sets.
2. Suppose only that $p$ has no two incompatible extensions. Show the same for $\{q : q \text{ is compatible with } p\}$.
:::

::: exercise exr:fpos-no-full-generic {level=2}
Show, without a model $M$, that no filter on $\operatorname{Fn}(\omega, 2)$ meets all dense sets.
:::

::: exercise exr:fpos-values-on-set {level=2}
Let $J \in M$ have at least two elements, and let $g: \omega \to J$ be the function of a generic filter on $\operatorname{Fn}(\omega, J)$ over $M$. Let $A \in M$ be an infinite subset of $\omega$. Find $\{g(n) : n \in A\}$. Does your answer hold for infinite sets $A \notin M$?
:::

::: exercise exr:fpos-infinitely-often {level=2}
Let $g: \omega \to \omega$ be the function of a generic filter on $\operatorname{Fn}(\omega, \omega)$ over $M$. Show that $g$ takes each value infinitely often. Show that for each $f: \omega \to \omega$ in $M$ there are infinitely many $n$ with $g(n) > f(n)$.
:::

::: exercise exr:fpos-regular-union {level=2}
Find two regular open sets of $\mathbb{R}$ whose union is not regular open. What is their join in $\operatorname{RO}(\mathbb{R})$? Which dense open sets of $\mathbb{R}$ are regular open?
:::

::: exercise exr:fpos-separative-quotient {level=2}
Let $\mathbb{P}$ be a forcing poset. Write $p \preceq q$ if each extension of $p$ is compatible with $q$, and $p \approx q$ if $p \preceq q$ and $q \preceq p$.

1. Show that $\preceq$ is reflexive and transitive, and that $p \le q$ gives $p \preceq q$.
2. Show that the classes of $\approx$ with the order from $\preceq$ form a separative poset. It is called the *separative quotient* of $\mathbb{P}$.
3. Show that the map from $p$ to its class is a dense embedding.
:::

::: exercise exr:fpos-same-completion {level=2}
Show that $\operatorname{Fn}(\omega, 2)$ and $\operatorname{Fn}(\omega, \omega)$ have isomorphic completions.
:::

::: exercise exr:fpos-tree-branch {level=2}
Let $T \in M$ be a set of finite sequences of natural numbers that contains all initial parts of its members. The order is that of @ex:fpos-tree. Suppose that each $s \in T$ has two incompatible extensions in $T$. Let $G$ be generic on $T$ over $M$. Show that $\bigcup G$ is an infinite sequence, that all its finite initial parts are in $T$, and that it is not in $M$.
:::

::: exercise exr:fpos-almost-disjoint {level=3}
Show that the poset of the infinite subsets of $\omega$ with $\subseteq$ has an antichain of size $\mathfrak{c}$. You can replace $\omega$ by the countable set $2^{<\omega}$.
:::

::: exercise exr:fpos-countable-dense-subset {level=3}
Let $\mathbb{P}$ be a separative poset with a countable dense subset $D$. Show that $\operatorname{RO}(\mathbb{P})$ is isomorphic to $\mathcal{P}(S)$, to $\operatorname{RO}(\operatorname{Fn}(\omega, 2))$ or to the product $\mathcal{P}(S) \times \operatorname{RO}(\operatorname{Fn}(\omega, 2))$, where $S$ is a nonempty countable set. Give an example for each of the three cases. Start with the atoms of $\operatorname{RO}(\mathbb{P})$ and with their join.
:::

::: exercise exr:fpos-two-colors {level=3}
Let $A$ and $B$ be nonempty countable dense linear orders without end points. In both orders each element is red or blue, and between any two elements there are a red one and a blue one. Show that there is an isomorphism from $A$ to $B$ that keeps the colors.
:::

::: exercise exr:fpos-stone {level=4 source=stone1937}
Let $B$ be a complete Boolean algebra and $X$ the set of its ultrafilters. Let $s(a) = \{U \in X : a \in U\}$ for $a \in B$. We show that $B$ is isomorphic to $\operatorname{RO}(X)$.

1. Use @thm:cho-zorn to show that each $a \ne 0$ is in an ultrafilter. With @thm:bool-stone, show that $s$ is one-to-one and keeps $\wedge$, $\vee$ and $\neg$.
2. Show that the sets $s(a)$ form a basis of a topology on $X$, and that each of them is open and closed. With this topology $X$ is the *Stone space* of $B$.
3. Show that $s$ is a dense embedding of the poset $B^+$ into $\operatorname{RO}(X)^+$.
4. Finish the proof with part 3 of @thm:fpos-completion. Where do you use that $B$ is complete?
5. Let $S \subseteq B$. Show that $s(\bigvee S)$ is the closure of $\bigcup \{s(a) : a \in S\}$.
:::

::: exercise exr:fpos-maximal-antichains {level=2 compute=true}
Write a program that lists the maximal antichains of $\operatorname{Fn}(3, 2)$. Check that there are 154, and count them by size. How large is the largest one?
:::

::: exercise exr:fpos-lean {level=2 lean=true}
In Mathlib, `Order.idealOfCofinals` builds an ideal that meets countably many cofinal sets, where larger elements know more. Use it for $\mathbb{P}$ with the opposite order, and prove @lem:fpos-rasiowa-sikorski in Lean.
:::

## Talk about it

- Explain to a friend why one set of natural numbers can meet all demands of a countable model, but not all demands.
- A generic real contains a million ones in a row. Does this make it special? Compare it with the digits of $\pi$.
- *Teach it.* Show with the nine conditions of $\operatorname{Fn}(2, 2)$ what an antichain, a dense set and a generic filter are.
- Project: choose six demands for a set of natural numbers, and find by hand a short condition that meets all of them.
