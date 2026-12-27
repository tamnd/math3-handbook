---
title: The classification
---

This section joins the two halves of the chapter. On one side, $\mathsf{PA}$ proves that each $F_\alpha$ with $\alpha < \varepsilon_0$ is total. On the other side stand all proofs in $\mathsf{PA}$, and each of them has a name in the sense of @sec:gent-names. We will read a running time out of such a name.

## Looking for a witness in a proof

Suppose that $\mathsf{PA}$ proves $\forall x \, \exists y \, \theta(x, y)$, where $\theta$ has only bounded quantifiers. How can we find a $y$ for a given $x$? One way is to test $y = 0, 1, 2, \dots$ This works, but it does not tell us how long we have to wait. Another way is to look into the proof. The proof must contain a reason for each instance, and so it must know a witness.

A derivation without cuts is best for this. Here is a small one.

::: example ex:ptot-ladder (Where does the ladder end?)
The number 0 is below 2, and the number 5 is not. So there is an $x$ with $x < 2$ and not $x + 1 < 2$. As a sequent this is
$$ \neg \, 0 < 2 , \quad \exists x \, (x < 2 \wedge \neg \, x + 1 < 2) , \quad 5 < 2 . $$
A tooth of the comb of @lem:gent-induction derives it. It has five steps for $\exists$, with the numbers 4, 3, 2, 1, 0 from the bottom to the top. After the step with the number $m$ there is a conjunction, with the parts $m < 2$ and $\neg \, m + 1 < 2$.

We go up from the last sequent and look for the truth. The first and the third formula are false, so the reason must be in the second one. The last step says "take $x = 4$". Is $4 < 2 \wedge \neg \, 5 < 2$ true? No, its first part is false. So we go to the premise with $4 < 2$. There the last step says "take 3", and again the first part $3 < 2$ is false. In the same way we leave 2 behind. Then the step says "take 1", and $1 < 2 \wedge \neg \, 2 < 2$ is true. We stop with the witness 1. @fig:ptot-false-path shows the way.
:::

::: figure fig:ptot-false-path {fig=f13-ptot-false-path width=1.0}
The way through the tooth of @ex:ptot-ladder, from the bottom to the top. Each box has the formulas that are not in all sequents, and its ordinal. The boxes on the left are steps for the existential formula, and the boxes on the right are conjunctions with a false part. The top box has the number 1, for which the instance is true.
:::

What made this work? At each sequent all formulas were false, apart from the one with $\exists x$. If a rule has a false formula below, it has a premise in which the new formula is false too. So we can always go on. We cannot arrive at an axiom, since an axiom contains a true formula. And the ordinals fall, so we cannot go on for ever. The only way out is a step for $\exists x$ with a good number.

## The false path

Now we make this precise for names. Recall from @def:gent-names that a name $h$ is a finite code for an infinite derivation. From $h$ one computes its last rule $\operatorname{rule}(h)$, its last sequent $\operatorname{End}(h)$, an ordinal $o(h)$, a number $c(h)$ that is 0 only if there are no cuts, and names $h[j]$ for the premises.

Fix a bounded formula $\theta(x, y)$ of $\mathcal{L}_A$ with no other free variables, in negation normal form. A bounded quantifier $\forall z < t$ stands for $\forall z \, (\neg \, z < t \vee \dots)$, and $\exists z < t$ for $\exists z \, (z < t \wedge \dots)$. By a *small formula* we mean a closed formula that comes from a subformula of $\theta$ when we put numbers for its free variables, in value form. There are finitely many subformulas, and each of them, read as a relation between numbers, is primitive recursive. So a primitive recursive function decides from the code of a small formula if it is true.

Let $n$ be a number. A name $h$ is *good for* $n$ if $c(h) = 0$ and if each formula of $\operatorname{End}(h)$ is $\exists y \, \theta(n, y)$ or a false small formula. The *false path* of a good name $h$ is the sequence $h_0 = h, h_1, h_2, \dots$ with this rule. If $\operatorname{rule}(h_i)$ is a step for $\exists$ with the main formula $\exists y \, \theta(n, y)$ and a number $k$ such that $\theta(n, k)$ is true, then the path ends, and $k$ is its *witness*. Otherwise $h_{i + 1} = \operatorname{next}(h_i)$, where $\operatorname{next}$ chooses a premise by the last rule:

| $\operatorname{rule}(h)$ | $\operatorname{next}(h)$ |
| --- | --- |
| repetition, $\vee$, $\exists$ | the only part $h[0]$ |
| $\wedge$ with the main formula $A \wedge B$ | $h[0]$ if $A$ is false, and $h[1]$ if not |
| ω-rule with the main formula $\forall z \, (\neg \, z < t \vee A(z))$ | $h[j]$ for the least $j$ such that $A(j)$ is false and $j < t$ |

In all other cases let $\operatorname{next}(h) = h$. The definition shows why we want only bounded quantifiers next to the formula $\exists y \, \theta(n, y)$. At the ω-rule there are infinitely many premises, and one of them has a false instance. We find it by a search below $t$.

::: lemma lem:ptot-false-path (The false path) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $h$ be good for $n$.

1. All names on the false path of $h$ are good for $n$. The path is finite, and it ends with a witness $k$ such that $\theta(n, k)$ is true.
2. $o(h_{i + 1}) < o(h_i)$ for all $i$ below the length of the path.
3. There is a strictly increasing primitive recursive function $g$, which depends only on $\theta$, with the following property. If $m$ is the code of $h$, then for each $i \ge 1$ on the path the code of $h_i$ and the norm of $o(h_i)$ are at most $g^{(i)}(m)$.
:::

::: proof

1. Let $h_i$ be good for $n$, and suppose that the path does not end at $h_i$. We go through the rules and use @thm:gent-names. The formulas of $\operatorname{End}(h_i[j])$ are in $\operatorname{End}(h_i)$, except for the minor formula. So we only have to look at this one.

   - *Axiom.* This is impossible. There is no $X$ here, so an axiom contains a true literal. The formula $\exists y \, \theta(n, y)$ is no literal, and all other formulas are false.
   - *Cut.* This is impossible, since $c(h_i) = 0$.
   - *Repetition.* There is no minor formula.
   - *$\vee$.* The main formula $A \vee B$ is a false small formula. So $A$ and $B$ are false, and they are small.
   - *$\wedge$.* The main formula $A \wedge B$ is false. So $A$ or $B$ is false, and $\operatorname{next}$ takes the premise with a false one.
   - *$\exists$.* If the main formula is a false small formula, then each instance of it is a false small formula. If it is $\exists y \, \theta(n, y)$ with the number $k$, then the minor formula is $\theta(n, k)$. It is a small formula, and it is false because the path does not end here.
   - *ω-rule.* The main formula is a false small formula $\forall z \, (\neg \, z < t \vee A(z))$. So there is a $j < t$ for which $A(j)$ is false. Then $\neg \, j < t \vee A(j)$ is a false small formula, and it is the minor formula of the premise number $j$.

   In each case $h_{i + 1}$ is a part of $h_i$, it is good for $n$, and its ordinal is smaller. The codes are well-ordered, so the path is finite. It can only end with a witness.

2. This was shown in the proof of part 1.
3. The functions $\operatorname{rule}$, $\operatorname{End}$, $o$ and $h, j \mapsto h[j]$ are primitive recursive, and so is the truth of small formulas. So $\operatorname{next}$, as a function on codes of names, is primitive recursive. (Let $\operatorname{next}(z) = 0$ if $z$ is not the code of a name.) Let
$$ g(x) = x + 1 + \sum_{z \le x} \bigl( \operatorname{next}(z) + N(o(\operatorname{next}(z))) \bigr) . $$ {#eq:ptot-speed}
Suppose that the code $z$ of $h_i$ is at most $g^{(i)}(m)$. This is true for $i = 0$. The code of $h_{i + 1}$ and the norm of its ordinal are two terms in the sum for $g(z)$. So both are at most $g(z) \le g^{(i + 1)}(m)$.
:::

So $o(h) > o(h_1) > o(h_2) > \dots$ is a controlled descending sequence for $g$ and $m$. The proof of the lemma is the ladder again. New are the repetitions, where nothing happens except that the ordinal falls. A name without cuts that comes from a name with cuts has many of them.

## One theorem and its name

Before we collect the bounds, let us follow one theorem from its proof to a witness. The function is $n \mapsto \lfloor n / 2 \rfloor$. The theorem says that each number is even or odd:
$$ \forall x \, \exists y \; \bigl( x = 2 \cdot y \; \vee \; x = S(2 \cdot y) \bigr) . $$ {#eq:ptot-half}

::: example ex:ptot-half (The half of a number)
$\mathsf{PA}$ proves @eq:ptot-half by induction on $x$. For $x = 0$ take $y = 0$. If $x = 2y$, then $S(x) = S(2y)$, and the same $y$ is good for $S(x)$. If $x = S(2y)$, then $S(x) = 2 \cdot S(y)$, and $S(y)$ is good. This uses the axiom of induction for the formula $\exists y \, (\dots)$ and four axioms for $+$ and $\cdot$.

*The name $g$ of the proof.* First comes a finite derivation of the theorem from the negations of these five axioms. Then the five axioms are cut away, with the names $\mathsf{Ind}(B)$ and $\mathsf{T}(B_j)$. The result has the last sequent @eq:ptot-half, the ordinal $\omega + 9$ and the cut rank 7. The largest cut formula is the axiom of induction. It has rank 6, and the number $c$ of a name is larger than the ranks of its cut formulas.

*The name without cuts.* We put seven signs $\mathsf{E}$ in front. The name $g_0 = \mathsf{E}^7 g$ has $c(g_0) = 0$, and its ordinal is a tower of seven powers of $\omega$ with $\omega + 9$ on top.

*The input.* Up to now there was no input. For the input $n$ we take the inversion $h = \mathsf{I}^n_C(g_0)$ with the formula @eq:ptot-half as $C$. Its last sequent is $\exists y \, (n = 2 \cdot y \vee n = S(2 \cdot y))$, and this is all. So $h$ is good for $n$. An inversion does not change the ordinal. So $o(h)$ is the same tower for all $n$, and only the code of $h$ grows with $n$.

*The path.* We follow the false path with a program. For $n = 0, 1, \dots, 6$ it has $16 n + 23$ names. All rules before the last one are repetitions, and the last rule is a step for $\exists$ with the number $\lfloor n / 2 \rfloor$. For $n = 6$ we get the witness 3 after 119 names. The work is hidden in the repetitions. Their number grows with $n$, because the tooth number $n$ of the comb uses the step of the induction $n$ times.
:::

The program does not know that the function is the half. It has only the name and the rules for the parts. In the same way each proof in $\mathsf{PA}$ of a sentence $\forall x \, \exists y \, \theta$ is a program for a function. The ordinal bounds its running time.

## The theorem

By the *running time* of a register program on an input we mean the number of steps of its run, until the first halting configuration.

::: theorem thm:ptot-classification (Provably total functions of $\mathsf{PA}$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For a function $f \colon \mathbb{N} \to \mathbb{N}$ the following are equivalent.

1. $f$ is provably total in $\mathsf{PA}$.
2. There are a program that computes $f$ and a code $\alpha$ below $\varepsilon_0$ such that for each $n$ the running time on the input $n$ is at most $F_\alpha(n + 1)$.

Moreover, if $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$, then the program $e$ itself has such an $\alpha$.
:::

The way from a proof to a bound has five steps:

1. a proof of $\mathrm{Tot}(\bar{e})$ in $\mathsf{PA}$;
2. a name without cuts for it;
3. the inversion of this name for the input $n$;
4. the false path of the new name, with its controlled ordinals;
5. the bound for the length of this path, and from it one for the running time.

::: proof
*From a proof to a bound.* Let $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$. The translation of $\mathrm{Run}(\bar{e}, x, s)$ into $\mathcal{L}_A$ is a $\Sigma_1$ formula, up to equivalence in $\mathsf{PA}$, and it is true for the same numbers. Let it be $\exists \vec{w} \, \rho(x, s, \vec{w})$ with a bounded formula $\rho$. We put one bound on all these variables:
$$ \theta(x, y) \; = \; \exists s < S(y) \; \exists \vec{w} < S(y) \; \rho(x, s, \vec{w}) . $$
Then $\mathsf{PA}$ proves $\forall x \, \exists y \, \theta(x, y)$: take the largest of the numbers $s, \vec{w}$ as $y$. And if $\theta(n, k)$ is true, then there is an $s \le k$ that codes the run of $e$ on the input $n$.

*The name.* Let $C$ be the sentence $\forall x \, \exists y \, \theta(x, y)$. By @prop:gent-calculus there are axioms $B_1, \dots, B_r$ of $\mathsf{PA}$ and a finite derivation of $\neg B_1, \dots, \neg B_r, C$. As in the proof of @thm:gent-consistency we cut the axioms, with the names $\mathsf{T}(B_j)$ and $\mathsf{Ind}(B_j)$, and put signs $\mathsf{E}$ in front until the cut rank is 0. This gives a name $g_0$ with $\operatorname{End}(g_0) = C$ and $c(g_0) = 0$. For each $n$ let
$$ h(n) = \mathsf{I}_C^n(g_0) . $$
By @def:gent-names the last sequent of $h(n)$ is $\exists y \, \theta(n, y)$, and $c(h(n)) = 0$. So $h(n)$ is good for $n$. Its ordinal is $\gamma = o(g_0)$. This is a code below $\varepsilon_0$, and it does not depend on $n$. The code $m(n)$ of the name $h(n)$ is a primitive recursive function of $n$.

*The bounds.* Let $l(n)$ be the number of steps on the false path of $h(n)$, let $k(n)$ be its witness, and let $g$ be the function of @lem:ptot-false-path. The ordinals on the path are a controlled descending sequence from $\gamma$ for $g$ and $m(n)$. By @thm:ptot-controlled there is a $\beta < \varepsilon_0$, which depends on $\gamma$ and $g$ only, such that
$$ l(n) \le F_\beta(m(n) + 1) . $$ {#eq:ptot-path-length}
The code of the last name on the path is at most $G(l(n), m(n))$, where $G(i, m) = g^{(i)}(m)$ is a primitive recursive function of $i$ and $m$. The witness $k(n)$ is part of the last rule, and it is primitive recursive in the code of this name. At last, there is an $s \le k(n)$ that codes the run, and its length is a primitive recursive function of $s$. So the running time is at most $t(k(n))$, for the primitive recursive function $t(k) = \max \{ \operatorname{lh}(s) : s \le k \}$. We have found a bound for the running time that is a composition of primitive recursive functions and one use of $F_\beta$. (Replace each primitive recursive function here by a larger one that increases in all arguments.) By @lem:ptot-bounds it has a bound $F_\alpha(n + 1)$ with $\alpha < \varepsilon_0$.

*From a bound to a proof.* Let $e$ compute $f$ with a running time of at most $F_\alpha(n + 1)$. It is possible that $\mathsf{PA}$ does not prove $\mathrm{Tot}(\bar{e})$, by @prop:ptot-other-program. So we take another program for $f$. It has a clock. On the input $n$ it first walks with the rule @eq:ptot-hardy-step from $(\omega^\alpha, n + 1)$ until the code is 0. Let $b$ be the number at the end. Then it runs $e$ on $n$ for $b$ steps. If $e$ has stopped by then, it prints the output of $e$, and if not, it prints 0.

By @thm:ptot-hardy $b = F_\alpha(n + 1)$. So the time is always long enough, and the new program computes $f$. It is the search program of @lem:ptot-search for
$$ R(n, i) \colon \; \operatorname{cd}(\hat{\omega}^{\bar{\alpha}}, n + 1, i) = 0 , \qquad u(n, i) = \text{the output of } e \text{ on } n \text{ after } \operatorname{nb}(\hat{\omega}^{\bar{\alpha}}, n + 1, i) \text{ steps, or } 0 . $$
The configuration after $b$ steps is primitive recursive in $n$ and $b$, so $u$ is a function sign. By @thm:ptot-fast-total, $\mathsf{PA}$ proves $\forall n \, \exists i \, R(n, i)$. So by @lem:ptot-search the new program is provably total in $\mathsf{PA}$.
:::

Look at the second part once more. $\mathsf{PA}$ does not have to know that the clock runs long enough. It proves only that the clock stops. That the output is $f(n)$ is a fact about the program, and @def:ptot-provably-total does not ask for a proof of it.

The theorem speaks about time and not about size. A function with small values can need a long time, and then $\mathsf{PA}$ fails for it although nothing grows. On the other hand the theorem does not depend much on the kind of machine. Suppose that another machine can do the work of a register program in a time that is primitive recursive in the input and the old time, and also the other way round. Then the same class comes out, by @lem:ptot-bounds.

With natural numbers $k$ in the place of $\alpha$ the theorem describes a class that we know. A function is primitive recursive if and only if some program computes it within time $F_k(n + 1)$ for some $k$. From left to right, the program $P_f$ in the proof of @lem:ptot-search has a primitive recursive running time, and @prop:ptot-primitive-recursive bounds it as in part 3 of @lem:ptot-bounds. From right to left, the program with a clock is primitive recursive, because $F_k$ is. This is the "if" that was missing in @sec:ptot-fast. @fig:ptot-classes shows the classes.

::: figure fig:ptot-classes {fig=f13-ptot-classes width=0.95}
Classes of total functions, one inside the other. From the inside to the outside: the primitive recursive functions, the functions with a time bound below $\omega^\omega$, the provably total functions of $\mathsf{PA}$, and all total computable functions. On the edge of each of the first three classes stands a function of the hierarchy that is outside of it: $F_\omega$, $F_{\omega^\omega}$ and $F_{\varepsilon_0}$.
:::

## The first function outside

@fig:ptot-classes has one function that we have not defined yet. The ordinal $\varepsilon_0$ is the limit of the towers $e_0 = \omega$, $e_{k + 1} = \omega^{e_k}$. We take these as its fundamental sequence, so $\varepsilon_0[n] = e_n$, and put
$$ F_{\varepsilon_0}(n) = F_{e_n}(n) . $$ {#eq:ptot-epsilon}

::: corollary cor:ptot-epsilon ($\mathsf{PA}$ stops at $\varepsilon_0$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}

1. If $f$ is provably total in $\mathsf{PA}$, then there is a code $\alpha$ below $\varepsilon_0$ with $f(n) \le F_\alpha(n + 1)$ for all $n$.
2. $F_{\varepsilon_0}$ is total and computable, and it dominates $F_\alpha$ and $n \mapsto F_\alpha(n + 1)$ for each code $\alpha$ below $\varepsilon_0$.
3. $F_{\varepsilon_0}$ is not provably total in $\mathsf{PA}$: for no program that computes it does $\mathsf{PA}$ prove that it stops for each input.
4. The sentence $\forall a \, D(a)$, with $D$ of @eq:ptot-ends and $a$ for all codes, is true, and $\mathsf{PA}$ does not prove it.
:::

::: proof

1. One step of a register program adds at most 1 to one register. So its output is at most the input plus the running time. By the theorem $f(n) \le n + F_\alpha(n + 1)$ for some $\alpha$, and @lem:ptot-bounds gives the claim.
2. For each $n$ the number $F_{e_n}(n)$ exists, because $e_n$ is a code. The code $e_n$ is computable from $n$, and then the walk of Hardy computes the value. Let $\alpha < \varepsilon_0$, and take $r$ with $\alpha < e_r$. If $n \ge \max(1, r, N(\alpha))$, then $\alpha < e_r \le e_n$, and $F_\alpha(n) < F_{e_n}(n) = F_{\varepsilon_0}(n)$ by @thm:ptot-domination. For $n \ge 1$ we also have
$$ F_\alpha(n + 1) \le F_\alpha(F_\alpha(n)) \le F_{\alpha + 1}(n) , $$ {#eq:ptot-shift}
and $F_{\varepsilon_0}$ dominates $F_{\alpha + 1}$.

3. If $F_{\varepsilon_0}$ were provably total, it would be at most $F_\alpha(n + 1)$ for some $\alpha$ and all $n$, by part 1. By part 2 it is larger than this for large $n$.
4. $D(a)$ is true for each code $a$, since each walk of Hardy ends. The function $n \mapsto \hat{\omega}^{e_n}$ is primitive recursive on codes. Suppose that $\mathsf{PA}$ proves $\forall a \, D(a)$. Then it proves $\forall n \, \exists i \, \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$. So by @lem:ptot-search the program that walks from $(\omega^{e_n}, n)$ is provably total. It computes $F_{\varepsilon_0}$, and this contradicts part 3.
:::

What did we assume? The corollary has no hypothesis such as "$\mathsf{PA}$ is consistent". We worked in ordinary mathematics, that is, in set theory. There the codes are well-ordered (@thm:onot-order-type), so false paths and walks end. Our proof that $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$ implies the truth of $\mathrm{Tot}(e)$ used only this. One can also say that all axioms of $\mathsf{PA}$ are true in $\mathbb{N}$, and so are its theorems. Both arguments use something that $\mathsf{PA}$ does not prove.

Compare the result with Chapter 4. There the unprovable sentence was $\mathrm{Con}_{\mathsf{PA}}$, which speaks about proofs. Here we have a sentence about a recursion that one can explain to a programmer in three lines. It says that a certain program always stops. The program does, and $\mathsf{PA}$ cannot prove it. In Chapter 6 the same function hides behind sentences about numbers, trees and colourings.

::: check chk:ptot-classification

1. Let $\operatorname{End}(h)$ have the formulas $\exists y \, \theta(2, y)$ and $\forall z \, (\neg \, z < 3 \vee z < 1)$, and let the last rule of $h$ be the ω-rule. Which premise does the false path take?
2. Why does the first ordinal of the path not depend on the input $n$? Where does $n$ enter the bound @eq:ptot-path-length?
3. The program $e$ computes $f$ within time $F_{\omega^2}(n + 1)$. Does $\mathsf{PA}$ prove $\mathrm{Tot}(\bar{e})$?
4. The function $f$ has only the values 0 and 1, and each program for $f$ needs more than $F_{\varepsilon_0}(n)$ steps for large $n$. Is $f$ provably total in $\mathsf{PA}$?
:::
