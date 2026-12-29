---
title: The truth values of small worlds
---

For a small category of stages, $\Omega$ is easy to compute. List the sieves on each object, and pull them back along each arrow. This section does it for the running examples. In each case the sieves have a plain meaning.

## Chains

By @ex:pshf-sieves, the stage $c$ of the chain $[n]$ has the $c + 2$ sieves $\{0, \dots, k - 1\}$ with $0 \le k \le c + 1$. So the stages have $2, 3, \dots, n + 1$ truth values. Read the stages as days, with the stage $n - 1$ as the first day. Let $x$ be an element at the stage $c$ and let $A$ be a subpresheaf. The sieve $\chi_A(x) = \{0, \dots, k - 1\}$ says that $x$ is in $A$ from the stage $k - 1$ on, and not before. So the truth values at a day are "from the day $j$ on", for each day $j$ that is not earlier, and "never". At the last day only "now" and "never" remain.

Restriction moves a truth value to a later day. It keeps "from the day $j$ on" when the new day is earlier than $j$. When the new day is $j$ or later, it gives "now".

## Groups and monoids

A group $G$ has only the two sieves $\varnothing$ and $G$ (@ex:pshf-sieves), and each $g$ fixes both. So $\Omega$ is the set $\{0, 1\}$ with the trivial action. So the logic of $G$-sets is classical. Section 1.7 shows that groupoids are the only categories with this property.

A monoid can have more truth values. Let $M = \{1, e\}$ with $ee = e$. Its right ideals are $\varnothing$, $\{e\}$ and $M$, so $\Omega$ has three elements. For a subset $A$ of an $M$-set, the value $\{e\}$ at $x$ says that $x \notin A$ but $x \cdot e \in A$. The action of $e$ on $\Omega$ is the pullback $e^* S = \{ m : em \in S \}$. It sends $\{e\}$ to $M$ and fixes the other two values. So restriction along $e$ turns "after $e$" into "now".

The tests of `examples/F10/sieves` count the sieves for several monoids. For example, the monoid of all maps from a set with two elements to itself has five right ideals, so five truth values.

## Graphs

For graphs, $\Omega(V)$ has the two sieves $\top = \{1_V\}$ and $\bot = \varnothing$, and $\Omega(E)$ has the five sieves of @fig:pshf-sieves-edge. So $\Omega$ is a graph with two vertices and five edges. The source of an edge $S$ is $S \cdot s = s^* S = \{ g : sg \in S \}$. The only arrow into $V$ is $1_V$, so the source is $\top$ when $s \in S$ and $\bot$ when $s \notin S$. The target is found in the same way with $t$.

::: example ex:pshf-omega-graph (The truth values of an edge)
Let $A$ be a subgraph of $X$ and let $e$ be an edge of $X$. Then $\chi_A(e)$ is one of the five edges of $\Omega$, which @fig:pshf-omega-graph draws, and each edge has a meaning.

1. All arrows: $e$ is in $A$. This is a loop at $\top$.
2. $\{s, t\}$: both ends of $e$ are in $A$, but $e$ is not. This is a second loop at $\top$.
3. $\{s\}$: only the source of $e$ is in $A$. This edge goes from $\top$ to $\bot$.
4. $\{t\}$: only the target of $e$ is in $A$. This edge goes from $\bot$ to $\top$.
5. $\varnothing$: no part of $e$ is in $A$. This is a loop at $\bot$.
:::

::: figure fig:pshf-omega-graph {fig=f10-pshf-omega-graph width=0.75}
The object of truth values $\Omega$ of the category of graphs. The vertex $\top$ says "the vertex is in $A$", and $\bot$ says that it is not. Each of the five edges carries its sieve, and @ex:pshf-omega-graph gives its meaning for an edge $e$. The program computes the ends of each edge from the rule $S \cdot s = s^* S$.
:::

In @ex:pshf-classify the edge $a$ has both ends in $A$, so it goes to the loop $\{s, t\}$. The edge $b$ leaves $A$, so it goes to the edge $\{s\}$ from $\top$ to $\bot$. The map $\chi_A$ is a map of graphs because the ends of each edge go to the ends of its value.

The two loops at $\top$ show the main new effect. An edge whose ends are both true need not be true. In the world of graphs, "both ends are in $A$" and "the edge is in $A$" are different truth values. Only the second is the value $\top$ at the stage $E$.

For reflexive graphs the picture is almost the same. The sieves are again two on $V$ and five on $E$, with the same ends. The chosen loops of $\Omega$ are the sieve of all arrows at $\top$ and $\varnothing$ at $\bot$. The loop $\{s, t, sr, tr\}$, which plays the part of $\{s, t\}$, is a loop of $\Omega$ that is not chosen.

::: check chk:pshf-omega-examples
1. In the chain $[3]$, restrict each truth value at the stage $2$ to the stages $1$ and $0$.
2. Let $M = \{1, a, b\}$ with $xy = x$ for $x \ne 1$. Find the sieves on $\ast$.
3. Let $X$ be the graph with one vertex and one loop, and let $A$ be its vertex. Compute $\chi_A$.
:::
