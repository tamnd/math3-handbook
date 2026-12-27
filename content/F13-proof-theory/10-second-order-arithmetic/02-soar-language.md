---
title: Numbers and sets
---

To compare claims about sets we need one language in which all of them can be written. It should speak about numbers and about sets of numbers, and about nothing else. Functions, fractions, real numbers and trees will be coded.

## Two kinds of variables

The language $\mathcal{L}_2$ has two sorts of variables. Small letters $x, y, n, \dots$ are for numbers, and capital letters $X, Y, \dots$ are for sets of numbers. The terms are those of the language of arithmetic (@def:pa-language), with number variables only. There is one new atomic formula, $t \in X$, for a term $t$. Both sorts have quantifiers. $X = Y$ is an abbreviation of $\forall n \, ( n \in X \leftrightarrow n \in Y )$.

::: definition def:soar-second-order-arithmetic (Second-order arithmetic) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
**Second-order arithmetic** $\mathsf{PA}_2$ is the theory in $\mathcal{L}_2$ with these axioms:

1. the eight axioms of $\mathsf{Q}$ (@def:pa-robinson);
2. the *induction axiom* $\forall X \, \bigl( 0 \in X \wedge \forall n \, ( n \in X \rightarrow S(n) \in X ) \rightarrow \forall n \; n \in X \bigr)$;
3. *comprehension*: the closure of $\exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr)$ for each formula $A(n)$ of $\mathcal{L}_2$ in which $X$ is not free.
:::

F7 uses the same sign $\mathsf{PA}_2$ (@sec:girsn-consistency). Simpson and most papers write $\mathsf{Z}_2$.

The name can mislead. "Second-order" means only that there are variables for sets. The logic is the usual first-order logic, for two sorts. A structure for $\mathcal{L}_2$ is a pair $(M, \mathcal{S})$. Here $M$ is a structure for arithmetic, and $\mathcal{S}$ is a nonempty family of subsets of $M$. A quantifier $\forall X$ means "for all $X$ in $\mathcal{S}$", and $\mathcal{S}$ need not contain all subsets. The completeness theorem holds: use one sort with two predicates "is a number" and "is a set" and a relation sign for $\in$, and apply @prop:henk-any-language. So if a theory in $\mathcal{L}_2$ does not prove a sentence, then some pair $(M, \mathcal{S})$ is a model in which the sentence is false.

@fig:soar-sorts shows the two sorts and what the axioms do between them.

::: figure fig:soar-sorts {fig=f13-soar-sorts width=0.9}
Numbers and sets. A comprehension axiom takes a formula and gives a set of numbers. The induction axiom goes back: if a set contains 0 and is closed under the successor, then it contains all numbers. The five theories have the same numbers and differ in the formulas that comprehension may use.
:::

## The base theory

Full comprehension gives far more sets than analysis needs. We now ask for few. A theory for the questions of @sec:soar-opening should prove what a program can do, and not more.

We carry the classes of @def:frag-classes over to $\mathcal{L}_2$. A formula is *bounded* if each of its quantifiers is a bounded number quantifier. It may contain set variables. $\Sigma^0_n$ and $\Pi^0_n$ are defined from the bounded formulas as before. So a $\Sigma^0_1$ formula has the form $\exists \vec{y} \, \theta$ with a bounded $\theta$. The 0 above the $\Sigma$ says that no set is quantified. A formula without quantifiers over sets is called *arithmetical*.

::: definition def:soar-rca (The theory RCA₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
$\mathsf{RCA}_0$ is the theory in $\mathcal{L}_2$ with these axioms:

1. the eight axioms of $\mathsf{Q}$;
2. induction for each $\Sigma^0_1$ formula $A(n)$: $\; A(0) \wedge \forall n \, ( A(n) \rightarrow A(S(n)) ) \rightarrow \forall n \, A(n)$;
3. **recursive comprehension**: for each $\Sigma^0_1$ formula $A(n)$ and each $\Pi^0_1$ formula $B(n)$ in which $X$ is not free,
$$ \forall n \, \bigl( A(n) \leftrightarrow B(n) \bigr) \rightarrow \exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr) . $$ {#eq:soar-delta-comprehension}

In 2 and 3 the formulas may have further free variables for numbers *and for sets*, the *parameters*. The axioms are the universal closures.
:::

The name stands for "recursive comprehension axiom", and the 0 for the restricted induction. We say that a set is given by *$\Delta^0_1$ comprehension*.

::: example ex:soar-even (Even numbers, with and without a parameter)
Let $E(n)$ be $\exists m \le n \; n = m + m$. It is bounded, so it is both $\Sigma^0_1$ and $\Pi^0_1$. We take it for $A$ and for $B$. So $\mathsf{RCA}_0$ proves that the set of the even numbers exists.

Now let a set $Y$ be given, whatever it is. The formula $n + n \in Y$ is bounded, and $Y$ is a parameter. So the set $\{ n : 2n \in Y \}$ exists. If $Y$ is the set $K$ of the halting problem, then the new set is not computable. $\mathsf{RCA}_0$ does not say that each set is computable. It says: if you have some sets, then you also have the sets that you can decide with their help.

In the same way we get, from $X$ and $Y$, the set $X \oplus Y = \{ 2n : n \in X \} \cup \{ 2n + 1 : n \in Y \}$, which holds the information of both.
:::

The hypothesis $\forall n \, ( A(n) \leftrightarrow B(n) )$ is part of the axiom, and in a use of the axiom it must be proved. A program can be behind this. If $A(n)$ is $\exists y \, \theta$ and $B(n)$ is $\forall y \, \theta'$, look in turn at $y = 0, 1, 2, \dots$ for a $y$ with $\theta$ or with $\neg \theta'$. One of the two must come.

The formulas without set variables in the axioms 1 and 2 are the axioms of $\mathsf{I}\Sigma_1$. So $\mathsf{RCA}_0$ proves all theorems of $\mathsf{I}\Sigma_1$.

## The tools of Chapter 8, with sets

In @sec:frag-isigma-one we did a lot of work inside $\mathsf{I}\Sigma_1$: codes of finite sequences, primitive recursive functions, the principle of the least number. *All of it holds in $\mathsf{RCA}_0$ for formulas with set parameters.* The proofs there use three things: the axioms of $\mathsf{Q}$, induction for formulas $\exists \vec{y} \, \theta$, and the rules that move quantifiers. None of them looks inside an atomic formula. So the proofs stay correct, word for word, if $t \in X$ is one more atomic formula. We cite the lemmas of Sections 8.2 and 8.3 in this sense.

A *function* $f$ is a set of codes of pairs that contains for each $n$ exactly one pair $(n, m)$. We write $f(n) = m$. This formula is bounded, up to the code of the pair. If $B(m)$ is $\Delta^0_1$, then so is "$f(n)$ satisfies $B$", as in @lem:frag-delta-one. Two lemmas save us work later.

::: lemma lem:soar-recursion (Recursion) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
$\mathsf{RCA}_0$ proves: for each number $a$ and each function $g$ of two arguments there is a function $f$ with $f(0) = a$ and $f(n + 1) = g(n, f(n))$ for all $n$.
:::

::: proof
Work in $\mathsf{RCA}_0$. Let $F(n, m)$ say that there are $c$ and $d$ such that $\beta(c, d, 0) = a$, $\beta(c, d, n) = m$, and $\beta(c, d, i + 1) = g(i, \beta(c, d, i))$ for all $i < n$. This is a $\Sigma^0_1$ formula with the parameters $g$ and $a$. As in the proof of @lem:frag-recursion, induction shows that there is exactly one $m$ with $F(n, m)$ for each $n$. So $F(n, m)$ is equivalent to $\forall k \, ( F(n, k) \rightarrow k = m )$, which is $\Pi^0_1$. By @eq:soar-delta-comprehension the set of the pairs $(n, m)$ with $F(n, m)$ exists.
:::

The second lemma is about sets that are not computable. Let $A(n)$ be $\Sigma^0_1$, for example "$P_n$ halts". The set of *all* such $n$ need not exist. But below a fixed $k$ there are only finitely many numbers, and a finite set has a code. The theory proves this, although no program finds the code from $k$.

::: lemma lem:soar-bounded-sets (Finite pieces) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Let $A(n)$ be $\Sigma^0_1$, with parameters. $\mathsf{RCA}_0$ proves: for each $k$ the set $\{ n < k : A(n) \}$ exists.
:::

::: proof
Work in $\mathsf{RCA}_0$ and fix $k$. The binary digits of a number $c < 2^k$ describe a set $D_c$ of numbers below $k$: $n \in D_c$ if the digit of $2^n$ is 1. The functions that we need are primitive recursive, so @thm:frag-pra-in-isigma gives them.

Call $c < 2^k$ *safe* if $\forall n < k \, ( n \in D_c \rightarrow A(n) )$. This is a $\Sigma^0_1$ formula, since a bounded quantifier may stand in front (@lem:frag-bounded). The number 0 is safe. There is a largest safe number: take the least $e$ such that $2^k - 1 - e$ is safe, by @thm:frag-induction-least. Let $c$ be the largest one. If $n < k$ had $A(n)$ and $n \notin D_c$, then $c + 2^n$ would be safe and larger. So $D_c = \{ n < k : A(n) \}$. The formula $n \in D_c$ is $\Delta^0_1$ with the parameter $c$, and so the set exists.
:::

## Real numbers

A fraction $\pm \frac{a}{b}$ is coded by a number, and sums, products and comparisons of fractions are primitive recursive. A real number needs infinitely much information. We take a sequence of fractions that comes near to it at a fixed speed.

::: definition def:soar-real (Real numbers) {lean="none: planned for the Lean module of this chapter, and not yet done"}
A *real number* is a function $q$ from the numbers to the rational numbers with
$$ |q_k - q_i| \le 2^{-k} \quad \text{for all } k \le i . $$
Let $x$ and $y$ be real numbers, given by $q$ and $r$. Then $x = y$ means $\forall k \; |q_k - r_k| \le 2^{-k + 1}$, and $x < y$ means $\exists k \; r_k - q_k > 2^{-k + 1}$. We write $x \le y$ for $\neg \, (y < x)$. A rational number $a$ is also the constant sequence $a, a, a, \dots$.
:::

Think of $q_k$ as a value with an error of at most $2^{-k}$. The values $q_k$ and $r_k$ can differ by $2^{-k + 1}$ even if they belong to one number. If they differ by more, we know which number is larger.

So $x < y$ is a $\Sigma^0_1$ formula. If it is true, a finite calculation shows it. But $x \le y$ and $x = y$ are $\Pi^0_1$. No finite part of the two sequences proves them. This difference will decide what a proof in $\mathsf{RCA}_0$ can do.

::: example ex:soar-two-zeros (Two sets, one real number)
The sequence $0, 0, 0, \dots$ is a real number, and so is $1, \frac{1}{2}, \frac{1}{4}, \dots, 2^{-k}, \dots$, since $2^{-k} - 2^{-i} \le 2^{-k}$ for $k \le i$. They are different sets of pairs. As real numbers they are equal, because $|0 - 2^{-k}| \le 2^{-k + 1}$. So "equal real numbers" does not mean "equal sets".
:::

A sequence $x_0, x_1, \dots$ of real numbers is one function of two arguments, whose value at $(n, k)$ is the fraction number $k$ of $x_n$. The sequence has the *limit* $x$ if for each $k$ there is an $n$ with $|x - x_i| \le 2^{-k}$ for all $i \ge n$. The sequence $c_0, c_1, \dots$ of @eq:soar-specker exists in $\mathsf{RCA}_0$. Its limit is another matter, and to see this we need models.

::: check chk:soar-language

1. Write "$X$ has a largest member" as a formula. Is it arithmetical? Is it $\Sigma^0_1$?
2. A friend says: "$\mathsf{RCA}_0$ proves that $\{ n : P_n \text{ halts on } n \}$ exists. The formula is $\Sigma^0_1$, and @lem:soar-bounded-sets gives all pieces of the set." Where is the mistake?
3. Why is $x = y$ not decidable by a program that can ask for each $q_k$ and $r_k$?
:::
