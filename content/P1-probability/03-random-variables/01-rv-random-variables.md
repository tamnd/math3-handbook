---
title: Random variables
---

Roll a red die and a blue die, as in Chapter 1, and let $S$ be the sum of the two numbers. For the outcome $\omega = (2, 5)$ we get $S(\omega) = 7$. The event "the sum is at most 4" is the set of the $\omega$ with $S(\omega) \le 4$. It has six members, from $(1, 1)$ to $(3, 1)$, so $\mathbb{P}(S \le 4) = \frac16$.

The pattern is the same in every example. A number $X(\omega)$ depends on the outcome, and a statement about the number, such as "$X \le 4$", picks out a set of outcomes. In the language of F1, this set is the [[preimage]] of the set $(-\infty, 4]$ under the function $X$. We need its probability, so it must be an event.

## Measurable functions and random variables

We write $\{X \in B\}$ for the set $X^{-1}(B) = \{\omega \in \Omega : X(\omega) \in B\}$, and in the same way $\{X \le x\}$, $\{X = x\}$ and $\{a < X \le b\}$. When the set is an event, we write $\mathbb{P}(X \in B)$ for its probability, without the braces.

::: definition def:rv-measurable-function (Measurable function)
Let $(\Omega, \mathcal{F})$ be a measurable space. A function $X : \Omega \to \mathbb{R}$ is a **measurable function** when $X^{-1}(B) \in \mathcal{F}$ for each Borel set $B \in \mathcal{B}(\mathbb{R})$.
:::

::: lean def:rv-measurable-function
:::

::: definition def:random-variable (Random variable)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space. A **random variable** is a measurable function $X : \Omega \to \mathbb{R}$. So $\{X \in B\}$ is an event, and $\mathbb{P}(X \in B)$ has a meaning, for each Borel set $B$.
:::

::: lean def:random-variable
:::

The definition asks about all Borel sets, and there are many of them. The next result shows that the half-lines $(-\infty, x]$ are enough. So the condition "$\{X \le x\}$ is an event for each $x$" is the right one. It is exactly the condition that makes the numbers $\mathbb{P}(X \le x)$ exist, and from it all the other events $\{X \in B\}$ follow.

::: proposition prop:rv-halflines (Half-lines are enough)
Let $(\Omega, \mathcal{F})$ be a measurable space and $X : \Omega \to \mathbb{R}$ a function. Then $X$ is measurable if and only if $\{X \le x\} \in \mathcal{F}$ for each $x \in \mathbb{R}$.
:::

::: proof
If $X$ is measurable, then $\{X \le x\} = X^{-1}((-\infty, x])$ is in $\mathcal{F}$, because a half-line is a Borel set.

For the converse, assume that $\{X \le x\} \in \mathcal{F}$ for each $x$, and let $\mathcal{G}$ be the family of the sets $B \subseteq \mathbb{R}$ with $X^{-1}(B) \in \mathcal{F}$. We show that $\mathcal{G}$ is a σ-algebra on $\mathbb{R}$. First, $X^{-1}(\mathbb{R}) = \Omega \in \mathcal{F}$. Next, preimages respect complements and unions:
$$ X^{-1}(\mathbb{R} \setminus B) = \Omega \setminus X^{-1}(B), \qquad X^{-1}\Big(\bigcup_n B_n\Big) = \bigcup_n X^{-1}(B_n) . $$
So if $B$ and $B_1, B_2, \ldots$ are in $\mathcal{G}$, then so are $\mathbb{R} \setminus B$ and $\bigcup_n B_n$, because $\mathcal{F}$ is a σ-algebra.

By assumption, $\mathcal{G}$ contains each half-line $(-\infty, x]$. We show that it contains each interval. For $a < b$,
$$ (a, b] = (-\infty, b] \setminus (-\infty, a], \qquad (a, b) = \bigcup_{n} \big(a, b - \tfrac1n\big], \qquad [a, b] = \bigcap_{n} \big(a - \tfrac1n, b\big] , $$
where the union and the intersection run over the $n$ with $\frac1n < b - a$. A σ-algebra is closed under differences, countable unions and countable intersections, so these intervals are in $\mathcal{G}$. In the same way $[a, b) = \bigcap_n (a - \frac1n, b)$, and the unbounded intervals are countable unions of bounded ones. So $\mathcal{G}$ is a σ-algebra that contains all the intervals. The Borel σ-algebra is the smallest such σ-algebra, by @prop:ps-generated, so $\mathcal{B}(\mathbb{R}) \subseteq \mathcal{G}$. This says that $X^{-1}(B) \in \mathcal{F}$ for each Borel set $B$.
:::

::: lean prop:rv-halflines
:::

The same proof works with $\{X < x\}$, or with $\{X > x\}$, in place of $\{X \le x\}$ (@exr:rv-halflines-other).

::: example ex:rv-examples (Random variables)
1. On a finite or countable sample space with $\mathcal{F} = \mathcal{P}(\Omega)$, every function $X : \Omega \to \mathbb{R}$ is a random variable, since every set of outcomes is an event. The sum of two dice and the number of heads in three tosses are examples.
2. Let $A$ be an event. The indicator $1_A$ is 1 on $A$ and 0 off $A$. The set $\{1_A \le x\}$ is $\varnothing$ for $x < 0$, $A^c$ for $0 \le x < 1$ and $\Omega$ for $x \ge 1$. All three are events, so $1_A$ is a random variable.
3. Let $\omega$ be uniform in $[0, 1]$, as in Chapter 1, and $X(\omega) = \omega^2$. For $0 \le x \le 1$ we get $\{X \le x\} = [0, \sqrt{x}]$, an interval, so an event. For $x < 0$ it is $\varnothing$ and for $x > 1$ it is $[0, 1]$. So $X$ is a random variable, and $\mathbb{P}(X \le x) = \sqrt{x}$ for $0 \le x \le 1$.
:::

A non-example shows what can go wrong. Roll one die, so $\Omega = \{1, \ldots, 6\}$, but take the small σ-algebra $\mathcal{F} = \{\varnothing, \{1, 3, 5\}, \{2, 4, 6\}, \Omega\}$. Think of a friend who tells you only whether the number is odd or even. The function $X(\omega) = \omega$ is not a random variable on $(\Omega, \mathcal{F})$, because $\{X \le 1\} = \{1\}$ is not in $\mathcal{F}$. The function $Y$ with $Y = 1$ on the odd numbers and $Y = 0$ on the even ones is a random variable. So measurability says that the value of $X$ is known from the information in $\mathcal{F}$. In the models of Chapter 1 with infinitely many outcomes, a function that is not measurable is hard to build: it needs a set such as the Vitali set of @sec:ps-vitali.

## New random variables from old ones

We add, multiply and compare random variables all the time. The next result shows that this is safe.

::: proposition prop:rv-sums (Sums, multiples and maxima)
Let $X$ and $Y$ be random variables on $(\Omega, \mathcal{F}, \mathbb{P})$ and $c \in \mathbb{R}$. Then $cX$, $X + Y$, $\max(X, Y)$ and $\min(X, Y)$ are random variables.
:::

::: proof
For $cX$: if $c > 0$, then $\{cX \le x\} = \{X \le x / c\}$, an event. If $c = 0$, the set is $\varnothing$ or $\Omega$. If $c < 0$, then $\{cX \le x\} = \{X \ge x / c\}$, the complement of $\{X < x / c\}$. This is an event, since $\{X < y\} = \bigcup_n \{X \le y - \frac1n\}$.

For the maximum, $\max(X, Y) \le x$ exactly when $X \le x$ and $Y \le x$, so $\{\max(X, Y) \le x\} = \{X \le x\} \cap \{Y \le x\}$. For the minimum, $\{\min(X, Y) \le x\} = \{X \le x\} \cup \{Y \le x\}$.

For the sum we use the condition with $<$ of @exr:rv-halflines-other. We claim that
$$ \{X + Y < x\} = \bigcup_{q \in \mathbb{Q}} \big(\{X < q\} \cap \{Y < x - q\}\big) . $$
If $X(\omega) < q$ and $Y(\omega) < x - q$, then $X(\omega) + Y(\omega) < x$. Conversely, if $X(\omega) + Y(\omega) < x$, then $X(\omega) < x - Y(\omega)$, and there is a rational $q$ between these two numbers. Then $X(\omega) < q$ and $Y(\omega) < x - q$. The union is over the countable set $\mathbb{Q}$, so it is an event.
:::

::: lean prop:rv-sums
:::

Products, such as $XY$ and $X^2$, are random variables too (@exr:rv-products), and so is $g(X)$ for each continuous or monotone function $g$ (@sec:rv-transformations). In practice, every function of random variables that you can write down with the usual operations is a random variable.

::: example ex:rv-dice-max (A worked example: the larger of two dice)
Roll two dice and let $M$ be the larger number, so $M = \max(X_1, X_2)$ where $X_1$ and $X_2$ are the two numbers. The event $\{M \le k\}$ is $\{X_1 \le k\} \cap \{X_2 \le k\}$, the square of the $k^2$ outcomes with both numbers at most $k$. So $\mathbb{P}(M \le k) = \frac{k^2}{36}$ for $k = 1, \ldots, 6$. Then
$$ \mathbb{P}(M = k) = \mathbb{P}(M \le k) - \mathbb{P}(M \le k - 1) = \frac{k^2 - (k - 1)^2}{36} = \frac{2k - 1}{36} . $$
These six numbers $\frac{1}{36}, \frac{3}{36}, \ldots, \frac{11}{36}$ add up to 1, as they must. The method "first $\{M \le k\}$, then the differences" works because the event for a maximum is an intersection. We use it again for continuous variables in @exr:rv-max-uniforms.
:::

::: pitfall pit:rv-not-random (A random variable is not random)
A random variable is a fixed function. There is nothing random in the rule $\omega \mapsto X(\omega)$: the chance sits in the choice of $\omega$. So "$X = 3$" is not a statement that is true or false. It is an event, a set of outcomes, and it has a probability. Also do not confuse $X$, a function, with $x$, a number: in $\mathbb{P}(X \le x)$ the letter $x$ is a fixed number and $X$ is the random variable.
:::

::: check chk:rv-random-variables
1. Toss a coin three times and let $X$ be the number of heads and $Y$ the number of the toss with the first head, with $Y = 0$ when there is no head. List the outcomes of $\{X = 1\}$ and of $\{Y = 2\}$, and find $\mathbb{P}(X = Y)$.
2. On $\Omega = \{1, 2, 3, 4\}$ with $\mathcal{F} = \{\varnothing, \{1, 2\}, \{3, 4\}, \Omega\}$, which of these functions are random variables: $X(\omega) = \omega$, $Y(\omega) = \lfloor (\omega + 1) / 2 \rfloor$, $Z(\omega) = 5$?
3. Show that $\{X = x\}$ is an event for each random variable $X$ and each $x \in \mathbb{R}$.
:::
