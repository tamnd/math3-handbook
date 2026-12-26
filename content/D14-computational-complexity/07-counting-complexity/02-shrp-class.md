---
title: Counting certificates
---

A set in $\mathrm{NP}$ asks if there is a certificate. Now we ask for the number of certificates. We measure it with a polynomial and a set in $\mathrm{P}$, so all certificates for $x$ have one length.

::: definition def:shrp-class (The class #P) {lean="none: Mathlib has no class of counting functions"}
The [[sharp-p-class|**class #P**]] is the set of all functions $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$ for which there are a polynomial $q$ and a set $B \in \mathrm{P}$ such that for all $x$
$$ f(x) = \# \{ y \in \{0, 1\}^{q(|x|)} : \langle x, y \rangle \in B \} . $$
We write $\mathrm{\#P}$ in formulas.
:::

So $0 \leq f(x) \leq 2^{q(|x|)}$, and $f(x)$ has at most $q(|x|) + 1$ binary digits. If the certificates have different lengths up to $p(|x|)$, write $y \, 1 \, 0^{p(|x|) - |y|}$ in the place of $y$. The number does not change.

The old classes are questions about functions in $\mathrm{\#P}$. A set $A$ is in $\mathrm{NP}$ if and only if $A = \{x : f(x) \geq 1\}$ for some $f \in \mathrm{\#P}$. It is in $\mathrm{PP}$ (@def:bppr-classes) if and only if $A = \{x : f(x) > 2^{q(|x|) - 1}\}$ for some $f$ with the polynomial $q$, since the coins of a machine are a word $y$. So $\mathrm{PP}$ knows if a count is more than half of all, and $\mathrm{\#P}$ asks for all its digits.

::: example ex:shrp-members (Functions in #P)
1. For a formula $\varphi$ let $\mathrm{\#SAT}(\varphi)$ be the number of its satisfying assignments. An assignment is a word with a bit for each variable, filled up with zeros. We write $\mathrm{\#3SAT}$ if $\varphi$ is a 3-CNF (@def:ckl-three-sat).
2. The permanent of a matrix with entries $0$ and $1$ is in $\mathrm{\#P}$: a certificate is a list $\sigma(1), \dots, \sigma(n)$, and we check that it is a permutation with $m_{i \sigma(i)} = 1$ for all $i$.
3. Each function $f \geq 0$ that a machine computes in polynomial time is in $\mathrm{\#P}$ (@exr:shrp-fp).
4. The number of spanning trees of a graph is in $\mathrm{\#P}$. A determinant computes it in polynomial time (@thm:gmx-matrix-tree).
:::

A word that is not the code of a formula, a matrix or a graph gets the value $0$.

## Reductions between functions

::: definition def:shrp-reductions (Parsimonious reduction, #P-complete) {lean="none: Mathlib has no reductions in polynomial time between functions"}
Let $f, g \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$.

1. A [[parsimonious-reduction|**parsimonious reduction**]] from $f$ to $g$ is a function $h$ that is computable in polynomial time and has $f(x) = g(h(x))$ for all $x$.
2. A machine *with an oracle for* $g$ writes a word $z$ on its query tape, and in one step it gets $g(z)$ in binary. The class of the sets that such machines decide in polynomial time is $\mathrm{P}^g$. We put $\mathrm{P}^{\mathrm{\#P}} = \bigcup_{g \in \mathrm{\#P}} \mathrm{P}^g$.
3. A function $g$ is *#P-hard* if a machine with an oracle for $g$ computes each $f \in \mathrm{\#P}$ in polynomial time. It is [[sharp-p-complete|**#P-complete**]] if also $g \in \mathrm{\#P}$.
:::

For $g \in \mathrm{\#P}$ this oracle can be replaced by an oracle for a set: the set of the $\langle z, 1^i \rangle$ such that the binary digit number $i$ of $g(z)$ is $1$. A machine asks for the digits one after the other. So the notation agrees with @def:phie-relativized. Hardness is defined for functions with integer values too, with a letter for the sign.

A parsimonious reduction asks one question and hands on its answer. Part 3 permits many questions and computations with the answers. Parsimonious reductions give more: $f(x) > 0$ if and only if $g(h(x)) > 0$, so $h$ is also a reduction between the sets of the $x$ with $f(x) > 0$ and with $g(x) > 0$ (@def:npc-reduction).

::: theorem thm:shrp-sharp-sat (Counting satisfying assignments) {lean="none: rests on the reduction from machines to formulas, which Mathlib does not have"}
For each $f \in \mathrm{\#P}$ there is a parsimonious reduction from $f$ to $\mathrm{\#3SAT}$. Its formulas are conjunctions of clauses with exactly three literals on three different variables. So $\mathrm{\#3SAT}$ and $\mathrm{\#SAT}$ are #P-complete.
:::

The proof of the Cook-Levin theorem in @sec:npcr-short already keeps the count. We only have to check that a machine has one accepting path for each certificate.

::: proof
Let $f$ belong to the polynomial $q$ and the set $B \in \mathrm{P}$. Let the machine $N$ do the following for an input $x$. It computes $1^{q(|x|)}$, guesses a word $y$ of this length letter by letter, writes $\langle x, y \rangle$, and decides without further guesses if this word is in $B$. A path of $N$ is determined by the letters that it guesses, because in all other steps both choices of $N$ do the same (@def:tihi-ntime). So $N$ has exactly $f(x)$ accepting paths on $x$.

$N$ runs in polynomial time. Choose a polynomial $T(n) = n^k + k$ that is a bound for the time, up to a constant factor. It is time-constructible. By @thm:npcr-short-cook-levin we can compute in polynomial time a formula $\varphi_x$ with clauses of at most three literals whose satisfying assignments correspond one to one to the accepting paths of $N$ on $x$. @rem:npcr-three-sat fills up the short clauses to three literals on different variables, and the number of satisfying assignments stays the same. So $f(x) = \mathrm{\#3SAT}(\varphi_x)$.

$\mathrm{\#3SAT}$ and $\mathrm{\#SAT}$ are in $\mathrm{\#P}$ by @ex:shrp-members. The value of $\mathrm{\#SAT}$ on $\varphi_x$ is the same number, so both functions are #P-complete.
:::

The seven clauses that fix the new variables in @rem:npcr-three-sat matter here. New variables with a free value would multiply the count by a power of $2$ that depends on the formula.

::: pitfall pit:shrp-count-lost (Reductions that lose the count)
A reduction between two sets in $\mathrm{NP}$ says nothing about the numbers of certificates. The usual reduction from $\mathrm{3SAT}$ to the independent sets of a graph (@prop:ckl-independent-set) takes a vertex for each literal in each clause. A satisfying assignment that makes several literals of a clause true gives several independent sets. @exr:shrp-independent-sets counts independent sets with another construction.
:::

## Easy to decide and hard to count

A search decides in polynomial time if a directed graph has a cycle. Here a cycle has no vertex twice, and we allow no loops. To count the cycles is another matter.

::: proposition prop:shrp-cycles (Counting cycles) {lean="none: the hypothesis speaks about machines in polynomial time"}
If a machine computes the number of cycles of each directed graph in polynomial time, then $\mathrm{P} = \mathrm{NP}$.
:::

The idea is to let long cycles count more. Replace each arc by a path that has a choice of two ways at many places. Then a cycle with $k$ arcs becomes many cycles, and one cycle through all vertices outweighs all shorter cycles together.

::: proof
We decide with such a machine if a directed graph $G$ with $n \geq 2$ vertices and without loops has a Hamiltonian cycle. This problem is NP-complete (@thm:ckl-hamiltonian).

Let $L = n \lceil \log n \rceil$, so $2^L \geq n^n$. A *diamond* from $u$ to $v$ has two new vertices $a$ and $b$ and the arcs $u \to a \to v$ and $u \to b \to v$. Replace each arc of $G$ by a chain of $L$ diamonds, with new vertices between them. The new graph $G'$ is computed in polynomial time. A cycle of $G'$ cannot stay inside a chain, so it goes through whole chains and corresponds to a cycle of $G$. A cycle with $k$ arcs in $G$ gives $2^{Lk}$ cycles in $G'$, one for each choice of a way in the $Lk$ diamonds.

If $G$ has a Hamiltonian cycle, then $G'$ has at least $2^{Ln}$ cycles. If not, then all cycles of $G$ have at most $n - 1$ arcs. A cycle is determined by the list of its vertices from a fixed start, so there are at most $n + n^2 + \dots + n^{n-1} < n^n$ cycles. So the number of cycles of $G'$ is less than
$$ n^n \cdot 2^{L(n-1)} \leq 2^L \cdot 2^{L(n-1)} = 2^{Ln} . $$
The number of cycles of $G'$ decides the question.
:::

::: example ex:shrp-cycles (Three vertices)
Let $G$ have three vertices and all six arcs. It has three cycles with two arcs and two cycles with three. Here $L = 3 \cdot 2 = 6$. So $G'$ has $3 \cdot 2^{12} + 2 \cdot 2^{18} = 536\,576$ cycles, more than $2^{18} = 262\,144$. If we remove the arcs from $1$ to $2$ and from $2$ to $1$, only two cycles with two arcs remain. Then $G'$ has $2 \cdot 2^{12} = 8192$ cycles.
:::

Such a gap between deciding and counting is common. A perfect matching is found in polynomial time, and @sec:shrp-zero-one shows that the number of perfect matchings is #P-complete. For formulas with two literals in each clause, $\mathrm{SAT}$ is in $\mathrm{P}$ (@prop:ckl-two-sat) and $\mathrm{\#SAT}$ is #P-complete (@exr:shrp-two-sat).

::: check chk:shrp-class
1. Let $f \in \mathrm{\#P}$ and $f(x) \geq 1$ for all $x$. Why does the set $B$ of $f$ not give at once a set for the function $f - 1$?
2. How many satisfying assignments has $x_1 \vee x_2$, and how many has $(x_1 \vee x_2 \vee z)$ with a new variable $z$? Why does the second formula not help in the proof of @thm:shrp-sharp-sat?
3. In the proof of @prop:shrp-cycles take $L = 1$ and $n = 4$. Give a graph without a Hamiltonian cycle for which $G'$ has at least $2^4$ cycles.
:::
