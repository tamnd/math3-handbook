---
title: Exercises
---

::: exercise exr:absm-union {level=1}
1. Compute $\bigcup A$ for $A = V_3$, and show that the axiom of union is true in $V_4$.
2. Show that it is false in the transitive set $\{0, 1, \{1\}, \{1, \{1\}\}\}$.
:::

::: exercise exr:absm-code {level=1}
Find the code of $\{0, \{1\}\}$. Which set has the code 20? Is one of the two sets transitive?
:::

::: exercise exr:absm-natural {level=1}
Write "$x$ is a natural number" as a $\Delta_0$ formula. Then find the part of your formula that is false for $x = \{1\}$.
:::

::: exercise exr:absm-pairing-infinity {level=1}
Find a transitive set in which the axiom of pairing is true and the axiom of infinity is false. Can such a set be finite?
:::

::: exercise exr:absm-onto {level=2}
Write "$f$ is a function from $a$ onto $b$" as a $\Delta_0$ formula. Find a set $M'$ that is not transitive, with elements $f, a, b$, for which the formula is true in $\mathbf{V}$ and false in $M'$.
:::

::: exercise exr:absm-countable {level=2}
Let $M \subseteq N$ be transitive models of ZFC.

1. Let $x \in M$ be countable in $M$. Show that $x$ is countable in $N$.
2. Show that the converse can fail, for a countable $M$ and $N = \mathbf{V}$. Use an ordinal for $x$.
3. In which direction does "$x$ is uncountable" go?
:::

::: exercise exr:absm-h-omega {level=2}
Prove that $H(\omega) = V_\omega$. Which axiom of ZFC is false in this set?
:::

::: exercise exr:absm-h-omega-one {level=2}
Prove that $|H(\omega_1)| = 2^{\aleph_0}$. For the upper bound, take a function $f$ from $\omega$ onto $\{x\} \cup \operatorname{TC}(x)$ with $f(0) = x$, and code $x \in H(\omega_1)$ by the relation $\{(m, n) : f(m) \in f(n)\}$ on $\omega$.
:::

::: exercise exr:absm-v-omega-one {level=2}
Show that the axiom of replacement is false in $V_{\omega_1}$. Use the set of all well-orders of $\omega$.
:::

::: exercise exr:absm-intersection {level=2}
Let $M$ and $N$ be transitive sets in which the axiom of pairing is true.

1. Suppose that $\{a, b\} \in M$ for all $a, b \in M$, and the same for $N$. Show that pairing is true in $M \cap N$.
2. Let $N_0 = \{0, 1, \{1\}\}$, $N_{n+1} = N_n \cup \{N_n\}$ and $N = \bigcup_n N_n$. Show that pairing is true in $\omega$ and in $N$, and false in $\omega \cap N$.
:::

::: exercise exr:absm-cofinality {level=2}
Let $M \subseteq N$ be transitive models of ZFC, and let $\lambda \in M$ be a limit ordinal.

1. Show that $\operatorname{cf}^N(\lambda) \le \operatorname{cf}^M(\lambda)$. So "$\lambda$ is a regular cardinal" goes down from $N$ to $M$.
2. Give an example in which the two cofinalities differ.
:::

::: exercise exr:absm-height {level=2}
Let $M$ be a transitive set, and let $\alpha$ be the least ordinal that is not in $M$.

1. Show that $\alpha = M \cap \mathbf{Ord}$. Find $\alpha$ for $M = V_{\omega + \omega}$ and for $M = H(\omega_1)$.
2. Let the axioms of ZF without the power set axiom be true in $M$. Show that $\alpha$ is closed under the sum, the product and the power of ordinals. Can $\alpha$ be $\omega^\omega$?
:::

::: exercise exr:absm-compute {level=2 compute=true}
A nonempty transitive subset of $V_4$ with at most 6 elements is a small model. List these sets with a program, or use the package `examples/F9/models`. How many are there of each size? In how many is each axiom true? Which of them satisfy the most axioms?
:::

::: exercise exr:absm-lean {level=2 lean=true}
Mathlib defines the ordered pair by `ZFSet.pair x y = {{x}, {x, y}}`. The lemmas `ZFSet.rank_singleton` and `ZFSet.rank_pair` give the ranks of $\{x\}$ and $\{x, y\}$. Prove in Lean that the rank of `ZFSet.pair x y` is $\max(\operatorname{rank}(x), \operatorname{rank}(y)) + 2$.
:::

::: exercise exr:absm-wrong-numbers {level=3}
Let $\Lambda$ be a finite list of theorems of ZF that contains extensionality and infinity and is long enough. Let $(M, E)$ be a set with a relation in which $\Lambda$ is true. Write $\omega^M$ for the element that $(M, E)$ takes for $\omega$. The model has the wrong natural numbers if the elements $n$ of $M$ with $n \mathrel{E} \omega^M$, with the relation $E$, are not isomorphic to $\omega$.

1. Show that a model with a well-founded relation $E$ does not have the wrong natural numbers.
2. Use the compactness theorem to show that $\Lambda$ has a model with the wrong natural numbers.
:::

::: exercise exr:absm-inaccessible-ctm {level=3}
Show that if there is an inaccessible cardinal, then there is a countable transitive set in which all axioms of ZFC are true. Where does the proof need that this is one sentence about a set?
:::

::: exercise exr:absm-least-model {level=3}
Suppose that some $V_\alpha$ is a model of ZFC, and let $\alpha$ be the least such ordinal. Prove that $\operatorname{cf}(\alpha) = \omega$. If the cofinality is larger, build ordinals $\beta_0 < \beta_1 < \cdots$ below $\alpha$ such that $V_\beta \preccurlyeq V_\alpha$ for their supremum $\beta$.
:::

::: exercise exr:absm-quine-atom {level=4 source=rieger1957}
We work in ZF and build a world with a set $x = \{x\}$. Let $F$ be the class function that exchanges $0$ and $1$ and leaves all other sets fixed. Define a new relation by $x \mathrel{E} y \iff x \in F(y)$. For a formula $\varphi$ let $\varphi^E$ be $\varphi$ with $E$ in place of $\in$.

1. Show that $0$ is the only set $x$ with $x \mathrel{E} 0$. Which set is empty in the new world?
2. Show that for each set $s$ there is exactly one $y$ such that $x \mathrel{E} y \iff x \in s$ for all $x$. Conclude that extensionality is true for $E$.
3. Prove $\sigma^E$ for pairing, union, power set, separation and replacement.
4. Prove $\sigma^E$ for infinity. If choice is true, prove it for $E$ in the form for disjoint families.
5. Conclude: if ZF is consistent, then ZF without foundation is consistent with the sentence $\exists x\, (x = \{x\})$.
:::

## Talk about it

- Explain to a friend how a countable set can say that the real line is uncountable. Which function does it miss?
- Which notions of your daily mathematics are absolute, and which are not? Sort ten of them.
- *Teach it.* Show with $V_4$ why extensionality is true in a transitive set, and why pairing fails.
- Project: Draw the transitive sets with at most 4 elements, and mark which axioms are true in each of them.
