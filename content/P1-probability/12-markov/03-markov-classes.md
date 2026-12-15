---
title: Classes and periods
---

Some states of a chain can reach each other and some cannot. A gambler with 5 units can reach 0, but a gambler with 0 units stays at 0. This section splits the states into classes, and it measures the rhythm of the returns to a state. Both ideas come from the transition graph.

## Communicating classes

::: definition def:markov-accessible (Accessible and communicating states)
Let $P$ be a transition matrix on $S$. A state $j$ is [accessible]{.idx} from a state $i$, written $i \to j$, if $P^n(i, j) > 0$ for some $n \ge 0$. The states $i$ and $j$ communicate, written $i \leftrightarrow j$, if $i \to j$ and $j \to i$.
:::

By @eq:markov-paths, $P^n(i, j) > 0$ exactly when the transition graph has a walk of length $n$ from $i$ to $j$ along the arrows: a sum of nonnegative terms is positive when one term is positive. So $i \to j$ when the graph has a directed walk from $i$ to $j$. Each state is accessible from itself, with the walk of length 0, because $P^0(i, i) = 1$.

::: proposition prop:markov-communicate-equivalence (Communication is an equivalence)
The relation $\leftrightarrow$ is an [[equivalence-relation|equivalence relation]] on $S$ (@def:equivalence-relation).
:::

::: proof
It is reflexive, since $i \to i$. It is symmetric, since the definition of $i \leftrightarrow j$ is symmetric in $i$ and $j$. For transitivity, it is enough to show that $i \to j$ and $j \to k$ give $i \to k$. Take $m$ and $n$ with $P^m(i, j) > 0$ and $P^n(j, k) > 0$. By @eq:markov-ck, $P^{m+n}(i, k) = \sum_l P^m(i, l) P^n(l, k) \ge P^m(i, j) P^n(j, k) > 0$, because all the terms of the sum are nonnegative.
:::

The inequality in this proof is used again and again in this chapter: for all states $i, j, k$ and all $m, n \ge 0$,
$$ P^{m+n}(i, k) \ge P^m(i, j) \, P^n(j, k) . $$ {#eq:markov-ck-lower}
In words: one way to go from $i$ to $k$ in $m + n$ steps is to go through $j$ at time $m$.

::: definition def:communicating-class (Communicating class)
The equivalence classes of $\leftrightarrow$ (@def:equivalence-class) are the **communicating classes** of the chain. A set $C$ of states is a **closed class** if it is a communicating class and $P(i, j) = 0$ for all $i \in C$ and $j \notin C$. A state $i$ with $P(i, i) = 1$ is an **absorbing state**.
:::

A chain that enters a closed class never leaves it. An absorbing state $i$ forms the closed class $\{i\}$ by itself. In the gambler's ruin, the states 0 and $N$ are absorbing. The states $1, \dots, N - 1$ form one class, and it is not closed: from 1 the chain goes to 0 with probability $q$.

::: definition def:irreducible-chain (Irreducible chain)
A chain is **irreducible** if all its states communicate, so that $S$ is one communicating class.
:::

The weather chain is irreducible, since each entry of its matrix is positive. The simple random walk on $\mathbb{Z}$ is irreducible: it goes from $i$ to $j > i$ in $j - i$ steps to the right. The Ehrenfest chain is irreducible for the same reason. A random walk on a graph is irreducible exactly when the graph is [[connected-graph|connected]] (@def:connected), because its arrows are the edges of the graph, in both directions.

::: example ex:markov-classes (A chain with three classes)
On the states $1, 2, 3, 4, 5$ let the chain go from 1 to 2 or 3 with probability $\frac12$ each, and from 2 to 1, 2 or 5 with probability $\frac13$ each. Let it go from 3 to 4, from 4 to 3 or 4 with probability $\frac12$ each, and let 5 be absorbing. @fig:classes shows the graph. The walks $1 \to 2 \to 1$ show $1 \leftrightarrow 2$, and $3 \to 4 \to 3$ shows $3 \leftrightarrow 4$. No arrow leaves the set $\{3, 4\}$ or the set $\{5\}$, so none of these states reaches 1 or 2. The classes are $\{1, 2\}$, $\{3, 4\}$ and $\{5\}$. The last two are closed, and the first is not: from 1 the chain goes to 3, and from 2 it goes to 5. A chain started at 1 or 2 leaves $\{1, 2\}$ at some time and never comes back. @sec:markov-hitting computes that it ends in $\{5\}$ with probability $\frac13$ from 1 and $\frac23$ from 2.
:::

::: figure fig:classes {fig=p1-classes width=0.85}
The chain of @ex:markov-classes. The boxes are its three communicating classes. The closed classes $\{3, 4\}$ and $\{5\}$ are shaded: once the chain is in one of them, it stays there. The class $\{1, 2\}$ is not closed, and the chain leaves it for good.
:::

The classes and the arrows between them form a directed graph with no directed cycle. If an arrow went from class $C$ to class $D$ and a walk came back from $D$ to $C$, then the states of $C$ and $D$ would communicate, and $C$ and $D$ would be one class. So a finite chain always has a closed class: start in a class and follow arrows out of classes; no class repeats, so after finitely many moves the walk stops in a class with no arrow out.

## The period of a state

The Ehrenfest chain moves one ball at each step. So the number of balls in the left urn changes its parity at each step, and the chain can come back to its start only after an even number of steps. This rhythm is the period.

::: definition def:period (Period)
Let $i$ be a state with $P^n(i, i) > 0$ for some $n \ge 1$, and let $R(i) = \{n \ge 1 : P^n(i, i) > 0\}$ be the set of the possible return times. The **period** $d(i)$ of $i$ is the greatest common divisor of $R(i)$: the largest positive integer that divides each element of $R(i)$. The state $i$ is aperiodic if $d(i) = 1$. A chain is **aperiodic** if all its states are aperiodic.
:::

The greatest common divisor of an infinite set of positive integers exists, and it is the greatest common divisor of finitely many elements of the set. List the elements $a_1 < a_2 < \cdots$ of the set and let $g_k$ be the greatest common divisor of $a_1, \dots, a_k$ (@def:gcd, taken two at a time). Then $g_{k+1}$ divides $g_k$, so $g_1 \ge g_2 \ge \cdots \ge 1$. A sequence of positive integers that does not increase is constant from some $k$ on. Its last value divides every $a_k$, and it is the largest number with this property.

The set $R(i)$ is closed under addition: if $m, n \in R(i)$, then $P^{m+n}(i, i) \ge P^m(i, i) P^n(i, i) > 0$ by @eq:markov-ck-lower. If $P(i, i) > 0$, then $1 \in R(i)$ and $d(i) = 1$.

::: proposition prop:markov-period-class (The period is a class property)
Two states that communicate have the same period. In particular, all the states of an irreducible chain have one period.
:::

::: proof
Let $i \leftrightarrow j$ with $i \ne j$. Take $a$ and $b$ with $P^a(i, j) > 0$ and $P^b(j, i) > 0$. By @eq:markov-ck-lower, $P^{a+b}(i, i) \ge P^a(i, j) P^b(j, i) > 0$, so $a + b \in R(i)$. For $n \in R(j)$, the walk from $i$ to $j$, then from $j$ back to $j$ in $n$ steps, then from $j$ to $i$ gives $P^{a+n+b}(i, i) \ge P^a(i, j) P^n(j, j) P^b(j, i) > 0$. So $d(i)$ divides both $a + b$ and $a + n + b$, and it divides their difference $n$. Thus $d(i)$ is a common divisor of $R(j)$, and $d(i) \le d(j)$. The same argument with $i$ and $j$ exchanged gives $d(j) \le d(i)$.
:::

::: example ex:markov-ehrenfest-period (The Ehrenfest chain has period 2)
Take $M = 3$ balls. The chain goes from $k$ to $k \pm 1$, so each step changes the parity of $k$, and $R(0)$ contains only even numbers. The walk $0 \to 1 \to 0$ has the probability $1 \cdot \frac13$, so $2 \in R(0)$ and $d(0) = 2$. By @prop:markov-period-class all four states have period 2. @fig:periodic-chain shows the return probabilities $P^n(0, 0)$. They are 0 at each odd $n$, and along the even $n$ they approach $\frac14$, not a single limit.
:::

::: figure fig:periodic-chain {fig=p1-periodic-chain width=1}
(a) The Ehrenfest chain with 3 balls; the state is the number of balls in the left urn. The even states are shaded. Each step goes from an even state to an odd state or back. (b) The return probability $P^n(0, 0)$ for $n = 0, 1, \dots, 20$. It is 0 at odd $n$, it is $\frac13$ at $n = 2$, and along even $n$ it approaches the dashed line at $\frac14$. So $P^n(0, 0)$ has no limit.
:::

The same parity argument works for the simple random walk on $\mathbb{Z}$, which has period 2. For the random walk on a connected graph the period is 1 or 2, and the graph decides which.

::: example ex:markov-graph-period (Period of a walk on a graph)
Let $G$ be a connected graph with at least one edge, and let $u$ be a vertex. The walk $u \to v \to u$ along an edge shows $2 \in R(u)$, so $d(u)$ is 1 or 2. If $G$ is [[bipartite-graph|bipartite]] (@def:bipartite-graph), each step goes from one side to the other, so each closed walk has even length and $d(u) = 2$. If $G$ is not bipartite, it has a cycle of odd length $\ell$ by @thm:bipartite-odd-cycle. Let $r$ be the distance from $u$ to the cycle. Go to the cycle in $r$ steps, around it in $\ell$ steps, and back in $r$ steps: this is a closed walk of odd length $2r + \ell$. So $R(u)$ contains 2 and an odd number, and $d(u) = 1$.
:::

A periodic chain can be made aperiodic. The lazy chain of $P$ has the transition matrix $\frac12 (P + I)$: at each step it stays where it is with probability $\frac12$, and else it makes a step of $P$. Here $I(i, j)$ is 1 for $i = j$ and 0 else. Each state of the lazy chain has $P(i, i) \ge \frac12 > 0$, so the lazy chain is aperiodic, and it has the same classes as $P$. Section 7 uses the lazy Ehrenfest chain.

## Aperiodic chains have positive powers

For an aperiodic state, each large enough time is a possible return time. The proof uses Bézout's identity from F1 (@thm:bezout).

::: lemma lem:markov-aperiodic-power (Large return times)
Let $A$ be a set of positive integers that is closed under addition and has the greatest common divisor 1. Then there is an $N$ with $n \in A$ for each $n \ge N$.
:::

::: proof
By the remark after @def:period, finitely many elements $a_1, \dots, a_r$ of $A$ have the greatest common divisor 1. First we find integers $c_1, \dots, c_r$ with $c_1 a_1 + \dots + c_r a_r = 1$, by induction on $r$. For $r = 1$, $a_1 = 1$ and $c_1 = 1$. For $r \ge 2$, let $g$ be the greatest common divisor of $a_1, \dots, a_{r-1}$. By induction, $g$ is an integer combination of $a_1, \dots, a_{r-1}$. Each common divisor of $g$ and $a_r$ divides all of $a_1, \dots, a_r$, so $\gcd(g, a_r) = 1$, and @thm:bezout gives $x g + y a_r = 1$. Put the combination for $g$ into this equation.

Now let $p$ be the sum of the terms $c_k a_k$ with $c_k > 0$, and let $q$ be minus the sum of the terms with $c_k < 0$. Then $p - q = 1$, and $p \in A$ because $A$ is closed under addition. If $q = 0$, then $p = 1 \in A$, and each $n \ge 1$ is a sum of ones, so $N = 1$ works. Else $q \in A$ too. Let $N = q^2$ and $n \ge N$. Divide: $n = aq + b$ with $0 \le b < q$, so $a \ge q > b$. Then
$$ n = aq + b(p - q) = (a - b) q + b p , $$
a sum of $a - b \ge 1$ copies of $q$ and $b \ge 0$ copies of $p$. So $n \in A$.
:::

::: proposition prop:markov-positive-power (Positive powers)
Let $P$ be the transition matrix of an irreducible aperiodic chain on a finite set $S$. Then there is an $n_0$ with $P^n(i, j) > 0$ for all states $i, j$ and all $n \ge n_0$.
:::

::: proof
For each state $i$ the set $R(i)$ is closed under addition and has the greatest common divisor 1, so by @lem:markov-aperiodic-power it contains each $n \ge N_i$. For each pair $i, j$ choose $m_{ij}$ with $P^{m_{ij}}(i, j) > 0$, by irreducibility. For $n \ge N_i + m_{ij}$, @eq:markov-ck-lower gives
$$ P^n(i, j) \ge P^{n - m_{ij}}(i, i) \, P^{m_{ij}}(i, j) > 0 . $$
Take $n_0$ to be the largest of the finitely many numbers $N_i + m_{ij}$.
:::

The proposition fails for periodic chains: in the Ehrenfest chain, $P^n(0, 0) = 0$ for each odd $n$. It also fails for reducible chains, where some $P^n(i, j)$ are 0 for all $n$. Section 7 uses it to make two copies of a chain meet.

::: pitfall pit:markov-period-one-step
The period is not the length of the shortest return. A state whose possible return times are 4, 6, 8, 10, and so on has period 2, not 4. Also, a state can have period 1 with $P(i, i) = 0$: in the chain of @ex:markov-three, the state 1 has $P(1, 1) = 0$, but it returns in 2 steps along $1 \to 2 \to 1$ and in 3 steps along $1 \to 2 \to 3 \to 1$, so $d(1) = 1$.
:::

::: check chk:markov-classes
1. Find the communicating classes of the gambler's ruin with $N = 4$, and say which are closed.
2. Find the period of each state of the chain of @ex:markov-three. Is the chain irreducible?
3. The cycle graph with 5 vertices has a random walk. What is its period? What is the period for the cycle with 6 vertices?
:::
