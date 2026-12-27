---
title: The integers with addition
---

In the group $\mathbb{Z}$ we cannot divide. The question if $\exists x \, (a < 2x \wedge 3x < b)$ has a solution now depends on more than an inequality. This section finds the right language for the integers, eliminates the quantifiers, and proves a theorem on Presburger arithmetic that F2 left without proof.

## A multiple in an interval

::: example ex:qelm-divisibility (Two bounds)
Multiply the conditions $a < 2x$ and $3x < b$ such that $x$ has the factor $6$ in both: $3a < 6x$ and $6x < 2b$. Over $\mathbb{Q}$ the number $6x$ is arbitrary, so a solution exists if and only if $3a < 2b$. Over $\mathbb{Z}$ the number $6x$ is a multiple of $6$. So a solution exists if and only if *a multiple of $6$ lies strictly between $3a$ and $2b$*. For $a = 0$ and $b = 1$ there is none between $0$ and $2$. For $a = 0$ and $b = 4$ there is one, the number $6$ between $0$ and $8$, and $x = 1$.

If there is such a multiple, then there is one among the first six numbers after $3a$. So the formula is equivalent in $\mathbb{Z}$ to
$$ \bigvee_{r = 1}^{6} \bigl( 3a + r < 2b \; \wedge \; 6 \text{ divides } 3a + r \bigr) . $$
The quantifier is gone, but the result uses divisibility by $6$.
:::

@fig:qelm-divisibility compares four cases.

::: figure fig:qelm-divisibility {fig=f8-qelm-divisibility width=0.95}
The line of the numbers $6x$ for four choices of $a$ and $b$. The thick segment is the open interval from $3a$ to $2b$, and the marks are the multiples of $6$. In the second and the third row the interval contains a multiple of $6$. In the first row it contains rational numbers but no multiple of $6$, and in the last row it is empty.
:::

The example suggests that we add divisibility by fixed numbers to the language. Without it the elimination is not possible (@exr:qelm-even).

## Language and axioms

Let $\mathcal{L}_{\mathbb{Z}} = \{+, <, 0, 1\} \cup \{D_n : n \geq 2\}$, where $D_n$ is a unary predicate. In $\mathbb{Z}$ the formula $D_n(x)$ means that $n$ divides $x$. For a term $t$ and $n \in \mathbb{N}$ we write $nt$ for a sum of $n$ terms $t$, and $n$ also for $n \cdot 1$. Let $T_{\mathbb{Z}}$ be the theory with these axioms.

1. The structure is an abelian group with a linear order, and $x < y$ implies $x + z < y + z$.
2. $0 < 1$, and there is no $x$ with $0 < x < 1$.
3. For each $n \geq 2$: for each $x$ there is a $y$ with $x = ny$, or $x = ny + 1$, or ..., or $x = ny + (n - 1)$.
4. For each $n \geq 2$: $D_n(x)$ holds if and only if $x = ny$ for some $y$.

The language has no symbol for the minus sign. We still write $s - t$ in the models, since they are groups, and formulas can be written without it: $s - t < u$ means $s < u + t$, and $D_n(s - t)$ means $D_n(s + (n - 1) t)$.

In axiom 3 the remainder is unique. If $ny + r = ny' + r'$ with $0 \leq r < r' < n$, then $n(y - y') = r' - r > 0$. So $y - y' > 0$, hence $y - y' \geq 1$ by axiom 2, and $n(y - y') \geq n > r' - r$, a contradiction. We write $x \equiv y \pmod n$ if $x - y$ is a multiple of $n$ in the model. Each element is congruent to exactly one of $0, 1, \dots, n - 1$ modulo $n$, and so also to exactly one of $1, 2, \dots, n$.

The group $\mathbb{Z}$ is a model of $T_{\mathbb{Z}}$, but it is not the only one. By compactness there are models with elements larger than all $n \cdot 1$. So we must not use that each element is reached from $0$ in finitely many steps.

## The lemma

In the next lemma each atomic formula with $x$ contains $x$ only once. Terms $t$ without $x$ are sums of variables $y$ with integer coefficients and of an integer.

::: lemma lem:qelm-test-points (Finitely many test points)
Let $\varphi(x, y)$ be built with $\wedge$ and $\vee$ from formulas of the forms
$$ t < x, \qquad x < t, \qquad D_m(x + t), \qquad \neg D_m(x + t), $$
and from formulas without $x$. Let $B$ be the set of the terms $t$ in the parts $t < x$. Let $\Delta \geq 1$ be a common multiple of all $m$ that occur. Let $\varphi_{-\infty}$ be $\varphi$ with $\bot$ in the place of each part $t < x$ and $\neg \bot$ in the place of each part $x < t$. Then in each model of $T_{\mathbb{Z}}$, for all values of $y$,
$$ \exists x \, \varphi(x, y) \iff \bigvee_{r = 1}^{\Delta} \varphi_{-\infty}(r, y) \; \vee \; \bigvee_{t \in B} \; \bigvee_{r = 1}^{\Delta} \varphi(t + r, y) . $$
:::

::: proof
*From left to right.* Let $x$ be a solution. The formula $\varphi$ is built with $\wedge$ and $\vee$ only. So it stays true at another element $x'$ if each of the four kinds of parts that is true at $x$ is true at $x'$.

*Case 1: some $t \in B$ has a value below $x$.* Let $t$ be the one with the largest value below $x$. Choose $r \in \{1, \dots, \Delta\}$ with $t + r \equiv x \pmod \Delta$, and let $x' = t + r$. We claim that $x' \leq x$. We have $x - t = \Delta w + r$ for some $w$. If $w < 0$, then $w \leq -1$ and $x - t \leq r - \Delta \leq 0$, but $x - t > 0$. So $w \geq 0$ and $x \geq t + r$. Now compare the parts. If $s < x$ is true for a term $s \in B$, then $s \leq t < x'$. If $x < s$ is true, then $x' \leq x < s$. The divisibility parts have the same truth at $x$ and $x'$, since each $m$ divides $\Delta$. So $\varphi(t + r, y)$ is true.

*Case 2: no $t \in B$ has a value below $x$.* Then all parts $t < x$ are false at $x$. Choose $r \in \{1, \dots, \Delta\}$ with $r \equiv x \pmod \Delta$. Then each part that is true at $x$ is true at $r$ after the replacement. So $\varphi_{-\infty}(r, y)$ is true.

*From right to left.* If $\varphi(t + r, y)$ is true, then $t + r$ is a solution. Let $\varphi_{-\infty}(r, y)$ be true. Let $u$ be the smallest of $0$ and of the values of all $t$ in the parts $t < x$ and $x < t$. Put $z = r - u + 1$ and $x = r - \Delta z$. Then $z \geq 1$, so $x \leq r - z = u - 1$. Hence all parts $t < x$ are false and all parts $x < t$ are true at $x$. The divisibility parts have the same truth at $x$ and $r$. So $\varphi(x, y)$ and $\varphi_{-\infty}(r, y)$ have the same truth, and $x$ is a solution.
:::

Case 1 is the idea of @ex:qelm-divisibility: a solution can be moved down in steps of $\Delta$ until it is close to the largest lower bound. In a nonstandard model this can need infinitely many steps, and the proof jumps there at once by axiom 3.

::: theorem thm:qelm-presburger (Elimination for the integers with addition)
The theory $T_{\mathbb{Z}}$ eliminates quantifiers in $\mathcal{L}_{\mathbb{Z}}$, and there is a program that finds the quantifier-free formulas.
:::

::: proof
By @lem:dfn-qe-one we eliminate $\exists x$ from a formula $\exists x \, \psi$, where $\psi$ is a conjunction of literals. We bring $\psi$ into the form of the lemma.

*Negations.* Since $1$ is the least positive element, $\neg (s < t)$ is equivalent to $t < s + 1$. The formula $s = t$ is equivalent to $s < t + 1 \wedge t < s + 1$, and $\neg (s = t)$ to $s < t \vee t < s$. After this step only formulas $D_m(s)$ can have a negation in front.

*One coefficient.* Collect $x$. Each atomic formula with $x$ now has the form $t < kx$, $kx < t$ or $D_m(kx + t)$ with an integer $k \geq 1$. For the last form we use that $D_m(-s)$ is equivalent to $D_m(s)$. Let $l$ be the least common multiple of all $k$. In an ordered group, $s < t$ holds if and only if $js < jt$, for $j \geq 1$. In the same way $D_m(s)$ holds if and only if $D_{jm}(js)$ holds, since $js = jmz$ implies $s = mz$. With $j = l / k$ each formula gets the coefficient $l$.

*No coefficient.* Now $x$ occurs only in $lx$. So $\exists x \, \psi$ is equivalent to $\exists x \, (\psi' \wedge D_l(x))$, where $\psi'$ has $x$ in the place of $lx$. For $l = 1$ leave out $D_l(x)$.

@lem:qelm-test-points gives a formula without $\exists x$. Remove the minus signs as above. All steps are finite rewritings, so a program can do them.
:::

::: corollary cor:qelm-presburger-complete (The theory of the integers with addition)
$T_{\mathbb{Z}}$ is complete, so its consequences are exactly the sentences of $\mathcal{L}_{\mathbb{Z}}$ that are true in $\mathbb{Z}$. There is a program that decides if a sentence of $\mathcal{L}_{\mathbb{Z}}$ is true in $\mathbb{Z}$.
:::

::: proof
Let $\mathfrak{G}$ be a model. The map $k \mapsto k \cdot 1$ from $\mathbb{Z}$ to $\mathfrak{G}$ respects $+$, $0$, $1$ and $<$. If $n$ divides $k$, then $D_n(k \cdot 1)$ is true. If $k = nq + r$ with $0 < r < n$, then $k \cdot 1$ has the remainder $r$ and not $0$, so $D_n(k \cdot 1)$ is false. So $\mathbb{Z}$ embeds in each model, and $T_{\mathbb{Z}}$ is complete by @prop:qelm-complete. A quantifier-free sentence speaks about numbers $k \cdot 1$, and a program computes its truth in $\mathbb{Z}$. The second claim follows by @rem:qelm-decision.
:::

## Definable sets of integers

::: proposition prop:qelm-integer-sets (Definable subsets of the integers)
A set $X \subseteq \mathbb{Z}$ is *periodic at both ends* if there are $N \geq 0$ and $p \geq 1$ such that $x \in X \iff x + p \in X$ for all $x > N$ and for all $x < -N - p$. The sets that are definable in $\mathbb{Z}$ with parameters, in the language $\mathcal{L}_{\mathbb{Z}}$, are exactly the sets that are periodic at both ends.
:::

::: proof
Let $\theta(x)$ be a quantifier-free formula with parameters that defines $X$. An atomic formula without divisibility has a constant truth value on $x > N$ and on $x < -N$ for some $N$. An atomic formula $D_m(kx + b)$ has the period $m$. Take a common $N$, and let $p$ be the product of all $m$. Conversely, a set that is periodic at both ends is the union of a finite set, of finitely many sets $\{x > N : x \equiv r \pmod p\}$, and of finitely many sets $\{x < -N : x \equiv r \pmod p\}$. Each of them is definable.
:::

@fig:qelm-periodic shows such a set.

::: figure fig:qelm-periodic {fig=f8-qelm-periodic width=0.95}
The set of the integers $x$ with $(x < -3 \wedge D_3(x)) \vee x = -2 \vee x = 1 \vee x = 2 \vee (5 < x \wedge \neg D_2(x))$, drawn from $-18$ to $18$. It has the period $6$ on both sides, with different patterns, and no pattern in the middle. The picture shows a part of the infinite line.
:::

The squares are not definable, since their distances grow.

::: example ex:qelm-integers-without-names (Model complete without elimination)
Drop the predicates $D_n$ and take the theory $T$ of $(\mathbb{Z}, +, <, 0, 1)$. The formula $D_n(x)$ is equivalent to $\exists y \, (x = ny)$. By axiom 3 and the uniqueness of the remainder, its negation is equivalent to $\exists y \, (x = ny + 1 \vee \dots \vee x = ny + (n - 1))$. Both are existential. The theory $T_{\mathbb{Z}}$ eliminates quantifiers, so it is model complete, and $T$ is model complete by @prop:qelm-drop-names. But $T$ does not eliminate quantifiers, since the even numbers have no quantifier-free definition (@exr:qelm-even).
:::

## Presburger arithmetic

F2 defined Presburger arithmetic $\mathsf{Pr}$ in the language $\{0, S, +, <\}$ by axioms for the natural numbers and induction for all formulas (@def:pa-presburger). It stated without proof that $\mathsf{Pr}$ is complete. Now we can prove it. The idea is that each model of $\mathsf{Pr}$ is the nonnegative part of a model of $T_{\mathbb{Z}}$.

::: corollary cor:qelm-pr-complete (Presburger arithmetic is complete)
$\mathsf{Pr}$ is complete. A program decides which sentences of $\{0, S, +, <\}$ are true in $\mathbb{N}$.
:::

::: proof
Let $\mathfrak{N}$ be a model of $\mathsf{Pr}$. F2 shows after @def:pa-presburger that the laws of addition, the laws of order and the division by each standard number hold in $\mathfrak{N}$. So $+$ is commutative and associative with $0$ neutral, $x + z = y + z$ implies $x = y$, the order is linear with least element $0$, and $x < y$ holds if and only if $x + z = y$ for some $z \neq 0$. Moreover $S(x) = x + S(0)$, and $S(0)$ is the least element above $0$.

*The group.* On the pairs in $N^2$ let $(a, b) \sim (a', b')$ mean $a + b' = a' + b$. The classes form an abelian group $G$, as $\mathbb{Z}$ is built from $\mathbb{N}$, with $(a, b) + (a', b') = (a + a', b + b')$. The class of $(a, b)$ is written $a - b$, and $a \in N$ is identified with $a - 0$. Let $a - b < a' - b'$ mean $a + b' < a' + b$. This is a linear order that respects the sum. An element $a - b \geq 0$ has $b \leq a$, so $a = b + z$ and $a - b = z \in N$. So $N$ is the set of the elements $\geq 0$ of $G$. With $1 = S(0)$ axiom 2 is true. For axiom 3, divide $a + (n - 1) b$ by $n$ in $\mathfrak{N}$: it is $nq + r$ with $0 \leq r < n$. Then $a - b = n (q - b) + r$. Define $D_n$ by axiom 4. So $G$ is a model of $T_{\mathbb{Z}}$.

*The sentences.* For a formula $\varphi$ of $\{0, S, +, <\}$ let $\varphi^+$ be the formula of $\mathcal{L}_{\mathbb{Z}}$ with $t + 1$ for $S(t)$, in which each quantifier $\exists y$ or $\forall y$ ranges over the $y \geq 0$ only. By induction on $\varphi$, for a tuple $a$ in $N$ we have $\mathfrak{N} \models \varphi(a)$ if and only if $G \models \varphi^+(a)$. For a sentence $\sigma$ and the model $\mathbb{N}$, whose group is $\mathbb{Z}$, we get: $\mathbb{N} \models \sigma$ if and only if $\mathbb{Z} \models \sigma^+$. By @cor:qelm-presburger-complete, $G$ and $\mathbb{Z}$ satisfy the same sentences. So $\mathfrak{N} \models \sigma$ if and only if $\mathbb{N} \models \sigma$. Hence $\mathsf{Pr}$ is complete, and the program for $\sigma^+$ decides $\sigma$.
:::

This proves @thm:pa-presburger-complete. The proof also gives the elimination that F2 used in @prop:dfn-presburger-periodic. In F2 the congruences $x \equiv_m y$ belong to the language. In $\varphi^+$ we write $D_m(s + (m - 1) t)$ for $s \equiv_m t$, with $t + 1$ for $S(t)$ as before. For a formula $\varphi$ of that language, $\varphi^+$ is equivalent modulo $T_{\mathbb{Z}}$ to a quantifier-free formula $\theta$ of $\mathcal{L}_{\mathbb{Z}}$. The terms of $\theta$ have no minus sign, so their values at elements of $N$ are in $N$, and $D_m(t)$ says $t \equiv_m 0$. So $\theta$ is a quantifier-free formula of F2 that is equivalent to $\varphi$ in each model of $\mathsf{Pr}$.

::: check chk:qelm-presburger

1. For $a = 5$, find the least integer $b$ such that $\exists x \, (a < 2x \wedge 3x < b)$ is true in $\mathbb{Z}$.
2. Apply @lem:qelm-test-points to $\exists x \, (x < y \wedge D_2(x))$. What is $B$, and what is the result?
3. Take the group $\mathbb{Z}^2$ with the lexicographic order and $1 = (0, 1)$. Which of the axioms 1 to 3 are true? What changes for $\mathbb{Q} \times \mathbb{Z}$?
:::
