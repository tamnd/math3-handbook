---
title: Many-one reductions
---

Chapter 6 showed that $K_0$ is not decidable by turning each question "is $e \in K$?" into the question "is $\pi(e, e) \in K_0$?" with the same answer (@prop:halt-pairs). This section names that kind of map.

::: definition def:rice-many-one (Many-one and one-one reduction)
Let $A, B \subseteq \mathbb{N}$.

1. A **many-one reduction** from $A$ to $B$ is a total computable function $f \colon \mathbb{N} \to \mathbb{N}$ with $x \in A \iff f(x) \in B$ for every $x$. If there is one, $A$ is *m-reducible* to $B$, written $A \le_m B$.
2. A **one-one reduction** is a many-one reduction that is injective. If there is one, we write $A \le_1 B$.
:::

::: lean def:rice-many-one
:::

The word many-one says that $f$ may send many questions to one. A one-one reduction implies a many-one reduction, so $A \le_1 B$ implies $A \le_m B$. @fig:rice-reduction draws a reduction as two boxes: the map $f$ goes first, and a decider for $B$ after it. Sets of words or of pairs are reduced in the same way, through their codes.

::: figure fig:rice-reduction {fig=f5-rice-reduction width=0.9}
A many-one reduction $f$ from $A$ to $B$. Left, $f$ sends $A$ into $B$ and the rest of $\mathbb{N}$ into the rest. Right, a decider for $A$ built from $f$ and a decider for $B$: the answer for $f(x)$ is the answer for $x$.
:::

::: proposition prop:rice-transitive (Reductions compose)
For all sets $A$, $B$ and $C$:

1. $A \le_m A$, and if $A \le_m B$ and $B \le_m C$, then $A \le_m C$;
2. $A \le_m B$ holds exactly when $\mathbb{N} \setminus A \le_m \mathbb{N} \setminus B$.

The same holds for $\le_1$.
:::

::: proof
1. The identity reduces $A$ to $A$. If $f$ reduces $A$ to $B$ and $g$ reduces $B$ to $C$, then $g \circ f$ is total and computable, and $x \in A \iff f(x) \in B \iff g(f(x)) \in C$. The identity and $g \circ f$ are injective when $f$ and $g$ are.
2. $x \in A \iff f(x) \in B$ says the same as $x \notin A \iff f(x) \notin B$, so the same $f$ serves.
:::

::: lean prop:rice-transitive
:::

::: proposition prop:rice-down (Decidability goes down)
Let $A \le_m B$. If $B$ is decidable, so is $A$. So if $A$ is not decidable, neither is $B$.
:::

::: proof
Let $f$ reduce $A$ to $B$. Then $\chi_A = \chi_B \circ f$, a composition of total computable functions (@def:rgm-decidable).
:::

::: lean prop:rice-down
:::

The second sentence of @prop:rice-down is how the rest of the chapter uses reductions. To prove that $B$ is undecidable, reduce a known undecidable set, most often $K$, *to* $B$. The direction matters. A reduction of $B$ to $K$ says only that $B$ is no harder than $K$, and every decidable set has one (@exr:rice-decidable-reduces).

## $K$ and $K_0$

The map $e \mapsto \pi(e, e)$ is injective, so the proof of @prop:halt-pairs gives $K \le_1 K_0$. The two sets reduce in the other direction too, with the s-m-n theorem.

::: proposition prop:rice-k-k0 ($K$ and $K_0$ are equivalent)
$K \le_1 K_0$ and $K_0 \le_1 K$.
:::

::: proof
The first was shown above. For the second, let $P_c$ be the program of two inputs that, on $(z, y)$, ignores $y$, computes $e$ and $x$ with $z = \pi(e, x)$ and runs $\Phi(e, x)$. It is a program by @thm:halt-universal and @thm:rgm-pairing-computable. Let $f(z) = s^1_1(c, z)$. For every input $y$, $P_{f(z)}$ on $y$ does what $P_c$ does on $(z, y)$. So
$$ f(z) \in K \iff \varphi_{f(z)}(f(z)) \downarrow \iff \Phi(e, x) \downarrow \iff z \in K_0. $$
The function $f$ is primitive recursive by @thm:halt-smn, and it is injective by @exr:halt-smn-length.
:::

::: lean prop:rice-k-k0
:::

The proof shows the pattern that recurs in this chapter. To make questions about a set $B$ out of $K$, build from $e$ a program whose behaviour depends on whether $P_e$ halts on $e$, and let the s-m-n theorem compute its number. The program $P_{f(z)}$ does not need its own input, and only the fact that it halts or not carries the answer.

Mathlib defines both relations for sets of any type with a coding, as `ManyOneReducible` and `OneOneReducible` with the notations `≤₀` and `≤₁`. The lemmas `ManyOneReducible.trans`, `manyOneReducible_refl` and `OneOneReducible.to_many_one` are parts of @prop:rice-transitive, and `ComputablePred.computable_of_manyOneReducible` is @prop:rice-down.

::: check chk:rice-reductions
1. Is the set of even numbers m-reducible to the set $\{ 0 \}$? Is $\{ 0 \}$ m-reducible to $\emptyset$?
2. Let $A \le_m B$, and let $B$ be finite. Must $A$ be finite?
3. Why is the map $e \mapsto \pi(e, e)$ a one-one reduction, and not only a many-one reduction?
:::
