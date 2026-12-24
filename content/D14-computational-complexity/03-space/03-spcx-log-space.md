---
title: Logarithmic space
---

To compare problems inside $\mathrm{P}$, the reductions of D12 are too strong. A machine with polynomial time could solve each problem in $\mathrm{P}$ itself and give a fixed answer. So here the reductions get less: logarithmic space.

::: definition def:spcx-log-reduction (Log-space reduction) {lean="none: Mathlib has no space classes"}
A function $f \colon \{0, 1\}^* \to \{0, 1\}^*$ is *computable in logarithmic space* if a deterministic machine with an output tape computes it in space $O(\log n)$. A set $A$ *reduces to* $B$ *in logarithmic space*, written $A \le_{\ell} B$, if there is such an $f$ with
$$ x \in A \iff f(x) \in B \qquad \text{for all } x . $$
The function $f$ is a [[log-space-reduction|**log-space reduction**]]. A set $B$ is *NL-complete* if $B \in \mathrm{NL}$ and $A \le_{\ell} B$ for each $A \in \mathrm{NL}$.
:::

By @lem:spcx-configurations the machine for $f$ halts after a polynomial number of steps. So $|f(x)|$ is at most a polynomial in $|x|$, and $A \le_{\ell} B$ implies $A \le_p B$.

## Composition

For polynomial time, we compose two reductions in the simple way: write $f(x)$ on a tape, then compute $g(f(x))$. In logarithmic space this fails, because $f(x)$ can be longer than the memory.

::: proposition prop:spcx-log-composition (Composition in logarithmic space) {lean="none: Mathlib has no space classes"}
Let $f$ and $g$ be computable in logarithmic space. Then so is $x \mapsto g(f(x))$. So the relation $\le_{\ell}$ is transitive. If $A \le_{\ell} B$ and $B \in \mathrm{L}$, then $A \in \mathrm{L}$, and the same is true with $\mathrm{NL}$ in place of $\mathrm{L}$.
:::

::: proof
Let $F$ compute $f$ and let $G$ compute $g$. A new machine $H$ has the input $x$ and simulates $G$ on the input $f(x)$, which it never writes down.

*The tapes.* $H$ has the work tapes of $F$ and of $G$, and two counters. The first counter holds the position $i$ of the input head of $G$ on the word $f(x)$, in binary. The second one counts the letters that $F$ gives.

*One step of $G$.* $H$ needs the letter at the place $i$ of $f(x)$. If $i = 0$, it is a blank. If $i \geq 1$, then $H$ erases the tapes of $F$ and runs $F$ on $x$ from the start. It does not write the letters of the output, but it counts them. When the letter with the number $i$ comes, $H$ keeps it in its state and stops $F$. If $F$ halts before, then $i = |f(x)| + 1$, and the letter is a blank. In this case a move of $G$ to the right has no effect. Now $H$ does the step of $G$ and changes $i$ by at most $1$.

*The count.* $F$ needs $O(\log n)$ cells. We have $|f(x)| \leq p(n)$ for a polynomial $p$, so $G$ needs $O(\log p(n)) = O(\log n)$ cells. The two counters have at most $\ell(p(n) + 1) = O(\log n)$ digits. All of $G$ halts, so $H$ halts.

If $f$ and $g$ are reductions, then so is the composition, and $\le_{\ell}$ is transitive. For the last statement let $G$ be a machine for $B$ in place of $g$. It may be nondeterministic, while $F$ is always deterministic. Each path of $H$ then follows one path of $G$ on $f(x)$.
:::

The machine $H$ computes $f(x)$ again for each step of $G$. This is slow, but the time does not matter here. It is the first example of a trade that occurs in this whole chapter: compute a value again and do not store it.

::: pitfall pit:spcx-output (The output is not a memory)
The cells of the output tape do not count, but the machine cannot use them. It writes from left to right and cannot read what it has written. If it could read its output, a machine with logarithmic space could copy its input and use the copy as a tape with $n$ cells.
:::

## Certificates that are read once

For $\mathrm{NP}$ we have certificates. A set in $\mathrm{NL}$ has them too, but the verifier must read them in a special way.

::: proposition prop:spcx-read-once (Certificates for NL) {lean="none: Mathlib has no space classes"}
Let $A \subseteq \{0, 1\}^*$. The set $A$ is in $\mathrm{NL}$ exactly if there are a polynomial $p$ and a deterministic machine $V$ as follows. $V$ has one more tape, which holds a word $y$ and which $V$ can only read, with a head that never moves to the left. For all $x$ and $y$ with $|y| \leq p(|x|)$, the machine $V$ uses space $O(\log |x|)$ and halts, and
$$ x \in A \iff V \text{ accepts } (x, y) \text{ for some } y \text{ with } |y| \leq p(|x|) . $$
:::

::: proof
Let $N$ decide $A$ in logarithmic space. A path of $N$ has at most $p(n)$ steps, for a polynomial $p$. Let $y$ be the word of its choices. $V$ simulates $N$ and reads one letter of $y$ for each step. If the word ends too early, $V$ rejects.

Conversely let $V$ be given. A nondeterministic machine $N$ simulates $V$. It guesses each letter of $y$ at the moment when $V$ moves its head to it, and it keeps only this letter in its state. It may also guess that the word ends here, and then all later letters are blanks. A counter makes sure that $|y| \leq p(n)$. The machine $V$ never comes back to an old letter, so $N$ need not remember it.
:::

The condition that the head never goes back is necessary. Suppose that $V$ may move the head on $y$ in both directions. Then the certificates give exactly $\mathrm{NP}$. Such a $V$ still runs in polynomial time, so the sets are in $\mathrm{NP}$. Conversely let $N$ decide $A$ in polynomial time. Let $y$ be the list of the configurations of an accepting path, all written with the same length. A machine with a few counters goes to and fro between neighboring configurations and compares them cell by cell. So it checks the list in logarithmic space.

But a fixed number of passes from left to right adds nothing. For two passes, $N$ guesses the configuration $C$ of $V$ at the end of the first pass. Then it guesses the letters of $y$ once and runs both passes on them at the same time, the second one from $C$. At the end it checks that the first pass has arrived at $C$.

## The path problem

Let $G$ be a directed graph with the vertices $1, \dots, m$. We write it as a word by $1^m 0$ and then the $m^2$ entries of its table, where the entry for $(u, v)$ is $1$ if there is an edge from $u$ to $v$. The [[directed-path-problem|**path problem in a directed graph**]] is the set
$$ \mathrm{PATH} = \{ \langle G, s, t \rangle : \text{there is a path from } s \text{ to } t \text{ in } G \} . $$

::: theorem thm:spcx-path-nl-complete (PATH is NL-complete) {lean="none: Mathlib has no space classes"}
The set $\mathrm{PATH}$ is NL-complete.
:::

::: proof
*It is in $\mathrm{NL}$.* If there is a path from $s$ to $t$, then there is one with fewer than $m$ edges. A nondeterministic machine keeps the number of one vertex $v$ and a counter for the steps. It starts with $v = s$. As long as $v \neq t$, it guesses a vertex $w$, checks in the table that there is an edge from $v$ to $w$, puts $w$ in place of $v$, and adds $1$ to the counter. It rejects if there is no such edge or if the counter reaches $m$. It accepts if $v = t$. The numbers have at most $\ell(m)$ digits, and $m \leq n$.

*Every set in $\mathrm{NL}$ reduces to it.* Let $N$ decide $A$ in space $c \, \ell(n)$. We change $N$ so that it has only one accepting configuration: it keeps a mark in each visited cell, and before it accepts, it erases all these cells and brings all heads back to the start. On an input $x$ of length $n$, we write each configuration as a word of one length $L = O(\log n)$, as in the proof of @thm:spcx-space-time. The graph $G_x$ has a vertex for each of the $2^L$ words of length $L$. An edge goes from $C$ to $D$ if $C$ and $D$ are configurations and one step of $N$ on $x$ leads from $C$ to $D$. Let $s$ be the start configuration and let $t$ be the accepting one. Then $N$ accepts $x$ exactly if $G_x$ has a path from $s$ to $t$.

A machine writes $\langle G_x, s, t \rangle$ in logarithmic space. First it marks $L$ cells and writes $2^L$ ones with the help of a counter, and a $0$. Then it goes with two counters of $L$ digits through all pairs $(C, D)$. For each pair it reads the position $i$ of the input head in $C$, finds the letter $x_i$ on the input tape, and compares $D$ with the one or two followers of $C$. It writes $1$ or $0$. At the end it writes $s$ and $t$.
:::

::: example ex:spcx-reduction-size (The size of the graph)
Take the machine $R'$ of @ex:spcx-two-blocks, and inputs with $n = 1000$ letters. The position of the input head is a number up to $1001$ and needs $10$ digits. The counter has at most $10$ digits, and with the blanks $R'$ uses $12$ cells. If a cell with one of three symbols and the place of the head takes $3$ digits, the work tape needs $36$ digits. For the state $3$ digits are enough. So $L \leq 49$, and the graph has $2^{49} \approx 5.6 \cdot 10^{14}$ vertices, nearly all without an edge. The reduction writes this graph with about $50$ cells for each counter.
:::

So $\mathrm{L} = \mathrm{NL}$ exactly if $\mathrm{PATH} \in \mathrm{L}$, by @prop:spcx-log-composition. Savitch's method for the maze is the best known way to solve $\mathrm{PATH}$ in little space, up to constant factors. For undirected graphs logarithmic space is enough. This is a theorem of O. Reingold [@reingold2008], and Chapter 5 comes back to it.

The proofs of this section use machines as boxes. But with an oracle and logarithmic space one must be careful, because a question can be much longer than the memory. We use oracles only with polynomial space or more.

::: check chk:spcx-log-space
1. The machine $G$ makes $10^4$ steps on $f(x)$. How often does the machine $H$ of @prop:spcx-log-composition start $F$?
2. Show that $\mathrm{L}$-machines can compute the table of a graph from a list of its edges.
3. Which part of the proof that $\mathrm{PATH} \in \mathrm{NL}$ goes wrong without the counter for the steps?
:::
