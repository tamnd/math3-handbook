---
title: Two oracles
---

Most proofs of this chapter relativize: they stay correct when all machines get the same oracle. F5 states that such a proof cannot settle whether $\mathrm{P} = \mathrm{NP}$ (@thm:pnp-baker-gill-solovay) and sketches the reason. Here we prove it with an oracle for each answer.

::: theorem thm:phie-baker-gill-solovay (Baker, Gill and Solovay) {lean="none: Mathlib has no classes defined by time"}
1. $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{NP}^{\mathrm{TQBF}} = \mathrm{PSPACE}$.
2. There is a decidable set $B$ with $\mathrm{P}^B \neq \mathrm{NP}^B$.
:::

A proof that $\mathrm{P} \neq \mathrm{NP}$ which relativizes would give $\mathrm{P}^{\mathrm{TQBF}} \neq \mathrm{NP}^{\mathrm{TQBF}}$, against Part 1. A proof that $\mathrm{P} = \mathrm{NP}$ which relativizes would give $\mathrm{P}^B = \mathrm{NP}^B$, against Part 2 (@baker1975). The idea of Part 1 is that an oracle for $\mathrm{PSPACE}$ makes guesses cheap. In Part 2 the oracle hides one word of a length among $2^n$ words, and a machine in polynomial time cannot ask about all of them.

## A strong oracle

::: proof (of Part 1)
*$\mathrm{PSPACE} \subseteq \mathrm{P}^{\mathrm{TQBF}}$.* Let $L \in \mathrm{PSPACE}$. By @thm:spcx-tqbf there is a reduction $f$ with $L \leq_p \mathrm{TQBF}$. A machine computes $f(x)$ on the query tape, asks, and accepts after $q_{\mathrm{yes}}$.

*$\mathrm{P}^{\mathrm{TQBF}} \subseteq \mathrm{NP}^{\mathrm{TQBF}}$* holds since a deterministic machine is a nondeterministic one.

*$\mathrm{NP}^{\mathrm{TQBF}} \subseteq \mathrm{PSPACE}$.* Let $N$ decide $L$ with the oracle $\mathrm{TQBF}$ in time $p(n)$. A deterministic machine $D$ goes through all choice words $b \in \{0, 1\}^{p(n)}$, in the order of a binary counter, and runs $N$ with the choices $b$. When $N$ asks a question $u$, the machine $D$ has $u$ on a tape of its own, with $|u| \leq p(n)$. It decides if $u \in \mathrm{TQBF}$ with a machine that uses space $r(|u|)$ for a polynomial $r$, by @thm:spcx-tqbf, then erases this work and goes on with the answer. $D$ accepts if one run accepts. The space is $O(p(n))$ for $b$, for the tapes of $N$ and for the question word, plus $r(p(n))$ for the answer, and all runs use the same cells again. So $L \in \mathrm{PSPACE}$.
:::

So for every $k$, $\Sigma_k^{p, \mathrm{TQBF}} = \mathrm{PSPACE}$: relative to $\mathrm{TQBF}$ the whole hierarchy stops at level $0$ (@exr:phie-simulation).

## An oracle that hides a word

For a set $B$ let
$$ L_B = \{ 1^n : B \text{ contains a word of length } n \} . $$
A nondeterministic machine with the oracle $B$ guesses a word of length $n$, asks it, and accepts after $q_{\mathrm{yes}}$. So $L_B \in \mathrm{NP}^B$ for every $B$. We build $B$ so that each machine in polynomial time is wrong about $L_B$ on one input.

We need a list of the oracle machines with clocks. Number all deterministic oracle machines $M_1, M_2, \dots$ by their codes, as in @sec:tihi-machines; a code now also lists the query tape and the states $q_?$, $q_{\mathrm{yes}}$, $q_{\mathrm{no}}$. The clock of @lem:tihi-clock runs on tapes of its own and counts every step, a question included, whatever the answers are. So the proof of @prop:tihi-clocked-list carries over: there are oracle machines $P_1, P_2, \dots$ and polynomials $p_1, p_2, \dots$ such that $P_j$ with any oracle $X$ halts within $p_j(n)$ steps, and every set of $\mathrm{P}^X$ is decided by some $P_j$ with the oracle $X$. The list and the bounds $p_j$ do not depend on $X$.

::: proof (of Part 2)
*The stages.* Let $B_0 = \emptyset$ and $n_0 = 0$. In stage $i \geq 1$ choose the least $n_i$ with
$$ n_i > n_{i-1} , \qquad n_i > p_j(n_j) \ \text{ for all } j < i , \qquad p_i(n_i) < 2^{n_i} . $$ {#eq:phie-stage}
Such an $n_i$ exists, since $2^n$ grows faster than every polynomial. Run $P_i$ on $1^{n_i}$ with the oracle $B_{i-1}$. If it accepts, let $B_i = B_{i-1}$. If it rejects, it has asked at most $p_i(n_i) < 2^{n_i}$ questions, so some word of length $n_i$ was not asked. Let $w_i$ be the least such word in the order of numbers, and let $B_i = B_{i-1} \cup \{w_i\}$. Let $B$ be the union of all $B_i$.

*Later stages do not change earlier answers.* The run of $P_i$ on $1^{n_i}$ asks only words of length at most $p_i(n_i)$. Each later stage $j > i$ adds at most one word, of length $n_j > p_i(n_i)$, by @eq:phie-stage. The word $w_i$ was not asked. So all questions of this run get the same answers from $B$ as from $B_{i-1}$, and $P_i$ with the oracle $B$ gives the same answer on $1^{n_i}$ as in stage $i$.

*Each machine is wrong.* All words of $B$ have lengths among $n_1, n_2, \dots$, and only stage $i$ adds a word of length $n_i$. If $P_i$ accepts $1^{n_i}$, then $B$ has no word of length $n_i$, so $1^{n_i} \notin L_B$. If $P_i$ rejects $1^{n_i}$, then $w_i \in B$, so $1^{n_i} \in L_B$. In both cases $P_i$ with the oracle $B$ does not decide $L_B$. Since every set of $\mathrm{P}^B$ is decided by some $P_i$ with the oracle $B$, we have $L_B \notin \mathrm{P}^B$.

*$B$ is decidable.* To decide if $w \in B$, run the stages until $n_i \geq |w|$; each stage is a finite computation, since the $p_j$ and the codes of $P_j$ are computed from $j$.
:::

::: example ex:phie-stages (The first stages)
Take three small oracle machines in place of $P_1, P_2, P_3$, each with its time bound:

1. $P_1$ asks $0^n$ and accepts if the answer is yes; $p_1(n) = 2n$.
2. $P_2$ asks the first $n$ words of length $n$ and accepts if some answer is yes; $p_2(n) = 2n^2$.
3. $P_3$ asks the first $2n$ words of length $n$ and accepts if the number of yes answers is even; $p_3(n) = 4n^2$.

Stage 1 needs $2n < 2^n$, which first holds for $n_1 = 3$. $P_1$ asks $000$, gets no, and rejects. The least word of length $3$ that it did not ask is $001$, so $B_1 = \{001\}$. Stage 2 needs $n > 3$, $n > p_1(3) = 6$ and $2n^2 < 2^n$, so $n_2 = 7$, where $98 < 128$. $P_2$ asks the words $0000000$ to $0000110$, gets no each time, and rejects. So $w_2 = 0000111$ and $B_2 = \{001, 0000111\}$. Stage 3 needs $n > p_2(7) = 98$, so $n_3 = 99$. $P_3$ gets $0$ yes answers, which is even, so it accepts, and $B_3 = B_2$. Each machine is wrong on its input (@fig:phie-separation).
:::

::: figure fig:phie-separation {fig=d14-phie-separation width=0.95}
The first three stages of the construction of $B$ for the machines of @ex:phie-stages, on a logarithmic axis of lengths. Stage $i$ works at the length $n_i$, and its questions have length at most $p_i(n_i)$, which is $6$, $98$ and $39\,204$. The next stage starts above this bound, so it cannot change the earlier answers. The filled words $001$ and $0000111$ are in $B$.
:::

The program below runs the stages against a list of machines given as functions with an oracle and a bound. The function `below(b, n)` tells if $b < 2^n$, without an overflow for large $n$. The tests check the stages against an exhaustive search for the least word not asked, and they run each machine again with the final $B$.

```go file=examples/D14/hierarchy/stages.go region=stages
// Stages runs the construction of B against the machines ms. It returns the lengths n_i and
// the set B, with words written as strings of 0 and 1.
func Stages(ms []Machine) ([]int, map[string]bool) {
    b := map[string]bool{}
    var lengths []int
    low := 0 // n_i must be larger than low
    for _, m := range ms {
        n := low + 1
        for !below(m.Bound(n), n) {
            n++
        }
        asked := map[string]bool{}
        oracle := func(w string) bool { asked[w] = true; return b[w] }
        if !m.Run(n, oracle) {
            b[leastNotAsked(n, asked)] = true
        }
        lengths = append(lengths, n)
        low = max(n, m.Bound(n))
    }
    return lengths, b
}
```

The construction diagonalizes. Diagonalization runs machines as black boxes, and so it relativizes. Part 2 shows that it cannot prove $\mathrm{P} = \mathrm{NP}$, and Part 1 that it cannot prove $\mathrm{P} \neq \mathrm{NP}$. The same holds for the levels: the proofs that use only simulation and diagonalization cannot separate $\Sigma_2^p$ from $\Sigma_1^p$ (@exr:phie-simulation). Chapter 9 gives more oracles, and Chapter 10 a result whose proof does not relativize.

::: check chk:phie-two-oracles
1. In @ex:phie-stages, what is $n_2$ if $p_2(n) = 4n^2$?
2. Why does @eq:phie-stage need $n_i > p_j(n_j)$ for all $j < i$, and not only for $j = i - 1$?
3. In stage 1 of @ex:phie-stages, which word goes into $B$ if $P_1$ asks both $000$ and $001$ and rejects?
:::
