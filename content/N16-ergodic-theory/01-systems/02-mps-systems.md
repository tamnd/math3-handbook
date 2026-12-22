---
title: Maps that keep a measure
---

::: definition def:mps-system (Measure-preserving maps and systems)
Let $(X, \mathcal{B}, \mu)$ and $(Y, \mathcal{C}, \nu)$ be measure spaces. A measurable map $T : X \to Y$ is a **measure-preserving map** if
$$ \mu(T^{-1}C) = \nu(C) \qquad \text{for each } C \in \mathcal{C} , $$ {#eq:mps-keep}
that is, if $T_*\mu = \nu$. A **measure-preserving system**, for short a system, is $(X, \mathcal{B}, \mu, T)$ with $\mu(X) = 1$ and a measure-preserving map $T : X \to X$.
:::

We also say that $T$ *keeps* $\mu$ and that $\mu$ is *invariant* under $T$. We write $T$ for a map and $f, g$ for functions on $X$, where N10 writes $f$ and $\varphi$. The map need not be onto or one-to-one. By induction $T^n$ keeps $\mu$ for each $n \ge 0$, and $T^{-n}A$ is the set of the $x$ with $T^n x \in A$. Two sets are equal modulo null sets if their symmetric difference $A \mathbin{\triangle} B$ is a null set.

Nobody can test @eq:mps-keep for all measurable sets. A [[pi-system|π-system]] is enough.

::: proposition prop:mps-pi-system (Testing a few sets)
Let $\mu(X) = \nu(Y) < \infty$, and let $\mathcal{P}$ be a π-system on $Y$ that generates $\mathcal{C}$. Let $T : X \to Y$ be a map with $T^{-1}C \in \mathcal{B}$ and $\mu(T^{-1}C) = \nu(C)$ for each $C \in \mathcal{P}$. Then $T$ is a measure-preserving map.
:::

::: proof
The sets $C$ with $T^{-1}C \in \mathcal{B}$ form a σ-algebra that contains $\mathcal{P}$, so $T$ is measurable. The finite measures $T_*\mu$ and $\nu$ agree on $\mathcal{P}$ and on $Y$. By @thm:salg-uniqueness they are equal.
:::

The intervals $[a, b) \subseteq [0, 1)$ with the empty set form a π-system that generates the Borel sets. So @eq:mps-preimage proves that the doubling map keeps $m$.

::: proposition prop:mps-integral (Testing functions)
Let $T : X \to X$ be measurable. Then $T$ keeps $\mu$ exactly if
$$ \int f \circ T \, d\mu = \int f \, d\mu $$ {#eq:mps-integral}
for each measurable $f : X \to [0, \infty]$, and then @eq:mps-integral holds for each integrable $f$. If $X$ is a compact metric space with its Borel sets and $\mu$ is finite, it is enough to test the continuous functions $f : X \to \mathbb{R}$.
:::

::: proof
By @prop:lint-translation the left side is $\int f \, d(T_*\mu)$. If $T_*\mu = \mu$, this gives @eq:mps-integral. Conversely, $f = 1_A$ gives $\mu(T^{-1}A) = \mu(A)$. Now let $X$ be compact and metric. Each open set is a countable union of compact sets, so the finite measures $\mu$ and $T_*\mu$ are Radon measures (@thm:rmk-regular). If they give the same integrals of continuous functions, they are equal by @thm:rmk-riesz.
:::

So $\lVert f \circ T \rVert_p = \lVert f \rVert_p$ for $1 \le p \le \infty$. If $f = g$ almost everywhere, then $f \circ T = g \circ T$ almost everywhere, since $T^{-1}$ of a null set is a null set.

## Standard spaces

Most theorems of this book hold for every probability space. Some need points that measurable sets can separate, and compact sets.

::: definition def:mps-standard (Standard space)
A **standard probability space** is $(X, \mathcal{B}, \mu)$, where $X$ is a Borel subset of a compact metric space $K$, $\mathcal{B}$ is the family of the Borel sets of $X$, and $\mu$ is a probability on $\mathcal{B}$. A space that a bijection, measurable in both directions, turns into such a space is also standard. A system on a standard probability space is a standard system.
:::

The interval $[0, 1)$ and the torus are standard. So is $\mathbb{R}$ with a probability on its Borel sets, since it is homeomorphic to $(0, 1)$. A countable product of standard spaces is standard, since a countable product of compact metric spaces is compact and metric (@thm:metz-countable-product, @thm:tych-tychonoff). We use two properties.

- A countable family of open balls generates $\mathcal{B}$, and it separates points: for $x \ne y$ one ball of the family contains exactly one of them. Take the rational radii and the centers in a countable dense set.
- The measure $E \mapsto \mu(E \cap X)$ on $K$ is a Radon measure. So each $B \in \mathcal{B}$ contains compact sets whose measures come as near to $\mu(B)$ as we like (@thm:rmk-regular).

Our σ-algebra is not completed. A subset of a null set need not be in $\mathcal{B}$.

## Invertible systems

A null set does not count, so it must not decide if a map is invertible.

::: definition def:mps-invertible (Invertible system)
A system $(X, \mathcal{B}, \mu, T)$ is invertible modulo null sets, for short *invertible*, if there is an $X' \in \mathcal{B}$ with $\mu(X') = 1$ such that $T$ maps $X'$ one-to-one onto $X'$ and the inverse $X' \to X'$ is measurable.
:::

We may then leave out the null set $X \setminus X'$ and take $T$ as a bijection. The inverse keeps $\mu$ too: for measurable $A \subseteq X'$ the set $TA$ is measurable, and $\mu(TA) = \mu(T^{-1}(TA) \cap X') = \mu(A)$.

The doubling map is not invertible. Let $\mu(X') = 1$. Then almost every $x \in [0, \frac12)$ has both $x$ and $x + \frac12$ in $X'$, and these two points have the same image.

::: check chk:mps-systems
1. Let $X = \{1, \dots, n\}$ with the measure $\frac1n$ for each point. Which maps $T : X \to X$ keep it?
2. Why does @prop:mps-pi-system need $\mu(X) = \nu(Y)$? Give an example with $\mathcal{P} = \{\emptyset\}$.
3. Let $T$ keep $\mu$ and let $\mu(A) = 0$. Show that almost no orbit ever visits $A$.
:::
