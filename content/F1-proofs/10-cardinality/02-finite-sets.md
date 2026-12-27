---
title: Finite sets
---

When you count the elements of a set, you point at them one after the other and say "one, two, three, four, five". The counting builds a bijection from $\{1, 2, 3, 4, 5\}$ to the set. If a friend counts the same set in another order, the friend also stops at five. This looks plain, but it is a theorem, and this section proves it. The proof rests on the fact that $n + 1$ objects never fit into $n$ places without two of them sharing a place.

## Finite and infinite sets

::: definition def:finite-set (Finite set)
A set $A$ is **finite** if $A \approx \{1, 2, \dots, n\}$ for some $n \in \mathbb{N}$. For $n = 0$ the set $\{1, \dots, n\}$ is the empty set. A set that is not finite is **infinite**.
:::

::: lean def:finite-set
:::

So $\{a, e, i, o, u\}$ is finite, since it is equinumerous to $\{1, 2, 3, 4, 5\}$, and the empty set is finite. To show that a set is infinite, you must show that it is equinumerous to none of the sets $\{1, \dots, n\}$. We do this for $\mathbb{N}$ at the end of the section.

## No injection from n + 1 elements into n

::: theorem thm:no-injection-succ (No injection from n + 1 elements into n)
For each $n \in \mathbb{N}$, there is no injective function from $\{1, \dots, n + 1\}$ to $\{1, \dots, n\}$.
:::

::: proof
We use induction on $n$ (@thm:induction).

Base case, $n = 0$. There is no function at all from $\{1\}$ to $\varnothing$, since the element 1 needs a value.

Induction step. Let $n \in \mathbb{N}$, and suppose that there is no injective function from $\{1, \dots, n + 1\}$ to $\{1, \dots, n\}$. Suppose that $f \colon \{1, \dots, n + 2\} \to \{1, \dots, n + 1\}$ is injective. We build an injective function $g$ from $\{1, \dots, n + 1\}$ to $\{1, \dots, n\}$, which contradicts the hypothesis. There are two cases.

Case 1: no $k \leq n + 1$ has $f(k) = n + 1$. Then let $g$ be $f$ on $\{1, \dots, n + 1\}$. Its values lie in $\{1, \dots, n\}$, and it is injective because $f$ is.

Case 2: some $k \leq n + 1$ has $f(k) = n + 1$. Since $f$ is injective, this $k$ is unique, and $f(n + 2) \neq n + 1$. Define $g$ on $\{1, \dots, n + 1\}$ by $g(k) = f(n + 2)$ and $g(i) = f(i)$ for $i \neq k$. So $g$ is $f$, except that the element $k$ takes the value of $n + 2$. Each value of $g$ is a value $f(i)$ with $i \neq k$, which is not $n + 1$, so the values of $g$ lie in $\{1, \dots, n\}$. Let $g(i) = g(j)$ with $i \neq j$. If neither $i$ nor $j$ is $k$, then $f(i) = f(j)$, so $i = j$, a contradiction. If $i = k$, then $f(n + 2) = g(k) = g(j) = f(j)$ with $j \leq n + 1$, so $j = n + 2$, again a contradiction. The case $j = k$ is the same. So $g$ is injective.

In both cases we have a contradiction. Hence $f$ does not exist, and the statement holds for $n + 1$.
:::

::: lean thm:no-injection-succ
:::

The second case is the heart of the proof. The element $k$ uses the top value $n + 1$, so we give $k$ the value of the last element $n + 2$ instead, and drop $n + 2$. The top value is then free, and the problem shrinks by one.

::: corollary cor:card-no-injection (No injection into a smaller set)
If $m > n$, there is no injective function from $\{1, \dots, m\}$ to $\{1, \dots, n\}$.
:::

::: proof
If $f$ were such a function, then $f$ restricted to $\{1, \dots, n + 1\}$ would be injective, since $n + 1 \leq m$. This contradicts @thm:no-injection-succ.
:::

::: lean cor:card-no-injection
:::

## The number of elements

::: corollary cor:card-well-defined (The size of a finite set is well defined)
If $A \approx \{1, \dots, m\}$ and $A \approx \{1, \dots, n\}$, then $m = n$.
:::

::: proof
By @prop:card-equinumerous-equivalence, $\{1, \dots, m\} \approx \{1, \dots, n\}$. Suppose $m \neq n$, say $m > n$. Then a bijection from $\{1, \dots, m\}$ to $\{1, \dots, n\}$ is injective, which contradicts @cor:card-no-injection. The case $m < n$ is the same, with the inverse bijection.
:::

::: lean cor:card-well-defined
:::

::: definition def:cardinality-finite (Number of elements of a finite set)
Let $A$ be a finite set. The unique $n \in \mathbb{N}$ with $A \approx \{1, \dots, n\}$ is the number of elements, or the **cardinality**, of $A$. We write $\lvert A \rvert = n$.
:::

::: lean def:cardinality-finite
:::

This is the $\lvert A \rvert$ of Chapter 4, now with a definition. Counting a set is building a bijection from $\{1, \dots, n\}$ to it, and @cor:card-well-defined says that every count of the same set gives the same $n$. Two finite sets are equinumerous exactly when they have the same number of elements, by @prop:card-equinumerous-equivalence.

The theorem also has a popular form. If you put 10 letters into 9 pigeonholes, some pigeonhole gets two letters. @fig:pigeonhole shows the smallest interesting case.

::: corollary cor:card-pigeonhole (The pigeonhole principle)
Let $A$ and $B$ be finite sets with $\lvert A \rvert > \lvert B \rvert$. Then each function $f \colon A \to B$ has two different elements $a \neq a'$ with $f(a) = f(a')$.
:::

::: proof
Let $m = \lvert A \rvert$ and $n = \lvert B \rvert$, and take bijections $u \colon \{1, \dots, m\} \to A$ and $v \colon B \to \{1, \dots, n\}$. If $f$ were injective, then $v \circ f \circ u$ would be an injective function from $\{1, \dots, m\}$ to $\{1, \dots, n\}$ by @prop:comp-injective, with $m > n$. This contradicts @cor:card-no-injection.
:::

::: lean cor:card-pigeonhole
:::

The statement is the **pigeonhole principle**. It is the version for finite sets of "no injection from a larger set", and it has many uses that look surprising.

::: figure fig:pigeonhole {fig=f1-pigeonhole width=0.55}
A function from a set of five elements to a set of four. Two arrows always end at the same element; here they are the arrows from 2 and 5, drawn in colour.
:::

::: example ex:card-pigeonhole-socks (Socks and birthdays)
1. A drawer holds black, white and grey socks. If you take four socks in the dark, two of them have the same colour: the function "sock to colour" goes from a set of 4 to a set of 3.
2. In a group of 367 people, two have the same birthday, since there are at most 366 days in a year.
3. Among any 6 integers, two have a difference divisible by 5. The function "integer to its remainder on division by 5" goes from 6 integers to the 5 remainders $0, 1, 2, 3, 4$. Two integers with the same remainder $r$ are $5q + r$ and $5q' + r$, and their difference is $5(q - q')$.
:::

::: example ex:card-pigeonhole-points (Five points in a square)
Put five points in a square of side 2. Then two of them are at distance at most $\sqrt{2}$. Cut the square into four squares of side 1. Five points in four small squares: two points lie in the same small square, by the pigeonhole principle, and two points of a square of side 1 are at distance at most its diagonal $\sqrt{2}$. (A point on a cutting line lies in two small squares; give it to one of them.)
:::

## Subsets of finite sets

::: proposition prop:card-subset-finite (Subsets of finite sets)
Let $A$ be a finite set and $S \subseteq A$. Then $S$ is finite and $\lvert S \rvert \leq \lvert A \rvert$. If $\lvert S \rvert = \lvert A \rvert$, then $S = A$.
:::

::: proof
First let $A = \{1, \dots, n\}$. We use induction on $n$. For $n = 0$, the only subset is $S = \varnothing = A$, which has 0 elements.

Suppose the statement holds for $\{1, \dots, n\}$, and let $S \subseteq \{1, \dots, n + 1\}$. If $n + 1 \notin S$, then $S \subseteq \{1, \dots, n\}$. By the hypothesis, $S$ is finite with $\lvert S \rvert \leq n < n + 1$. If $n + 1 \in S$, let $S' = S \setminus \{n + 1\}$, a subset of $\{1, \dots, n\}$. By the hypothesis, $S'$ is finite, with $k = \lvert S' \rvert \leq n$. Take a bijection $b \colon \{1, \dots, k\} \to S'$ and extend it by $b(k + 1) = n + 1$. The extended function is a bijection from $\{1, \dots, k + 1\}$ to $S$, so $\lvert S \rvert = k + 1 \leq n + 1$. If $\lvert S \rvert = n + 1$, then the first case is impossible, and in the second case $k = n$, so $S' = \{1, \dots, n\}$ by the hypothesis and $S = \{1, \dots, n + 1\}$.

Now let $A$ be any finite set with $\lvert A \rvert = n$, and let $u \colon A \to \{1, \dots, n\}$ be a bijection. Then $u$ gives a bijection from $S$ to the subset $u(S)$ of $\{1, \dots, n\}$. By the first part $u(S)$ is finite with at most $n$ elements, so $S$ is too. If $\lvert S \rvert = n$, then $u(S) = \{1, \dots, n\}$, and since $u$ is a bijection, $S = A$.
:::

::: lean prop:card-subset-finite
:::

::: proposition prop:card-finite-proper-subset (A finite set is larger than its proper subsets)
A finite set is not equinumerous to any proper subset of itself.
:::

::: proof
Let $A$ be finite and $S \subsetneq A$. By @prop:card-subset-finite, $S$ is finite and $\lvert S \rvert \leq \lvert A \rvert$, and equality would give $S = A$. So $\lvert S \rvert < \lvert A \rvert$, and $S \not\approx A$, by @cor:card-well-defined.
:::

::: lean prop:card-finite-proper-subset
:::

::: proposition prop:card-nat-infinite (The natural numbers form an infinite set)
The set $\mathbb{N}$ is infinite. More generally, a set $A$ is infinite if there is an injective function $f \colon \mathbb{N} \to A$.
:::

::: proof
The function $n \mapsto n + 1$ is a bijection from $\mathbb{N}$ onto its proper subset $\mathbb{N} \setminus \{0\}$, as in @ex:card-hilbert-hotel. If $\mathbb{N}$ were finite, this would contradict @prop:card-finite-proper-subset. For the second statement, $f$ is a bijection from $\mathbb{N}$ to the subset $f(\mathbb{N})$ of $A$. If $A$ were finite, then $f(\mathbb{N})$ would be finite by @prop:card-subset-finite, and so would $\mathbb{N}$.
:::

::: lean prop:card-nat-infinite
:::

So $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ are infinite, since each of them contains $\mathbb{N}$. In 1888 Richard Dedekind turned @prop:card-finite-proper-subset around and used it as a definition: a set is infinite when it is equinumerous to a proper subset of itself. The two definitions agree, but the proof that each infinite set in our sense contains a copy of $\mathbb{N}$ needs a form of the axiom of choice (@exr:card-infinite-countable-subset).

::: pitfall pit:card-pigeonhole-direction
The pigeonhole principle says that some hole gets two pigeons. It does not say which hole, and it does not say that every hole gets one. With 5 pigeons and 4 holes, three of the holes may be empty.
:::

::: pitfall pit:card-finite-counting
"Count the elements one by one" is not a proof that a set is finite, since the counting must stop. A set is finite when a bijection with some $\{1, \dots, n\}$ exists. For example, the set of prime numbers has no such bijection, by @thm:infinitely-many-primes, although you can count its first million elements.
:::

::: check chk:card-finite
1. Which step of the proof of @thm:no-injection-succ uses that $f$ is injective to show $f(n + 2) \neq n + 1$?
2. Show by the pigeonhole principle that among any 13 people, two were born in the same month.
3. Why is the set $\{n^2 \mid n \in \mathbb{N}\}$ infinite?
:::
