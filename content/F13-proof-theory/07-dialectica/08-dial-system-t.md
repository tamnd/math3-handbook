---
title: The functions of System T
---

Which functions on numbers can be written in System T? The recursor $R_{\mathbb{N}}$ gives all primitive recursive functions, and $R_{\mathbb{N} \to \mathbb{N}}$ gives the Ackermann function. Higher types give more. @cor:dial-peano says that System T has a term for each function that $\mathsf{PA}$ proves total. In this section we prove the converse, and we keep a promise of F7.

## Each term has a value

Let $t$ be a closed term of type $\mathbb{N}$. In this section a *step* is a β-step or a step of the recursor, at any place inside the term. By @thm:indt-system-t-sn each sequence of steps from $t$ ends.

It ends at a numeral. A step keeps the type and brings in no new free variable, so the last term is again closed and of type $\mathbb{N}$. So let $t$ be a closed term of type $\mathbb{N}$ that allows no step. We use induction on $t$. The term $0$ is a numeral, and if $t = S s$, then $s$ is a numeral by the hypothesis. In all other cases $t$ begins with $\lambda y . \, s$ or with $R_\tau \, a \, g \, s$, and arguments may follow. A variable cannot stand at the beginning, since $t$ is closed. After $\lambda y . \, s$ there is an argument, since $t$ has type $\mathbb{N}$, and this allows a β-step. In $R_\tau \, a \, g \, s$ the term $s$ is a numeral by the hypothesis, and this allows a step of the recursor. So these cases do not occur.

To prove for all $t$ that a sequence of steps leads to a numeral, one uses the method of Tait. For each type $\sigma$ one defines what it means that a term of this type is computable. The definition for $\sigma \to \tau$ has a quantifier over all computable terms of type $\sigma$. So the formula gets longer with the type, and no single formula of arithmetic covers all types. But one term $t$ has only finitely many parts, and these have finitely many types. So for one term the method is a proof in $\mathsf{PA}$.

::: lemma lem:dial-computable (One term at a time) {lean="none: Mathlib has no System T"}
Let $t$ be a closed term of type $\mathbb{N} \to \mathbb{N}$. Then $\mathsf{PA}$ proves the sentence "for each $x$ some sequence of steps leads from $t \, \underline{x}$ to a numeral".
:::

::: proof
Terms and finite sequences of steps have codes, and "the sequence $y$ leads from the term $a$ to the term $b$" is a formula without quantifiers in the language of $\mathsf{PRA}$. For each type $\sigma$ we define a formula $C_\sigma(a)$ about codes of closed terms $a$ of type $\sigma$:

- $C_{\mathbb{N}}(a)$ says that some sequence of steps leads from $a$ to a numeral;
- $C_{\sigma \to \tau}(a)$ is $\forall b \, \bigl( C_\sigma(b) \rightarrow C_\tau(a b) \bigr)$, with $b$ for closed terms of type $\sigma$.

*Step 1.* For each $\sigma$, $\mathsf{PA}$ proves: if $a$ goes to $a'$ in one step and $C_\sigma(a')$, then $C_\sigma(a)$. For $\mathbb{N}$ put the step in front of the sequence. For $\sigma \to \tau$ let $C_\sigma(b)$. Then $C_\tau(a' b)$, and $a b$ goes to $a' b$ in one step, so $C_\tau(a b)$ by the claim for $\tau$. By an induction in $\mathsf{PA}$ on the number of steps the claim holds for sequences of steps too.

*Step 2.* Let $s$ be a term with free variables $x_1, \dots, x_k$ of types $\sigma_1, \dots, \sigma_k$. We show that $\mathsf{PA}$ proves: if $C_{\sigma_i}(b_i)$ for $i = 1, \dots, k$, then $C_\sigma(s')$, where $s'$ is $s$ with $b_i$ in the place of $x_i$. We go through the parts of $s$ from the inside to the outside.

- For a variable this is the assumption. For an application it is the definition of $C_{\sigma \to \tau}$.
- For $\lambda y . \, s$ let $C(c)$. The term $(\lambda y . \, s') c$ goes in one step to $s'$ with $c$ in the place of $y$. This term satisfies $C$ by the claim for $s$, and step 1 gives the claim.
- $0$ is a numeral. If a sequence leads from $s'$ to a numeral, then one leads from $S s'$ to the next numeral.
- For $R_\tau \, a \, g \, s$ let $C(a')$ and $C(g')$ hold. We show $C_\tau(R_\tau \, a' \, g' \, \underline{n})$ for all $n$ by an induction in $\mathsf{PA}$. For $n = 0$ the term goes to $a'$. For $n + 1$ it goes to $g' \, \underline{n} \, (R_\tau \, a' \, g' \, \underline{n})$, and this satisfies $C_\tau$ by the hypothesis, since numerals satisfy $C_{\mathbb{N}}$. In both cases use step 1. Now some sequence leads from $s'$ to a numeral $\underline{n}$. The same steps lead from $R_\tau \, a' \, g' \, s'$ to $R_\tau \, a' \, g' \, \underline{n}$, and step 1 gives the claim.

For the term $t$ step 2 gives $C_{\mathbb{N} \to \mathbb{N}}(t)$. Since numerals satisfy $C_{\mathbb{N}}$, $\mathsf{PA}$ proves $C_{\mathbb{N}}(t \, \underline{x})$ for all $x$.
:::

The proof has two kinds of induction. The inductions on $n$ and on the number of steps take place inside $\mathsf{PA}$. But "for each $\sigma$" and "through the parts of $s$" are inductions outside. They tell us how to write a proof in $\mathsf{PA}$ for the given $t$, with formulas $C_\sigma$ that depend on $t$.

## The theorem

::: theorem thm:dial-system-t (The functions of System T) {lean="none: Mathlib has no System T"}
For a function $f \colon \mathbb{N}^k \to \mathbb{N}$ the following are equivalent.

1. $f$ is provably total in $\mathsf{PA}$.
2. $f$ is provably total in $\mathsf{HA}$.
3. $f$ is given by a closed term $t$ of System T: for all $\vec{n}$ the term $t \, \underline{n_1} \cdots \underline{n_k}$ has the value $f(\vec{n})$.
:::

::: proof
We write the case $k = 1$. More arguments change nothing.

*1 and 2.* "Program $\bar{e}$ halts on each input" is the sentence $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. So the equivalence is @thm:dial-pi2-conservation.

*From 1 to 3.* Let $e$ be a program for $f$ with $\mathsf{PA} \vdash \forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. By part 2 of @cor:dial-peano there is a closed term $r$ with $\mathsf{T} \vdash \mathrm{Run}(\bar{e}, x, r x)$. The theorems of $\mathsf{T}$ are true in the standard model, so for each $n$ the value of $r \, \underline{n}$ is the code of a halting run on the input $n$. The output is $U(r n)$ with the primitive recursive function $U$ of Section 5.2. System T has a term for $U$. So $t = \lambda x . \, U(r x)$ is a term for $f$.

*From 3 to 1.* Let $t$ be a term for $f$. Let $Q(x, y)$ be the formula "$y$ is the code of a sequence of steps from $t \, \underline{x}$ to a numeral", and let $u(y)$ be the number at the end of the sequence. By @lem:ptot-search there is a program $e$ such that $\mathsf{PRA}$ proves $\exists s \, \mathrm{Run}(\bar{e}, x, s) \leftrightarrow \exists y \, Q(x, y)$, and each output of $e$ on $x$ is some $u(y)$ with $Q(x, y)$. By @lem:dial-computable $\mathsf{PA} \vdash \forall x \, \exists y \, Q(x, y)$, and so $\mathsf{PA}$ proves that $e$ halts on each input. Steps do not change the value of a term in the standard model. So the numeral at the end of each sequence from $t \, \underline{n}$ is $f(n)$, and $e$ computes $f$.
:::

This proves @thm:indt-system-t-pa, which F7 stated without a proof. There, "provably total" was said with a formula $\varphi(\vec{x}, y)$ of $\Sigma_1$ form that defines the graph of $f$. This is the same notion. If $\mathsf{PA}$ proves that a program $e$ halts on each input, then $\exists s \, (\mathrm{Run}(\bar{e}, x, s) \wedge U(s) = y)$ is such a formula. Conversely let $\varphi(x, y)$ be $\exists z \, \theta(x, y, z)$. A program that searches for a pair $\langle y, z \rangle$ with $\theta$ and gives out $y$ computes $f$, and @lem:ptot-search shows that $\mathsf{PA}$ proves its totality.

Together with @thm:ptot-classification we now have four descriptions of one class of functions (@fig:dial-system-t). By @cor:ptot-epsilon the function $F_{\varepsilon_0}$ has no term in System T.

::: figure fig:dial-system-t {fig=f13-dial-system-t width=0.95}
Four descriptions of the same functions. They are total by a proof in $\mathsf{PA}$, or by one in $\mathsf{HA}$. They have a closed term of System T. They are computable in a time bounded by a function $F_\alpha$ with $\alpha < \varepsilon_0$. Each arrow says where the step is proved.
:::

## All terms at once

::: corollary cor:dial-termination (Termination of System T) {lean="none: Mathlib has no System T"}
For each single closed term $a$ of type $\mathbb{N}$, $\mathsf{PA}$ proves that some sequence of steps leads from $a$ to a numeral. But $\mathsf{PA}$ does not prove the sentence "for each closed term $a$ of type $\mathbb{N}$ some sequence of steps leads from $a$ to a numeral".
:::

::: proof
By @thm:indt-system-t-sn and the argument at the start of this section some sequence of steps leads from $a$ to a numeral. A program can check this one sequence, so already $\mathsf{PRA}$ proves the first statement by a calculation.

For the second one suppose that $\mathsf{PA}$ proves the sentence. Consider the function $h$ with $h(n) = v + 1$, if $n$ is the code of a closed term $t$ of type $\mathbb{N} \to \mathbb{N}$ and $v$ is the value of $t \, \underline{n}$, and $h(n) = 0$ if $n$ is no such code. The program for $h$ searches for a sequence of steps from $t \, \underline{n}$ to a numeral. By our assumption and @lem:ptot-search $\mathsf{PA}$ proves that it halts on each input. By @thm:dial-system-t there is a closed term $t$ for $h$. Let $m$ be its code. Then $t \, \underline{m}$ has the value $h(m)$, and by the definition of $h$ this value plus 1 is $h(m)$. This is a contradiction.
:::

So this is one more true sentence of the form $\forall \exists$ that $\mathsf{PA}$ does not prove. The proof that all terms have values needs all formulas $C_\sigma$ at once, or an ordinal like $\varepsilon_0$.

## Beyond arithmetic

Does the method end with $\mathsf{PA}$? The theory called *analysis* speaks about numbers and about sets of numbers, and it has the comprehension axiom for each formula. One way to write it down is $\mathsf{PA}^\omega$, which is $\mathsf{HA}^\omega$ with classical logic, together with the axiom of choice for numbers $\forall x^{\mathbb{N}} \, \exists y^\sigma \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x)$. In classical logic this axiom gives comprehension: take for $A(x, y)$ the formula "$y = 0$ if and only if $B(x)$". After the negative translation the axiom of choice is no longer free, since double negations stand inside it. C. Spector found a new recursion that interprets it. *Bar recursion* defines a functional on finite sequences. It continues a sequence as long as a given functional $Y$ has not yet reached its stopping condition, and it assumes that each infinite sequence reaches it.

::: theorem thm:dial-spector (Spector) {lean="none: stated without proof"}
Let $A$ be a sentence that $\mathsf{PA}^\omega$ proves with the axiom of choice for numbers. Then there are closed terms $t$ of System T with bar recursion in all types such that $(A^N)_D(t, x)$ is provable in $\mathsf{T}$ with the equations for bar recursion and a weak rule of extensionality.
:::

We state this theorem without proof and use it nowhere [@spector1962; @kohlenbach2008, Chapter 11]. Bar recursion does not hold in the model of all functions, since a discontinuous $Y$ need not reach its condition. It holds in models of continuous functionals. So the terms of Spector compute, but it is harder to show that they stop. In the language of ordinals, analysis lies beyond $\varepsilon_0$ and beyond the ordinal $\Gamma_0$ of Chapter 11.

::: check chk:dial-system-t

1. Which sentence proves that $t = \lambda x . \, R_{\mathbb{N}} \, 0 \, (\lambda k . \lambda r . \, S (S r)) \, x$ has a value for each $x$? Which formulas $C_\sigma$ occur in the proof?
2. Where does the proof of @lem:dial-computable break if we try to prove the sentence for all terms at once?
3. Is there a term of System T for the function that takes the code of a closed term of type $\mathbb{N}$ to its value? Give the reason.
:::
