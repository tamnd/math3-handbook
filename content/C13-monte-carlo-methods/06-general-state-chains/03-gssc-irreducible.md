---
title: Irreducibility and small sets
---

On a countable space, an irreducible chain can reach every state from every state. On $\mathbb{R}$ no single point is reached, so we ask instead that every set of positive size is reached. The size is measured by a measure $\varphi$ that we choose.

::: definition def:gssc-phi-irreducible (φ-irreducible kernel) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsIrreducible, which allows n = 0; the two forms agree, see the text; no tie yet"}
Let $\varphi \ne 0$ be a σ-finite measure on $\mathcal{E}$. A kernel $P$ is **φ-irreducible** if for every $A \in \mathcal{E}$ with $\varphi(A) > 0$ and every $x \in E$ there is an $n \ge 1$ with $P^n(x, A) > 0$.
:::

Mathlib asks the same with $n \ge 0$. The two forms agree. If the condition with $n \ge 0$ holds and $\varphi(A) > 0$, then $h(y) = \sum_{n \ge 0} 2^{-n} P^n(y, A)$ is positive at every $y$. So $Ph(x) > 0$, and some $P^{n+1}(x, A)$ is positive.

The AR(1) chain is irreducible with respect to the Lebesgue measure $\varphi$. The density of $P(x, \cdot)$ is positive everywhere, so $P(x, A) > 0$ whenever $\varphi(A) > 0$.

Irreducibility says that the chain can go everywhere. To compare two starting points we need more: a set from which the next step has a part that does not depend on the start.

::: definition def:gssc-minorization (Minorization condition) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A set $C \in \mathcal{E}$ satisfies the **minorization condition** with an integer $m \ge 1$, a number $\varepsilon > 0$ and a probability $\nu$ on $\mathcal{E}$ if
$$ P^m(x, B) \ge \varepsilon \, \nu(B) \quad \text{for all } x \in C \text{ and } B \in \mathcal{E} . $$ {#eq:gssc-minorization}
The condition is *one-step* if $m = 1$.
:::

::: definition def:gssc-small-set (Small set) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A set $C \in \mathcal{E}$ is a **small set** if it satisfies the minorization condition for some $m$, $\varepsilon$ and $\nu$. We then call $C$ an $(m, \varepsilon, \nu)$-small set.
:::

Take $B = E$ in @eq:gssc-minorization: then $\varepsilon \le 1$. On a countable space every single state $x$ is small, with $m = 1$, $\varepsilon = 1$ and $\nu = P(x, \cdot)$. A subset of a small set is small. On a general space the points are too small to be useful, and a small set plays the part of a state. From every $x \in C$, a part of mass $\varepsilon$ of the law of $X_m$ is the same measure $\varepsilon \nu$. @fig:gssc-kernel shows this part for the AR(1) chain.

::: figure fig:gssc-kernel {fig=c13-gssc-kernel width=0.85}
The densities of $P(x, \cdot) = \mathcal{N}(0.9x, 0.19)$ for $x = -1, 0, 1$, and the function $g$ of @prop:gssc-ar1-small for $C = [-1, 1]$, shaded. Each density lies above $g$. The shaded area is $\varepsilon = 0.03895$, and $g/\varepsilon$ is the law $\nu$.
:::

::: proposition prop:gssc-ar1-small (Compact sets are small for AR(1)) {lean="none: the AR(1) kernel is not in Mathlib"}
For the AR(1) chain with $\rho \ne 0$, let $c > 0$ and $C = [-c, c]$, and let $g$ be the density of $\mathcal{N}(0, s^2)$ moved out by $|\rho| c$:
$$ g(y) = \frac{1}{s\sqrt{2\pi}} \exp\Bigl(-\frac{(|y| + |\rho| c)^2}{2s^2}\Bigr) . $$
Then $P(x, dy) \ge g(y) \, dy$ for all $x \in C$. So $C$ is $(1, \varepsilon, \nu)$-small with $\varepsilon = 2\Phi(-|\rho| c/s)$ and $\nu(dy) = g(y) \, dy/\varepsilon$, where $\Phi$ is the standard normal distribution function. Every bounded Borel set is small.
:::

::: proof
For $|x| \le c$ and real $y$, $|y - \rho x| \le |y| + |\rho| c$, so the density of $P(x, \cdot)$ at $y$ is at least $g(y)$. The function $g$ is even, so
$$ \int g = 2 \int_0^\infty \frac{1}{s\sqrt{2\pi}} e^{-(y + |\rho| c)^2/(2s^2)} \, dy = 2\Bigl(1 - \Phi\bigl(|\rho| c/s\bigr)\Bigr) = 2\Phi(-|\rho| c/s) . $$
This is $\varepsilon$, and $\nu = g/\varepsilon$ is a probability density. A bounded Borel set lies in some $[-c, c]$, and a subset of a small set is small.
:::

For $\rho = 0.9$ and $c = 1$ we have $s = 0.43589$, $|\rho| c/s = 2.0647$ and $\varepsilon = 0.03895$. For $c = 1/2$ the constant is $\varepsilon = 0.3019$, and for $c = 2$ it is $3.636 \cdot 10^{-5}$. A small set is a compromise: a larger $C$ is visited more often, but each visit gives a smaller $\varepsilon$.

For $\rho = 0$ the steps are i.i.d., and the whole line is small with $\varepsilon = 1$ and $\nu = \mathcal{N}(0, 1)$.

## Do small sets exist?

For the AR(1) chain we found small sets by hand. In general a φ-irreducible chain always has them, under a mild condition on $\mathcal{E}$. We state the theorem and do not prove it here. @exr:gssc-small-sets-exist follows the proof of Meyn and Tweedie.

::: theorem thm:gssc-small-sets-exist (Small sets exist) {lean="none: small sets are not in Mathlib"}
Let $\mathcal{E}$ be countably generated, and let $P$ be φ-irreducible. Then every $A \in \mathcal{E}$ with $\varphi(A) > 0$ contains a small set $C$ with $\varphi(C) > 0$.
:::

This is [@robertsrosenthal2004, Theorem 19], where it is credited to Jain and Jamison [@jainjamison1967]. A proof is in [@meyntweedie1993, Theorems 5.2.1 and 5.2.2]. The Borel σ-algebra of $\mathbb{R}^d$ is countably generated, by the balls with rational centres and rational radii. The $m$ that the theorem gives may be larger than $1$.

The splitting of the next section needs a one-step condition. When only $P^m$ has a minorization, we apply the splitting to the *$m$-skeleton*, the chain $X_0, X_m, X_{2m}, \ldots$ with the kernel $P^m$. A law $\pi$ invariant for $P$ is invariant for $P^m$. A limit of averages along the skeleton gives a limit along the chain when we combine the $m$ skeletons that start at $X_0, \ldots, X_{m-1}$. In this chapter we state the theorems for $m = 1$.

Small sets of positive measure need not exist. The rotation of the circle by an irrational angle is a deterministic chain, so each of its nonempty small sets has one point, and no small set has positive length (@exr:gssc-rotation).

::: check chk:gssc-irreducible

1. Is the AR(1) chain with $\rho = 0.9$ irreducible with respect to $\mathcal{N}(0, 1)$? With respect to $\delta_0$?
2. Let $C$ be $(1, \varepsilon, \nu)$-small, and let $P(x, C) \ge \delta > 0$ for all $x$ in a set $D$. Show that $D$ is $(2, \delta\varepsilon, \nu)$-small.
3. Why can no set with a one-step minorization have $\varepsilon > 1$?
:::
