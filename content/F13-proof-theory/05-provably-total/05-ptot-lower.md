---
title: PA proves that they are total
---

$F_{\omega^\omega}(5)$ is a number that no machine will ever print. Can $\mathsf{PA}$ prove that it exists, and that $F_{\omega^\omega}(n)$ exists for each $n$? This section shows that it can, for each $\alpha < \varepsilon_0$ in the place of $\omega^\omega$. First we need a formula that says "$F_\alpha(n) = y$".

## The graph as one formula

The definition of $F_\alpha$ is a recursion along ordinals, and a formula of arithmetic cannot refer to itself. But a formula can speak about a finite computation. The walks of the last section are such computations, and their steps are simple.

In $\mathsf{PRA}$ the codes are numbers, and the member $a[n]$, the sum and the power are function signs (@prop:onot-arithmetization). The rule @eq:ptot-hardy-step makes from a state $(a, n)$ the next state. Let it leave the states $(0, n)$ as they are. This is a primitive recursive function on pairs, and so is its repetition. Hence there are function signs $\operatorname{cd}$ and $\operatorname{nb}$ such that
$$ \bigl( \operatorname{cd}(a, n, i), \; \operatorname{nb}(a, n, i) \bigr) \quad \text{is the state after } i \text{ steps from } (a, n) . $$ {#eq:ptot-states}
In the walk of @ex:ptot-hardy-walk, for example, $\operatorname{cd}(\omega^2, 1, 4) = \omega$ and $\operatorname{nb}(\omega^2, 1, 4) = 3$. Now we write
$$ \begin{aligned} H_a(n) = y \quad &\text{for} \quad \exists i \, \bigl( \operatorname{cd}(a, n, i) = 0 \wedge \operatorname{nb}(a, n, i) = y \bigr) , \\ F_a(n) = y \quad &\text{for} \quad H_{\hat{\omega}^a}(n) = y . \end{aligned} $$ {#eq:ptot-graph}
Here $\hat{\omega}^a$ is the code for the power of $\omega$ with the exponent $a$. These are two formulas, and $a$ is a variable in them. So one formula speaks about all functions $F_a$ at once. By part 2 of @thm:ptot-hardy it is true exactly for the right values.

A theory does not know what a formula is meant to say. It has to prove that the formula has the properties that we expect.

::: lemma lem:ptot-graph (What $\mathsf{PRA}$ knows about the hierarchy) {lean="none: Mathlib has no theory PRA"}
$\mathsf{PRA}$ proves for all codes $a, b$ and all numbers $n, y, z$:

1. if $H_a(n) = y$ and $H_a(n) = z$, then $y = z$;
2. $H_0(n) = n$, and $H_{a + 1}(n) = y \leftrightarrow H_a(n + 1) = y$, and $H_a(n) = y \leftrightarrow H_{a[n]}(n) = y$ if $a$ is a limit;
3. if $b + a$ is normal, then $H_{b + a}(n) = y \leftrightarrow \exists z \, \bigl( H_a(n) = z \wedge H_b(z) = y \bigr)$;
4. $F_0(n) = n + 1$, and $F_a(n) = y \leftrightarrow F_{a[n]}(n) = y$ if $a$ is a limit. And $F_{a + 1}(n) = y$ holds if and only if there are sequences $z_0, \dots, z_{n + 1}$ and $i_0, \dots, i_n$ with the following two properties. We have $z_0 = n$ and $z_{n + 1} = y$. For each $j \le n$ the walk from $(\hat{\omega}^a, z_j)$ comes to the code 0 after exactly $i_j$ steps, with the number $z_{j + 1}$.
:::

::: proof

1. When the code 0 is reached, the state does not change any more. So if the code is 0 after $i$ steps and after $j$ steps with $i \le j$, the numbers are equal, by induction on $j$.
2. After $i + 1$ steps from $(a, n)$ the state is the one after $i$ steps from the next state of $(a, n)$. This is an induction on $i$. The three claims are the three kinds of codes.
3. A step changes only the last term of a code. So as long as the walk from $(a, n)$ has not reached 0, the walk from $(b + a, n)$ has the same numbers, and its codes have $b$ in front:
$$ \operatorname{cd}(b + a, n, i) = b + \operatorname{cd}(a, n, i) , \qquad \operatorname{nb}(b + a, n, i) = \operatorname{nb}(a, n, i) . $$
This is an induction on $i$. When the first walk arrives at $(0, z)$, the second one is at $(b, z)$ and goes on from there.

4. The first two claims are part 2 for $\hat{\omega}^0 = 1$ and for the limit $\hat{\omega}^a$. For the third, the walk from $\hat{\omega}^{a + 1}$ goes to $n + 1$ copies of $\hat{\omega}^a$. Apply part 3 to one copy after another. In the one direction a bounded search finds the numbers $z_j$ and $i_j$ in the walk from $(\hat{\omega}^{a + 1}, n)$. In the other direction show by induction on $j$ that after $1 + i_0 + \dots + i_{j - 1}$ steps this walk is at $n + 1 - j$ copies of $\hat{\omega}^a$ with the number $z_j$. This is a formula without quantifiers. The numbers $i_j$ belong to the statement, because in general $\mathsf{PRA}$ cannot collect them from $n + 1$ separate claims that they exist.
:::

All inductions here are for formulas without quantifiers. So $\mathsf{PRA}$ knows how the values of the functions depend on each other. What it does not know is that the values exist.

## Existence by transfinite induction

Let $D(a)$ be the formula
$$ D(a) \; = \; \forall n \, \exists i \; \operatorname{cd}(a, n, i) = 0 . $$ {#eq:ptot-ends}
In words, the walk of Hardy from the code $a$ ends, whatever number it begins with. So $D(a)$ says that $H_a$ is total, and $D(\hat{\omega}^a)$ says that $F_a$ is total.

::: theorem thm:ptot-fast-total ($\mathsf{PA}$ proves $F_\alpha$ total) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each code $\alpha$ below $\varepsilon_0$, $\mathsf{PA} \vdash D(\bar{\alpha})$ and $\mathsf{PA} \vdash D(\hat{\omega}^{\bar\alpha})$. So $H_\alpha$ and $F_\alpha$ are provably total in $\mathsf{PA}$.
:::

::: proof
*$D$ is progressive.* We argue in $\mathsf{PA}$. Let $a$ be a code such that $D(b)$ holds for all $b \prec a$. We show $D(a)$, so let $n$ be given.

- If $a = 0$, then $i = 0$ is good.
- If $a = b + 1$, the next state is $(b, n + 1)$. By $D(b)$ for the number $n + 1$ the walk from there ends after some $i$ steps. So the walk from $(a, n)$ ends after $i + 1$ steps.
- If $a$ is a limit, the next state is $(a[n], n)$ with $a[n] \prec a$. By $D(a[n])$ for the number $n$ the walk ends again.

So $\mathsf{PA} \vdash \mathrm{Prog}(D)$ in the sense of @def:onot-ti-schema.

*The induction.* Let $\beta$ be a code. By @thm:gent-lower, $\mathsf{PA} \vdash \mathrm{TI}(\beta + 1, D)$. The two theorems together give $D(x)$ for all $x \prec \beta + 1$, and so $D(\bar{\beta})$. Take $\beta = \alpha$ and $\beta = \omega^\alpha$.

*A program.* Let $R(n, i)$ be the formula $\operatorname{cd}(\hat{\omega}^{\bar\alpha}, n, i) = 0$, and $u(n, i) = \operatorname{nb}(\hat{\omega}^{\bar\alpha}, n, i)$. The program $e$ of @lem:ptot-search walks until the code is 0 and prints the number. By @thm:ptot-hardy it computes $F_\alpha$. By the lemma and the first part of the proof, $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$. For $H_\alpha$ take $\bar\alpha$ in the place of $\hat{\omega}^{\bar\alpha}$.
:::

Where does the work sit? The formula $D(a)$ is the same for all $\alpha$, and it is short: one $\forall$ and one $\exists$. That $D$ is progressive is a few lines. The work is in $\mathrm{TI}(\beta + 1, D)$. The proof of this in Chapter 4 replaces $D$ by its jump $D'$, then by $D''$, and so on. Each jump adds quantifiers to the induction formula. For an $\alpha$ with a higher tower of powers one needs more jumps. So there is one proof for each $\alpha$, and these proofs do not have a common bound for the quantifiers. We do not get a proof of $\forall a \, D(a)$, and we will see in @sec:ptot-classification that there is none.

## The same thing without codes

For small $\alpha$ one can write these proofs by hand. They show what the jump does.

::: example ex:ptot-omega-by-hand ($F_\omega$ is total)
Let $B(k)$ be the formula "$F_k$ is total", that is, $\forall n \, \exists y \; F_k(n) = y$ with the variable $k$ for a finite code. We argue in $\mathsf{PA}$ and use @lem:ptot-graph.

$B(0)$ holds, since $F_0(n) = n + 1$. Suppose $B(k)$, and let $n$ be given. We show by induction on $j$ that the sequence $z_0 = n$, $z_{j + 1} = F_k(z_j)$ exists up to the place $j$, together with the numbers of steps between its members. For $j = 0$ it does. If $z_j$ exists, then $B(k)$ for the input $z_j$ gives $z_{j + 1}$ and the number of steps. For $j = n + 1$ we get $F_{k + 1}(n)$ by part 4 of the lemma. So $B(k + 1)$ holds.

By induction $B(k)$ holds for all $k$. Since $\omega[n] = n + 1$, $F_\omega(n) = F_{n + 1}(n)$ exists by $B(n + 1)$. So $\mathsf{PA}$ proves that $F_\omega$ is total.
:::

The outer induction is for the formula $B(k)$, which has two quantifiers, $\forall$ in front of $\exists$. Within the step $B(k)$ is used for the inputs $z_0, z_1, \dots$, which are not known in advance. A theory that has induction only for formulas $\exists y \, \theta$ with bounded $\theta$ cannot do this, as we will see in Chapter 8.

What about $F_{\omega \cdot 2}$? Let $B(a)$ say that $F_a$ is total, for any code $a$. The proof above shows that for each code $a$ which is 0 or a limit
$$ \text{if } B(a) , \text{ then } B(a + k) \text{ for all } k , \text{ and so } B(a + \omega) . $$
Two uses give $B(\omega \cdot 2)$. An induction on $k$ with this sentence gives $B(\omega \cdot k)$ for all $k$, and so $B(\omega^2)$. Now look at the sentence
$$ C(k) \; = \; \forall a \, \bigl( B(a) \rightarrow B(a + \omega^k) \bigr) , $$
where $a$ runs over the codes such that $a + \omega^k$ is normal. $C(0)$ is the successor step. If $C(k)$ holds, then $n + 1$ uses of it lead from $a$ to $a + \omega^k \cdot (n + 1)$, and this gives $C(k + 1)$. So all $C(k)$ hold, and with $a = 0$ we get $B(\omega^\omega)$.

The formula $C(k)$ talks about all $a$ with the property $B$. This is Gentzen's jump @eq:gent-jump for a formula that is a little simpler. One jump lifts the bound from $\omega$ to $\omega^\omega$, and the next one to $\omega^{\omega^\omega}$.

::: check chk:ptot-lower

1. The formula "$F_a(n) = y$" has the variable $a$. Why is it still not possible to prove $\forall a \, \forall n \, \exists y \; F_a(n) = y$ in $\mathsf{PA}$ by the argument of @thm:ptot-fast-total?
2. For which formula is transfinite induction used in the proof that $F_{\omega^2}$ is total, and up to which ordinal?
3. Part 1 of @lem:ptot-graph says that there is at most one value. Which statement says that there is at least one?
:::
