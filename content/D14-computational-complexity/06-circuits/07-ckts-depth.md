---
title: Depth
---

Suppose that each gate is a small processor and that all gates of one layer work at the same time. Then the time is the depth of the circuit, and the size is the number of processors. Which problems can be solved in a depth that is much smaller than $n$?

## Uniform families

So far a family of circuits could contain anything, also undecidable information. To compare circuits with classes of machines, a machine must build them.

::: definition def:ckts-nc (The classes NC and AC) {lean="none: Mathlib has no Boolean circuits"}
A family $C_0, C_1, \dots$ of circuits is *log-space uniform* if a machine computes the code of $C_n$ from $1^n$ in space $O(\log n)$. Then its size is polynomial.

1. For $i \geq 1$ let $\mathrm{NC}^i$ be the class of the sets that a log-space uniform family of circuits with depth $O((\log n)^i)$ decides. The union $\mathrm{NC} = \bigcup_{i \geq 1} \mathrm{NC}^i$ is the [[nc-class|**class NC**]].
2. For $i \geq 0$ let $\mathrm{AC}^i$ be the class that we get if the gates are $\neg$ and gates $\wedge$ and $\vee$ with any finite number of nodes, and the depth is $O((\log n)^i)$. In particular $\mathrm{AC}^0$ is the [[ac-zero-class|**class AC⁰**]] of the sets with circuits of polynomial size and constant depth.
:::

As before, $\log n$ means at least $1$ here.

::: proposition prop:ckts-nc-ac (NC and AC) {lean="none: Mathlib has no Boolean circuits"}
$\mathrm{NC}^i \subseteq \mathrm{AC}^i \subseteq \mathrm{NC}^{i+1}$ for $i \geq 1$, $\mathrm{AC}^0 \subseteq \mathrm{NC}^1$, and $\mathrm{NC} \subseteq \mathrm{P}$.
:::

::: proof
Each gate with two inputs is a circuit of depth at most $3$ with $\neg$, $\wedge$ and $\vee$. Conversely, in a family of $\mathrm{AC}^i$ a gate has polynomially many nodes. A balanced binary tree of depth $O(\log n)$ replaces it, so the depth grows by a factor $O(\log n)$. A machine makes both changes in logarithmic space while it reads the code. By @prop:spcx-log-composition the new family is log-space uniform. For the last inclusion, a machine writes the code of $C_{|x|}$ in polynomial time and evaluates it.
:::

::: example ex:ckts-parity-depth (Parity and addition)
A balanced tree of $n - 1$ gates $\oplus$ computes the parity of $n \geq 1$ bits in depth $\lceil \log n \rceil$. So the set of the words with an odd number of ones is in $\mathrm{NC}^1$. The circuit for the sum of two numbers in @exr:ckts-adder has a depth proportional to $n$, since each carry waits for the one before.
:::

## Between two classes of circuits

::: theorem thm:ckts-nl-nc (Small depth and small space) {lean="none: Mathlib has neither Boolean circuits nor space classes"}
$\mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2$.
:::

Borodin found this connection [@borodin1977]. The first inclusion evaluates a circuit without storing all values. The third one squares a matrix.

::: proof
*$\mathrm{NC}^1 \subseteq \mathrm{L}$.* Let the circuits $C_n$ have depth at most $d = O(\log n)$. A machine evaluates $C_n$ depth first from the output. To store the numbers of all gates on the way to the present node would need $O(\log n)$ cells for each level, together $O(\log^2 n)$. Instead it stores for each level one bit that says if the way goes to the first or to the second node. If it goes to the second one, then the machine also stores the value of the first one, which is known by then. These are $O(\log n)$ cells.

To find the present node, the machine starts at the output and follows the stored directions. It keeps only one gate number at a time. Whenever it needs a letter of the code of $C_n$, it computes the code again from the start and throws the other letters away, as in @prop:spcx-log-composition. When the value of a node is known, the machine goes back by one level. If the way went to the first node, it stores the value and turns to the second node. If the way went to the second node, it now knows both values and computes the value of the gate.

*$\mathrm{NL} \subseteq \mathrm{AC}^1$.* Let a nondeterministic machine $N$ decide $A$ in space $O(\log n)$. As in the proof of @thm:spcx-path-nl-complete, $N$ has one accepting configuration, and its configurations on words of length $n$ are words of one length $m = O(\log n)$. So there are $V = 2^m$ possible configurations, and this number is polynomial in $n$. A configuration contains the position of the input head. So for two configurations $u, v$ the statement "$v$ follows from $u$ in one step" depends on at most one letter of $x$. Let $M_0[u, v]$ be $1$ if $u = v$, and otherwise the value of this statement. It is one of $0$, $1$, $x_i$ and $\neg x_i$. For $j = 0, \dots, m - 1$ let
$$ M_{j+1}[u, v] = \bigvee_w \bigl( M_j[u, w] \wedge M_j[w, v] \bigr) . $$ {#eq:ckts-squaring}
By induction on $j$, $M_j[u, v] = 1$ exactly if there is a path from $u$ to $v$ with at most $2^j$ steps. A shortest path has fewer than $V = 2^m$ steps. So $N$ accepts $x$ exactly if $M_m[u_0, u_1] = 1$ for the start configuration $u_0$ and the accepting configuration $u_1$.

Each of the $m$ squarings has depth $2$, and the negations of the inputs add $1$. So the depth is $2m + 1 = O(\log n)$, and the size is polynomial. The number of a gate is an explicit expression in $j$, $u$, $v$ and $w$, and one step of $N$ is easy to test. So the family is log-space uniform. The other inclusions are known.
:::

::: example ex:ckts-squaring (Paths between eight vertices)
Let a graph with $8$ vertices be given by its table, with ones on the diagonal. Three squarings give all paths with at most $8$ steps. If the edges are only $1 \to 2 \to \dots \to 8$, then the vertex $1$ reaches the vertices up to $2$, $3$, $5$ and $8$ after $0$, $1$, $2$ and $3$ squarings (@fig:ckts-squaring).

With two inputs for each gate, one entry of a product needs $8$ gates $\wedge$ and $7$ gates $\vee$ in a tree. So one squaring has $64 \cdot 15 = 960$ gates in depth $1 + 3 = 4$. The whole circuit has $2880$ gates and depth $12$.
:::

::: figure fig:ckts-squaring {fig=d14-ckts-squaring width=0.95}
The four tables $M_0, M_1, M_2, M_3$ for the path with eight vertices. A filled square in row $u$ and column $v$ means that $v$ can be reached from $u$ in at most $1$, $2$, $4$ or $8$ steps.
:::

## Problems that resist

::: proposition prop:ckts-p-complete (P-complete sets and NC) {lean="none: Mathlib has no Boolean circuits"}
If one P-complete set is in $\mathrm{NC}$, then $\mathrm{P} = \mathrm{NC}$.
:::

::: proof
Let $B$ be P-complete and $B \in \mathrm{NC}$. Each $A \in \mathrm{P}$ has $A \leq_{\ell} B$, and $\mathrm{NC}$ is closed under log-space reductions (@exr:ckts-nc-closed). So $A \in \mathrm{NC}$.
:::

So a proof that a problem is P-complete is a sign that parallel processors do not help much. The circuit value problem is the first example: we know no way to evaluate a circuit that is much faster than layer by layer. On 25 December 2026 it was not known if $\mathrm{P} = \mathrm{NC}$. It was not even known if $\mathrm{NC}^1 = \mathrm{NP}$.

::: check chk:ckts-depth
1. In the evaluation of a circuit of depth $d$ in the proof of @thm:ckts-nl-nc, how many bits does the machine store at most for the way?
2. Which entries $M_1[u, v]$ change in @ex:ckts-squaring if we remove the edge $4 \to 5$?
3. Why do the levels of a circuit in $\mathrm{NC}$ not bound the time of a machine with one processor?
:::
