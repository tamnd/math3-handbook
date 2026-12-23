---
title: "Link: the size of a set"
---

This section looks ahead to N6 Measure and Integration. No later section of this book depends on it.

## The absolute value as a factor of measure {#sec:lcmp-n6-link link=N6}

Let $K$ be a local field with $q$ elements in its residue field. Its additive group is locally compact. By a theorem of N6 it has a [[haar-measure]] $\mu$, a measure with $\mu(x + E) = \mu(E)$ for all $x \in K$ and all Borel sets $E$. It is finite on compact sets and positive on nonempty open sets. With these properties $\mu$ is unique up to a constant factor (@thm:rmk-haar). We choose the factor so that $\mu(\mathcal{O}_K) = 1$.

The ring $\mathcal{O}_K$ is the disjoint union of $q^n$ translates of $\pi^n\mathcal{O}_K$ (@exr:lcmp-index). They have the same measure, so $\mu(\pi^n\mathcal{O}_K) = q^{-n}$. A disc of $\mathbb{Q}_p$ with the radius $p^{-n}$ has the measure $p^{-n}$. The units have the measure $\mu(U_K) = \mu(\mathcal{O}_K) - \mu(\pi\mathcal{O}_K) = 1 - \frac1q$.

::: proposition prop:lcmp-haar (The normalized absolute value as a factor) {lean="none: Mathlib has the Haar character of a field, but not its equality with the normalized absolute value"}
For $x \in K^\times$ and each Borel set $E \subseteq K$ we have $\mu(xE) = \lvert x \rvert_K \, \mu(E)$.
:::

::: proof
Multiplication by $x$ is a homeomorphism of $K$ and an automorphism of its additive group. So $E \mapsto \mu(xE)$ is a Haar measure too, and it is $c\mu$ with a number $c > 0$. Take $E = \mathcal{O}_K$ and $x = \pi^nu$ with a unit $u$. Then $xE = \pi^n\mathcal{O}_K$, and $c = \mu(\pi^n\mathcal{O}_K) = q^{-n} = \lvert x \rvert_K$, for $n < 0$ because $\mathcal{O}_K = \pi^{-n}(\pi^n\mathcal{O}_K)$.
:::

The formula makes sense for the archimedean local fields. On $\mathbb{R}$ the factor is the usual $\lvert x \rvert$. On $\mathbb{C}$ it is $\lvert x \rvert^2$, since multiplication by $x$ scales areas by $\lvert x \rvert^2$. This is the square that the product formula of a number field needs at a complex place (@thm:padl-places). So one definition gives the right factor at all places: how much does $x$ stretch the measure?
