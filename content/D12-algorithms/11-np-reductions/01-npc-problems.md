---
title: Problems and encodings
---

## Decision problems

An algorithm for shortest paths returns a path, and an algorithm for maximum flows returns a flow. To compare the difficulty of problems, it is simpler to ask questions with the answer yes or no. "Does the graph $G$ have a clique of $k$ vertices?" is such a question. Its input is the pair $(G, k)$, and the answer depends on the pair.

An algorithm sees its input as a string of bits. Let $\{0, 1\}^*$ be the set of all finite strings of bits, with the empty string $\varepsilon$. For a string $x$, write $|x|$ for its length.

::: definition def:npc-decision-problem (Decision problem)
A **decision problem** is a set $L \subseteq \{0, 1\}^*$. A string $x$ is a yes instance of $L$ if $x \in L$, and a no instance otherwise. An algorithm decides $L$ if it stops on every input $x$ and outputs 1 when $x \in L$ and 0 when $x \notin L$.
:::

::: lean def:npc-decision-problem
:::

A set of strings is also called a language. The problems of this chapter have names in capitals. Here are the first four.

- CLIQUE: the pairs $(G, k)$ such that the graph $G$ has a clique of $k$ vertices.
- INDEPENDENT-SET: the pairs $(G, k)$ such that $G$ has an independent set of $k$ vertices.
- HAM-CYCLE: the graphs that have a Hamiltonian cycle.
- SUBSET-SUM: the lists $(a_1, \dots, a_n, t)$ of natural numbers such that $\sum_{i \in S} a_i = t$ for some $S \subseteq \{1, \dots, n\}$.

Each problem asks if some object exists: a clique, a cycle, a subset. The decision form loses little. An optimization problem asks for the largest $k$ such that $G$ has a clique of $k$ vertices. An algorithm for the decision problem answers it with at most $n$ questions, for $k = n, n - 1, \dots$, or with about $\log_2 n$ questions by binary search. In @sec:npc-complete the clique itself also comes from a few questions.

## Encodings

A graph is not a string of bits. It must be written as one first.

::: definition def:npc-encoding (Encoding)
An **encoding** of a set $I$ of instances is a one-to-one map $e: I \to \{0, 1\}^*$. The size of an instance $i$ under $e$ is $|e(i)|$. The problem of $I$ under $e$ is the set of the strings $e(i)$ for the yes instances $i$.
:::

::: lean def:npc-encoding
:::

A graph with the vertices $0, \dots, n - 1$ has several natural encodings. The adjacency matrix gives $n^2$ bits, written row after row. A list of edges writes $n$ and then each edge as a pair of numbers in binary, with $O((m + 1) \log (n + 1))$ bits for $m$ edges. A string that is not the code of any instance must also get an answer. By convention such strings are no instances, and an algorithm detects them by a check of the form.

The size of a number matters more. The number $t$ takes $\lfloor \log_2 t \rfloor + 1$ bits in binary, for $t \ge 1$, and $t$ symbols in unary, the string $1^t$. In Chapter 8 the table for subset sum takes $O(nt)$ steps (@def:dyp-pseudo-polynomial). For an input in unary this is polynomial in the size, since the size is at least $n + t$. For an input in binary the size is about $n \log_2 t$. Then $t$ can be $2^{\sqrt N}$ for an input of size $N$, and the table takes exponential time. A step count must state the encoding of the input.

## Polynomially related encodings

Two encodings are interchangeable if each code can be converted into the other fast.

::: definition def:npc-related (Polynomially related encodings)
Two encodings $e$ and $e'$ of $I$ are polynomially related if there are algorithms that compute $e'(i)$ from $e(i)$ and $e(i)$ from $e'(i)$ in time polynomial in the length of their input.
:::

::: lean def:npc-related
:::

The adjacency matrix and the list of edges are polynomially related. From the matrix, a loop over the $n^2$ entries writes the list. From the list, a loop over the edges fills the matrix, in $O(n^2 + m \log n)$ steps. Binary and unary are not polynomially related, since the unary code of $t$ has length $t$, exponential in the length of the binary code.

::: proposition prop:npc-encodings (Encodings do not change polynomial time) {lean="none: the proof composes two machines, and Mathlib has no composition of machines with several stacks"}
Let $e$ and $e'$ be polynomially related encodings of $I$. If an algorithm decides the problem under $e'$ in polynomial time, then an algorithm decides it under $e$ in polynomial time.
:::

::: proof
Let $C$ convert $e(i)$ into $e'(i)$ in at most $p(|e(i)|)$ steps, and let $A$ decide the problem under $e'$ in at most $q(|e'(i)|)$ steps, with polynomials $p$ and $q$ with nonnegative coefficients. Run $C$ and then $A$ on its output, and let $n = |e(i)|$. Each step of $C$ writes at most one word of $O(\log n)$ bits, so its output has at most $r(n)$ bits for a polynomial $r$. So the time is at most $p(n) + q(r(n))$, a polynomial in $n$. The answer is right, since $A$ answers for $e'(i)$, the code of the same instance.
:::

So the class of problems with polynomial-time algorithms does not depend on the encoding, as long as the encodings are polynomially related. All the encodings of this chapter are of this kind, with numbers in binary. The rest of the chapter writes $G$ for the code of a graph $G$, and $(G, k)$ for the code of a pair.

::: check chk:npc-problems
1. Write the adjacency matrix code of the path with the vertices 0, 1, 2 and the edges 01 and 12.
2. A graph has $n$ vertices and $m$ edges. For which values of $m$ is the list of edges shorter than the matrix?
3. Is the table for subset sum a polynomial algorithm for inputs in which every $a_i$ and $t$ is at most $n^2$?
:::
