---
title: Exercises
---

::: exercise exr:pspace-two-tosses {level=1}
Find the law of the pair $(d_1, d_2)$ of the first two tosses in each of the three models of Section 1.1. In the model of binary digits, write each of the four events $\{ d_1 = a, d_2 = b \}$ as an interval of $[0, 1)$. Then find the law of $d_1 + d_2$.
:::

::: exercise exr:pspace-sigma-heads {level=1}
Toss a coin twice, with $\Omega = \{ HH, HT, TH, TT \}$, and let $X$ be the number of heads. List the cells and the events of $\sigma(X)$. Is the event "the first toss is a head" in $\sigma(X)$? Is $\mathbf{1}\{X = 1\}$ a function of $X$?
:::

::: exercise exr:pspace-mixture-cdf {level=1}
Let $F_1, F_2, F_3$ be distribution functions and $p_1, p_2, p_3 \ge 0$ with $p_1 + p_2 + p_3 = 1$.

1. Show that $F = p_1 F_1 + p_2 F_2 + p_3 F_3$ is a distribution function. If $X_i$ has the law $F_i$, show that $\mathbb{E}[g(X)] = \sum_i p_i \mathbb{E}[g(X_i)]$ for $X$ with the law $F$ and each bounded Borel $g$, or each $g \ge 0$.
2. For the mixed law of Section 1.5, find $F(1.5)$, $F(2.5)$, the mean and the variance.
:::

::: exercise exr:pspace-function-measurable {level=2}
Let $X$ be a random variable and $g \colon \mathbb{R} \to \mathbb{R}$ a Borel function.

1. Show that $\sigma(g(X)) \subseteq \sigma(X)$.
2. Show that equality holds if $g$ is one to one and $g^{-1}$ is Borel on the range of $g$.
3. Give a Borel $g$ that is not one to one, and an $X$, with $\sigma(g(X)) = \sigma(X)$.
:::

::: exercise exr:pspace-intervals {level=2}
Let $\mu$ and $\nu$ be probabilities on the Borel sets of $\mathbb{R}$ with $\mu((a, b]) = \nu((a, b])$ for all $a < b$. Show that $\mu = \nu$. Is it enough that they agree on the intervals $(a, b]$ with rational $a$ and $b$? Is it enough that they agree on the intervals $(a, a + 1]$ for all real $a$?
:::

::: exercise exr:pspace-exp-quantile {level=2}
Let $F(x) = 1 - e^{-\lambda x}$ for $x \ge 0$, with $\lambda > 0$.

1. Find $F^{-1}$, and show that $-\lambda^{-1} \log U$ has the law $F$ for $U$ uniform on $(0, 1)$.
2. Show that $\lceil -\lambda^{-1} \log U \rceil$ has a geometric law, and find its parameter.
3. A program uses $-\log(1 - U)$ with $U$ from a generator that can return $0$ but never $1$. Which of the two formulas is safe?
:::

::: exercise exr:pspace-cantor-no-density {level=2}
Let $C$ have the Cantor law, with the distribution function $G$.

1. For each $\varepsilon > 0$, find a finite union of intervals with total length less than $\varepsilon$ that has probability $1$ under the Cantor law. Show from @def:pspace-singular-law that the law is not absolutely continuous.
2. Show that $G(3^{-k}) = 2^{-k}$. Conclude that there is no constant $L$ with $|G(x) - G(y)| \le L |x - y|$ for all $x, y$, so the law has no bounded density.
3. Show that $\mathbb{P}(C = x) = 0$ for each $x$ from the continuity of $G$.
:::

::: exercise exr:pspace-limits-measurable {level=2}
Let $X_1, X_2, \ldots$ be random variables.

1. Show that $\sup_n X_n$ and $\limsup_n X_n$ are random variables with values in $[-\infty, \infty]$.
2. Let $T(\omega)$ be the least $n$ with $X_n(\omega) > 0$, and $T(\omega) = \infty$ if there is none. Show that $T$ is a random variable with values in $\{1, 2, \ldots, \infty\}$.
3. Show that $X_T$, put equal to $0$ on $\{ T = \infty \}$, is a random variable.
:::

::: exercise exr:pspace-cantor-self-similar {level=2}
Let $C$ have the Cantor law.

1. Show that the law of $C$ is $\tfrac12 \mu_0 + \tfrac12 \mu_1$, where $\mu_0$ is the law of $C/3$ and $\mu_1$ is the law of $(2 + C)/3$.
2. Use part 1 to find $\mathbb{E}[C]$ and $\mathbb{E}[C^2]$ without a series, and check $\operatorname{Var}(C) = 1/8$.
3. Find $\mathbb{E}[C^3]$ in the same way.
:::

::: exercise exr:pspace-completion {level=2}
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be complete. Let $X$ be a random variable and $Y \colon \Omega \to \mathbb{R}$ a map with $Y = X$ outside a null event. Show that $Y$ is a random variable. Then let $\Omega = \{1, 2, 3\}$, $\mathcal{F} = \{ \emptyset, \{1\}, \{2, 3\}, \Omega \}$ and $\mathbb{P}(\{1\}) = 1$. Find a map $Y$ that equals $X = 0$ outside a null event and is not a random variable.
:::

::: exercise exr:pspace-doob-dynkin-vector {level=3}
Prove @thm:pspace-doob-dynkin for $Y$ with values in $\mathbb{R}^n$: if each coordinate of $Y$ is $\sigma(X)$-measurable, then $Y = g(X)$ with $g \colon E \to \mathbb{R}^n$ measurable. Then let $X$ and $Y$ be random variables with $\sigma(Y) = \sigma(X)$. Show that $Y = g(X)$ and $X = h(Y)$ with Borel $g$ and $h$. Must $g$ be one to one on all of $\mathbb{R}$?
:::

::: exercise exr:pspace-decomposition-unique {level=3}
Prove the uniqueness part of @thm:pspace-lebesgue-decomposition-law. Suppose that $\mu_d + \mu_{ac} + \mu_{sc} = \mu_d' + \mu_{ac}' + \mu_{sc}'$, with parts of the three kinds.

1. Show that $\mu_d = \mu_d'$, by looking at the atoms of both sides.
2. Let $N$ and $N'$ be null sets on which $\mu_{sc}$ and $\mu_{sc}'$ live. Compare the two sides on Borel subsets of $N \cup N'$ and of its complement. Show that $\mu_{sc} = \mu_{sc}'$ and $\mu_{ac} = \mu_{ac}'$.
:::

::: exercise exr:pspace-cylinder-sigma {level=3}
Let $\Omega = \{0, 1\}^{\mathbb{N}}$ with the product σ-algebra $\mathcal{C}$, generated by the cylinder sets.

1. Show that the cylinder sets with the empty set form a π-system.
2. Let $\mathbb{P}$ and $\mathbb{Q}$ be probabilities on $\mathcal{C}$ that agree on all cylinder sets. Show that $\mathbb{P} = \mathbb{Q}$.
3. Let $D \colon [0, 1) \to \Omega$ be the map to the binary digits. Show that a set $A \subseteq \Omega$ is in $\mathcal{C}$ if and only if $D^{-1}(A)$ is a Borel set. Hint: $D$ is a bijection from $[0, 1)$ to the set $\Omega'$ of the sequences that do not end in all ones, and $\Omega \setminus \Omega'$ is countable.
:::

::: exercise exr:pspace-flip-vitali {level=3}
Let $\Omega = \{0, 1\}^{\mathbb{N}}$. For a finite set $J \subseteq \mathbb{N}$, let $\phi_J$ flip the coordinates in $J$. Show that there is no probability $\mathbb{P}$ on all subsets of $\Omega$ with $\mathbb{P}(\phi_J(A)) = \mathbb{P}(A)$ for all $A$ and all finite $J$. Hint: call two sequences equivalent when they differ in finitely many places, and follow the Vitali argument of P1, @thm:no-uniform-all-subsets.
:::

::: exercise exr:pspace-kolmogorov-grundbegriffe {level=4 source=kolmogorov1933}
Read Chapter 1 and Chapter 2 of Kolmogorov's *Grundbegriffe der Wahrscheinlichkeitsrechnung* of 1933. Chapter 1 has the axioms for a finite field of events, and Chapter 2 adds the axiom of continuity. Show that, for a probability on a field of sets, the axiom of continuity is equivalent to countable additivity. Explain why Kolmogorov needs a σ-algebra, and not only a field, to speak of the random variables of an infinite sequence of trials.
:::

::: exercise exr:pspace-borel-block {level=4 source=borel1909}
In 1909 Borel proved that almost every number in $[0, 1)$ is normal in base $2$: each block of $k$ digits occurs with the limit frequency $2^{-k}$. Prove the case of the block $1$, which is the strong law for the digits, with a fourth moment bound and the first lemma of Borel and Cantelli as in P1, Chapter 10. Then extend the proof to the block $11$, where the indicators of the block at the places $j$ and $j + 1$ are not independent. Hint: split the places into the even and the odd ones.
:::

::: exercise exr:pspace-cantor-compute {level=2 compute=true}
The sampler of @alg:pspace-cantor uses $k$ tosses, so it draws a discrete law with $2^k$ atoms. Use `CantorSample` and `SupDistance` of `examples/P3/laws` to draw $n = 100000$ values with $k = 3, 5, 8, 30$. Compare $D_n$ with $2^{-k}$ and with $1/\sqrt{n}$. Explain why $D_n$ does not tend to $0$ as $n$ grows when $k$ is fixed, and how large $k$ must be for a sample of size $n$.
:::

::: exercise exr:pspace-lean {level=2 lean=true}
In Mathlib, `MeasurableSpace.comap X inferInstance` is the σ-algebra $\sigma(X)$ of a function $X \colon \Omega \to \mathbb{R}$, and `Measurable[m] Y` says that $Y$ is measurable for the σ-algebra `m` on $\Omega$. Prove both directions of @thm:pspace-doob-dynkin for real variables.

```lean
open MeasureTheory

example {Ω : Type*} (X Y : Ω → ℝ)
    (hY : Measurable[MeasurableSpace.comap X inferInstance] Y) :
    ∃ g : ℝ → ℝ, Measurable g ∧ Y = g ∘ X := by
  sorry

example {Ω : Type*} (X : Ω → ℝ) {g : ℝ → ℝ} (hg : Measurable g) :
    Measurable[MeasurableSpace.comap X inferInstance] (g ∘ X) := by
  sorry
```
:::
