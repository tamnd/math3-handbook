---
title: Nondeterministic time
---

D12 defined $\mathrm{NP}$ with certificates. The same class comes from machines that guess, and for a hierarchy theorem we need the machines.

::: definition def:tihi-ntime (Nondeterministic time) {lean="none: Mathlib has no nondeterministic machine with several tapes and no time classes"}
A *nondeterministic machine* $N$ is a machine as in @def:tihi-machine with two transition functions $\delta_0$ and $\delta_1$. At each step it may use either one. A word $b_1 b_2 \dots b_t$ over $\{0, 1\}$ fixes the choices of the first $t$ steps, and each infinite sequence of choices gives one *path* of $N$ on $x$. $N$ *accepts* $x$ if at least one path halts in $q_{\mathrm{acc}}$.

$N$ decides $A$ *in time* $T$ if each path on each input of length $n$ halts after at most $T(n)$ steps, and $N$ accepts exactly the $x \in A$. The [[ntime-class|**class NTIME**]]$(T)$ is the class of all sets that a nondeterministic machine decides in time $c \, T$ for a constant $c$. Moreover
$$ \mathrm{NE} = \bigcup_{c \geq 1} \mathrm{NTIME}(2^{cn}) , \qquad \mathrm{NEXP} = \bigcup_{k \geq 1} \mathrm{NTIME}(2^{n^k}) . $$
:::

A machine with one transition function is the case $\delta_0 = \delta_1$, so $\mathrm{DTIME}(T) \subseteq \mathrm{NTIME}(T)$. If $T$ is time-constructible, a deterministic machine can try all choice words of length $c \, T(n)$ one after another, so
$$ \mathrm{NTIME}(T) \subseteq \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, T}) . $$ {#eq:tihi-ntime-dtime}

::: proposition prop:tihi-np (NP by guessing) {lean="none: Mathlib has no class NP"}
$\mathrm{NP} = \bigcup_{k \geq 1} \mathrm{NTIME}(n^k)$.
:::

::: proof
Let $V$ and $p$ be a verifier for $A$ (@def:npc-verifier). A nondeterministic machine counts to $p(n)$ on a clock and meanwhile guesses a word $y$ of length at most $p(n)$. Then it runs $V$ on $(x, y)$. Each path takes polynomial time, and some path accepts exactly if $x$ has a certificate. Conversely let $N$ decide $A$ in time $c \max(n^k, n + 1)$. Take as certificate the choice word of an accepting path. The verifier runs $N$ along this word and needs no guess.
:::

The definition is not symmetric in the two answers. One accepting path makes $N$ accept, but for a rejection all paths must reject. We cannot see from one path that $N$ rejects.

## Guess a record and check it

For deterministic machines, two tapes cost a factor $\log T$. A machine that guesses does not pay this price. It writes down a complete record of a run, which it guesses, and then it checks the record for one tape after another.

::: lemma lem:tihi-two-tape-ntime (Two tapes are enough for guessing) {lean="none: Mathlib has no nondeterministic machine with several tapes"}
1. For each nondeterministic machine $N$ there are a constant $c$ and a nondeterministic machine $N'$ with two work tapes such that $N'$ accepts exactly the words that $N$ accepts. If $N$ accepts $x$ on a path of $t$ steps, then $N'$ accepts $x$ on a path of at most $c \, t$ steps.
2. There is a nondeterministic machine $V$ with a fixed number of work tapes that accepts $\langle \alpha, x \rangle$ exactly if $\alpha$ is a code of a nondeterministic machine $N_\alpha$ that accepts $x$. For each description $u$ there is a constant $c_u$ such that for each code $\alpha = u10^j$: if $N_\alpha$ accepts $x$ on a path of $t$ steps, then $V$ accepts $\langle \alpha, x \rangle$ on a path of at most $c \, |\alpha| + c_u t$ steps, with a constant $c$ that does not depend on $u$.
:::

::: proof
1. Let $N$ have $k$ work tapes. For one step of $N$, an *entry* consists of the state, the $k + 1$ symbols under the heads, and the choice $0$ or $1$. The machine $N'$ works in three phases.

*Guess.* $N'$ writes a finite sequence of entries on its first tape, one in each cell. It guesses all of them. It checks with its state that the first entry has the start state, and that the new state after each entry, which $\delta_0$ or $\delta_1$ gives, is the state of the next one. The last entry must lead to $q_{\mathrm{acc}}$.

*Check the work tapes.* For each $j = 1, \dots, k$ the machine goes through the record from the start. The second tape plays the $j$-th work tape of $N$, on a track of its own that is still blank. For each entry, $N'$ compares the symbol under its second head with the guessed symbol for the tape $j$. If they are different, this path rejects. Otherwise it writes and moves as the entry says.

*Check the input tape.* $N'$ goes through the record once more and moves its own input head as the entries say. It compares the letters.

If all checks succeed, then each entry has the symbols that $N$ sees at that step, so the record is an accepting path of $N$. Conversely, the record of an accepting path of $t$ steps passes all checks. The first phase takes $t$ steps, each check takes $t$ steps, and the way back on the first tape takes $t + 1$ steps each time. So the total is at most $(2k + 4)(t + 1)$ steps.

2. $V$ does the same, but it writes an entry as a word whose length depends on $u$ only, and it looks up the steps in $u$ on a third tape. The cells of the simulated tape are records on the second tape, as in the proof of @cor:tihi-universal. A fourth tape counts the tapes $j$ and measures the records. So each step of $N_\alpha$ costs a number of steps that depends on $u$ only. The search for the two parts of the input takes $O(|\alpha|)$ steps.
:::

The machines $N'$ and $V$ have paths that never end, on which the guess goes on forever. If we need a machine whose paths all halt, we add a clock, as in @lem:tihi-clock.

## Why the diagonal does not work directly

Let $V$ take the place of $U$ in the proof of @thm:tihi-time-hierarchy. The diagonal machine must accept $w$ if $N_w$ rejects $w$. But "$N_w$ rejects $w$" means that no path of $N_w$ accepts. A machine that guesses can confirm that some path accepts. It cannot confirm that none does, at least not by one guess. If it exchanges the two answers on each path, it accepts whenever some path rejects, and this is a different set. The deterministic way is to try all paths, and this takes time $2^{O(f(n))}$, far more than $g(n)$.

S. A. Cook found the first way around this in 1973 [@cook1973a]. The proof below is due to L. Fortnow and R. Santhanam [@fortnowsanthanam2011]. Its idea is to delay the opposite answer. The diagonal machine copies the behavior of $N_i$ from longer words to shorter ones. Only on very long words it does the opposite, and there it has enough time, because the long word itself contains the choices of one path.

::: theorem thm:tihi-ntime-hierarchy (Hierarchy for nondeterministic time) {lean="none: Mathlib has no nondeterministic time classes"}
Let $f$ and $g$ be time-constructible, let $f$ be nondecreasing, and let $f(n + 1) = o(g(n))$. Then
$$ \mathrm{NTIME}(f) \subsetneq \mathrm{NTIME}(g) . $$
:::

The proof uses words of the form
$$ x = 1^i \, 0 \, 1^m \, 0 \, w \qquad (i \geq 1, \ m \geq 1, \ w \in \{0, 1\}^*) . $$ {#eq:tihi-lazy-word}
The number $i$ selects the machine $N_i$, the nondeterministic machine whose code is the $i$-th word. The number $m$ makes the word long. The word $w$ is a list of choices. Call $y = 1^i 0 1^m 0$ the *root* of $x$, let $h = i + m + 2$ be its length, and let $L = i \cdot f(h)$. The words $yw$ with $|w| \leq L$ form a binary tree of height $L$, as @fig:tihi-lazy shows. The leaves are all choice words that a run of $N_i$ on the root can use, if it takes at most $L$ steps.

::: figure fig:tihi-lazy {fig=d14-tihi-lazy width=0.9}
The tree of the words $yw$ below a root $y$, here with $L = 3$. At an inner word, the set $B$ says yes exactly if the machine $N_i$ accepts both words below it. At a leaf $yw$ the set $B$ says yes exactly if the path of $N_i$ on the root $y$ with the choices $w$ does not accept. If $N_i$ decides $B$, then the answer at the root is yes exactly if all leaves say yes, so exactly if $N_i$ rejects the root.
:::

::: proof
Since $f$ is nondecreasing, $f(n) \leq f(n + 1) = o(g(n))$. So $\mathrm{NTIME}(f) \subseteq \mathrm{NTIME}(g)$. It remains to find a set $B$ in the second class that is not in the first.

*The machine $D$.* On an input $x$ of length $n$ the nondeterministic machine $D$ first computes $\operatorname{bin}(g(n))$ and starts a clock. After $g(n)$ steps of the following work, each path that has not halted rejects.

1. If $x$ does not have the form @eq:tihi-lazy-word, reject. Otherwise find $i$, $m$ and $w$, the code $\alpha$ of $N_i$, the length $h$ of the root, and the number $L = i \cdot f(h)$.
2. If $|w| < L$, run $V$ on $\langle \alpha, x0 \rangle$, and then run $V$ on $\langle \alpha, x1 \rangle$. Accept if both runs accept.
3. If $|w| \geq L$, guess the record of the path of $N_i$ on the root $y$ in which the choices are the letters of $w$. The record ends when $N_i$ halts or when $w$ is used up. Check it as in the proof of @lem:tihi-two-tape-ntime. If a check fails, reject. If the record is correct, accept if it does not end in $q_{\mathrm{acc}}$, and reject if it does.

Let $B$ be the set of the words that $D$ accepts. The clock is in $D$, so $B \in \mathrm{NTIME}(g)$, whatever the machines $N_i$ do.

In Step 3 there is no real choice: for given $y$ and $w$ exactly one record is correct. So exactly one path of $D$ gets through the checks, and it knows how this one path of $N_i$ ends. Here the opposite answer is possible.

*Is there enough time?* Fix a number $i$. We claim that there is an $m_0$ such that for each $m \geq m_0$ and each $w$ with $|w| \leq L$ the clock is long enough for two purposes. First, all of Step 1 and Step 3 fit into it. Second, Step 2 fits into it if $N_i$ accepts each of $x0$ and $x1$ on a path of at most $c \, f(n + 1)$ steps, for the constant $c$ that belongs to $N_i$.

- *Step 1.* The numbers $i$, $m$ and $|w|$ are counted in $O(n)$ steps. The value $f(h)$ takes $O(f(h))$ steps, and $f(h) \leq f(n + 1)$ because $h \leq n$ and $f$ is nondecreasing. The product with $i$ and the comparison with $|w|$ are operations on numerals with $O(\log n + \log f(n+1))$ digits. All this is $O(n + f(n + 1))$.
- *Step 2.* The words $x0$ and $x1$ have the length $n + 1$. By @lem:tihi-two-tape-ntime the two accepting paths of $V$ take at most $2(c \, |\alpha| + c_u \, c \, f(n + 1))$ steps, where $u$ is the description of $N_i$. This is $O(f(n + 1))$, since $i$ is fixed.
- *Step 3.* The record has at most $|w| \leq n$ entries, and the check costs at most a constant $c_u$ for each entry and each tape. This is $O(n)$, since $i$ is fixed.

Now $f(n + 1) \geq n + 2$, so all three costs are $O(f(n + 1)) = o(g(n))$, with constants that depend on $i$ only. Since $n \geq m$, each large $m$ is suitable.

*No machine decides $B$ in time $O(f)$.* Suppose that a nondeterministic machine $N$ decides $B$ and that each path of $N$ on each word of length $n$ has at most $c \, f(n)$ steps. The machine $N$ has infinitely many numbers $i$, since its code can have any number of zeros at the end. Take an $i \geq c$ with $N_i = N$, and then take $m \geq m_0$ for this $i$. Let $y = 1^i 0 1^m 0$, $h = |y|$ and $L = i \cdot f(h)$. The time is sufficient, so $D$ does what the steps say:

- for $|w| < L$ we have $yw \in B$ exactly if $yw0 \in B$ and $yw1 \in B$, because $N$ decides $B$;
- for $|w| = L$ we have $yw \in B$ exactly if the path of $N$ on $y$ with the choices $w$ does not accept.

By the first statement, applied to $|w| = L - 1, L - 2, \dots, 0$, the root $y$ is in $B$ exactly if all $2^L$ words $yw$ with $|w| = L$ are in $B$. By the second statement this means that no path of $N$ on $y$ accepts within $L$ steps. But $L = i \, f(h) \geq c \, f(h)$, so each path of $N$ on $y$ halts within $L$ steps. So $y \in B$ exactly if $N$ does not accept $y$. This is a contradiction, because $N$ decides $B$.
:::

Two different lengths have a clock here. The machine $D$ stops after $g(|x|)$ steps, where $x$ is its own input. The number $L$ is a bound for the run of $N_i$ on the *root*, which is shorter than $x$. The condition $f(n+1) = o(g(n))$ comes from Step 2, where a machine with input length $n$ looks at words of length $n + 1$. No logarithm appears, because $V$ is cheaper than $U$.

::: example ex:tihi-lazy (The tree for $f(n) = n^2$)
Let $f(n) = n^2$ and $g(n) = n^3$. For $i = m = 1$ the root is $1010$ with $h = 4$, and $L = 1 \cdot 4^2 = 16$. So the tree has the words of the lengths $4$ to $20$, and it has $2^{16} = 65\,536$ leaves. For $i = 3$ and $m = 4$ the root is $1110\,11110$ with $h = 9$, and $L = 3 \cdot 9^2 = 243$. The leaves have the length $252$. A leaf has room for the whole path of $N_3$ on the root, and so $D$ can follow the path in $O(252)$ steps, for a fixed machine.
:::

::: corollary cor:tihi-np-nexp (NP is not NEXP) {lean="none: Mathlib has no nondeterministic time classes"}
$\mathrm{NP} \subsetneq \mathrm{NEXP}$. More precisely, $\mathrm{NTIME}(2^n) \subsetneq \mathrm{NTIME}(4^n)$.
:::

::: proof
Let $f(n) = 2^n$ and $g(n) = 4^n$. Both are time-constructible, $f$ is increasing, and $f(n + 1) = 2 \cdot 2^n = o(4^n)$. So the two classes are different by @thm:tihi-ntime-hierarchy. By @prop:tihi-np we have $\mathrm{NP} \subseteq \mathrm{NTIME}(2^n)$, and $\mathrm{NTIME}(4^n) \subseteq \mathrm{NEXP}$.
:::

The proof of the theorem also relativizes: $D$ runs other machines and checks records, and it does not use how they are built.

::: check chk:tihi-ntime
1. A machine guesses a word $y$ with $|y| = |x|$ and then compares it with $x$. How many paths does it have on an input of length $n$, if each letter of $y$ is one guess? How many accept?
2. Why must $f$ be time-constructible in @thm:tihi-ntime-hierarchy, but not in @thm:tihi-time-hierarchy?
3. In @ex:tihi-lazy, how long are the leaves for $i = 2$ and $m = 1$?
:::
