---
title: Exercises
---

::: exercise exr:zrel-pairs-small {level=1}
Let $0 = \emptyset$, $1 = \{0\}$ and $2 = \{0, 1\}$. Write each pair as a set with braces and the names $0$, $1$, $2$, and give the number of its elements.

1. $(0, 0)$, $(0, 1)$ and $(1, 0)$.
2. $(1, 2)$ and $(2, 1)$.
3. $(\{0\}, 0)$. Is it equal to one of the pairs in part 1 or part 2?
:::

::: exercise exr:zrel-three-four {level=1}
Write the naturals $3$ and $4$ with $\emptyset$ and braces only. Then compute $\bigcup 4$, $3 \cap 4$ and $4 \setminus 3$, and say whether $3 \in 4$, $3 \subseteq 4$ and $4 \subseteq 3$.
:::

::: exercise exr:zrel-which-transitive {level=1}
Which of these sets are transitive (@def:zrel-transitive)? For each set that is not transitive, give an element of an element that is not an element.

1. $\{\{\emptyset\}\}$.
2. $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
3. $\{\emptyset, \{\{\emptyset\}\}\}$.
4. $\{0, 2\}$, with the von Neumann naturals.
5. $\mathcal{P}(2)$.
:::

::: exercise exr:zrel-small-relation {level=1}
Let $A = \{0, 1, 2\}$ and $R = \{(0, 1), (1, 2), (2, 2)\}$. Compute $\operatorname{dom} R$, $\operatorname{ran} R$, $R^{-1}$, $R \circ R$, $R[\{0, 1\}]$ and $R \restriction \{0\}$. Is $R$ a function from $A$ to $A$? Is $R^{-1}$?
:::

::: exercise exr:zrel-pair-coordinates {level=2}
Give a second proof of @thm:zrel-pair with the coordinates. For a pair $p = (a, b)$, show these facts.

1. $\bigcap p = \{a\}$, so $a$ is the only element of $\bigcap p$.
2. If $\bigcup p$ has one element, then $b = a$. If $\bigcup p$ has two elements, then $b$ is the element of $\bigcup p$ that is not in $\bigcap p$.

Then explain why parts 1 and 2 give $a = c$ and $b = d$ when $(a, b) = (c, d)$.
:::

::: exercise exr:zrel-other-pair {level=2}
Let $\langle a, b \rangle = \{a, \{a, b\}\}$. Use the axiom of foundation to show that $\langle a, b \rangle = \langle c, d \rangle$ implies $a = c$ and $b = d$. (Hint: if $a \ne c$, then $a = \{c, d\}$ and $c = \{a, b\}$. Use @thm:zfc-no-self-member.)
:::

::: exercise exr:zrel-union-pair {level=2}
Let $p = (a, b)$.

1. Compute $\bigcup p$, $\bigcup \bigcup p$ and $\bigcap \bigcap p$.
2. Show that $a = \bigcup \bigcap p$. Find a formula for $b$ in the same style, with $\bigcup$, $\bigcap$ and $\setminus$, that holds when $a \ne b$.
3. Let $R$ be a relation. Show that $\operatorname{dom} R \cup \operatorname{ran} R = \bigcup \bigcup R$.
:::

::: exercise exr:zrel-transitive-union {level=2}
Show that these three conditions on a set $x$ are equivalent: $x$ is transitive; $\bigcup x \subseteq x$; $x \subseteq \mathcal{P}(x)$. Then show that if $x$ is transitive, then $S(x)$ and $\mathcal{P}(x)$ are transitive. Use this to give a proof by induction that each natural is transitive.
:::

::: exercise exr:zrel-no-self-member-nat {level=2}
Do not use the axiom of foundation in this exercise. Prove by induction on $n$ that $n \notin n$ for each $n \in \omega$. (Hint: if $S(n) \in S(n)$, then $S(n) \in n$ or $S(n) = n$. Use that $n$ is transitive, which the proof of @prop:zrel-nat-transitive shows without foundation.)
:::

::: exercise exr:zrel-codes {level=2 compute=true}
Use the Ackermann codes of @sec:zfc-hereditarily-finite and @alg:zrel-nat and @alg:zrel-pair.

1. Compute the codes of the naturals $0$ to $4$, and the number of decimal digits in the code of $5$.
2. Compute the codes of the pairs $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$ and $(0, 2)$.
3. Show that the code of $(2, 3)$ is $2^8 + 2^{2056}$, and find its number of decimal digits.
:::

::: exercise exr:zrel-recursion-proof {level=3}
Write out the second proof of @thm:zrel-recursion in the three steps of @sec:zrel-recursion. Call a function $h$ an approximation if its domain is $S(k)$ for some $k \in \omega$, $h(0) = a$, and $h(S(j)) = g(h(j))$ for each $j \in k$.

1. Prove by induction on $k$ that for each $k$ there is exactly one approximation with domain $S(k)$.
2. Prove that two approximations agree on the intersection of their domains.
3. Let $H$ be the set of approximations. Show that $H$ is a set, that $f = \bigcup H$ is a function from $\omega$ to $X$, that it satisfies the two rules, and that it is the only such function.
:::

::: exercise exr:zrel-subset-member {level=3}
Prove that for $m, n \in \omega$, $m \subsetneq n$ implies $m \in n$. (Hint: the order on $\omega$ is total (@prop:nq-nat-order). Use @prop:zrel-order-membership.)
:::

::: exercise exr:zrel-transitive-subsets {level=3}
1. Show that each element of a natural is a natural.
2. Let $X \subseteq \omega$ be a transitive set. Prove that $X = \omega$ or $X \in \omega$. (Hint: if $X \ne \omega$, let $n$ be the least element of $\omega \setminus X$, and show that $X = n$.)
3. Deduce that the naturals are exactly the transitive sets $x \subseteq \omega$ with $x \ne \omega$.
:::

::: exercise exr:zrel-finite-sequences {level=3}
A finite sequence of naturals is a function $f \colon n \to \omega$ for some $n \in \omega$. Let $\omega^{<\omega}$ be the class of finite sequences of naturals.

1. Show that $\omega^{<\omega}$ is a set by separation from $\mathcal{P}(\omega \times \omega)$.
2. Give a second proof with replacement and union, from the sets $\omega^n$.
3. Write the finite sequences $f$ with $f \subseteq 2 \times 2$ as sets of pairs. How many are there?
:::

::: exercise exr:zrel-kuratowski-order {level=4 source=kuratowski1921}
Kuratowski's paper of 1921 [@kuratowski1921] describes an order on a set $M$ by a family $\mathcal{M}$ of subsets of $M$. Among his conditions are these: (a) any two members of $\mathcal{M}$ are comparable by $\subseteq$; (b) for distinct $x, y \in M$, some member of $\mathcal{M}$ contains one of them and not the other. He then puts $x < y$ when some member of $\mathcal{M}$ contains $y$ and not $x$.

1. Let $\mathcal{M}$ satisfy (a) and (b). Show that $<$ is a strict total order on $M$: it is irreflexive, transitive, and any two distinct elements are comparable.
2. Let $<$ be a strict total order on a finite set $M$, and let $\mathcal{M}$ be the family of the final segments $\{y \in M : x \le y\}$ for $x \in M$. Show that $\mathcal{M}$ satisfies (a) and (b) and gives back the order $<$.
3. Later in the paper, Kuratowski takes the ordered pair with $a$ first to be the family $\{\{a, b\}, \{a\}\}$. Show that this is the Kuratowski pair $(a, b)$, and that it is the family of the initial segments $\{y : y \le x\}$ of the order with $a < b$.
:::

::: exercise exr:zrel-dedekind-chains {level=4 source=dedekind1888}
Dedekind [@dedekind1888] works with a map $\varphi \colon S \to S$. A part $K \subseteq S$ is a chain if $\varphi[K] \subseteq K$, and the chain $A_0$ of a part $A$ is the intersection of all chains that contain $A$. We call a set $N$ a *Dedekind system* if there are an injective map $\varphi \colon N \to N$ and an element $e \in N \setminus \varphi[N]$ such that $N$ is the chain of $\{e\}$. Dedekind's term is *einfach unendlich*.

1. Show that $\omega$ is a Dedekind system, with the map $s$ and $e = 0$. Compare the chain of $\{0\}$ with @def:zrel-omega.
2. Call $S$ Dedekind infinite if there is an injective map $\varphi \colon S \to S$ with $\varphi[S] \ne S$. Show that $S$ is Dedekind infinite if and only if $S$ has a subset that is a Dedekind system.
3. To show that an infinite set exists, Dedekind uses the totality of all things that can be objects of his thought. Why can ZF not use this argument? Which axiom takes its place?
:::
