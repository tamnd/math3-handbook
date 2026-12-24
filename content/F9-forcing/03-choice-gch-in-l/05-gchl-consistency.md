---
title: What Gödel proved
---

Is the continuum hypothesis true? The last section does not say so. It says that CH is true in one world, and this world might be smaller than ours. But one part of the question is now decided for ever. Nobody will find a refutation of CH from the axioms of ZFC, unless ZF itself has a contradiction.

## A translation of proofs

::: theorem thm:gchl-consistency (Gödel: relative consistency of AC and GCH)
If ZF is consistent, then ZFC with GCH is consistent. The theory stays consistent if we add the axiom $\mathbf{V} = \mathbf{L}$.
:::

::: proof
Let $S$ be the theory ZF with the axiom $\mathbf{V} = \mathbf{L}$. By @thm:gchl-choice and @thm:gchl-gch, $S$ proves the axiom of choice and GCH. So each theorem of ZFC with GCH and $\mathbf{V} = \mathbf{L}$ is a theorem of $S$. By @cor:cstr-v-equals-l, a contradiction in $S$ gives a contradiction in ZF. So if ZF is consistent, then $S$ is consistent, and so are ZFC with GCH and all parts of $S$.
:::

The hypothesis is the consistency of ZF, not of ZFC. In particular, *the axiom of choice does not add a contradiction to ZF*. If you trust ZF, then you can trust ZFC and GCH.

The theorem is a statement about finite texts. Suppose that somebody shows us a proof of $0 = 1$ from the axioms of ZFC and GCH. Then we can do these steps:

1. replace each use of the axiom of choice and of GCH by its proof from $\mathbf{V} = \mathbf{L}$, which gives a proof of $0 = 1$ in $S$;
2. write $\varphi^{\mathbf{L}}$ in place of each line $\varphi$ of this proof, so that each rule of logic stays correct (@thm:absm-relative-consistency);
3. put in front of each relativized axiom its proof in ZF (@thm:cstr-zf and @thm:cstr-minimal).

The last line is $(0 = 1)^{\mathbf{L}}$, which is $0 = 1$. So we have a proof of $0 = 1$ in ZF. No step asks if there is a model, or if $\mathbf{V} = \mathbf{L}$ is true.

::: corollary cor:gchl-no-refutation (What cannot be refuted)
If ZF is consistent, then ZF does not prove that the axiom of choice is false, and ZFC does not prove that $2^{\aleph_0} \ne \aleph_1$.
:::

::: proof
If ZF proves the negation of the axiom of choice, then ZFC is inconsistent, and so is ZF by the theorem. The second statement is proved in the same way.
:::

This is one half of the independence of CH. The other half says that ZFC does not prove CH. An inner model cannot show this in the way in which $\mathbf{L}$ did it here. Suppose that ZFC proves that CH is false in an inner model that some formula defines. Then ZFC with $\mathbf{V} = \mathbf{L}$ proves this too. But under $\mathbf{V} = \mathbf{L}$ the only inner model is $\mathbf{L}$ itself (@thm:cstr-minimal), and CH is true there. A new idea is needed, and it is the subject of Chapters 4 to 6.

::: remark rem:gchl-true
Should we take $\mathbf{V} = \mathbf{L}$ as a new axiom? It answers many questions, and it gives a clear picture of all sets. Many set theorists say no. The axiom says that there are no other sets than the ones that the definitions give, and this limits the idea of an arbitrary subset. The next subsection and Chapter 10 look at large cardinals, and there we see one more reason. Mathematics does not decide this question by a proof.
:::

## Large cardinals in L

An [[inaccessible-cardinal|inaccessible cardinal]] is uncountable, regular and a strong limit (@def:cum-inaccessible). It is weakly inaccessible if it is uncountable, regular and a limit cardinal. Do such cardinals survive in $\mathbf{L}$?

::: proposition prop:gchl-inaccessible (Inaccessible cardinals go down to L)
Let $\kappa$ be a weakly inaccessible cardinal. Then "$\kappa$ is inaccessible" is true in $\mathbf{L}$, and $L_\kappa$ is a model of ZFC and $\mathbf{V} = \mathbf{L}$.
:::

::: proof
*Regular.* Let $\mu < \kappa$ and let $f \in \mathbf{L}$ be a function from $\mu$ to $\kappa$. Then $f$ is also a function in $\mathbf{V}$, and $\kappa$ is regular there. So the values of $f$ are bounded in $\kappa$. This is absolute, so $\kappa$ is regular in $\mathbf{L}$. In the same way $\kappa$ is a cardinal in $\mathbf{L}$. It is uncountable in $\mathbf{L}$, since a function from $\omega$ onto $\kappa$ in $\mathbf{L}$ would be one in $\mathbf{V}$.

*Limit.* Let $\mu < \kappa$ be an infinite cardinal of $\mathbf{L}$. As $\kappa$ is a limit cardinal in $\mathbf{V}$, there is a cardinal $\nu$ of $\mathbf{V}$ with $\mu < \nu < \kappa$. By @ex:cstr-cardinals, $\nu$ is a cardinal of $\mathbf{L}$. So the successor of $\mu$ in the sense of $\mathbf{L}$ is at most $\nu$, and it is below $\kappa$.

*Strong limit.* In $\mathbf{L}$ we have GCH (@thm:gchl-gch). So $\mathbf{L}$ says that $2^\mu = \mu^+$, and we have seen that this is below $\kappa$. So "$\kappa$ is a strong limit" is true in $\mathbf{L}$.

*The model $L_\kappa$.* By @prop:cstr-l-kappa, $L_\kappa$ satisfies all axioms of ZF except perhaps the power set axiom, and $\mathbf{V} = \mathbf{L}$. We work in $\mathbf{L}$ and let $x \in L_\kappa$. Then $x \subseteq L_\alpha$ for some infinite cardinal $\alpha < \kappa$ of $\mathbf{L}$. As in @ex:gchl-powers, each subset of $L_\alpha$ is in $L_\gamma$ for $\gamma = (\alpha^+)^{\mathbf{L}} < \kappa$. So $\{y \in L_\gamma : y \subseteq x\}$ is the power set of $x$ in $L_\kappa$, and it is an element of $L_{\gamma + 1} \subseteq L_\kappa$. Choice is true in $L_\kappa$ by @thm:gchl-choice.
:::

So $\mathbf{V} = \mathbf{L}$ does not remove the small large cardinals. If ZFC with an inaccessible cardinal is consistent, then so is ZFC with an inaccessible cardinal and $\mathbf{V} = \mathbf{L}$. Chapter 10 shows that this ends at the measurable cardinals at the latest. If one of them exists, then $\mathbf{V} \ne \mathbf{L}$.

Can we prove that inaccessible cardinals exist? And if not, can we prove that they do no harm? These are two questions. Write I for the sentence "there is an inaccessible cardinal", and $\operatorname{Con}(T)$ for the sentence of arithmetic that says that the theory $T$ is consistent.

::: proposition prop:gchl-inaccessible-strength (Existence and consistency)
1. If ZFC is consistent, then ZFC does not prove I.
2. If ZFC with I is consistent, then ZFC does not prove the sentence $\operatorname{Con}(\mathrm{ZFC}) \to \operatorname{Con}(\mathrm{ZFC} + \mathrm{I})$.
:::

::: proof
ZFC with I proves $\operatorname{Con}(\mathrm{ZFC})$. Indeed, let $\kappa$ be inaccessible. Then $V_\kappa$ is a set and a model of ZFC (@thm:cum-inaccessible-model), and a theory with a model is consistent. ZFC can carry out this argument, as @sec:cum-inaccessible explains. ZFC interprets arithmetic by the set $\omega$ with its sum and product. So the second incompleteness theorem holds for ZFC and for ZFC with I too.

*Part 1.* If ZFC proves I, then ZFC proves $\operatorname{Con}(\mathrm{ZFC})$. By the second incompleteness theorem of Gödel (@thm:inc-second), ZFC is then inconsistent.

*Part 2.* Suppose that ZFC proves the implication. ZFC with I proves its hypothesis, so ZFC with I proves $\operatorname{Con}(\mathrm{ZFC} + \mathrm{I})$. This is a theory that proves its own consistency. By the second incompleteness theorem it is inconsistent.
:::

Compare part 2 with @thm:gchl-consistency. For AC, for GCH and for $\mathbf{V} = \mathbf{L}$ we can prove that they add no new contradiction. For I such a proof cannot exist, even if we may use all of ZFC, unless ZFC with I is inconsistent. So the theory ZFC with I is stronger in a strict sense. One says that it has a higher *consistency strength*. In Section 7.7 we meet a statement about trees that has at least this strength, in Chapter 10 statements about ultrafilters, and in Section 11.8 one about sets of real numbers.

::: check chk:gchl-consistency
1. Somebody finds a contradiction in ZFC with GCH. What follows for ZF?
2. Why does the proof of @thm:gchl-consistency not need a model of ZF that is a set?
3. Let $\kappa$ be inaccessible in $\mathbf{L}$. Must $\kappa$ be a cardinal in $\mathbf{V}$?
4. Which part of the proof of @prop:gchl-inaccessible fails for a successor cardinal such as $\omega_1$?
:::
