---
title: Smaller errors
---

Why the number $\frac23$ in the definition of $\mathrm{BPP}$? Nothing depends on it. We run the machine many times and take the answer of the majority. This [[error-reduction|**error reduction**]] turns a small advantage over a coin into near certainty.

::: theorem thm:bppr-amplification (Majority vote) {lean="none: Mathlib has no classes defined by coins; @exr:bppr-lean states the bound for the vote"}
Let $c, d \geq 1$ be integers, and let $M$ be a probabilistic machine that runs in polynomial time. Suppose that for each input $x$ of length $n \geq 2$ the answer of $M$ about "$x \in A$" is wrong with probability at most $\frac12 - n^{-c}$. Then there is a probabilistic machine that runs in polynomial time and is wrong on each such $x$ with probability less than $2^{-n^d}$. It runs $M$ exactly $n^{2c + d}$ times.
:::

::: proof
*The machine.* On $x$ with $n = |x| \geq 2$ it runs $M$ on $x$ for $k = n^{2c + d}$ times, each time with new coins, and counts the acceptances. It accepts if more than $\frac{k}{2}$ runs accept, and rejects otherwise. One counter keeps the number of runs, and one the number of acceptances. The time is polynomial in $n$.

*The error.* Let $X_i = 1$ if run $i$ gives the wrong answer, and $X_i = 0$ otherwise. Let $S = X_1 + \dots + X_k$. If the machine errs, then $S \geq \frac{k}{2}$, also after a tie. The $X_i$ are independent, and $\mathbb{E}[S] \leq k \bigl( \frac12 - n^{-c} \bigr)$. So $S - \mathbb{E}[S] \geq k n^{-c}$. By Hoeffding's inequality (@thm:hoeffding), with all $X_i$ between $0$ and $1$,
$$ \Pr[\text{error}] \leq \exp \Bigl( - \frac{2 (k n^{-c})^2}{k} \Bigr) = \exp \bigl( -2 k n^{-2c} \bigr) = e^{-2 n^d} < 2^{-n^d} . $$
:::

There are only three words of length less than $2$, and the machine can have their answers in a table.

So in the definition of $\mathrm{BPP}$ we can put $\frac12 - n^{-c}$ or $2^{-n^d}$ in place of $\frac13$, and the class does not change. An error of $2^{-100}$ is smaller than the probability that a computer fails during the run.

::: example ex:bppr-vote (One hundred and one runs)
Let the error of one run be exactly $\frac13$. The majority of $101$ runs is wrong if at least $51$ of them are wrong:
$$ \sum_{i = 51}^{101} \binom{101}{i} \Bigl( \frac13 \Bigr)^i \Bigl( \frac23 \Bigr)^{101 - i} = 0.000272\ldots $$
Hoeffding's inequality gives $\exp(-2 \cdot 101 \cdot \frac{1}{36}) = 0.00366$. This is more than ten times larger, but it falls at an exponential rate too (@fig:bppr-majority).
:::

::: figure fig:bppr-majority {fig=d14-bppr-majority width=0.9}
The error of a majority vote with $k$ runs, for odd $k$, if each run is wrong with probability $\frac13$. The vertical scale is logarithmic. The dots are exact values, and the line is Hoeffding's bound $e^{-k/18}$.
:::

The exact values come from this function, with fractions of large integers.

```go file=examples/D14/random/random.go region=vote
// VoteError is the exact probability that at least half of k independent runs are
// wrong, if each run is wrong with probability p.
func VoteError(k int, p *big.Rat) *big.Rat {
    q := new(big.Rat).Sub(big.NewRat(1, 1), p)
    sum := new(big.Rat)
    for i := (k + 1) / 2; i <= k; i++ {
        term := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k), int64(i)))
        term.Mul(term, power(p, i))
        sum.Add(sum, term.Mul(term, power(q, k-i)))
    }
    return sum
}
```

For $\mathrm{RP}$ no vote is needed. Run $M$ for $k$ times and accept if at least one run accepts. A set member is missed with probability at most $2^{-k}$, and a non-member is never accepted. The same rule shows that in the definition of $\mathrm{RP}$ we can put $n^{-c}$ in place of $\frac12$ (@exr:bppr-weak-rp).

For $\mathrm{PP}$ the method fails. There the advantage can be $2^{-p(n)}$ with a polynomial $p$, and the vote would need about $2^{2 p(n)}$ runs.

## A promise

A machine for $\mathrm{NP}$ needs no special property: *each* nondeterministic machine with a clock decides some set in $\mathrm{NP}$. So the words $\langle N, x, 1^t \rangle$ such that $N$ accepts $x$ within $t$ steps form an $\mathrm{NP}$-complete set. For $\mathrm{BPP}$ this breaks down. If a machine accepts some input with probability $\frac12$, it is not a machine for any set of $\mathrm{BPP}$. The gap between $\frac13$ and $\frac23$ is a promise about the machine on all inputs, and we cannot see from the table of the machine if the promise is kept. For questions of this kind there is a separate notion.

::: definition def:bppr-promise (Promise problem) {lean="none: Mathlib has no such classes"}
A [[promise-problem|**promise problem**]] is a pair $(Y, N)$ of disjoint sets of words. A machine *solves* it if it accepts the words in $Y$ and rejects the words in $N$. On all other words it can do anything. The problem $(Y, N)$ is in $\mathrm{prBPP}$ if a probabilistic machine that runs in polynomial time accepts each $x \in Y$ with probability at least $\frac23$ and each $x \in N$ with probability at most $\frac13$. A *reduction* from $(Y, N)$ to $(Y', N')$ is a function $f$ that is computable in polynomial time, with $f(Y) \subseteq Y'$ and $f(N) \subseteq N'$.
:::

A set $A$ is the promise problem $(A, \overline{A})$ in which the promise is empty. Now the usual construction works.

::: proposition prop:bppr-promise-complete (A complete promise problem) {lean="none: Mathlib has no such classes"}
Let $Y$ be the set of the words $\langle M, x, 1^t \rangle$ for which the probabilistic machine $M$ accepts $x$ within $t$ steps with probability at least $\frac23$, and let $N$ be the same with "at most $\frac13$". Then $(Y, N)$ is in $\mathrm{prBPP}$, and each problem in $\mathrm{prBPP}$ has a reduction to it.
:::

The proof is @exr:bppr-promise. Is there also a *set* that is complete for $\mathrm{BPP}$ under $\leq_p$? If $\mathrm{BPP} = \mathrm{P}$, then yes: each set in $\mathrm{P}$ other than $\emptyset$ and $\{0, 1\}^*$ is complete. Without this hypothesis no such set is known on 25 December 2026. For the same reason there is no known hierarchy theorem for the time of machines with bounded error. The proof of Chapter 1 needs a list of all machines, and here only the machines that keep the promise may be on the list.

::: check chk:bppr-amplify
1. One run is wrong with probability at most $\frac14$. Use Hoeffding's inequality to find how many runs make the error of the vote less than $e^{-10}$.
2. Why does the proof of the theorem need new coins for each run?
3. Let $A$ be a set in $\mathrm{BPP}$. What are the sets $Y$ and $N$ if we see $A$ as a promise problem?
:::
