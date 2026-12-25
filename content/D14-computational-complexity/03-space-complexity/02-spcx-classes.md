---
title: Space classes
---

A machine of @def:tihi-machine reads its input on a tape of its own. So we can count the cells of its work without the input.

::: definition def:spcx-space (Space) {lean="none: Mathlib does not count the cells of such machines"}
Let $S \colon \mathbb{N} \to \mathbb{N}$ be a function with $S(n) \geq 1$. A machine, with or without guesses, *uses space* $S$ if for each input of each length $n$ every path halts and visits at most $S(n)$ cells of the work tapes, all tapes together. The cells of the input tape do not count. If the machine has an output tape, its cells do not count either, because the machine cannot read them again.

The [[space-class|**space class**]] $\mathrm{SPACE}(S)$ is the class of all sets that a deterministic machine decides in space $c \, S$ for a constant $c$. For nondeterministic machines the class is $\mathrm{NSPACE}(S)$.
:::

A nondeterministic machine accepts if at least one of its paths accepts (@def:tihi-ntime).

A bound can be smaller than $n$. Then the machine cannot copy its input, but it can still read all of it, as often as it likes. In a bound, $\log n$ means at least $1$, as in Chapter 1.

::: example ex:spcx-two-blocks (Two blocks of the same length)
Let $A = \{ 0^a 1^a : a \geq 0 \}$. The machine $R$ reads the input once. It writes a mark for each $0$ on its work tape, and at each $1$ it goes back by one mark. It accepts if the input has the right form and the marks are used up exactly at the end. On $0^a 1^a$ it uses $a + 1$ cells, so its space is of the order of $n$.

A second machine $R'$ keeps the number of zeros as a binary numeral. It adds $1$ for each $0$ and subtracts $1$ for each $1$. This number is at most $n$, so $R'$ visits at most $\ell(n) + 2$ cells: the digits of the counter and a blank at each end. Here $\ell(n)$ is the number of binary digits of $n$ (@sec:tihi-clocks), with $\ell(0) = 1$. So $A \in \mathrm{SPACE}(\log n)$. For $n = 10^6$ the second machine needs at most $22$ cells.
:::

## Configurations

What does a machine know at one moment? All of it is in a *configuration*: the state, the contents of the work tapes, and the positions of all heads. The input is not a part of it, because it does not change. If the machine has an output tape, its content and its head are not a part either, because the machine cannot read them. For an input $x$, the configurations are the vertices of a directed graph, the [[configuration-graph|**graph of configurations**]] of the machine on $x$. An edge goes from $C$ to $D$ if one step leads from $C$ to $D$. A machine accepts $x$ exactly if this graph has a path from the start configuration to an accepting one. @fig:spcx-configurations shows a part of such a graph.

::: figure fig:spcx-configurations {fig=d14-spcx-configurations width=0.95}
The graph of configurations of the machine $R$ of @ex:spcx-two-blocks on the input $0011$. Each box has the state, the position of the input head, and the work tape with a frame around the cell of its head. The last configuration accepts. The gray boxes are configurations that $R$ never reaches from its start.
:::

::: lemma lem:spcx-configurations (Number of configurations) {lean="none: Mathlib has no such machines"}
For each machine $M$ there is a constant $c$ as follows. Let $x$ be an input of length $n$ and let $s \geq 1$.

1. At most $(n + 2) \, 2^{cs}$ configurations occur on the paths of $M$ on $x$ that visit at most $s$ cells of the work tapes.
2. A path of $M$ on $x$ that halts and visits at most $s$ cells never repeats a configuration, if $M$ is deterministic. So it has fewer than $(n + 2) \, 2^{cs}$ steps.
3. If a nondeterministic $M$ has an accepting path on $x$ that visits at most $s$ cells, then it has one that also has fewer than $(n + 2) \, 2^{cs}$ steps.
:::

::: proof
1. Let $M$ have $q$ states, $k$ work tapes, and an alphabet of $g$ symbols. The input head is on one of the $n + 2$ cells $0, \dots, n + 1$. On a work tape, all visited cells are at a distance of less than $s$ from the start of the head. These are fewer than $2s$ cells. So the tape has at most $g^{2s}$ contents, and its head has fewer than $2s \leq 2^{2s}$ places. The number of configurations is at most
$$ q \, (n + 2) \, \bigl( 2^{2s} g^{2s} \bigr)^k \leq (n + 2) \, 2^{cs} \qquad \text{with } c \geq \log q + 2k (1 + \log g) . $$

2. In a deterministic machine a configuration fixes all later ones. If one occurs twice, the machine goes through the same configurations again and again, and it never halts.

3. If a configuration occurs twice on an accepting path, we cut out the part between the two places. The rest is still an accepting path. It visits no new cells, and it is shorter. After finitely many cuts no configuration repeats.
:::

For $S(n) \geq \log n$ the factor $n + 2$ is at most $2^{2 S(n) + 1}$, and then all configurations together are at most $2^{O(S(n))}$.

## Stopping a machine

To stop a machine in time, Chapter 1 used a clock. For space, the machine must know how many cells it may use.

::: definition def:spcx-constructible (Space-constructible function) {lean="none: Mathlib has no such bounds"}
A function $S \colon \mathbb{N} \to \mathbb{N}$ with $S(n) \geq 1$ is a [[space-constructible-function|**space-constructible function**]] if some deterministic machine does the following on each input $x$. It writes the word $1^{S(|x|)}$ on its first work tape, visits at most $c \, S(|x|)$ cells for a constant $c$, and halts.
:::

It is enough to compute $\operatorname{bin}(S(n))$ in space $O(S(n))$. Then the machine subtracts $1$ from this numeral until it is $0$, and it writes a $1$ each time. For example, a counter finds $\operatorname{bin}(n)$ with $\ell(n)$ digits while the machine reads the input. So $\ell(n)$ is space-constructible. The same holds for $n^k$, for $\ell(n)^k$ and for $\lceil \sqrt n \, \rceil$, with $1$ in place of $0$, since short computations with $\operatorname{bin}(n)$ give their numerals. We also call $\log n$ space-constructible and mean $\ell(n)$, which has the same order.

A machine with a small memory can still run for ever, when it repeats a configuration. We stop it by a count of its steps, whose numeral is short.

::: lemma lem:spcx-stop (Stopping by space) {lean="none: Mathlib does not count the cells of such machines"}
Let $S(n) \geq \log n$ be space-constructible, and let $M$ be any machine, with or without guesses. There is a machine $M^S$ of the same kind that uses space $O(S(n))$, so that all its paths halt, as follows. If $M$ accepts $x$ on a path that visits at most $S(|x|)$ cells, then $M^S$ accepts $x$. If no path of $M$ accepts $x$, then no path of $M^S$ does.
:::

::: proof
*The tapes.* $M^S$ has a tape for each work tape of $M$, and one tape for a counter. On each tape for $M$ it first marks the cells at a distance of less than $S(n)$ from the start, on a track of their own. On the last tape it writes the numeral of $2^{\ell(n + 2) + c S(n)}$, a $1$ with $\ell(n + 2) + c \, S(n)$ zeros, where $c$ is the constant of @lem:spcx-configurations. All this takes $O(S(n))$ cells.

*The run.* $M^S$ repeats two actions: it subtracts $1$ from the counter, and it does one step of $M$. If $M$ halts, it gives the same answer. If a head leaves the marked cells, or if the counter is at $0$, it rejects. So each path halts, and it accepts only if a path of $M$ accepts.

*It finds the short paths.* If $M$ accepts $x$ on a path with at most $S(n)$ cells, then by @lem:spcx-configurations it does so on a path that also has fewer than $(n + 2) \, 2^{c S(n)}$ steps. This path stays on the marked cells, and the counter does not reach $0$.
:::

So for such bounds $S$, the condition in @def:spcx-space that every path halts costs nothing. For deterministic machines this is true for all $S$ [@sipser1980].

## Time and space

::: theorem thm:spcx-space-time (Time and space) {lean="none: Mathlib has no space classes"}
Let $S$ be space-constructible.

1. If $S(n) \geq n + 1$, then $\mathrm{NTIME}(S) \subseteq \mathrm{SPACE}(S)$.
2. If $S(n) \geq \log n$, then $\mathrm{SPACE}(S) \subseteq \mathrm{NSPACE}(S) \subseteq \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, S})$.
:::

::: proof
1. Let $N$ with $k$ work tapes decide $A$ in time $c \, S(n)$. A deterministic machine marks $c \, S(n)$ cells and uses them for a word of choices. It goes through all words $b_1 \dots b_{c S(n)}$ over $\{0, 1\}$, in the order of a binary counter. For each word it runs $N$ from the start with these choices, and then it erases the tapes of $N$. It accepts if one of these runs accepts. In $c \, S(n)$ steps $N$ visits at most $k (c \, S(n) + 1)$ cells, and each run uses the same cells again. So the space is $O(S(n))$.

2. The first inclusion holds because a deterministic machine is a nondeterministic one with two equal transition functions. For the second, let $N$ decide $A$ in space $c_0 \, S(n)$. We write a configuration of $N$ as a word over $\{0, 1\}$ of one fixed length $m = O(S(n))$. The word holds the state, the numeral of the position of the input head, and the marked cells of the tapes with the places of the heads. This is possible because $S(n) \geq \log n$. A deterministic machine marks $m$ cells. By @lem:spcx-configurations the machine for this halts after $2^{O(S(n))}$ steps.

Now the machine makes a list of all configurations that $N$ can reach on $x$. The list starts with the start configuration. Each entry has a sign that says if its followers are already in the list. The machine takes the first entry without this sign, reads the letter of $x$ that this configuration sees, and computes the one or two followers. It adds each one that is not yet in the list. When all entries have the sign, it accepts if the list has an accepting configuration.

The list has at most $2^m$ entries of length $m + 1$. For each entry the machine goes a constant number of times through the list and through $x$. So the time is $O(2^m (2^m \, m + n + 2)) = 2^{O(S(n))}$, because $n \leq 2^{S(n) + 1}$.
:::

::: definition def:spcx-classes (The classes L, NL and PSPACE) {lean="none: Mathlib has no space classes"}
The [[complexity-class-l|**class L**]] is $\mathrm{L} = \mathrm{SPACE}(\log n)$, and the [[complexity-class-nl|**class NL**]] is $\mathrm{NL} = \mathrm{NSPACE}(\log n)$. The [[complexity-class-pspace|**class PSPACE**]] is
$$ \mathrm{PSPACE} = \bigcup_{k \geq 1} \mathrm{SPACE}(n^k) , \qquad \text{and} \quad \mathrm{NPSPACE} = \bigcup_{k \geq 1} \mathrm{NSPACE}(n^k) . $$
:::

For $\mathrm{L}$ and $\mathrm{NL}$, the theorem with $S(n) = \ell(n)$ gives time $2^{O(\log n)} = n^{O(1)}$. For $\mathrm{PSPACE}$ it gives time $2^{O(n^k)}$. So we have a chain:
$$ \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP} . $$ {#eq:spcx-chain}

## The space hierarchy theorem

::: theorem thm:spcx-hierarchy (Space hierarchy) {lean="none: Mathlib has no space classes"}
Let $g$ be space-constructible with $g(n) \geq \log n$, and let $f \colon \mathbb{N} \to \mathbb{N}$ with $f(n) \geq 1$ and $f(n) = o(g(n))$. Then $\mathrm{SPACE}(f) \subsetneq \mathrm{SPACE}(g)$.
:::

::: proof
The inclusion holds because $f(n) = O(g(n))$. We build a machine $D$ that uses space $O(g(n))$ and decides a set $B \notin \mathrm{SPACE}(f)$.

*The machine.* The input is a word $w$ of length $n$. $D$ marks $g(n)$ cells of its first work tape. There it simulates the machine $M_w$ on the input $w$. The marked cells hold the state of $M_w$ and, one after the other, the used parts of its work tapes with the places of the heads. States and symbols are written as words over a fixed alphabet. When a used part gets longer, $D$ moves the parts after it. The table of $M_w$ is not copied, because it stands at the start of $w$ on the input tape. So the input head of $D$ goes to and fro between the table and the letter that $M_w$ reads. For this, $D$ keeps the position of the input head of $M_w$ as a numeral. A further tape counts the simulated steps in binary.

1. If $M_w$ halts, $D$ gives the opposite answer.
2. If the simulation needs more than the $g(n)$ marked cells, $D$ rejects.
3. If the counter reaches $(n + 2) \, 2^{g(n)}$, $D$ rejects.

The two counters need at most $\ell(n + 2) + \ell(n + 2) + g(n) + 1$ cells. So $D$ halts on every input and uses space $O(g(n))$, and $B \in \mathrm{SPACE}(g)$.

*No machine with less space decides $B$.* Suppose that $M$ decides $B$ in space $c_0 \, f(n)$. Let $u$ be its description. For each $j \geq 0$ the word $w = u10^j$ is a code of $M$ of length $n = |u| + 1 + j$. The simulation uses for each cell of $M$ the same number of symbols, which depends on $u$ only. So it needs at most $c_u \, (f(n) + 1)$ cells, where $c_u$ does not depend on $j$. And by @lem:spcx-configurations $M$ halts on $w$ after fewer than $(n + 2) \, 2^{c c_0 f(n)}$ steps. Since $f(n) = o(g(n))$ and $g(n) \to \infty$, both $c_u (f(n) + 1)$ and $c \, c_0 \, f(n)$ are less than $g(n)$ for some $j$. For this $j$ the cases 2 and 3 do not occur, so $D$ accepts $w$ exactly if $M$ rejects $w$. But $D$ and $M$ decide the same set, a contradiction.
:::

::: corollary cor:spcx-l-pspace (L is not PSPACE) {lean="none: Mathlib has no space classes"}
$\mathrm{L} \subsetneq \mathrm{PSPACE}$. Moreover $\mathrm{SPACE}(n^a) \subsetneq \mathrm{SPACE}(n^b)$ for all integers $1 \leq a < b$.
:::

::: proof
We have $\log n = o(n)$ and $n^a = o(n^b)$, and $n$ and $n^b$ are space-constructible, with $1$ in place of $0$. So $\mathrm{L} \subsetneq \mathrm{SPACE}(n) \subseteq \mathrm{PSPACE}$.
:::

So at least one inclusion between $\mathrm{L}$ and $\mathrm{PSPACE}$ in @eq:spcx-chain is strict. It is not known which one (@fig:spcx-classes).

The proofs of this section use a machine only through its runs and its number of configurations. They stay true if all machines get the same oracle, when the cells of the tape for the questions count as space. Such a proof is said to *relativize*. The proofs of @thm:spcx-savitch and @thm:spcx-immerman-szelepcsenyi do so too. The proofs of @thm:spcx-tqbf and @thm:spcx-williams do not, as they stand. They need that one step depends on a few cells only, but a question to an oracle can be long. For the same reason we use oracles only with polynomial space or more.

::: check chk:spcx-classes
1. A machine uses at most $10$ cells on every input, and it halts on every input. Show that its time is $O(n)$.
2. In the proof of @thm:spcx-hierarchy, why must $D$ count the steps of $M_w$?
3. We know that $\mathrm{SPACE}(n) \neq \mathrm{SPACE}(n^2)$. Why does this not show that $\mathrm{P} \neq \mathrm{PSPACE}$?
:::
