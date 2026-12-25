---
title: Exercises
---

::: exercise exr:ckts-adder {level=1}
Two numbers with $n \geq 1$ binary digits are given. Describe a circuit with $5n - 3$ gates that computes the $n + 1$ digits of their sum.
:::

::: exercise exr:ckts-all-variables {level=1}
Let $f$ depend on all its $n \geq 1$ variables: for each $i$ there is an $x$ such that $f(x)$ changes if $x_i$ changes. Show that $f$ has a size of at least $n - 1$.
:::

::: exercise exr:ckts-parity {level=1}
(a) Show that the parity of $n \geq 1$ bits has the size $n - 1$. (b) Name two other functions of $n \geq 2$ variables with this size. (c) Which depth can the circuit have at least?
:::

::: exercise exr:ckts-undecidable {level=1}
(a) Show that $\mathrm{P/poly}$ is uncountable. Conclude again that it contains a set that no machine decides. (b) Show that some subset of $\{0, 1\}^*$ is not in $\mathrm{P/poly}$.
:::

::: exercise exr:ckts-exp-hard {level=2}
Let $\mathrm{P} = \mathrm{NP}$. Show that there is a set $A \in \mathrm{E}$ such that for all $n \geq 6$ each circuit that decides $A$ for the words of length $n$ has more than $2^n / (2n)$ gates. Hint: take the table of a function with $N = 2^n$ values as a word of length $N$.
:::

::: exercise exr:ckts-formula-depth {level=2}
A *formula* is a circuit in which each gate is a node of at most one other gate, and only once. Show that a function that a formula with $s \geq 1$ gates computes also has a circuit of depth at most $2 \lceil \log_{3/2} (s + 1) \rceil + 1$.
:::

::: exercise exr:ckts-monotone-cvp {level=2}
Let $\mathrm{MCVP}$ be the set of all $\langle C, x \rangle \in \mathrm{CVP}$ such that all gates of $C$ are $\wedge$ or $\vee$. Show that $\mathrm{MCVP}$ is P-complete.
:::

::: exercise exr:ckts-bpp-advice {level=2}
Let $M$ be a probabilistic machine that runs in polynomial time, let $q$ be a polynomial, and let $a_0, a_1, \dots$ be words with $|a_n| \leq q(n)$. Let $A$ be a set such that for each $x$ the answer of $M$ on $\langle x, a_{|x|} \rangle$ to "$x \in A$" is wrong with probability at most $\frac13$. Show that $A \in \mathrm{P/poly}$.
:::

::: exercise exr:ckts-conp-advice {level=2}
Let $\mathrm{coNP} \subseteq \mathrm{NP/poly}$. Show that $\mathrm{PH} = \Sigma_3^p$. Hint: guess the advice, and test it for all words of one length.
:::

::: exercise exr:ckts-pspace {level=2}
Show that $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$ implies $\mathrm{PSPACE} = \Sigma_2^p$.
:::

::: exercise exr:ckts-nc-closed {level=2}
Let $A \leq_{\ell} B$ and $B \in \mathrm{NC}^i$ for some $i \geq 1$. Show that $A \in \mathrm{NC}^j$ with $j = \max(i, 2)$.
:::

::: exercise exr:ckts-matrix-product {level=2}
Let $n \geq 2$ matrices over $\mathbb{F}_2$ with $n$ rows and $n$ columns be given. Show that a circuit of depth $\lceil \log n \rceil (1 + \lceil \log n \rceil)$ and polynomial size computes all entries of their product.
:::

::: exercise exr:ckts-a-four {level=2}
Let $A_4$ be the group of the $12$ even permutations of $\{1, 2, 3, 4\}$. (a) Show that $p \, q \, p^{-1} q^{-1}$ is the identity or a product of two disjoint exchanges, such as $(1\,2)(3\,4)$, for all $p, q \in A_4$. (b) Conclude that no nonempty set of permutations in $A_4 \setminus \{e\}$ has the property of the 5-cycles in @lem:ckts-commutator.
:::

::: exercise exr:ckts-log-advice {level=3}
Let $S$ be the set of all $\langle \varphi, u \, 1 \, 0^{m - |u|} \rangle$ such that $\varphi$ is a formula with $m$ variables, $|u| \leq m$, and some satisfying assignment of $\varphi$ begins with $u$. This set takes the place of $\mathrm{SAT}$, because all questions about one $\varphi$ then have the same length. Suppose that there are a set $D \in \mathrm{P}$, a constant $c$ and words $a_n$ with $|a_n| \leq c \log n + c$ for $n \geq 1$, such that $w \in S \iff \langle w, a_{|w|} \rangle \in D$ for all $w$. Show that $\mathrm{P} = \mathrm{NP}$.
:::

::: exercise exr:ckts-kannan-both {level=3}
(a) Show that the set $A$ in @thm:ckts-kannan can be chosen in $\Sigma_2^p \cap \Pi_2^p$. (b) Suppose that there is one $k$ such that each set in $\mathrm{P}$ is decided by circuits with at most $c \, n^k + c$ gates, where $c$ may depend on the set. Show that $\mathrm{P} \neq \mathrm{NP}$.
:::

::: exercise exr:ckts-two-ones {level=4 source=schnorr1974}
Let $T_n(x) = 1$ if at least two of the $n \geq 2$ bits of $x$ are $1$. Show that $T_n$ has a size of at least $2n - 3$. Hint: take a circuit with the least number of gates and look at a first gate with the inputs $x_i$ and $x_j$. At least one of these two inputs is a node of another gate too.
:::

::: exercise exr:ckts-compute {level=2 compute=true}
Use `Least` and `Formulas` of the package `examples/D14/circuits`. (a) Does a function of three variables need more gates if the value of a gate may be used only once? (b) Now forbid the gates $\oplus$ and $\leftrightarrow$, and use each value only once. How many functions need $0, 1, 2, \dots$ gates? How many gates does the parity of three bits need?
:::

::: exercise exr:ckts-lean {level=2 lean=true}
Let $D$ be a finite set of descriptions, for example the circuits with at most $S$ gates, and let `eval d` be the function that $d$ describes. Prove in Lean: if $2 |D| < 2^{2^n}$, then more than half of all Boolean functions of $n$ variables have no description.

```lean
import Mathlib.Data.Fintype.BigOperators

open Finset Classical in
theorem half_hard {n : ℕ} {D : Type*} [Fintype D]
    (eval : D → (Fin n → Bool) → Bool) (h : 2 * Fintype.card D < 2 ^ 2 ^ n) :
    2 ^ 2 ^ n < 2 * #{f : (Fin n → Bool) → Bool | ∀ d, eval d ≠ f} := by
  sorry
```
:::
