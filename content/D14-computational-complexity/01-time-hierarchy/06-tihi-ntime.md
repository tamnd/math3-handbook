---
title: Nondeterministic time
---

D12 defined $\mathrm{NP}$ with certificates. The same class comes from machines that guess.

::: definition def:tihi-ntime (Nondeterministic time) {lean="none: Mathlib has no nondeterministic time"}
A *nondeterministic machine* $N$ is a machine as in @def:tihi-machine with two transition functions $\delta_0$ and $\delta_1$. At each step it may use either one. A word $b_1 b_2 \dots b_t$ over $\{0, 1\}$ fixes the choices of the first $t$ steps. Each sequence of choices gives one *path* of $N$ on $x$, which ends when $N$ halts. At a step where $\delta_0$ and $\delta_1$ agree, both choices give the same path. $N$ *accepts* $x$ if at least one path halts in $q_{\mathrm{acc}}$.

$N$ decides $A$ *in time* $T$ if each path on each input of length $n$ halts after at most $T(n)$ steps, and $N$ accepts exactly the $x \in A$. The [[ntime-class|**class NTIME**]]$(T)$ is the class of all sets that a nondeterministic machine decides in time $c \, T$ for a constant $c$. Moreover $\mathrm{NE} = \bigcup_{c \geq 1} \mathrm{NTIME}(2^{cn})$ and $\mathrm{NEXP} = \bigcup_{k \geq 1} \mathrm{NTIME}(2^{n^k})$.
:::

The description of a nondeterministic machine lists both tables. Codes and numbers are as in @sec:tihi-machines, and $N_\alpha$ and $N_i$ are the nondeterministic machines with the code $\alpha$ and with the number $i$.

The case $\delta_0 = \delta_1$ gives $\mathrm{DTIME}(T) \subseteq \mathrm{NTIME}(T)$. If $T$ is time-constructible, a deterministic machine can try all choice words of length $c \, T(n)$ one after another. So $\mathrm{NTIME}(T) \subseteq \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, T})$.

::: proposition prop:tihi-np (NP by guessing) {lean="none: Mathlib has no class NP"}
$\mathrm{NP} = \bigcup_{k \geq 1} \mathrm{NTIME}(n^k)$.
:::

::: proof
Let $V$ be a verifier for $A$ with the polynomial $p$ (@def:npc-verifier). A nondeterministic machine counts to $p(n)$ on a clock and meanwhile guesses a word $y$ of length at most $p(n)$. Then it runs $V$ on $(x, y)$. Each path takes polynomial time, and some path accepts exactly if $x$ has a certificate. Conversely let $N$ decide $A$ in polynomial time. The choice word of an accepting path is a certificate, and the verifier runs $N$ along it.
:::

The two answers are not symmetric. One accepting path makes $N$ accept, but $N$ rejects only if all paths do.

## Guess a record and check it

For deterministic machines, two tapes cost a factor $\log T$. A machine that guesses does not pay this price. It guesses a complete record of a run, and then checks the record for one tape after another.

::: lemma lem:tihi-two-tape-ntime (Two tapes are enough for guessing) {lean="none: Mathlib has no such machines"}
1. For each nondeterministic machine $N$ there are a constant $c$ and a nondeterministic machine $N'$ with two work tapes that accepts exactly the words that $N$ accepts. If $N$ accepts $x$ on a path of $t$ steps, then $N'$ does so on a path of at most $c \, (t + 1)$ steps.
2. There is a nondeterministic machine $V$ with a fixed number of work tapes that accepts $\langle \alpha, x \rangle$ exactly if $\alpha$ is a code of a nondeterministic machine $N_\alpha$ that accepts $x$. There is a constant $c$, and for each description $u$ there is a constant $c_u$ for all codes $\alpha = u10^j$, as follows. If $N_\alpha$ accepts $x$ on a path of $t$ steps, then $V$ accepts $\langle \alpha, x \rangle$ on a path of at most $c \, |\alpha| + c_u (t + 1)$ steps.
:::

::: proof
1. Let $N$ have $k$ work tapes. For one step of $N$, an *entry* consists of the state, the $k + 1$ symbols under the heads, and the choice $0$ or $1$.

*Guess.* If the start state is $q_{\mathrm{acc}}$, then $N'$ accepts at once. Otherwise it guesses a finite sequence of entries and writes them on its first tape, one in each cell. It checks with its state that $\delta_0$ or $\delta_1$ leads from each entry to the state of the next one. The first entry must have the start state, and the last must lead to $q_{\mathrm{acc}}$.

*Check the work tapes.* For each $j = 1, \dots, k$ the machine goes through the record from the start. The second tape plays the $j$-th work tape of $N$, on a track of its own that is still blank. For each entry, $N'$ compares the symbol under its second head with the guessed symbol for the tape $j$. If they are different, this path rejects. Otherwise it writes and moves as the entry says.

*Check the input tape.* $N'$ goes through the record once more, moves its own input head as the entries say, and compares the letters.

If all checks succeed, then each entry has the symbols that $N$ sees at that step, so the record is an accepting path of $N$. Conversely, the record of an accepting path passes all checks. The guess, each check and each way back on the first tape take at most $t + 1$ steps, together at most $(2k + 4)(t + 1)$.

2. $V$ does the same, but an entry is a word, and $V$ looks up the steps in $u$ on a third tape. The cells of the simulated tape are records on the second tape, as in the proof of @cor:tihi-universal. A fourth tape counts the tapes $j$ and measures the records. In the check of the input tape there is one more point. $V$ reads $x$ inside its own input, and the letter to the left of $x$ is not a blank. So a head on a track of the second tape that is still blank moves together with the input head, and a mark on this track shows the cell $0$ of $x$. When this head is on the mark, $V$ takes the symbol as blank, and a move to the left has no effect. So the cost of each step of $N_\alpha$ depends on $u$ only. The search for the two parts of the input takes $O(|\alpha|)$ steps.
:::

The machines $N'$ and $V$ have paths on which the guess goes on forever. A clock as in @lem:tihi-clock removes them.

## Why the diagonal does not work directly

Let $V$ take the place of $U$ in the proof of @thm:tihi-time-hierarchy. The diagonal machine must accept $w$ if no path of $N_w$ accepts $w$. A guess can confirm that some path accepts, but not that none does. If each path exchanges its answer, the machine accepts whenever some path rejects, and this is a different set. To try all paths takes time $2^{O(f(n))}$, far more than $g(n)$.

S. A. Cook found the first way around this in 1973 [@cook1973a]. The proof below is due to L. Fortnow and R. Santhanam [@fortnowsanthanam2011]. Its diagonal machine copies the behavior of $N_i$ from longer words to shorter ones, and it does the opposite only on the longest words. These contain the choices of one path, so there it has enough time.

::: theorem thm:tihi-ntime-hierarchy (Hierarchy for nondeterministic time) {lean="none: Mathlib has no nondeterministic time"}
Let $f$ and $g$ be time-constructible, let $f$ be nondecreasing, and let $f(n + 1) = o(g(n))$. Then $\mathrm{NTIME}(f) \subsetneq \mathrm{NTIME}(g)$.
:::

The proof uses words of the form
$$ x = 1^i \, 0 \, 1^m \, 0 \, w \qquad (i \geq 1, \ m \geq 1, \ w \in \{0, 1\}^*) . $$ {#eq:tihi-lazy-word}
The number $i$ selects the nondeterministic machine $N_i$ whose code is the $i$-th word, the number $m$ makes the word long, and $w$ is a list of choices. Call $y = 1^i 0 1^m 0$ the *root* of $x$, let $h = i + m + 2$ be its length, and let $L = i \cdot f(h)$. The words $yw$ with $|w| \leq L$ form a binary tree of height $L$, as in @fig:tihi-lazy. The leaves are all choice words for $L$ steps of $N_i$ on the root.

::: figure fig:tihi-lazy {fig=d14-tihi-lazy width=0.9}
The tree of the words $yw$ below a root $y$, here with $L = 3$. At an inner word, the set $B$ says yes exactly if the machine $N_i$ accepts both words below it. At a leaf $yw$ the set $B$ says yes exactly if the path of $N_i$ on the root $y$ with the choices $w$ does not accept. If $N_i$ decides $B$, then the root says yes exactly if all leaves do, so exactly if $N_i$ rejects the root.
:::

::: proof
Since $f$ is nondecreasing, $f(n) \leq f(n + 1) = o(g(n))$. So $\mathrm{NTIME}(f) \subseteq \mathrm{NTIME}(g)$. We construct a set $B$ in the second class that is not in the first.

*The machine $D$.* On an input $x$ of length $n$ the nondeterministic machine $D$ first computes $\operatorname{bin}(g(n))$ and starts a clock. After $g(n)$ steps of the following work, each path that has not halted rejects.

1. If $x$ does not have the form @eq:tihi-lazy-word, reject. Otherwise find $i$, $m$ and $w$, the code $\alpha$ of $N_i$, the length $h$ of the root, and the number $L = i \cdot f(h)$.
2. If $|w| < L$, run $V$ on $\langle \alpha, x0 \rangle$, and then run $V$ on $\langle \alpha, x1 \rangle$. Accept if both runs accept.
3. If $|w| \geq L$, copy the root $y$ to a work tape, with a marked blank on each side, and use this tape as the input tape of $N_i$. The marks stop the head as the ends of the input tape do. Guess the record of the path of $N_i$ on $y$ in which the choices are the letters of $w$. The record ends when $N_i$ halts or when $w$ is used up. Check it as in the proof of @lem:tihi-two-tape-ntime. If a check fails, reject. If the record is correct, accept if it does not end in $q_{\mathrm{acc}}$, and reject if it does.

Let $B$ be the set of the words that $D$ accepts. The clock is in $D$, so $B \in \mathrm{NTIME}(g)$, whatever the machines $N_i$ do. In Step 3 exactly one record is correct for given $y$ and $w$. So exactly one path of $D$ gets through the checks, and it can give the opposite answer.

*Is there enough time?* Fix $i$, and let $c$ be a constant. We claim that the clock is long enough for all $m$ from some $m_0$ on and all $w$ with $|w| \leq L$. For Step 2 we claim this only if $N_i$ accepts each of $x0$ and $x1$ on a path of at most $c \, f(n + 1)$ steps.

- *Step 1.* The numbers $i$, $m$ and $|w|$ are counted in $O(n)$ steps. The value $f(h)$ takes $O(f(h))$ steps, and $f(h) \leq f(n + 1)$ because $h \leq n$ and $f$ is nondecreasing. The product with $i$ and the comparison with $|w|$ are short. All this is $O(n + f(n + 1))$.
- *Step 2.* The words $x0$ and $x1$ have the length $n + 1$. By @lem:tihi-two-tape-ntime the two accepting paths of $V$ take $O(f(n + 1))$ steps, since $i$ is fixed.
- *Step 3.* The copy of $y$ takes $O(n)$ steps. The record has at most $n$ entries, and the check of each costs at most a constant, since $i$ is fixed. This is $O(n)$.

Now $f(n + 1) \geq n + 2$, so all three costs are $O(f(n + 1)) = o(g(n))$, with constants that depend on $i$ and $c$ only. Since $n \geq m$, this proves the claim.

*No machine decides $B$ in time $O(f)$.* Suppose that a nondeterministic machine $N$ decides $B$ and that each path of $N$ on each word of length $n$ has at most $c \, f(n)$ steps. The machine $N$ has infinitely many numbers $i$, since its code can have any number of zeros at the end. Take an $i \geq c$ with $N_i = N$, and then take $m \geq m_0$ for this $i$ and $c$. Let $y = 1^i 0 1^m 0$, $h = |y|$ and $L = i \cdot f(h)$. The time is sufficient, so $D$ does what the steps say:

- for $|w| < L$ we have $yw \in B$ exactly if $yw0 \in B$ and $yw1 \in B$, because $N$ decides $B$;
- for $|w| = L$ we have $yw \in B$ exactly if the path of $N$ on $y$ with the choices $w$ does not accept.

By the first statement for $|w| = L - 1, L - 2, \dots, 0$, the root $y$ is in $B$ exactly if all words $yw$ with $|w| = L$ are in $B$. By the second statement this means that no path of $N$ on $y$ accepts within $L$ steps. But $L \geq c \, f(h)$, so each path of $N$ on $y$ halts within $L$ steps. So $y \in B$ exactly if $N$ does not accept $y$. But $N$ decides $B$, a contradiction.
:::

There are two clocks here. $D$ stops after $g(|x|)$ steps, where $x$ is its own input, and $L$ bounds the run of $N_i$ on the shorter root. The condition $f(n+1) = o(g(n))$ comes from Step 2. It has no logarithm, because $V$ is cheaper than $U$.

::: example ex:tihi-lazy (The tree for $f(n) = n^2$)
Let $f(n) = n^2$ and $g(n) = n^3$. For $i = m = 1$ the root is $1010$ with $h = 4$, and $L = 1 \cdot 4^2 = 16$. So the tree has $2^{16} = 65\,536$ leaves, of length $20$. For $i = 3$ and $m = 4$ the root is $1110\,11110$ with $h = 9$, and $L = 3 \cdot 9^2 = 243$. The leaves have the length $252$, so each has room for a whole path of $N_3$ on the root.
:::

::: corollary cor:tihi-np-nexp (NP is not NEXP) {lean="none: Mathlib has no nondeterministic time"}
$\mathrm{NP} \subsetneq \mathrm{NEXP}$. More precisely, $\mathrm{NTIME}(2^n) \subsetneq \mathrm{NTIME}(4^n)$.
:::

::: proof
Both bounds are time-constructible, and $2^{n+1} = o(4^n)$. So @thm:tihi-ntime-hierarchy separates the two classes. By @prop:tihi-np we have $\mathrm{NP} \subseteq \mathrm{NTIME}(2^n)$, and $\mathrm{NTIME}(4^n) \subseteq \mathrm{NEXP}$.
:::

The proof also relativizes: $D$ runs other machines and checks records.

::: check chk:tihi-ntime
1. A machine guesses a word $y$ with $|y| = |x|$, one letter in each guess, and compares it with $x$. How many paths does it have on an input of length $n$? How many accept?
2. Why must $f$ be time-constructible in @thm:tihi-ntime-hierarchy, but not in @thm:tihi-time-hierarchy?
3. In @ex:tihi-lazy, how long are the leaves for $i = 2$ and $m = 1$?
:::
