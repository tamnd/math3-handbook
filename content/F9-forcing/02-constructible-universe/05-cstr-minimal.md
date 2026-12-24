---
title: The smallest inner model
---

Let $N$ be a transitive class that satisfies ZF and contains all ordinals. A person who lives in $N$ can do the construction of Section 2.3 there. She starts with $\emptyset$, forms the definable subsets again and again, and gets the stages $L_0^N, L_1^N, L_2^N, \dots$ of $N$. Do they differ from ours? The definable subsets of a set are the same for her and for us, by @prop:cstr-def-absolute. The limit steps are unions. So she must get the same stages.

If she lives in $\mathbf{L}$, then she finds that each set is in some $L_\alpha$. She says "every set is constructible".

::: definition def:cstr-v-equals-l (Axiom of constructibility)
The **axiom of constructibility** is the statement $\forall x\, \exists \alpha\ (\alpha \text{ is an ordinal} \wedge x \in L_\alpha)$. We write $\mathbf{V} = \mathbf{L}$ for it.
:::

The letters $\mathbf{V}$ and $\mathbf{L}$ are classes, but $\mathbf{V} = \mathbf{L}$ is one sentence in the language of set theory. In it $L_\alpha$ is written out with the formula of the recursion.

::: proposition prop:cstr-l-absolute (The stages are absolute)
Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true. Then for each ordinal $\alpha \in M$ we have $L_\alpha \in M$, and $L_\alpha^M = L_\alpha$. A certain finite list $\Lambda_L$ of these axioms is enough for this.
:::

::: proof
For each ordinal $\alpha$ we have
$$ L_\alpha = \bigcup_{\beta < \alpha} \operatorname{Def}(L_\beta) . $$ {#eq:cstr-one-clause}
For $\alpha = 0$ both sides are empty. For $\alpha = \gamma + 1$ the sets $\operatorname{Def}(L_\beta) = L_{\beta + 1}$ with $\beta \le \gamma$ are subsets of the last one, $L_{\gamma + 1}$. For a limit $\alpha$ the union of the stages $L_{\beta + 1}$ is the union of all stages below $\alpha$. So one rule replaces the three cases of @def:cstr-l.

This is a recursion on $\mathbf{Ord}$ with the relation $\in$. The predecessors of $\alpha$ form the set $\alpha$ itself. The step is given by a formula without parameters: $G(\alpha, s) = \bigcup \{\operatorname{Def}(s(\beta)) : \beta \in \alpha\}$ if $s$ is a function with domain $\alpha$, and $G(\alpha, s) = \emptyset$ if not. If $\alpha, s \in M$, then each $\operatorname{Def}(s(\beta))$ is in $M$ and means the same there, by @prop:cstr-def-absolute. By replacement and union in $M$ also $G(\alpha, s) \in M$, and $G$ is absolute for $M$. Now part 2 of @thm:absm-recursion says that $\alpha \mapsto L_\alpha$ is absolute for $M$. By @rem:absm-finite-list and the same remark for @prop:cstr-def-absolute, the proof uses finitely many axioms.
:::

The class $\mathbf{L}$ in the sense of $M$ is $\mathbf{L}^M = \bigcup_{\alpha \in M} L_\alpha$. So it depends only on the ordinals of $M$. If $M$ contains all ordinals, then $\mathbf{L}^M = \mathbf{L}$. If $M$ is a set with $M \cap \mathbf{Ord} = \delta$, then $\delta$ is a limit ordinal, and $\mathbf{L}^M = L_\delta$.

::: theorem thm:cstr-minimal (L is the smallest inner model)
1. The sentence $\mathbf{V} = \mathbf{L}$ is true in $\mathbf{L}$.
2. If $N$ is an inner model, then $\mathbf{L} \subseteq N$ and $\mathbf{L}^N = \mathbf{L}$.
:::

Part 1 is a theorem of ZF. In part 2, $N$ is given by a formula, so this is a schema.

::: proof
*Part 1.* By @thm:cstr-zf the axioms of ZF are true in $\mathbf{L}$, and $\mathbf{L}$ is transitive. Let $x \in \mathbf{L}$. There is an ordinal $\alpha$ with $x \in L_\alpha$, and $\alpha \in \mathbf{L}$. By @prop:cstr-l-absolute for $M = \mathbf{L}$ we have $L_\alpha^{\mathbf{L}} = L_\alpha$. So "$x \in L_\alpha$" is true in $\mathbf{L}$. As $x$ was any element of $\mathbf{L}$, the sentence $\forall x\, \exists \alpha\ x \in L_\alpha$ is true in $\mathbf{L}$.

*Part 2.* Let $x \in \mathbf{L}$, with $x \in L_\alpha$. Then $\alpha \in N$, since $N$ contains all ordinals. By @prop:cstr-l-absolute for $M = N$ we have $L_\alpha \in N$. As $N$ is transitive, $x \in N$. So $\mathbf{L} \subseteq N$. And $\mathbf{L}^N$ is the union of the sets $L_\alpha^N = L_\alpha$ with $\alpha \in N$. These are all stages.
:::

@fig:cstr-minimal shows part 2 for three inner models.

::: figure fig:cstr-minimal {fig=f9-cstr-minimal width=0.95}
Three inner models with $\mathbf{L}$ inside each. They have the same ordinals, and they differ in width. A person in any of them who builds the constructible sets gets the same class $\mathbf{L}$.
:::

In a universe with $\mathbf{V} = \mathbf{L}$ there is no smaller inner model than $\mathbf{V}$ itself. So with inner models we cannot show that the negation of $\mathbf{V} = \mathbf{L}$ is consistent. Cohen's method of 1963 goes the other way and makes a model larger.

::: corollary cor:cstr-v-equals-l (V = L is consistent relative to ZF)
1. If the theory ZF with the axiom $\mathbf{V} = \mathbf{L}$ is inconsistent, then ZF is inconsistent.
2. ZF with the axiom $\mathbf{V} = \mathbf{L}$ proves the axiom of choice.
:::

::: proof
For part 1 we use @thm:absm-relative-consistency with $T = \mathrm{ZF}$, with the theory $S$ of ZF and $\mathbf{V} = \mathbf{L}$, and with the class $\mathbf{L}$. The class is given by a formula without parameters, and ZF proves that it is not empty. ZF proves $\varphi^{\mathbf{L}}$ for each axiom $\varphi$ of ZF by @thm:cstr-zf, and $(\mathbf{V} = \mathbf{L})^{\mathbf{L}}$ by @thm:cstr-minimal.

For part 2 let $x$ be a set. By $\mathbf{V} = \mathbf{L}$ there is an infinite $\alpha$ with $x \in L_\alpha$, and then $x \subseteq L_\alpha$. By part 4 of @prop:cstr-levels there is a bijection between $L_\alpha$ and the ordinal $|\alpha|$. It gives a well-order of $x$. So each set has a well-order, and this implies the axiom of choice (@thm:cho-equivalence).
:::

So if ZF is consistent, then ZFC is consistent too. The axiom of choice does not bring a contradiction that was not there before. In part 2 each set gets its own well-order. Section 3.2 does better: it defines one well-order of the whole class $\mathbf{L}$.

## Cardinals of L

::: example ex:cstr-cardinals (A cardinal of L that may not be a cardinal)
Let $\omega_1^{\mathbf{L}}$ be the least ordinal that $\mathbf{L}$ calls uncountable. So in $\mathbf{L}$ there is no function from $\omega$ onto it.

Each cardinal $\kappa$ of $\mathbf{V}$ is a cardinal of $\mathbf{L}$: if $\mathbf{L}$ had a bijection from $\kappa$ onto a smaller ordinal, then $\mathbf{V}$ would have the same bijection. So $\omega_1$ is an uncountable cardinal of $\mathbf{L}$, and $\omega_1^{\mathbf{L}} \le \omega_1$. The other direction may fail. A function from $\omega$ onto $\omega_1^{\mathbf{L}}$ is a set, and $\mathbf{V}$ may have such a function while $\mathbf{L}$ has none. Then $\omega_1^{\mathbf{L}}$ is a countable ordinal.

In ZFC we cannot decide which case holds. If $\mathbf{V} = \mathbf{L}$, then $\omega_1^{\mathbf{L}} = \omega_1$. Chapters 4 and 5 add to a model a new function from $\omega$ onto a given ordinal, and in such an extension $\omega_1^{\mathbf{L}}$ can be countable.
:::

The same example shows what is not absolute. The function $\alpha \mapsto L_\alpha$ is the same in $\mathbf{L}$ and in $\mathbf{V}$, but the function $\alpha \mapsto \omega_\alpha$ need not be.

::: pitfall
$\mathbf{L}$ is not small. Each stage gets only few new sets, but $\mathbf{L}$ is a proper class, and it contains all ordinals. If $\mathbf{V} = \mathbf{L}$, then it contains all sets. Nothing in ZFC tells us that some set is missing in $\mathbf{L}$.
:::

::: check chk:cstr-minimal
1. Let $N_1$ and $N_2$ be inner models. Show that $\mathbf{L} \subseteq N_1 \cap N_2$.
2. Let $M$ be a countable transitive model of ZF with $M \cap \mathbf{Ord} = \delta$. What is $\mathbf{L}^M$? Is it a model of ZF?
3. Why does the proof of part 2 of @thm:cstr-minimal need that $N$ contains all ordinals?
4. Why is "$\mathbf{V} = \mathbf{L}$ is true in $\mathbf{L}$" not true by definition?
:::
