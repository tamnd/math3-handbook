---
title: Exercises
---

::: exercise exr:alll-one-neighbour {level=1}
Let $\varphi$ be a $3$-CNF formula in which each clause shares variables with at most one other clause. Show that $\varphi$ is satisfiable, first by @thm:lll-ksat and then directly.
:::

::: exercise exr:alll-dependency {level=1}
Draw the dependency graph of the clauses $C_1 = x_1 \vee x_2 \vee x_3$, $C_2 = \neg x_3 \vee x_4 \vee x_5$, $C_3 = x_5 \vee \neg x_6 \vee x_7$, $C_4 = x_1 \vee \neg x_7 \vee x_8$ and $C_5 = \neg x_2 \vee x_6 \vee x_9$. Does @thm:lll-ksat apply? Which pairs of clauses that meet can be false together? Is the instance extremal?
:::

::: exercise exr:alll-mean-length {level=1}
Let $E$ be an injective map from $\{0, 1\}^N$ to the finite strings of bits, the empty string included. Show that the mean length of $E(r)$ for a uniform $r$ is at least $N - 2 + (N + 2)/2^N$.
:::

::: exercise exr:alll-sink-independent {level=1}
Let $u$ and $v$ be two vertices of a graph that are not neighbours. Show that the events "$u$ is a sink" and "$v$ is a sink" of @sec:alll-sink-free are independent, and find the probability that both happen.
:::

::: exercise exr:alll-cycle-orientations {level=1}
Show that the cycle $C_n$ with $n \ge 3$ has exactly $2$ sink-free orientations, and that the star $K_{1,3}$ has none.
:::

::: exercise exr:alll-lean {level=2 lean=true}
Prove in Lean that there are $2^n$ strings of $n$ bits, the count at the base of @lem:alll-incompressible.

```lean
import Mathlib

theorem card_bit_strings (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  sorry
```
:::

::: exercise exr:alll-own-list {level=2}
Change @alg:alll-fix so that $\Gamma[C]$ does not contain $C$ itself. Run call 3 of @ex:alll-fix-run again with this change. Show that Solve returns values at which $C_5$ is false, and find the step of the proof of @prop:alll-fix-invariant that breaks.
:::

::: exercise exr:alll-general-c {level=2}
Let $c \ge 3$, and let each list $\Gamma[C]$ have at most $2^{k-c}$ clauses. Run Solve with $b = k - c$. Show that $\mathbb{P}(T \ge t) < 2^{m - (c-2)t}$ for $(c - 2)t \ge m$, and that $\mathbb{E}\,T < m/(c - 2) + 2$.
:::

::: exercise exr:alll-hypergraph {level=2}
Each edge of a hypergraph $H$ has $k \ge 4$ vertices, and each edge meets at most $2^{k-4} - 1$ other edges. Colour each vertex red or blue at random. Adapt @alg:alll-fix: while an edge has one colour, draw its colours again. Show that a call costs at most $k - 1$ bits of the code, and that the mean number of calls is less than $m + 1$, where $m$ is the number of edges. Conclude that $H$ has a colouring in which no edge has one colour.
:::

::: exercise exr:alll-shearer-c4 {level=2}
Let $G$ be the cycle $C_4$ with the vertices $1, 2, 3, 4$ in order and $p_i = p$ for all $i$. Find all $q_I$. Show that $q_I \ge 0$ for all $I$ exactly when $p \le 1 - 1/\sqrt{2} \approx 0.2929$. Compare the two bounds of @thm:alll-kolipaka-szegedy at $p = 1/10$.
:::

::: exercise exr:alll-not-extremal {level=2}
Let $X_1, X_2$ be fair bits, $A_1 = \{X_1 = 1\}$ and $A_2 = \{X_1 = 1, X_2 = 1\}$. Show that the law of the output of @alg:alll-prs is $\mathbb{P}(X_1 = 0, X_2 = 0) = 2/3$ and $\mathbb{P}(X_1 = 0, X_2 = 1) = 1/3$, and not the uniform law on the good assignments.
:::

::: exercise exr:alll-sink-compute {level=2 compute=true}
Write a program that lists the orientations of $K_4$ and of the cube $Q_3$ and finds $Z_0$ and $Z_1$. Then run @alg:alll-sink-popping $10^5$ times on each graph with a seed, and compare the counts, the mean numbers of rounds and the mean numbers of resampled sinks with @ex:alll-k4 and @ex:alll-cube.
:::

::: exercise exr:alll-cube-exact {level=2}
Show that $Z_0 = \sum_I (-1)^{|I|} 2^{m - \sum_{v \in I} d(v)}$ for any graph, with the sum over the independent sets $I$. Use it to find $Z_0 = 962$ and $Z_1 = 2232$ for the cube.
:::

::: exercise exr:alll-tree-free {level=3}
Show that a finite simple graph with no isolated vertex has a sink-free orientation exactly when no component of it is a tree.
:::

::: exercise exr:alll-hard-core {level=3}
Let $G$ be the path $1, 2, 3$, and let each vertex be occupied with probability $\frac{1}{2}$, independently. The bad events are the edges with both ends occupied.

1. Show that this instance is not extremal.
2. Guo, Jerrum and Liu redraw, in each round, the occupied components with at least $2$ vertices and their neighbours [@guojerrumliu2019]. Show that the output is uniform on the $5$ independent sets, with a mean of $3/5$ rounds.
3. Redraw only the occupied components with at least $2$ vertices. Show that the output gives $\emptyset$ the probability $5/21$.
:::

::: exercise exr:alll-acyclic {level=3}
An edge colouring is acyclic if it is proper and no cycle has only two colours. Let $G$ have $m$ edges and maximum degree $\Delta \ge 2$, and let $K = 6\Delta - 5$. Follow the steps after Esperet and Parreau [@esperetparreau2013], who need only $4(\Delta - 1)$ colours.

1. At each step colour the first uncoloured edge $e = uv$ with the $s$-th colour, in increasing order, that no edge at $e$ has, where $s$ is uniform in $\{1, \dots, 4\Delta - 3\}$. Show that at least $4\Delta - 3$ colours are free.
2. If $e$ now lies on a cycle with two colours, take one by a fixed rule, and uncolour all its edges except the two that follow $e$ from $v$. Show that the colouring stays proper and acyclic.
3. Record the steps and the uncolourings as a word of $t$ letters $\mathsf{U}$ and at most $t$ letters $\mathsf{D}$, and each cycle as a walk from $v$. Show that the records with the final partial colouring determine the choices $s$.
4. Use $\binom{2t+1}{t} \le 4^t$ to show that the probability of at least $t$ steps is at most $(K + 1)^m \big(4(\Delta - 1)/(4\Delta - 3)\big)^t$. Conclude.
:::

::: exercise exr:alll-squares {level=4}
A square is a word of the form $xx$ with $x$ not empty. Let $L_1, \dots, L_n$ be sets of $4$ symbols each. Grytczuk, Kozik and Micek showed that some word $a_1 \dots a_n$ with $a_i \in L_i$ contains no square [@grytczukkozikmicek2013]. Prove it by entropy compression.

1. Keep a word without squares, of length $\ell$. At each step draw $a_{\ell+1}$ uniformly from $L_{\ell+1}$. If a square appears, show that it is a suffix. Take the shortest square suffix $xx$, and erase the last $|x|$ symbols.
2. Record a step as $\mathsf{U}$ and an erased symbol as $\mathsf{D}$. Show that the record and the final word determine the drawn symbols.
3. Show that the number of records of $M$ steps that end at length $\ell$ is at most $\binom{2M - \ell}{M} \le \binom{2M}{M}2^{-\ell}$.
4. Use $\binom{2M}{M} \le 4^M/\sqrt{3M + 1}$ to show that the probability that the word is shorter than $n$ after $M$ steps is less than $2^n/\sqrt{3M + 1}$. Conclude.
:::

## Talk about it

- Moser's proof by bits and the proof of Moser and Tardos by witness trees both show that long runs are rare. What does each proof count, and which constant does each give?
- Partial rejection sampling is exact on extremal instances and wrong on @exr:alll-not-extremal. Find the line of the proof of @thm:alll-prs-extremal that fails there.
- *Teach it.* Explain at a blackboard, in ten minutes, why sink popping returns a uniform sink-free orientation, with $C_4$ as the example.
