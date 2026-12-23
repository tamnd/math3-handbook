---
title: How a set knows that it is a stage
---

Suppose that a countable transitive set $M$ is given, and we want to know if it is one of the stages $L_\delta$. From outside we could compare it with each stage. Is there a test that $M$ can do by itself, by looking at its own elements? A sentence that is true in the right sets and false in all other transitive sets would be such a test.

Chapter 3 needs it. There we take a small submodel of a large stage and collapse it. The result is a transitive set, and we know only which sentences are true in it. From this we must conclude that it is a stage $L_\delta$ again, with a small $\delta$.

## The sentence σ

By @prop:cstr-l-absolute, finitely many axioms $\Lambda_L$ of ZF without the power set axiom are enough to make the function $\alpha \mapsto L_\alpha$ correct in a transitive class. We fix once and for all the sentence
$$ \sigma = \text{(the conjunction of a finite list } \Lambda_\sigma) \wedge (\mathbf{V} = \mathbf{L}) . $$ {#eq:cstr-sigma}
The list $\Lambda_\sigma$ consists of $\Lambda_L$, the axiom of infinity, the axiom of separation that gives the set $\omega$, and finitely many axioms that prove that there is no largest ordinal. For this they must give the ordinal $\alpha \cup \{\alpha\}$ for each $\alpha$. We also put into $\Lambda_\sigma$ the finitely many axioms that the recursion for the order of $\mathbf{L}$ in Section 3.2 needs. All these are axioms of ZF, and none is the power set axiom. The proofs of this section stay the same if more such axioms are in the list.

The whole rest of this volume uses the same $\sigma$. We do not need to write it out. We need only the three things that it says: the stages are computed correctly, there is no largest ordinal, and each set is in a stage.

::: theorem thm:cstr-recognition (Recognition of the stages)
1. The sentence $\sigma$ is true in $\mathbf{L}$. It is the conjunction of finitely many axioms of ZF without the power set axiom and of $\mathbf{V} = \mathbf{L}$.
2. If $M$ is a transitive set and $\sigma$ is true in $M$, then $M = L_\delta$ for the ordinal $\delta = M \cap \mathbf{Ord}$, and $\delta$ is a limit ordinal with $\delta > \omega$.
:::

::: proof
*Part 1.* The axioms in $\Lambda_\sigma$ are true in $\mathbf{L}$ by @thm:cstr-zf, and $\mathbf{V} = \mathbf{L}$ is true in $\mathbf{L}$ by @thm:cstr-minimal.

*Part 2.* As $M$ is transitive, the ordinals in $M$ form an initial segment of the ordinals, so $\delta = M \cap \mathbf{Ord}$ is an ordinal. The axiom of infinity and our axiom of separation are true in $M$, so $\omega \in M$ as in part 7 of @prop:absm-axiom-tests. So $\delta > \omega$. If $\alpha \in M$, then $M$ contains the set that $M$ calls $\alpha \cup \{\alpha\}$. This notion is absolute, so $\alpha + 1 \in M$. So $\delta$ is a limit ordinal.

*$L_\delta \subseteq M$.* Let $\alpha < \delta$. Then $\alpha \in M$, and $L_\alpha \in M$ by @prop:cstr-l-absolute. As $M$ is transitive, $L_\alpha \subseteq M$. The union over all $\alpha < \delta$ is $L_\delta$.

*$M \subseteq L_\delta$.* Let $x \in M$. The sentence $\mathbf{V} = \mathbf{L}$ is true in $M$. So there is an ordinal $\alpha \in M$ such that "$x \in L_\alpha$" is true in $M$. As $L_\alpha^M = L_\alpha$, this gives $x \in L_\alpha$, and $\alpha < \delta$.
:::

@fig:cstr-recognition shows the two inclusions of the proof.

::: figure fig:cstr-recognition {fig=f9-cstr-recognition width=0.95}
A transitive set $M$ in which $\sigma$ is true, and the stage $L_\delta$ with the same ordinals. For $\alpha < \delta$ the set $L_\alpha$ is in $M$, so $L_\delta \subseteq M$. Each $x \in M$ is in some $L_\alpha$ with $\alpha \in M$, so $M \subseteq L_\delta$.
:::

The theorem is about transitive sets. The stage $L_\delta$ has many isomorphic copies in which $\sigma$ is true too, and none of the others is transitive. This is no loss, since the collapse makes a well-founded copy transitive.

Part 2 does not say that $\sigma$ is true in each $L_\delta$ with a limit $\delta$. It is false in $L_\omega$, where infinity is false. For which $\delta$ is it true?

::: proposition prop:cstr-l-kappa (Stages in which σ is true)
1. For each ordinal $\alpha$ there is a limit ordinal $\delta > \alpha$ such that $\sigma$ is true in $L_\delta$.
2. Let $\kappa$ be a regular uncountable cardinal. Then each axiom of ZF without the power set axiom is true in $L_\kappa$, and so is $\mathbf{V} = \mathbf{L}$. So $\sigma$ is true in $L_\kappa$.
:::

::: proof
*Part 1.* We use @lem:cstr-reflection for $\theta = \mathbf{Ord}$ and the formula $\sigma$. It gives a limit $\delta > \alpha$ such that $\sigma^{L_\delta}$ is equivalent to $\sigma^{\mathbf{L}}$, and $\sigma^{\mathbf{L}}$ is true.

*Part 2.* $L_\kappa$ is transitive, and $\kappa$ is a limit ordinal larger than $\omega$. Extensionality, foundation, pairing, union and infinity are proved as in @thm:cstr-zf, with ordinals below $\kappa$. The proof of separation needs a $\beta < \kappa$ such that $L_\beta$ reflects a given formula in $L_\kappa$. This is @lem:cstr-reflection for $\theta = \kappa$.

For replacement let $A, \bar{p} \in L_\kappa$, and suppose that for each $x \in A$ there is exactly one $y \in L_\kappa$ with $\psi^{L_\kappa}(x, y, \bar{p})$. Let $s(x) < \kappa$ be the least $\gamma$ with $y \in L_\gamma$. We have $A \subseteq L_\alpha$ for some $\alpha < \kappa$, so $|A| \le |L_\alpha| < \kappa$. As $\kappa$ is regular, the ordinals $s(x)$ have an upper bound $\gamma < \kappa$. So the set $L_\gamma \in L_\kappa$ contains all the values $y$.

Now we know that the axioms of ZF without the power set axiom are true in $L_\kappa$. So @prop:cstr-l-absolute can be used for $M = L_\kappa$. Each $x \in L_\kappa$ is in some $L_\alpha$ with $\alpha < \kappa$, and "$x \in L_\alpha$" is true in $L_\kappa$. This is $\mathbf{V} = \mathbf{L}$ in $L_\kappa$.
:::

The proof of part 2 works in ZF. Without the axiom of choice we may not know that regular uncountable cardinals exist, but part 1 always gives stages above each given ordinal.

::: example ex:cstr-omega-one (The stage $L_{\omega_1}$)
In ZFC the cardinal $\omega_1$ is regular. So $\sigma$ is true in $L_{\omega_1}$, and the power set axiom may be false there. If $\mathbf{V} = \mathbf{L}$, then it is false: each constructible subset of $\omega$ appears before $\omega_1$, as @exr:cstr-h-omega-one shows, and there are uncountably many of them. A set in $L_{\omega_1}$ is a subset of a countable $L_\alpha$, so no element of $L_{\omega_1}$ contains all these subsets.

By the downward theorem of Löwenheim and Skolem, $L_{\omega_1}$ has a countable submodel $X \preccurlyeq L_{\omega_1}$. Its collapse is a countable transitive set in which $\sigma$ is true. So by @thm:cstr-recognition the collapse is $L_\delta$ for a countable limit ordinal $\delta$. In this way we find a countable stage in which $\sigma$ is true, and we did not compute anything in it. Section 3.3 turns this argument into the main tool for $\mathbf{L}$.
:::

::: check chk:cstr-recognition
1. Is $\sigma$ true in $L_{\omega + 1}$? Is it true in $L_{\omega_1 + 1}$?
2. Let $M$ be a transitive set in which $\Lambda_\sigma$ is true, and $\mathbf{V} = \mathbf{L}$ is false. What does the proof of @thm:cstr-recognition still show about $M$ and $L_\delta$?
3. Where does the proof of part 2 of @prop:cstr-l-kappa use that $\kappa$ is uncountable?
4. Let $\kappa$ be regular and uncountable. Is $L_\kappa$ a model of ZF?
:::
