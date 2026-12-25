---
title: Classes with an oracle
---

F5 gives a machine an oracle: a set $A$ about which the machine may ask questions, each answered in one step (@def:ahier-oracle). Section 14.6 of F5 does this for Turing machines with a query tape and defines $\mathrm{P}^A$ and $\mathrm{NP}^A$ (@sec:pnp-relativize). Here we fix the details that matter for time, and we describe each level of the hierarchy with an oracle from the level below.

## Machines with an oracle

An oracle machine may write a word on its query tape and then learn in one step if the word is in the oracle. It must still halt within its time bound, and writing the question costs one step for each letter.

::: definition def:phie-relativized (Classes with an oracle) {lean="none: Mathlib has no classes defined by time"}
An *oracle machine* is a machine of @def:tihi-machine with one more tape, the *query tape*, and three more states $q_?$, $q_{\mathrm{yes}}$ and $q_{\mathrm{no}}$. The query tape has cells $0, 1, 2, \dots$, starts blank, and its head writes and moves as on a work tape. Let $A \subseteq \{0, 1\}^*$ be the oracle. The *question* is the word in the cells from cell $0$ up to the first blank. In one step from $q_?$ the machine goes to $q_{\mathrm{yes}}$ if the question is in $A$, and to $q_{\mathrm{no}}$ if not; in the same step the query tape becomes blank and its head goes to cell $0$.

1. $\mathrm{P}^A$ is the class of the sets that a deterministic oracle machine with the oracle $A$ decides in time $p(n)$, for a polynomial $p$. $\mathrm{NP}^A$ is the same for nondeterministic oracle machines (@def:tihi-ntime), whose paths all halt within time $p(n)$.
2. For a class $\mathcal{C}$ of sets, $\mathrm{P}^{\mathcal{C}}$ is the union of the classes $\mathrm{P}^A$ for $A \in \mathcal{C}$, and in the same way $\mathrm{NP}^{\mathcal{C}}$ and $\mathrm{coNP}^{\mathcal{C}}$, the class of the complements of the sets of $\mathrm{NP}^{\mathcal{C}}$.
3. A set $B$ is *reducible to $A$ in polynomial time*, written $B \leq_T^p A$, if $B \in \mathrm{P}^A$.
:::

These are the [[oracle-complexity-class|**classes with an oracle**]] and the [[polynomial-time-turing-reduction|**polynomial-time Turing reduction**]]. It is the reduction $\leq_T$ of F5 (@def:ahier-turing-reducible) with a polynomial bound on the time. The reduction $\leq_p$ is the case with one question at the end, whose answer is the answer of the machine.

Since writing a letter costs one step, a machine with time bound $p(n)$ asks only questions of length at most $p(n)$, and at most $p(n)$ of them. The free erasing changes no bound: a machine that must erase its question with its own head needs at most one step more for this than it needed to write it. So the time grows by at most a factor $3$. With a bound on the space, the query tape needs care, since a long question may need more cells than the work tapes have; Chapter 9 treats such machines.

::: proposition prop:phie-oracle-rules (Rules for oracles) {lean="none: Mathlib has no classes defined by time"}
Let $A$ and $B$ be sets.

1. $\mathrm{P}^A = \mathrm{P}^{\overline{A}}$, and $\mathrm{P}^A$ is closed under complements.
2. If $A \leq_p B$, then $\mathrm{P}^A \subseteq \mathrm{P}^B$ and $\mathrm{NP}^A \subseteq \mathrm{NP}^B$.
3. If $A$ is complete for $\mathrm{NP}$ under $\leq_p$, then $\mathrm{P}^A = \mathrm{P}^{\mathrm{NP}}$ and $\mathrm{NP}^A = \mathrm{NP}^{\mathrm{NP}}$.
4. $\mathrm{NP} \cup \mathrm{coNP} \subseteq \mathrm{P}^{\mathrm{NP}}$.
:::

::: proof
1. A machine for $\mathrm{P}^{\overline{A}}$ swaps $q_{\mathrm{yes}}$ and $q_{\mathrm{no}}$ after each question. A machine for the complement swaps $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$.
2. Let $f$ be the reduction, computed in time $r(n)$. Before each question $u$, the new machine copies $u$ to a work tape, computes $f(u)$ on the query tape and asks it. A machine with time bound $p$ has $|u| \leq p(n)$, so each question costs $O(r(p(n)) + p(n))$ more steps, and there are at most $p(n)$ questions.
3. Each $C \in \mathrm{NP}$ has $C \leq_p A$, so $\mathrm{P}^C \subseteq \mathrm{P}^A$ by Part 2. The other inclusion holds since $A \in \mathrm{NP}$. The same holds for $\mathrm{NP}$ in place of $\mathrm{P}$.
4. A machine for $C \in \mathrm{NP}$ copies its input to the query tape, asks $C$ and accepts after $q_{\mathrm{yes}}$. For $\mathrm{coNP}$ it accepts after $q_{\mathrm{no}}$.
:::

## An example with an oracle in NP

The independence number of a graph with $n$ vertices lies in $0, 1, \dots, n$. With the oracle INDEPENDENT-SET, a machine asks questions "is $\alpha(G) \geq s$?" and halves the set of possible values with each answer.

::: example ex:phie-binary-search (Binary search for the independence number)
Keep the possible values in an interval $[\mathit{lo}, \mathit{hi}]$, starting with $[0, n]$. While $\mathit{lo} < \mathit{hi}$, ask if $\alpha(G) \geq s$ for $s = \mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor + 1$. After yes put $\mathit{lo} = s$, and after no put $\mathit{hi} = s - 1$. An interval with $v$ values becomes one with at most $\lceil v/2 \rceil$ values. So after $\lceil \log (n + 1) \rceil$ questions one value is left, and it is $\alpha(G)$.

For the 5-cycle the interval starts as $[0, 5]$ (@fig:phie-oracle-tree). The first question is "$\alpha \geq 3$?", with the answer no. The second is "$\alpha \geq 2$?", with the answer yes. Now $\mathit{lo} = \mathit{hi} = 2$ after $2$ questions. Other graphs with $5$ vertices need $3 = \lceil \log 6 \rceil$ questions.
:::

::: figure fig:phie-oracle-tree {fig=d14-phie-oracle-tree width=0.85}
The questions of the binary search for a graph with $5$ vertices. Each inner node asks "is $\alpha \geq s$?", the right edge is the answer yes, and the leaves are the $6$ possible values. No leaf has depth more than $\lceil \log 6 \rceil = 3$. The thick path is the one for the 5-cycle, which ends at the value $2$ after two questions.
:::

```go file=examples/D14/hierarchy/search.go region=search
// Search returns the largest s in 0, ..., n with atLeast(s) true, and the number of questions.
// The oracle atLeast must be true for 0, ..., s and false for s+1, ..., n.
func Search(n int, atLeast func(s int) bool) (value, questions int) {
    lo, hi := 0, n
    for lo < hi {
        s := lo + (hi-lo)/2 + 1
        questions++
        if atLeast(s) {
            lo = s
        } else {
            hi = s - 1
        }
    }
    return lo, questions
}
```

So the set of the pairs $\langle G, k \rangle$ with $\alpha(G) = k$ is in $\mathrm{P}^{\mathrm{NP}}$: the machine finds $\alpha(G)$ and compares. The question "is $\alpha(G) \geq s$?" is a question to INDEPENDENT-SET about the pair of $G$ and $s$. @sec:phie-few-questions shows that two questions are enough for this set, and that $\lceil \log (n + 1) \rceil$ questions are enough for much more.

## The levels with an oracle

An existential quantifier in front of a level is a machine in $\mathrm{NP}$ that asks the level. The converse is the main point: the questions and their answers can be written into the certificate.

::: theorem thm:phie-oracle (The levels with an oracle) {lean="none: Mathlib has no classes defined by time"}
For every $k \geq 0$,
$$ \Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p} \qquad \text{and} \qquad \Pi_{k+1}^p = \mathrm{coNP}^{\Sigma_k^p} . $$
:::

We try it on $k = 1$ first, with question 4 of @sec:phie-opening, which is in $\Pi_2^p$. A machine in $\mathrm{NP}$ with an oracle in $\mathrm{NP}$ decides its complement: it guesses a circuit $D$ with fewer gates, and asks the oracle "is there an input $a$ with $D(a) \neq C(a)$?". It accepts if the answer is no. The other direction is harder, since the machine may ask many questions and use the answers.

::: proof
The second equation follows from the first by complements. For $k = 0$ the oracle is in $\mathrm{P}$, and a machine answers each question itself in polynomial time, since each question has polynomial length. So $\mathrm{NP}^{\mathrm{P}} = \mathrm{NP} = \Sigma_1^p$. Let $k \geq 1$.

*$\Sigma_{k+1}^p \subseteq \mathrm{NP}^{\Sigma_k^p}$.* Let $A \in \Sigma_{k+1}^p$. As in the proof of @thm:phie-collapse there are a polynomial $q$ and a set $B \in \Pi_k^p$ with $x \in A$ exactly if $\langle x, y \rangle \in B$ for some $y$ of length $q(|x|)$. The complement $\overline{B}$ is in $\Sigma_k^p$. A nondeterministic machine with the oracle $\overline{B}$ guesses $y$, writes $\langle x, y \rangle$ on the query tape, asks, and accepts exactly if the answer is no. It runs in polynomial time.

*$\mathrm{NP}^{\Sigma_k^p} \subseteq \Sigma_{k+1}^p$.* Let $N$ be a nondeterministic oracle machine that decides $A$ with an oracle $L \in \Sigma_k^p$ in time $p(n)$, and let $L$ have the polynomial $q$ and the matrix $E$. Take $q$ nondecreasing. A path of $N$ on $x$ is determined by its choice word $c \in \{0, 1\}^{p(n)}$ and by the answers. Let $a \in \{0, 1\}^{p(n)}$ be a word of *claimed answers*. With $c$ and $a$ fixed, a deterministic machine runs $N$ on $x$ and gives the answer $a_j$ to the question $j$. Let $u_1, \dots, u_m$ be the questions of this run, with $m \leq p(n)$ and $|u_j| \leq p(n)$. Then $x \in A$ exactly if there are $c$ and $a$ such that the run accepts and all claimed answers are right:
$$ a_j = 1 \implies u_j \in L , \qquad a_j = 0 \implies u_j \notin L \qquad (j = 1, \dots, m). $$
Indeed, if the claimed answers are right, the run is a path of $N$ with the oracle $L$.

Write $r = q(p(n))$. All quantified words below have the length $r$, and a statement about $u_j$ reads only the first $q(|u_j|)$ letters of each word; this does not change its value, as in Part 1 of @prop:phie-rules. A *yes answer* $a_j = 1$ is right exactly if
$$ \exists z_1^j \, \forall z_2^j \cdots \mathsf{Q} z_k^j \; \langle u_j, z_1^j \cdots z_k^j \rangle \in E , $$
with $k$ quantifiers that start with $\exists$. A *no answer* $a_j = 0$ is right exactly if
$$ \forall w_1^j \, \exists w_2^j \cdots \overline{\mathsf{Q}} w_k^j \; \langle u_j, w_1^j \cdots w_k^j \rangle \notin E , $$
with $k$ quantifiers that start with $\forall$, where $\overline{\mathsf{Q}}$ is the quantifier other than $\mathsf{Q}$. Put the quantifiers of a yes answer at the places $1, \dots, k$, and those of a no answer at the places $2, \dots, k + 1$. At each place, all quantifiers are of the same kind: $\exists$ at the odd places and $\forall$ at the even places. The conjunction of statements on disjoint variables lets us move the quantifiers to the front, one place after the other. This gives
$$ x \in A \iff \exists (c, a, Z_1) \, \forall Z_2 \, \exists Z_3 \cdots \mathsf{Q}' Z_{k+1} \; M , $$
where $Z_i$ consists of the words $z_i^j$ and $w_{i-1}^j$ for $j = 1, \dots, p(n)$, and the words $z_{k+1}^j$ and $w_0^j$ do not exist. The quantifier $\mathsf{Q}'$ is $\exists$ if $k + 1$ is odd and $\forall$ if it is even. The matrix $M$ runs $N$ with $c$ and $a$, computes $u_1, \dots, u_m$, and checks that the run accepts, that $\langle u_j, z_1^j \cdots z_k^j \rangle \in E$ for each $j \leq m$ with $a_j = 1$, and that $\langle u_j, w_1^j \cdots w_k^j \rangle \notin E$ for each $j \leq m$ with $a_j = 0$. It ignores the words for $j > m$. These are $p(n)$ runs of a machine in polynomial time, so the matrix is in $\mathrm{P}$. There are $k + 1$ blocks, starting with $\exists$, so $A \in \Sigma_{k+1}^p$ by Part 1 of @prop:phie-rules.
:::

The first block holds the choices, the claimed answers and the certificates of the yes answers. The no answers are checked by the next universal quantifier. So each question costs no extra block, and the hierarchy is the same whether we count quantifiers or oracles. The proof relativizes: with one more oracle $A$ for all machines, the same steps work.

So $\Sigma_2^p = \mathrm{NP}^{\mathrm{NP}}$, and by Part 3 of @prop:phie-oracle-rules also $\Sigma_2^p = \mathrm{NP}^{\mathrm{SAT}}$. A machine with an oracle in $\Sigma_k^p$ that is deterministic gives the classes between the levels.

::: definition def:phie-delta (The classes Delta) {lean="none: Mathlib has no classes defined by time"}
For $k \geq 0$ let $\Delta_{k+1}^p = \mathrm{P}^{\Sigma_k^p}$.
:::

So $\Delta_1^p = \mathrm{P}$, and $\Delta_2^p = \mathrm{P}^{\mathrm{NP}}$ contains the exact independence problem. Part 1 of @prop:phie-oracle-rules shows that $\Delta_{k+1}^p$ is closed under complements. A machine for $\Sigma_k^p$ asks its input, so $\Sigma_k^p \cup \Pi_k^p \subseteq \Delta_{k+1}^p$. A deterministic machine is a nondeterministic one, so $\Delta_{k+1}^p \subseteq \mathrm{NP}^{\Sigma_k^p} = \Sigma_{k+1}^p$, and by complements $\Delta_{k+1}^p \subseteq \Pi_{k+1}^p$. These are the inclusions of @fig:phie-levels.

For a set $A$, the *relativized levels* $\Sigma_k^{p, A}$ and $\Pi_k^{p, A}$ are defined as in @def:phie-hierarchy with the matrix in $\mathrm{P}^A$ in place of $\mathrm{P}$. Since the proofs of this section and of @sec:phie-levels relativize, $\Sigma_{k+1}^{p, A} = \mathrm{NP}^{\Sigma_k^{p, A}}$, and the hierarchy relative to $A$ stops at level $k$ if $\Sigma_k^{p, A} \subseteq \Pi_k^{p, A}$.

::: check chk:phie-oracles
1. A machine asks the questions $u_1 = 01$ and $u_2 = 110$ in this order. How many steps does it need at least, counting the steps of the questions?
2. In the proof of @thm:phie-oracle for $k = 2$, which block contains the words $w_1^j$ of a no answer, and which kind of quantifier does it have?
3. Why is $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{coNP}}$?
:::
