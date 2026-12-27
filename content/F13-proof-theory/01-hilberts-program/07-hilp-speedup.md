---
title: Short proofs by ideal means
---

Suppose that an ideal method proves nothing new about some real statement. Is it then useless? Hilbert praised the ideal elements for another reason too: they make proofs short. In this section we make this exact. A sentence can have a proof in $\mathsf{PA}$, and the shortest one can be longer than any computable bound allows, while one more axiom gives a short proof.

## How long is the shortest proof?

We measure a proof by its code. A different measure, such as the number of signs, would change the numbers and not the theorem, because we allow any computable function as a comparison.

Let $\mathsf{PA}^{+}$ be the theory $\mathsf{PA}$ with $\mathrm{Con}_{\mathsf{PA}}$, in its translation to the language of $\mathsf{PA}$, as a further axiom. By @thm:hilp-second it proves more sentences than $\mathsf{PA}$. We look at the sentences that both prove. **Speed-up of proofs** means that a second theory has much shorter proofs for some theorems of the first one.

The idea is a sentence that says "I have no short proof". If $\mathsf{PA}$ had a short proof of it, the sentence would be false, and $\mathsf{PA}$ could see this by a finite check. So $\mathsf{PA}$ would be inconsistent. Hence the sentence is true. This argument itself is short, and it uses that $\mathsf{PA}$ is consistent. It is a proof in $\mathsf{PA}^{+}$. In $\mathsf{PA}$ there is also a proof, but one has to look through all short proofs to see that none of them ends with the sentence.

::: theorem thm:hilp-speedup (Speed-up by a consistency statement) {lean="none: Mathlib has no arithmetization of proofs"}
Let $f \colon \mathbb{N} \to \mathbb{N}$ be a computable function. There are a sentence $A$ and a number $p$ such that

1. $p$ is the code of a proof of $A$ in $\mathsf{PA}^{+}$;
2. $\mathsf{PA}$ proves $A$;
3. no proof of $A$ in $\mathsf{PA}$ has a code that is at most $f(p)$.
:::

::: proof
The sentence has to know $p$, and $p$ is a proof of the sentence. We avoid this circle. We make one sentence $L(\bar{n})$ for each program $n$, and choose the program at the end.

*The formula.* Let $\varphi_x$ be the function that program $x$ computes. By @thm:murec-normal-form, "$s$ codes a halting computation of program $x$ on the input $x$" is a primitive recursive relation, and the output is a primitive recursive function $U(s)$. Let $H(x, s)$ say that $s$ is the smallest number with this property. We write $H$ without quantifiers, as in @sec:hilp-pra. So for each $x$ at most one $s$ satisfies $H(x, s)$, and $\mathsf{PRA}$ proves this. We use @lem:hilp-diagonal with the function $\operatorname{tr}$, as in the proof of @thm:hilp-second. By @def:hilp-contains-pra, $\mathsf{PRA}$ proves that $\operatorname{tr}$ takes $\ulcorner L(\dot{x}) \urcorner$ to $\ulcorner L^{\circ}(\dot{x}) \urcorner$. So there is a formula $L(x)$ of $\mathsf{PRA}$ with
$$ \mathsf{PRA} \vdash L(x) \leftrightarrow \forall s \, \forall q \, \bigl( H(x, s) \wedge q \le U(s) \rightarrow \neg \mathrm{Prf}_{\mathsf{PA}}(q, \ulcorner L^{\circ}(\dot{x}) \urcorner) \bigr) . $$ {#eq:hilp-speedup-formula}
The sentence $L(\bar{n})$ says: "if program $n$ stops on the input $n$ with the output $b$, then no proof in $\mathsf{PA}$ of me has a code that is at most $b$."

*A proof in $\mathsf{PA}^{+}$ for all $x$.* We show
$$ \mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PA}} \rightarrow L(x) . $$ {#eq:hilp-speedup-con}
Work in $\mathsf{PRA}$ and suppose that $L(x)$ is false. Then there are $s$ and $q$ with $H(x, s)$, $q \le U(s)$ and $\mathrm{Prf}_{\mathsf{PA}}(q, \ulcorner L^{\circ}(\dot{x}) \urcorner)$. The conjunction $C(x, s, q)$ of these three facts has no quantifiers. By @eq:hilp-sigma-complete, $\mathsf{PA}$ proves $C^{\circ}(\dot{x}, \dot{s}, \dot{q})$. By @eq:hilp-speedup-formula, $C(x, s, q) \rightarrow \neg L(x)$ is a theorem of $\mathsf{PRA}$, so $\mathsf{PA}$ proves $\neg L^{\circ}(\dot{x})$ by @lem:hilp-operations. But $q$ is a proof of $L^{\circ}(\dot{x})$ in $\mathsf{PA}$. So $\mathsf{PA}$ proves $\bot$, and $\mathrm{Con}_{\mathsf{PA}}$ is false.

The translation of @eq:hilp-speedup-con is a theorem of $\mathsf{PA}$. Hence $\mathsf{PA}^{+}$ proves $\forall x \, L^{\circ}(x)$. Take one such proof and add one step ${\forall}\mathrm{E}$ with the numeral of $n$. Let $h(n)$ be the code of the result. The function $h$ is primitive recursive, and $h(n)$ is a proof of $L^{\circ}(\bar{n})$ in $\mathsf{PA}^{+}$.

*The choice of the program.* The function $n \mapsto f(h(n))$ is computable. Let $e$ be a program for it, let $A$ be $L^{\circ}(\bar{e})$, and let $p = h(e)$. Then $p$ is a proof of $A$ in $\mathsf{PA}^{+}$, and program $e$ stops on the input $e$ with the output
$$ \varphi_e(e) = f(h(e)) = f(p) . $$

*No short proof.* Suppose that $q \le f(p)$ is the code of a proof of $A$ in $\mathsf{PA}$. Let $s$ be the number with $H(e, s)$, so $U(s) = f(p)$. Then $C(\bar{e}, \bar{s}, \bar{q})$ is true, and $\mathsf{PRA}$ proves it by @lem:hilp-computes. So $\mathsf{PRA}$ proves $\neg L(\bar{e})$, and $\mathsf{PA}$ proves $\neg A$. Then $\mathsf{PA}$ is not consistent. But $\mathsf{PA}$ is consistent, so no such $q$ exists.

*A long proof.* By the last step, $\neg \mathrm{Prf}_{\mathsf{PA}}(\bar{q}, \overline{\ulcorner A \urcorner})$ is true for each of the finitely many $q \le f(p)$. $\mathsf{PRA}$ proves these sentences, and it proves $H(\bar{e}, \bar{s})$ and $U(\bar{s}) = \overline{f(p)}$. It also proves that no other $s$ satisfies $H(\bar{e}, s)$. By @eq:hilp-speedup-formula, $\mathsf{PRA}$ proves $L(\bar{e})$, and so $\mathsf{PA}$ proves $A$.
:::

The function $f$ can grow as fast as you like, as long as it is computable. $\mathsf{PA}$ need not prove that the program for $f$ always stops. The proof uses only that it stops on one input, and that is a finite computation.

::: example ex:hilp-speedup-tower (The sentence for $f(p) = 2^p$)
For $f(p) = 2^p$ the sentence $A$ says that it has no proof in $\mathsf{PA}$ with a code that is at most $2^p$. Here $p$ is not a letter but a fixed number, the code of a proof of $A$ in $\mathsf{PA}^{+}$. A person who trusts $\mathrm{Con}_{\mathsf{PA}}$ needs one proof with the code $p$. A person who trusts only $\mathsf{PA}$ needs a proof with a code above $2^p$.

There are faster functions. The towers are defined by $2_0 = 1$ and $2_{k + 1} = 2^{2_k}$. So $2_1 = 2$ and $2_2 = 4$, then $2_3 = 16$ and $2_4 = 65536$. The function $f(p) = 2_p$ is computable. So for some sentence and its code $p$, each proof in $\mathsf{PA}$ has a code above a tower of $p$ twos (@fig:hilp-speedup). No computer could hold it. Yet it exists, by the theorem.
:::

::: figure fig:hilp-speedup {fig=f13-hilp-speedup width=1.0}
The codes of the two proofs on a scale of towers. The marks on the line are the towers $2_0, 2_1, 2_2, \dots$, at equal distances, so a step to the right takes $x$ to $2^x$. The code $p$ of the proof in $\mathsf{PA}$ with $\mathrm{Con}_{\mathsf{PA}}$ is on the left. For $f(p) = 2_p$, no proof in $\mathsf{PA}$ has a code up to the mark $2_p$, and the shortest one is somewhere to the right of it.
:::

The theorem is not about $\mathsf{PA}$ only. The proof works for each consistent theory $T$ that contains $\mathsf{PRA}$ and has a primitive recursive list of axioms. Ehrenfeucht and Mycielski have a general reason [@ehrenfeuchtmycielski1971]: if $T$ with the axiom $\neg B$ is undecidable, then the axiom $B$ shortens the proofs of some theorems of $T$ by more than any given computable function. So a real statement can be provable by finite methods in principle and by ideal methods in practice.

Chapter 2 has a speed-up of another kind. There the theory stays the same, and one rule, the cut, makes proofs shorter by a tower.

::: check chk:hilp-speedup

1. Is $L(\bar{n})$ true if program $n$ does not stop on the input $n$?
2. Where does the proof use @thm:hilp-provable-completeness, and where only @lem:hilp-computes?
3. Why does the theorem not contradict the fact that $\mathsf{PA}$ proves $A$?
:::
