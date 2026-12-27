---
title: No proof in Peano arithmetic
---

Now we know the last base exactly, and we know from Chapter 5 which functions $\mathsf{PA}$ can prove total. This section puts the two together. First we must say with care what $\mathsf{PA}$ is asked to prove.

## The sentence

A theory of arithmetic does not know the word "sequence". But the step of a Goodstein sequence is a simple computation. The digits of $m$ in base $b$, the bump $B_b(m)$ and the ordinal $o_b(m)$ as a code come from recursions in which the exponents are smaller than the number. So these functions are primitive recursive. Let $g$ be the function sign of $\mathsf{PRA}$ with
$$ g(m, 0) = m , \qquad g(m, k + 1) = B_{k + 2}(g(m, k)) \mathbin{\dot{-}} 1 , $$
where $x \mathbin{\dot{-}} 1$ is $x - 1$ for $x > 0$ and $0 \mathbin{\dot{-}} 1 = 0$. So $g(m, k)$ is the term in base $k + 2$ of the sequence from $m$, and after the first 0 all values are 0. The sentence
$$ \forall m \, \exists k \; g(m, k) = 0 $$ {#eq:indp-goodstein}
says that each Goodstein sequence ends. In $\mathsf{PA}$ it is read with the translation of $g$, as each formula of $\mathsf{PRA}$ in this book. By @thm:oar-goodstein it is true.

A true sentence cannot be refuted in $\mathsf{PA}$, because all axioms of $\mathsf{PA}$ are true in $\mathbb{N}$. So if $\mathsf{PA}$ does not prove it, then $\mathsf{PA}$ does not decide it. An **independence result** for a theory $T$ is a theorem which says that $T$ neither proves nor refutes a certain sentence. For all sentences of this chapter one half is easy in this way, and the work is in the other half.

## The right starts

We need starts $m$ for which the last base is larger than $F_{\varepsilon_0}(n) = F_{e_n}(n)$. Recall the towers $e_0 = \omega$, $e_{k + 1} = \omega^{e_k}$ and $2_0 = 1$, $2_{k + 1} = 2^{2_k}$. In base 2 the number $2_{k + 1}$ is a tower of twos, and $\omega$ takes their place:
$$ o_2(2_1) = o_2(2) = \omega = e_0 , \qquad o_2(2_{k + 2}) = o_2(2^{2_{k + 1}}) = \omega^{o_2(2_{k + 1})} , \quad \text{so} \quad o_2(2_{k + 1}) = e_k . $$ {#eq:indp-towers}
The start $2_{n + 2}$ has the ordinal $e_{n + 1} = \omega^{e_n}$, and its last base is $F_{e_n}(2)$. The index is right, and the argument is too small. So we put a second tower behind the first one. Its part of the walk comes first, because a walk works from the right, and it makes the base large.

| $k$ | Start $2_k + 2_{k - 1}$ | Ordinal | Last base |
| --- | --- | --- | --- |
| 1 | $2 + 1 = 3$ | $\omega + 1$ | $7$ |
| 2 | $4 + 2 = 6$ | $\omega^\omega + \omega$ | $F_\omega(5)$ |
| 3 | $16 + 4 = 20$ | $\omega^{\omega^\omega} + \omega^\omega$ | $F_{\omega^\omega}(F_\omega(2))$ |
| 4 | $65\,536 + 16$ | $\omega^{\omega^{\omega^\omega}} + \omega^{\omega^\omega}$ | $F_{e_2}(F_{\omega^\omega}(2))$ |

::: theorem thm:indp-goodstein (Goodstein's theorem has no proof in $\mathsf{PA}$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each $n$ let $t(n) = 2_{n + 2} + 2_{n + 1}$. The last base of the Goodstein sequence from $t(n)$ is larger than $F_{\varepsilon_0}(n)$.

The sentence @eq:indp-goodstein is true, and $\mathsf{PA}$ does not prove it. $\mathsf{PA}$ does not even prove $\forall n \, \exists k \; g(t(n), k) = 0$.
:::

::: proof
First we compute the last base, in ordinary mathematics. Then we turn a proof in $\mathsf{PA}$ into a program that $\mathsf{PA}$ proves total and that is too slow for this.

*The last base.* We have $t(n) = 2^{2_{n + 1}} + 2^{2_n}$ with $2_{n + 1} > 2_n$. So by @eq:indp-towers the ordinal of $t(n)$ is $e_{n + 1} + e_n$, and this sum is normal. Let $c$ be the last base of the Goodstein sequence from $2_{n + 1}$, whose ordinal is $e_n$. So $c = H_{e_n}(2)$. By @thm:indp-cichon and @thm:ptot-hardy the last base of the sequence from $t(n)$ is
$$ H_{e_{n + 1} + e_n}(2) = H_{e_{n + 1}}(H_{e_n}(2)) = H_{\omega^{e_n}}(c) = F_{e_n}(c) . $$ {#eq:indp-exact}
How large is $c$? A bump never makes a number smaller, so a step takes away at most 1. The sequence from $2_{n + 1}$ needs at least $2_{n + 1}$ steps, and $c \ge 2 + 2_{n + 1} > n$. By part 2 of @thm:ptot-domination, $F_{e_n}$ is strictly increasing. So
$$ F_{e_n}(c) > F_{e_n}(n) = F_{\varepsilon_0}(n) . $$

*No proof.* Suppose that $\mathsf{PA}$ proves $\forall n \, \exists k \; g(t(n), k) = 0$. The function $t$ is primitive recursive, so $R(n, k) = \bigl( g(t(n), k) = 0 \bigr)$ is a formula of $\mathsf{PRA}$ without quantifiers. By @lem:ptot-search, with $u(n, k) = k + 2$, there is a program $e$ that searches for such a $k$ and gives out $k + 2$, and $\mathsf{PRA}$ proves
$$ \exists s \, \mathrm{Run}(\bar{e}, n, s) \leftrightarrow \exists k \, R(n, k) . $$
So $\mathsf{PA}$ proves that $e$ stops for each $n$. Let $h$ be the function that $e$ computes. It is provably total in $\mathsf{PA}$, and by part 1 of @cor:ptot-epsilon there is a code $\alpha$ below $\varepsilon_0$ with $h(n) \le F_\alpha(n + 1)$ for all $n$.

The number $h(n)$ is a base $k + 2$ in which the term is 0. So it is at least the last base, and $h(n) > F_{\varepsilon_0}(n)$ for all $n$. But by part 2 of @cor:ptot-epsilon the function $F_{\varepsilon_0}$ is larger than $F_\alpha(n + 1)$ for large $n$. This is a contradiction.

If $\mathsf{PA}$ proved @eq:indp-goodstein, it would also prove the sentence for the starts $t(n)$. By @thm:oar-goodstein both sentences are true.
:::

What did $\mathsf{PA}$ have to know about ordinals in this proof? Nothing. $\mathsf{PA}$ proves that a program stops, and that is all we took from it. The comparison with the hierarchy took place outside, where we may use that codes are well-ordered. This is the pattern for all unprovability proofs of the chapter:

1. The statement has the form "for each $x$ there is a $y$ with $R(x, y)$", and a program can check $R(x, y)$.
2. If $\mathsf{PA}$ proves it, the program that searches for $y$ is provably total.
3. For suitable starts $x$, which come from a primitive recursive function of $n$, each $y$ is larger than $F_{\varepsilon_0}(n)$.

Only the third point needs a new idea for each statement.

## A proof for each start

There is a second question, and it is easy to mix it up with the first one. Take one start, say 4. The sentence $\exists k \; g(\bar{4}, k) = 0$ is true. Does $\mathsf{PA}$ prove it?

It does, for a silly reason. The number $k = 3 \cdot 2^{402\,653\,211} - 3$ is a witness, and a true equation between closed terms can be proved by computing both sides. This proof is much too long to be written down. But there is another proof, and it is short. $\mathsf{PA}$ knows transfinite induction along the codes below $\alpha$, if $\alpha$ is one fixed code below $\varepsilon_0$. One such $\alpha$ is enough for the sequence from 4, and even for all sequences whose ordinal is below $\alpha$.

Let $G(b, m, j)$ be the function sign for the term with the number $j$ of the sequence from $m$ in base $b$. So $G(b, m, 0) = m$, $G(b, m, j + 1) = B_{b + j}(G(b, m, j)) \mathbin{\dot{-}} 1$, and $g(m, k) = G(2, m, k)$. Let $\hat{o}(b, m)$ be the function sign for the code of $o_b(m)$.

::: proposition prop:indp-each-start (A proof for each start) {lean="none: Mathlib has no Peano arithmetic with its proofs"}

1. For each code $\alpha$ below $\varepsilon_0$, $\mathsf{PA}$ proves
$$ \forall b \ge 2 \; \forall m \, \bigl( \hat{o}(b, m) \prec \alpha \rightarrow \exists j \; G(b, m, j) = 0 \bigr) . $$

2. For each number $m$, $\mathsf{PA}$ proves that the Goodstein sequence from $m$ ends.
:::

::: proof
Let $A(a)$ be the formula $\forall b \ge 2 \; \forall m \, \bigl( \hat{o}(b, m) = a \rightarrow \exists j \; G(b, m, j) = 0 \bigr)$. It says that all sequences whose first ordinal is $a$ end. The plan: $\mathsf{PA}$ proves that $A$ is progressive, and then @thm:gent-lower does the rest.

*Facts about one step.* $\mathsf{PA}$ proves the following for all $b \ge 2$ and all $m$.

- $\hat{o}(b, m)$ is a code, and if it is 0, then $m = 0$.
- If $m < m'$, then $\hat{o}(b, m) \prec \hat{o}(b, m')$. Further $\hat{o}(b + 1, B_b(m)) = \hat{o}(b, m)$, and $B_b(m) \ge m$.
- If $m > 0$ and $m' = B_b(m) \mathbin{\dot{-}} 1$, then $G(b, m, j + 1) = G(b + 1, m', j)$ for all $j$.

The first two are the statements of @lem:oar-hereditary, except for $B_b(m) \ge m$, which follows by the same induction. Their proofs in F3 use strong induction on numbers, facts about digits, and the comparison of two normal forms at the first place where they differ. These are ordinary inductions, for formulas of arithmetic, and the comparison of codes is in @prop:onot-arithmetization. The third one is an induction on $j$ with the equations for $G$.

*$A$ is progressive.* We work in $\mathsf{PA}$. Let $a$ be a code with $A(a')$ for all $a' \prec a$, and let $\hat{o}(b, m) = a$. If $m = 0$, then $j = 0$ is a witness. If $m > 0$, let $m' = B_b(m) \mathbin{\dot{-}} 1$. Then $m' < B_b(m)$, so
$$ \hat{o}(b + 1, m') \prec \hat{o}(b + 1, B_b(m)) = \hat{o}(b, m) = a . $$
By $A(\hat{o}(b + 1, m'))$ there is a $j$ with $G(b + 1, m', j) = 0$, and then $G(b, m, j + 1) = 0$. So $A(a)$ holds, and $\mathsf{PA} \vdash \mathrm{Prog}(A)$.

*Part 1.* By @thm:gent-lower, $\mathsf{PA} \vdash \mathrm{TI}(\alpha, A)$. Together with $\mathrm{Prog}(A)$ this gives $A(a)$ for all $a \prec \alpha$, and this is the claim.

*Part 2.* Let $\alpha = o_2(m) + 1$. This is a code below $\varepsilon_0$, and $\mathsf{PA}$ proves $\hat{o}(2, \bar{m}) \prec \alpha$ by a computation. Part 1 with $b = 2$ gives $\exists j \; g(\bar{m}, j) = 0$.
:::

So $\mathsf{PA}$ proves the sentence for the start 0, for the start 1, for the start 2, and so on. It does not prove the sentence "for all $m$". For different $m$ the proofs use transfinite induction up to different ordinals $o_2(m) + 1$, and these ordinals have no bound below $\varepsilon_0$. A proof for all $m$ would have to pack all of them into one finite proof. If we give $\mathsf{PA}$ one more axiom, the formula $\mathrm{TI}(\varepsilon_0, A)$ for this one formula $A$, then the proof above gives @eq:indp-goodstein at once.

::: pitfall pit:indp-for-each (For each number, and for all numbers)
"For each $m$, $\mathsf{PA}$ proves $\varphi(\bar{m})$" is a statement about infinitely many proofs. "$\mathsf{PA}$ proves $\forall m \, \varphi(m)$" is a statement about one proof. The second implies the first. The sentence @eq:indp-goodstein shows that the first does not imply the second.
:::

Compare this with the consistency of $\mathsf{PA}$ in Chapter 4. There too $\mathsf{PA}$ can check each single number $p$ and prove that $p$ is not a proof of a contradiction. It cannot prove it for all $p$ together. But the reason was another one. That proof goes through a sentence that speaks about its own proofs. Here the reason is growth: a proof of the sentence would give a bound for the last base, and the last base respects no such bound.

::: check chk:indp-goodstein

1. Compute $t(0)$, $t(1)$ and their ordinals.
2. The proof uses $c > n$. What would go wrong for the starts $2_{n + 2}$ without the second tower?
3. In the formula $A(a)$ there is a quantifier for the base. Where does the proof that $A$ is progressive need it?
4. Which $\alpha$ do you need in part 1 to treat all Goodstein sequences from starts below 16 with one proof?
:::
