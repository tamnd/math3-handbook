---
title: Exercises
---

::: exercise exr:salg-two-sets {level=1}
Let $X = \{1, 2, 3, 4, 5\}$, $A = \{1, 2, 3\}$ and $B = \{3, 4\}$. Find the atoms of $\{A, B\}$ and list all members of $\sigma(\{A, B\})$. Is $\{1\}$ a member? Is $\{1, 2, 5\}$?
:::

::: exercise exr:salg-which-families {level=1}
Let $X = \{1, 2, 3, 4\}$. For each family, say whether it is a π-system, a Dynkin system, an algebra.

1. $\{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$.
2. $\{\emptyset, X, \{1\}, \{2, 3, 4\}, \{1, 2\}, \{3, 4\}\}$.
3. $\{\emptyset, X, \{1, 2\}, \{3, 4\}, \{1, 3\}, \{2, 4\}\}$.
4. $\{\emptyset, X, \{1\}, \{2\}, \{1, 2\}, \{3, 4\}, \{2, 3, 4\}, \{1, 3, 4\}\}$.
:::

::: exercise exr:salg-three-sets {level=1}
Let $\mu$ be a measure and $A$, $B$, $C$ measurable sets.

1. If $A$, $B$, $C$ are disjoint with $\mu(A) = 0.2$, $\mu(B) = 0.3$ and $\mu(A \cup B \cup C) = 0.9$, find $\mu(C)$ and $\mu(A \cup C)$.
2. If all values are finite, show that $\mu(A \cup B \cup C) = \mu(A) + \mu(B) + \mu(C) - \mu(A \cap B) - \mu(A \cap C) - \mu(B \cap C) + \mu(A \cap B \cap C)$.
:::

::: exercise exr:salg-generators {level=2}
Show that each family generates $\mathcal{B}(\mathbb{R})$:

1. the compact sets;
2. the intervals $[a, b)$ with rational $a < b$.

Show that the open discs generate $\mathcal{B}(\mathbb{R}^2)$.
:::

::: exercise exr:salg-finite-or-uncountable {level=2}
Let $\mathcal{A}$ be an infinite σ-algebra on $X$.

1. Show that there is a sequence of nonempty disjoint sets $A_1, A_2, \dots$ in $\mathcal{A}$. (If some $E \in \mathcal{A}$ has $\{F \in \mathcal{A} : F \subseteq E\}$ infinite, split $E$ into two nonempty members, one of which again has infinitely many members below it.)
2. Deduce that $\mathcal{A}$ is uncountable. So a σ-algebra is finite or uncountable, and no σ-algebra has exactly $\aleph_0$ members.
:::

::: exercise exr:salg-finitely-additive {level=2}
1. On $\mathcal{P}(\mathbb{N})$ let $\mu(E) = 0$ for finite $E$ and $\mu(E) = \infty$ for infinite $E$. Show that $\mu$ is finitely additive and not a measure.
2. On the algebra of the finite sets of $\mathbb{N}$ and their complements, let $\nu(E) = 0$ for finite $E$ and $\nu(E) = 1$ for cofinite $E$. Show that $\nu$ is finitely additive and not countably additive.
:::

::: exercise exr:salg-countable-measure {level=2}
Let $\mathcal{A}$ be the σ-algebra of the countable and co-countable subsets of $\mathbb{R}$ (@ex:salg-examples). Put $\mu(E) = 0$ if $E$ is countable and $\mu(E) = 1$ if $E^c$ is countable. Show that $\mu$ is a measure. Is it complete?
:::

::: exercise exr:salg-dirac-completion {level=2}
Let $\mu = \delta_0$ on $\mathcal{B}(\mathbb{R})$. Describe the null sets of $\mu$, show that $\mu$ is not complete, and show that its completion is $\delta_0$ on all subsets of $\mathbb{R}$. You may use that some subset of $\mathbb{R}$ is not a Borel set.
:::

::: exercise exr:salg-restriction {level=2}
Let $(X, \mathcal{A}, \mu)$ be a measure space and $E \in \mathcal{A}$.

1. Show that $\mu_E(A) = \mu(A \cap E)$ is a measure on $\mathcal{A}$.
2. Show that $\mathcal{A}_E = \{A \cap E : A \in \mathcal{A}\}$ is a σ-algebra on $E$, and that it consists of the members of $\mathcal{A}$ that lie in $E$.
3. Show that $\mu$ is σ-finite if and only if $X$ is a union of increasing sets $X_n \in \mathcal{A}$ with $\mu(X_n) < \infty$.
:::

::: exercise exr:salg-compute {level=2 compute=true}
Use the package `examples/N6/sigma` of @alg:salg-generate, or your own program. Choose $m$ random subsets of $X = \{0, \dots, 9\}$, putting each point in each set with probability $\frac12$.

1. For $m = 1, \dots, 6$, find the mean number of atoms over $10\,000$ trials.
2. Show that the expected number of atoms is $2^m \left(1 - (1 - 2^{-m})^{10}\right)$, and compare.
3. For $m = 6$, how often is $\sigma$ of the family the whole power set?
:::

::: exercise exr:salg-lean {level=2 lean=true}
In Lean with Mathlib, `Measure.dirac a` is the Dirac measure $\delta_a$ on a measurable space. Prove:

1. `Measure.dirac a s = 1` whenever `a ∈ s`, for every set `s`;
2. `Measure.dirac a s = 0` whenever `s` is measurable and `a ∉ s`;
3. part 1 of @thm:salg-continuity, for a measure `μ` and an increasing sequence of sets `A : ℕ → Set α`, as a statement about `Filter.Tendsto`.
:::

::: exercise exr:salg-limits-of-sets {level=3}
Let $(X, \mathcal{A}, \mu)$ be a measure space and $E_1, E_2, \dots \in \mathcal{A}$. Put $\limsup E_n = \bigcap_n \bigcup_{k \ge n} E_k$ and $\liminf E_n = \bigcup_n \bigcap_{k \ge n} E_k$.

1. Show that $\mu(\liminf E_n) \le \liminf \mu(E_n)$.
2. If $\mu(X) < \infty$, show that $\limsup \mu(E_n) \le \mu(\limsup E_n)$. Give an example with $\mu(X) = \infty$ where this fails.
3. If $\sum_n \mu(E_n) < \infty$, show that $\mu(\limsup E_n) = 0$: almost every point lies in only finitely many $E_n$.
:::

::: exercise exr:salg-completion-sandwich {level=3}
Let $(X, \mathcal{A}, \mu)$ be a measure space with completion $(X, \overline{\mathcal{A}}, \bar\mu)$. Show that $E \in \overline{\mathcal{A}}$ if and only if there are $A, B \in \mathcal{A}$ with $A \subseteq E \subseteq B$ and $\mu(B \setminus A) = 0$, and that then $\bar\mu(E) = \mu(A) = \mu(B)$.
:::

::: exercise exr:salg-monotone-class {level=3}
A family $\mathcal{M}$ of subsets of $X$ is a monotone class if it contains the union of each increasing sequence and the intersection of each decreasing sequence of its members. Let $\mathcal{A}_0$ be an algebra on $X$.

1. Show that a monotone class that is an algebra is a σ-algebra.
2. Let $\mathcal{M}$ be the smallest monotone class that contains $\mathcal{A}_0$. Show, with the two steps of the proof of @thm:salg-pi-lambda, that $\mathcal{M}$ is an algebra.
3. Conclude that $\mathcal{M} = \sigma(\mathcal{A}_0)$. This is the monotone class theorem.
:::

::: exercise exr:salg-four-points {level=3}
Let $X = \{1, 2, 3, 4\}$.

1. Find two probability measures on $\mathcal{P}(X)$ that agree on $\{1, 2\}$ and $\{1, 3\}$ and are different. Do these two sets generate $\mathcal{P}(X)$?
2. Show that two probability measures that agree on $\{1, 2\}$, $\{1, 3\}$ and $\{1\}$ are equal.
3. Let $\mu$ and $\nu$ be the counting measure and twice the counting measure on $\mathcal{P}(\mathbb{Q})$. Show that they agree on the π-system of the sets $(a, b] \cap \mathbb{Q}$ with $a < b$, which generates $\mathcal{P}(\mathbb{Q})$. Which hypothesis of @prop:salg-sigma-finite-uniqueness fails?
:::

::: exercise exr:salg-translation {level=3}
Let $\mu$ be a measure on $\mathcal{B}(\mathbb{R})$ with $\mu((0, 1]) = 1$ that is translation invariant: $\mu(B + x) = \mu(B)$ for every Borel set $B$ and $x \in \mathbb{R}$.

1. Show that $\mu((0, \frac1q]) = \frac1q$ for each integer $q \ge 1$, and that $\mu((a, b]) = b - a$ for rational $a < b$.
2. Show, with @thm:salg-continuity, that $\mu((a, b]) = b - a$ for all $a < b$.
3. Conclude that there is at most one such measure.
:::

::: exercise exr:salg-borel-1898 {level=4 source=borel1898}
In his lectures of 1898 Borel says which sets of $[0, 1]$ he will measure. They are the intervals and the sets that one reaches from them by two operations. The first is the union of countably many disjoint sets, with the sum of their measures. The second is the difference $E \setminus F$ of two sets with $F \subseteq E$, with the difference of their measures. Read the passage. Show with @thm:salg-pi-lambda that the smallest family of subsets of $[0, 1]$ that contains the intervals and is closed under these two operations is $\mathcal{B}([0, 1])$. What did Borel still have to show to know that his measure is well defined?
:::

::: exercise exr:salg-dynkin-1961 {level=4 source=dynkin1961}
Dynkin's book on Markov processes uses systems of sets that contain $X$ and are closed under proper differences $B \setminus A$ with $A \subseteq B$ and under unions of increasing sequences. Show that these are exactly the Dynkin systems of @def:salg-dynkin. Then state the π-λ theorem in his terms, and adapt the proof of @thm:salg-pi-lambda to them.
:::
