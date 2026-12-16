---
title: Solutions
---

## Check yourself

::: answer chk:npc-problems
1. The rows are 010, 101 and 010, so the code is 010101010.
2. The list needs about $2m \lceil \log_2 (n + 1) \rceil$ bits, and the matrix $n^2$. The list is shorter when $m$ is less than about $n^2 / (2 \log_2 n)$, that is, for sparse graphs.
3. Yes. The table takes $O(nt) = O(n^3)$ steps, and the input has at least $n$ bits.
:::

::: answer chk:npc-turing
1. Both are palindromes, so the machine accepts. On 010 it takes $(3 + 1)(3 + 2)/2 = 10$ steps, and on 0110 it takes 15 steps.
2. In the state $s$ the machine accepts on $\sqcup$, rejects on 1, and erases a 0. It runs right to the end, checks that the last symbol is 1, erases it, and runs back. A 0 after a 1 is never erased, so the machine also rejects strings such as 0101. It takes $O(n^2)$ steps, as for palindromes.
3. Yes. Depth-first search from $s$ (@alg:gra-dfs-times) decides it in $O(n + m)$ steps.
:::

::: answer chk:npc-np
1. The order 0, 1, 2, 3, 4, 5: the edges 01, 12, 23, 34, 45 and 50 are all in the graph.
2. A list of $k$ vertices, pairwise not adjacent. It has $O(k \log n)$ bits. The verifier is @alg:npc-verify-clique with the test of adjacency reversed.
3. With $a_1, \dots, a_6 = 3, 34, 4, 12, 5, 2$, the sets $\{3, 5\}$ (with $4 + 5 = 9$) and $\{1, 3, 6\}$ (with $3 + 4 + 2 = 9$).
:::

::: answer chk:npc-reductions
1. The complement of $K_4$ has no edges, so the reduction gives (four isolated vertices, 2). It has no clique of 2 vertices, and the answer is no. This is right, since any two vertices of $K_4$ are adjacent.
2. $10 - 4 = 6$, by @prop:npc-cover-independent.
3. For one vertex, $G$ has a Hamiltonian path, but $G^+$ has two vertices and no cycle at all. The map would send a yes instance to a no instance.
:::

::: answer chk:npc-complete
1. $C \in \mathrm{NP}$, by @prop:npc-p-closed. It says nothing about how hard $C$ is. To show that $C$ is hard, a known hard problem must reduce to $C$.
2. The calls for the vertices 3, 4 and 5 answer no. For $k = 2$ the calls for 0, 1, 2 and 3 answer yes, the calls for 4 and 5 answer no, and the algorithm returns the edge 45.
3. Find the largest $k$ with $D(G, k)$ true by binary search, with $O(\log n)$ calls. Then run @alg:npc-search-clique for that $k$. Its first call can be skipped, so it makes $n$ more calls.
:::

::: answer chk:npc-conp
1. All the numbers are even and 5 is odd, so no subset sums to 5. This proves the no answer for this instance only. A problem is in coNP when every no instance has a certificate that one verifier checks, and parity does not give that.
2. If $L \in \mathrm{coNP}$, then $\overline L \in \mathrm{NP}$, so $\overline L \le_p \text{CLIQUE}$ since CLIQUE is NP-complete. If $\overline L \le_p \text{CLIQUE}$, then $\overline L \in \mathrm{NP}$ by @prop:npc-p-closed, so $L \in \mathrm{coNP}$.
3. It is in coNP, as the complement of CLIQUE. It is in NP only if $\mathrm{NP} = \mathrm{coNP}$, and in P only if $\mathrm{P} = \mathrm{NP}$, once CLIQUE is known to be NP-complete. Neither is known.
:::

## Exercises

::: solution exr:npc-encode-graph
The rows of the matrix are 0101, 1010, 0101 and 1010, so the code is 0101101001011010, with 16 bits. For the list, write $n = 4$ as 100 and each vertex in 2 bits: 00 01, 01 10, 10 11, 11 00. With a fixed rule for the widths, this is $3 + 16 = 19$ bits. A string of length 3 is the matrix code of no graph, since 3 is not a square, and 0100 is not either, since the matrix is not symmetric. In the list, a vertex number at least $n$ codes nothing.
:::

::: solution exr:npc-certificates-hand
For CLIQUE with $k = 2$, any edge is a certificate, such as $\{0, 1\}$. The verifier tests that the two vertices differ and are adjacent. The complement $\overline G$ has the edges 02, 03, 04, 13, 15, 24, 25 and 35, and 0, 3, 1, 5, 2, 4 is a Hamiltonian cycle. The verifier tests that each vertex occurs once and that the pairs 03, 31, 15, 52, 24 and 40 are edges. For SUBSET-SUM, $7 + 11 + 13 + 19 = 50$: the verifier adds the four numbers. For COMPOSITE, the divisor 13, since $221 = 13 \cdot 17$: the verifier divides.
:::

::: solution exr:npc-reduce-hand
The complement of the path has the edges 13, 14, 15, 24, 25 and 35. The vertices 1, 3, 5 form a clique of $\overline G$, and in the path no two of them are adjacent, so they form an independent set of 3 vertices.
:::

::: solution exr:npc-unary-subset-sum
Let $N$ be the length of the input. Then $n \le N$ and $t \le N$. The table of Chapter 8 takes $O(nt) = O(N^2)$ steps, so UNARY-SUBSET-SUM is in P. This does not help with binary inputs. Converting $t$ from binary to unary makes the input exponentially longer, so the two encodings are not polynomially related, and @prop:npc-encodings does not apply.
:::

::: solution exr:npc-divisor-search
A certificate is the divisor $d$, and the verifier checks $2 \le d \le y$ and divides $x$ by $d$, in time polynomial in the number of bits. For the factorization, find the least $y$ with $(x, y) \in \text{DIVISOR}$ by binary search on $[2, x]$, with $O(\log x)$ calls. This $y$ is the least divisor of $x$ above 1, so it is a prime $p$. Record $p$, replace $x$ by $x / p$, and repeat until $x = 1$. There are at most $\log_2 x$ prime factors, so the calls number $O((\log x)^2)$.
:::

::: solution exr:npc-preorder
The identity is computed in polynomial time and $x \in A \iff x \in A$. For the second part, fix $y_1 \in B$ and $y_0 \notin B$. Let $f(x) = y_1$ if $x \in A$ and $f(x) = y_0$ otherwise. A machine decides $x \in A$ in polynomial time and then writes a fixed string, so $f$ is a reduction. If $B = \emptyset$, then $f(x) \in B$ never holds, so only $A = \emptyset$ reduces to $B$. In the same way only $\{0, 1\}^*$ reduces to $\{0, 1\}^*$.
:::

::: solution exr:npc-union-intersection
Let $(V_A, p_A)$ and $(V_B, p_B)$ be verifiers. For $A \cup B$, a certificate is a bit $b$ and a string $y$. The verifier runs $V_A(x, y)$ if $b = 0$ and $V_B(x, y)$ if $b = 1$, with the bound $1 + p_A + p_B$. For $A \cap B$, a certificate is a pair $(y_1, y_2)$, written with the length of $y_1$ first. The verifier accepts if $V_A(x, y_1) = 1$ and $V_B(x, y_2) = 1$. Both run in polynomial time, and both are right by the definitions. For P, run the two machines one after the other and combine the answers with "or" or "and".
:::

::: solution exr:npc-search-ham
If $D(G)$ is false, stop. Otherwise set $H = G$, and for each edge $e$ in turn, set $H = H - e$ if $D(H - e)$ is true. This makes $m + 1$ calls. The invariant is that $H$ has a Hamiltonian cycle. At the end let $C$ be one. Let $e$ be an edge of the final $H$. At its trial, $D(H_e - e)$ was false, so every Hamiltonian cycle of $H_e$ uses $e$. The final $H$ is a subgraph of $H_e$, so $C$ is a Hamiltonian cycle of $H_e$, and $e \in C$. So every edge of $H$ is in $C$, and $H = C$.
:::

::: solution exr:npc-one-tape
The one-tape machine uses the alphabet $(\Gamma \times \{0, 1\})^k$: a cell holds the $k$ symbols of the $k$ tapes in one place, each with a bit that marks the head of that tape. First it rewrites the input in this form, in $O(n^2)$ steps, which is $O(t(n)^2)$. To simulate one step it sweeps from the left end to the right end of the used part and records the $k$ symbols under the marks in its state. Then it knows the move of the $k$-tape machine. It sweeps back, writes the new symbols and moves each mark by one cell. The $k$-tape machine visits at most $t(n)$ cells on each tape, so the used part has $O(t(n))$ cells, and each simulated step costs $O(t(n))$ steps. The total is $O(t(n)^2)$.
:::

::: solution exr:npc-space
The search keeps one certificate $y$ at a time, with at most $p(n)$ cells, and a counter that steps $y$ through all strings in order. A run of $V(x, y)$ takes $q(n)$ steps and visits at most $q(n)$ cells. After the run, its cells are cleared and used again. So the space is $O(p(n) + q(n))$. Time cannot be used again: each of the $2^{p(n)}$ runs needs its own steps.
:::

::: solution exr:npc-p-np-conp
Let $\mathrm{P} = \mathrm{NP}$. If $L \in \mathrm{NP}$, then $L \in \mathrm{P}$, so $\overline L \in \mathrm{P} \subseteq \mathrm{NP}$ and $L \in \mathrm{coNP}$. If $L \in \mathrm{coNP}$, then $\overline L \in \mathrm{NP} = \mathrm{P}$, so $L \in \mathrm{P} \subseteq \mathrm{NP}$. For the second part, let $B$ be NP-complete and in coNP. For $A \in \mathrm{NP}$, a reduction from $A$ to $B$ is also one from $\overline A$ to $\overline B$, and $\overline B \in \mathrm{NP}$. By @prop:npc-p-closed $\overline A \in \mathrm{NP}$, so $A \in \mathrm{coNP}$. Thus $\mathrm{NP} \subseteq \mathrm{coNP}$. Then $L \in \mathrm{coNP}$ gives $\overline L \in \mathrm{NP} \subseteq \mathrm{coNP}$, so $L \in \mathrm{NP}$.
:::

::: solution exr:npc-halting
Let $A \in \mathrm{NP}$ with the verifier $V$ and the bound $p$. For $x$, let $M_x$ be the machine that writes each string $y$ of length at most $p(|x|)$ in turn, runs $V(x, y)$, and halts if the result is 1. If no $y$ works, it enters a state that moves right forever. Let $f(x) = (M_x, \varepsilon)$. The table of $M_x$ is a fixed table with the string $x$ built in, so $f$ is computed in time polynomial in $|x|$. Now $x \in A$ if and only if some $y$ works, if and only if $M_x$ halts. HALT is not in NP, since it is not decidable at all [@turing1937].
:::

::: solution exr:npc-edmonds-paper
Edmonds calls an algorithm good if its difficulty grows only algebraically with the size of the graph, and contrasts this with the obvious finite search, whose difficulty grows exponentially. He then gives a good algorithm for a largest matching. "Algebraically" means bounded by a polynomial, so the good algorithms are those that place a problem in P. The Tutte-Berge formula says that the largest matching has $\min_U \frac12 (n + |U| - o(G - U))$ edges, where $o(G - U)$ is the number of components of $G - U$ with an odd number of vertices. A yes certificate for $k$ is a matching of $k$ edges. A no certificate is a set $U$ with $\frac12 (n + |U| - o(G - U)) < k$, which a search of the components checks in polynomial time. So the problem is in $\mathrm{NP} \cap \mathrm{coNP}$.
:::

::: solution exr:npc-hartmanis-paper
Hartmanis and Stearns count the steps of a multitape machine that prints an infinite sequence of bits. A sequence is in the class $S_T$ if the $n$-th bit is printed within $T(n)$ steps. Their hierarchy theorem says, roughly, that if $U$ is computable within its own bound and the lower limit of $T(n)^2 / U(n)$ is 0, then $S_U$ contains a sequence that is not in $S_T$. The proof diagonalizes over all machines that stay within $T$. The same argument works for decision problems. Take $T(n) = 2^n$ and $U(n) = 2^{3n}$. Every problem in P is decided within $2^n$ steps for large $n$, and some problem decided within $2^{3n}$ steps is not decided within $2^n$ steps. That problem is in EXP and not in P.
:::

::: solution exr:npc-ladner-paper
Let $B$ be NP-complete and $\mathrm{P} \ne \mathrm{NP}$. Ladner's set is $A = \{x \in B : f(|x|) \text{ is even}\}$, where $f$ is a slowly growing function that a machine computes in time polynomial in $n$. While $f(n) = 2i$, $A$ agrees with $B$ on the inputs of length $n$. The stage ends once a search has found an input on which the $i$-th polynomial-time machine and $A$ disagree. Such an input exists, since otherwise $A$ would differ from $B$ on finitely many inputs only, and $B$ would be in P. While $f(n) = 2i + 1$, $A$ is empty on those lengths. The stage ends once the $i$-th reduction has been seen to fail on some input. Such an input exists. Otherwise the stage never ends, $A$ is empty on all larger lengths and so in P, and the reduction puts $B$ in P. Every machine and every reduction fails, so $A \notin \mathrm{P}$ and $A$ is not NP-complete. Membership in $A$ needs a certificate for $B$ and the value of $f(|x|)$, which is computed in polynomial time, so $A \in \mathrm{NP}$.
:::

::: solution exr:npc-fortnow-paper
Fortnow describes a world with $\mathrm{P} = \mathrm{NP}$ and fast algorithms: optimal schedules and designs would be easy to find, and learning from data would become much easier. Public-key cryptography would be impossible. He discusses four approaches to $\mathrm{P} \ne \mathrm{NP}$. Diagonalization meets the barrier of Baker, Gill and Solovay, since its proofs hold relative to any oracle. Lower bounds for Boolean circuits gave strong results for restricted circuits, and then met the barrier of natural proofs of Razborov and Rudich. Proof complexity gives lower bounds for the lengths of proofs in restricted systems only. The geometric approach of Mulmuley and Sohoni uses algebraic geometry and representation theory, and is still far from the goal.
:::

::: solution exr:npc-adder-compute
The machine keeps the carry in its state. In the state $c_0$ or $c_1$ it reads the column, writes the bit of the sum, and moves right. At the first blank it writes a last 1 if there is a carry, and halts. The Go function `Adder` builds it.

```go file=examples/D12/np/turing.go region=turing-adder
d := map[Key]Action{}
sum := map[byte]int{'a': 0, 'b': 1, 'c': 1, 'd': 2}
carry := []string{"c0", "c1"} // the state holds the carry
for c := 0; c <= 1; c++ {
    for sym, s := range sum {
        t := s + c
        d[Key{carry[c], sym}] = Action{carry[t/2], byte('0' + t%2), 1}
    }
}
d[Key{"c0", '_'}] = Action{"done", '_', 1}
d[Key{"c1", '_'}] = Action{"done", '1', 1}
return TM{Start: "c0", Accept: "done", Reject: "no", Delta: d}
```

The test runs it on all pairs of numbers of $n$ bits, for $n \le 7$, and finds $n + 1$ steps for every pair. A one-tape machine that gets $x + y$ in the usual form has the two numbers far apart. A direct machine fetches one bit of $y$, carries it to the matching place of $x$, adds it and comes back, so each bit costs $O(n)$ steps and the whole sum $O(n^2)$ steps. The encoding in columns does this work before the input reaches the machine.
:::
