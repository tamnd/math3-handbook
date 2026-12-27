---
title: Induction with bounds
---

We begin with the theory that has only $+$ and $\cdot$ and only bounded formulas in its inductions. We want to show that it does not prove that $2^x$ exists. A first idea is to look at the possible proofs one after another. This fails, since there are too many of them. Instead we shall find a theorem about all proofs of this theory: whatever they prove to exist is not larger than the value of a term.

## The theory $\mathsf{I}\Delta_0$

Recall from F2 that a formula in the language $0, S, +, \cdot, <$ is *bounded*, or $\Delta_0$, if each of its quantifiers has the form $\forall y < t$ or $\exists y < t$ with a term $t$ (@def:pa-delta-zero). As in Chapter 8, $x \le t$ means $x < S(t)$, so we may also use $\le$ in a bound. The theory $\mathsf{I}\Delta_0$ has the basic axioms Q1 to Q8 of @def:pa-robinson and induction for all bounded formulas, with parameters. This is the theory $\mathsf{I}\Sigma_0$ of @def:frag-sigma-induction. One theory has two names, and in work on bounded arithmetic the first one is usual.

What can we say with a bounded formula? For example, that $y$ is a power of two: each divisor of $y$ other than 1 is even. In symbols this is
$$ y \ne 0 \; \wedge \; \forall d \le y \, \forall e \le y \; \bigl( d \cdot e = y \wedge d \ne \bar{1} \rightarrow \exists f \le d \;\; f + f = d \bigr) . $$ {#eq:barm-power-of-two}
It is harder to say *which* power $y$ is.

A bounded formula speaks only of numbers below the values of its bounds. So it does not notice if we cut off all larger numbers. This will be the main tool of the proof.

## The theorem of Parikh

::: theorem thm:barm-parikh (Parikh) {lean="none: Mathlib has no theory with induction for bounded formulas"}
Let $\theta(\vec{x}, y)$ be a bounded formula with no free variables other than $\vec{x}$ and $y$. If $\mathsf{I}\Delta_0 \vdash \forall \vec{x} \, \exists y \; \theta(\vec{x}, y)$, then there is a term $t(\vec{x})$ with
$$ \mathsf{I}\Delta_0 \vdash \forall \vec{x} \, \exists y \le t(\vec{x}) \;\; \theta(\vec{x}, y) . $$
:::

The terms are made from $\vec{x}$ with $0, S, +$ and $\cdot$. So **Parikh's theorem** says: if a proof shows that something exists, then it can be found below a polynomial in $\vec{x}$. No detour through large numbers helps.

The proof is by contradiction and has four steps. Suppose that no term is a good bound.

1. Find a model with elements $\vec{c}$ such that no $y$ below the value of any term at $\vec{c}$ satisfies $\theta(\vec{c}, y)$.
2. Cut the model: keep only the elements below the values of the terms.
3. Show that the part that is left is again a model of $\mathsf{I}\Delta_0$.
4. In this part there is no $y$ for $\vec{c}$. So $\mathsf{I}\Delta_0$ does not prove that there is one.

@fig:barm-parikh shows the cut.

::: figure fig:barm-parikh {fig=f13-barm-parikh width=0.95}
The model $M$ as a line, from small elements on the left to large ones on the right. The part $I$ contains $c$ and all elements below the value of some term at $c$. All elements $y$ with the property $\theta(c, y)$ lie to the right of $I$.
:::

::: proof
Suppose that for no term $t$ the sentence $\forall \vec{x} \, \exists y \le t(\vec{x}) \, \theta(\vec{x}, y)$ is provable in $\mathsf{I}\Delta_0$.

*Step 1. The model.* Add new constants $\vec{c}$ to the language, and let $T$ be the theory $\mathsf{I}\Delta_0$ with the axioms
$$ \forall y \le t(\vec{c}) \;\; \neg \theta(\vec{c}, y) \qquad \text{for each term } t(\vec{x}) . $$ {#eq:barm-parikh-axioms}
Each finite part of $T$ has a model. For let $t_1, \dots, t_r$ be the terms in the new axioms of this part, and let $t$ be the term $t_1 + \dots + t_r$. By our assumption there are a model of $\mathsf{I}\Delta_0$ and elements $\vec{c}$ in it such that $\neg \theta(\vec{c}, y)$ for all $y \le t(\vec{c})$. Each $t_i(\vec{c})$ is at most $t(\vec{c})$, so all axioms of the part hold. By compactness (@thm:lsk-compactness) $T$ has a model $M$.

*Step 2. The cut.* Let $I$ be the set of all $a$ in $M$ with $a \le t(\vec{c})$ for some term $t(\vec{x})$. Then the elements $\vec{c}$ are in $I$, and with $a$ all smaller elements are in $I$. If $a \le t(\vec{c})$ and $b \le s(\vec{c})$, then $S(a)$, $a + b$ and $a \cdot b$ are at most the values of $S(t)$, $t + s$ and $t \cdot s$. So $I$ is closed under the operations, and it is a structure for our language.

*Step 3. Bounded formulas mean the same in $I$ and in $M$.* Let $\varphi(\vec{v})$ be a bounded formula and $\vec{a}$ in $I$. We claim that $\varphi(\vec{a})$ holds in $I$ if and only if it holds in $M$. We use induction on $\varphi$. For formulas without quantifiers the claim holds since $I$ has the operations and the order of $M$. For the connectives it is clear. Now let $\varphi$ be $\exists v < s \; \psi(v)$. The value of $s$ is in $I$, and all elements below it are in $I$ too. So $v$ runs through the same elements in $I$ and in $M$, and for each of them $\psi(v)$ means the same by the induction hypothesis. The case of $\forall v < s$ is the same.

*$I$ is a model of $\mathsf{I}\Delta_0$.* Six of the eight basic axioms are equations or implications for all elements, and they remain true for fewer elements. The two others ask for an element: Q3 says that each $x \ne 0$ is $S(y)$ for some $y$, and Q8 says that $x < y$ exactly if $x + S(z) = y$ for some $z$. In $M$ we have $y < x$ and $z < y$ for these elements, so they are in $I$.

For the induction let $\varphi(x)$ be bounded, with parameters in $I$. Suppose that in $I$ we have $\varphi(0)$, and $\varphi(x) \rightarrow \varphi(S(x))$ for all $x$. Let $a$ be in $I$. Consider the formula $x \le a \rightarrow \varphi(x)$ in $M$. It is bounded and true for $x = 0$. If it is true for $x$, it is true for $S(x)$: for $S(x) \le a$ both numbers are in $I$, and there we can use our assumption, since $\varphi$ means the same in $I$ and $M$. By the induction in $M$ it is true for $x = a$. So $\varphi(a)$ holds in $M$, and so in $I$.

*Step 4. The contradiction.* By step 3 everything that $\mathsf{I}\Delta_0$ proves is true in $I$. So there is an element $d$ of $I$ such that $\theta(\vec{c}, d)$ is true in $I$, and by step 3 also in $M$. But $d \le t(\vec{c})$ for some term $t$. This contradicts @eq:barm-parikh-axioms.
:::

We used three facts about the theory: finitely many terms are below one term, terms grow with their arguments, and all axioms are about bounded formulas. A theory with more signs has the same theorem, as long as these facts stay true.

The proof tells us that a term $t$ exists, but not how to find it from a proof of $\theta$. @exr:barm-parikh-cuts gives a second proof, by cut elimination, and there one can read off the term.

## The number $2^x$ is out of reach

::: corollary cor:barm-no-exponential (No proof that $2^x$ exists) {lean="none: Mathlib has no theory with induction for bounded formulas"}
Let $\psi(x, y)$ be a $\Sigma_1$ formula such that, for all natural numbers $a$ and $b$, $\psi(a, b)$ is true if and only if $b = 2^a$. Then $\mathsf{I}\Delta_0$ does not prove $\forall x \, \exists y \; \psi(x, y)$.
:::

::: proof
The formula $\psi$ has the form $\exists z_1 \cdots \exists z_k \, \theta(x, y, \vec{z})$ with $\theta$ bounded. Suppose that $\mathsf{I}\Delta_0$ proves $\forall x \, \exists y \, \psi(x, y)$. If $y$ and $\vec{z}$ exist, there is also a number $w$ that is at least as large as all of them, for example their sum. So $\mathsf{I}\Delta_0$ proves
$$ \forall x \, \exists w \;\; \exists y \le w \, \exists z_1 \le w \cdots \exists z_k \le w \;\; \theta(x, y, \vec{z}) . $$
The formula after $\exists w$ is bounded. By @thm:barm-parikh there is a term $t(x)$ that bounds $w$. The natural numbers are a model of $\mathsf{I}\Delta_0$, so this holds for them: for each $a$ there are $b \le t(a)$ and $\vec{z}$ with $\theta(a, b, \vec{z})$. Then $b = 2^a$, and so $2^a \le t(a)$ for all $a$.

But terms do not grow so fast. For each term $t(x)$ there is a $k$ with $t(a) \le (a + 2)^k$ for all $a$. This holds for $0$ and $x$. If it holds for $t$ and $s$ with $k$ and $l$, then $S(t)$ satisfies it with $k + 1$, $t + s$ with $k + l + 1$, and $t \cdot s$ with $k + l$. And for large $a$ the number $2^a$ is larger than $(a + 2)^k$. This is a contradiction.
:::

The corollary speaks of every $\Sigma_1$ formula that defines $2^x$. So it does not matter how one writes the function: no other definition changes the answer. This is also what the proof of @thm:frag-strict needs for $n = 0$. $\mathsf{I}\Sigma_1$ proves that $2^x$ exists, and $\mathsf{I}\Delta_0$ does not.

And yet $\mathsf{I}\Delta_0$ can speak of $2^x$. There is even a *bounded* formula that is true exactly for $y = 2^x$, and $\mathsf{I}\Delta_0$ proves for it the usual laws, such as $2^{x + 1} = 2^x + 2^x$ where the powers exist. This goes back to J. Bennett in 1962, and to H. Gaifman and C. Dimitracopoulos for the proofs in $\mathsf{I}\Delta_0$ [@buss1998fragments, Section 1.3.1]. We do not need this fact.

::: example ex:barm-parikh-models (What a model says)
What does a model of $\mathsf{I}\Delta_0$ look like in which $2^x$ does not always exist? Take a model $M$ of $\mathsf{PA}$ with an element $c$ that is larger than all natural numbers. As in the proof, let $I$ be the set of all $a$ with $a \le (c + 2)^k$ for some natural number $k$. By step 3, $I$ is a model of $\mathsf{I}\Delta_0$. In $M$ there is an element $2^c$, and it is larger than $(c + 2)^k$ for each $k$. So it is not in $I$. But $I$ has many powers of two: if $n$ is the length of $c$, then $2^n, 2^{2n}, 2^{3n}, \dots$ are in it. Which ones are missing? All powers $2^e$ with $e > k \cdot n$ for every natural number $k$.

The element $2^{n \cdot n}$ is missing as well. This looks like an accident, but it will be important in the next section.
:::

::: check chk:barm-parikh

1. In step 3 of the proof we use induction in $M$ for the formula $x \le a \rightarrow \varphi(x)$. Why not for $\varphi(x)$ itself?
2. $\mathsf{I}\Delta_0$ proves that for each $x$ there is a $y$ with $y \cdot y \le x < (y + 1) \cdot (y + 1)$. Which term bounds $y$?
3. Does $\mathsf{I}\Delta_0$ prove that for each $x$ there is a power of two larger than $x$? Use the theorem to say how large it can be.
:::
