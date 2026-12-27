---
title: Exercises
---

::: exercise exr:subm-three-elements {level=1}
Two functions on the subsets of $\{1, 2, 3\}$ have the following values. Which one is submodular?

| $S$ | $\emptyset$ | 1 | 2 | 12 | 3 | 13 | 23 | 123 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f(S)$ | 0 | 3 | 2 | 4 | 2 | 4 | 3 | 4 |
| $g(S)$ | 0 | 2 | 2 | 3 | 2 | 3 | 3 | 5 |
:::

::: exercise exr:subm-concave-size {level=1}
Let $g(0), \dots, g(n)$ be numbers with $n \ge 1$, and let $f(S) = g(\lvert S \rvert)$ for $S \subseteq \{1, \dots, n\}$. Show that $f$ is submodular if and only if the differences $g(i + 1) - g(i)$ never grow.
:::

::: exercise exr:subm-two-corners {level=1}
Let $f$ have the values $0, a, b, c$ on $\emptyset$, 1, 2, 12, with $a + b \ge c$. Find the corners of $B(f)$, and draw $B(f)$ for $a = 2$, $b = 1$, $c = 0$. When is there only one corner?
:::

::: exercise exr:subm-extension-size {level=1}
Find the Lovász extension of $f(S) = \lvert S \rvert$ and the one of $f(S) = \min(1, \lvert S \rvert)$.
:::

::: exercise exr:subm-minimizers {level=2}
Let $S$ and $T$ be sets with the smallest value of a submodular function $f$. Show that $S \cup T$ and $S \cap T$ have the smallest value too.
:::

::: exercise exr:subm-entropy {level=2}
Let $X_e$ for $e \in E$ be random variables with finitely many values on one probability space. Show that the entropy $H(S)$ of @ex:subm-families is submodular, with $H(\emptyset) = 0$. Use $\log t \le t - 1$.
:::

::: exercise exr:subm-largest-entries {level=2}
Let $1 \le k \le n$, and let $s_k(w)$ be the sum of the $k$ largest entries of $w \in \mathbb{R}^n$. Show that $s_k$ is the Lovász extension of a submodular function. Conclude that $s_k$ is convex, and write it as a maximum of linear functions.
:::

::: exercise exr:subm-uniform {level=2}
Let $f(S) = \min(r, \lvert S \rvert)$ on a set $E$ with $n$ elements, where $1 \le r \le n$ are integers. Describe $B(f)$ with few inequalities. Find its corners and its minimum norm point.
:::

::: exercise exr:subm-matroid-base {level=2}
Let $r$ be the rank function of a matroid on $E$. Show that $B(r)$ is the convex hull of the vectors $\chi^B$ of the bases $B$.
:::

::: exercise exr:subm-symmetric {level=2}
A function is *symmetric* if $f(S) = f(E \setminus S)$ for all $S$. Show that $f(S) \ge f(\emptyset)$ for a symmetric submodular $f$. Which question about such an $f$ is still interesting?
:::

::: exercise exr:subm-pair-order {level=2}
A graph on the vertices 1, 2, 3, 4 has the edges 12, 23, 34, 14 and 13 with the capacities 3, 2, 4, 1 and 2. Let $f(S)$ be the capacity of the cut of $S$. Order the vertices as follows. Start with $v_1 = 1$ and $W_1 = \{v_1\}$. For $i \ge 2$ let $v_i$ be a vertex $v \notin W_{i-1}$ with the smallest $f(W_{i-1} + v) - f(\{v\})$, and let $W_i = W_{i-1} + v_i$. Find the order. Check that $\{v_4\}$ is a smallest cut between $v_3$ and $v_4$. What is this order in Section 4.8?
:::

::: exercise exr:subm-costs {level=2}
Let $f$ be monotone and submodular with $f(\emptyset) = 0$. Each $e$ has a cost $c_e > 0$, and we may spend at most $b$, where all $c_e \le b$. Start with $S = \emptyset$. Take an element with the largest quotient of extra value and cost, add it if the budget allows this, drop it otherwise, and repeat with the elements that are left. Compare the result with the best single element, and return the better one. Show that this reaches at least $\tfrac12 (1 - \tfrac1e)$ of the optimum. Why is the single element needed?
:::

::: exercise exr:subm-lattice {level=3}
Let $\mathcal{F}$ be a family of nonempty subsets of $E$ such that $S \cup T$ and $S \cap T$ are in $\mathcal{F}$ for all $S, T \in \mathcal{F}$ with $S \cap T \neq \emptyset$. For these pairs let $f : \mathcal{F} \to \mathbb{R}$ satisfy $f(S) + f(T) \ge f(S \cup T) + f(S \cap T)$. Let $\mathcal{L}$ contain $\emptyset$ and all unions of disjoint members of $\mathcal{F}$. For $S \in \mathcal{L}$ let $g(S)$ be the smallest $\sum_i f(S_i)$ over all partitions of $S$ into members $S_i$ of $\mathcal{F}$, and $g(\emptyset) = 0$.

1. Show that $\mathcal{L}$ is closed under union and intersection, and that $g$ is submodular on $\mathcal{L}$.
2. Let $E$ be the edge set of a graph, and let $f(F)$ be the number of the ends of the edges in $F$, minus 1, for $F \neq \emptyset$. What is $g$?
:::

::: exercise exr:subm-random-quarter {level=3}
Let $f \ge 0$ be a submodular function that need not be monotone. A random set $R$ contains each $e \in E$ with the probability $\tfrac12$, independently.

1. Let $h$ be submodular on the subsets of $A$, and let $A(p)$ contain each element of $A$ with the probability $p$, independently. Show that the mean of $h(A(p))$ is at least $(1 - p) h(\emptyset) + p \, h(A)$.
2. Show that the mean of $f(R)$ is at least $\tfrac14 \max f$, and that $\tfrac14$ cannot be larger.
:::

::: exercise exr:subm-orientation {level=3}
Let $G = (V, E)$ be a graph and $d(v) \ge 0$ an integer for each vertex. Show that the edges can be directed such that exactly $d(v)$ arcs enter each $v$ if and only if $d(V) = \lvert E \rvert$ and $d(U) \ge \lvert E[U] \rvert$ for all $U \subseteq V$, where $E[U]$ has the edges with both ends in $U$. Which base polytope do these vectors $d$ belong to?
:::

::: exercise exr:subm-queyranne {level=4 source=queyranne1998}
Let $f$ be a symmetric submodular function on the subsets of $E$ with $n \ge 2$ elements. We look for a set $S$ with $\emptyset \neq S \neq E$ and the smallest value. Order the elements as in @exr:subm-pair-order: $v_1$ is arbitrary, and $v_i$ has the smallest $f(W_{i-1} + v) - f(\{v\})$.

1. For disjoint sets put $h(S, T) = f(S) + f(T) - f(S \cup T)$. Show that $h(S, T) \le h(S, T')$ for $T \subseteq T'$.
2. Prove $f(W_i) + f(\{u\}) \le f(W_i \setminus X) + f(X + u)$ for $1 \le i < n$, $u \notin W_i$ and $X \subseteq W_{i-1}$, with $W_0 = \emptyset$. Use induction on $i$.
3. Conclude that $\{v_n\}$ has the smallest value of all sets that contain $v_n$ and not $v_{n-1}$. Describe an algorithm for the smallest value with $O(n^3)$ questions.
4. Compare it with the algorithm of Section 4.8.
:::

::: exercise exr:subm-random-cuts {level=2 compute=true}
Take a random graph with $n$ vertices, where each edge is present with the probability $4/n$ and has a capacity from 1 to 9. Add a modular function with random entries from $-15$ to 15 to its cut function. Find a smallest set for $n = 10, 20, 40, 80$ with @alg:subm-minimum-norm, and check the value with one maximum flow. How many rounds and questions do you need?
:::

::: exercise exr:subm-lean-forms {level=2 lean=true}
State and prove in Lean that parts 1 and 2 of @prop:subm-diminishing are equivalent for a function `f : Finset α → ℝ`.
:::

## Talk about it

- *Teach it.* Explain to a friend with a drawing of shops and blocks why one more shop helps less when there are many. Then ask for the largest and for the smallest value. Which question is easier?
- Where in your life does the second one give less than the first one? Is there an example where it gives more?
- A share of the costs is fair if no group pays more than its own cost. Is this enough? Which corner of the base polytope would you choose, or which point between the corners?
- Project: Take a map of your town and ten possible places for a library. Choose three with the greedy choice, and then find the best three. What did you count, and what did the count leave out?
