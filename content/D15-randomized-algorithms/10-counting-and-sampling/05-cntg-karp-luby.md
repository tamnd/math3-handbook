---
title: The scheme of Karp and Luby
---

A *literal* is a Boolean variable $x_r$ or its negation $\neg x_r$. A *clause* here is a conjunction of literals, such as $x_1 \wedge \neg x_2 \wedge x_5$, and a formula in *disjunctive normal form* is a disjunction $C_1 \vee \dots \vee C_m$ of clauses. An assignment of the values $0$ and $1$ to $x_1, \dots, x_n$ satisfies the formula if it satisfies at least one clause. We want the number of satisfying assignments.

To decide whether a formula in disjunctive normal form has a solution is easy: it has one exactly when some clause does not contain both a variable and its negation. Counting the solutions is $\#\mathrm{P}$-complete. Indeed, if $\varphi$ is a formula in conjunctive normal form, then $\neg \varphi$ is a formula in disjunctive normal form with one clause for each clause of $\varphi$. Its number of solutions is $2^n$ minus the number of solutions of $\varphi$ (D14 Chapter 7). A clause with $w$ literals and no contradiction has exactly $2^{n - w}$ solutions, since the other $n - w$ variables are free. The difficulty is that the clauses overlap. The plain Monte Carlo estimator fails when the solutions are few (@pit:cntg-additive). The method of Karp and Luby samples only among the solutions, and it removes the overlaps by a rule that counts each solution once [@karplubymadras1989].

## The union of sets

The method works for any union of sets with three properties. Let $S_1, \dots, S_m$ be finite sets. Suppose that we know each size $|S_j|$, that we can draw a uniform element of each $S_j$, and that for an element $a$ and an index $i$ we can test whether $a \in S_i$. We want the size of $S = S_1 \cup \dots \cup S_m$.

::: algorithm alg:cntg-karp-luby (The estimator of Karp and Luby) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Input: the sets $S_1, \dots, S_m$, given by their sizes, uniform samplers and tests of membership, and a number $N$ of trials. Output: an estimate $Z$ of $|S_1 \cup \dots \cup S_m|$.

1. Compute $W = |S_1| + \dots + |S_m|$. If $W = 0$, output $0$ and stop.
2. Repeat $N$ times: draw $j$ with probability $|S_j|/W$, draw a uniform element $a$ of $S_j$, and record a hit if $a \notin S_i$ for all $i < j$.
3. Let $H$ be the number of hits, and output $Z = W H/N$.
:::

This is a Monte Carlo algorithm: it stops after $N$ trials, and its output can be far from the truth, with a small probability.

::: theorem thm:cntg-karp-luby (Karp and Luby) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the trials as independent Bernoulli variables"}
Let $S = S_1 \cup \dots \cup S_m$ with $W > 0$. Then one trial of @alg:cntg-karp-luby records a hit with the probability $p = |S|/W \ge 1/m$, and $\mathbb{E} Z = |S|$. If $0 < \varepsilon \le 1$ and $N \ge 4m/\varepsilon^2$, then
$$
\mathbb{P}\big(|Z - |S|| \ge \varepsilon |S|\big) \le \tfrac14 .
$$
So the median of $2k + 1 \ge 8 \ln(1/\delta)$ independent runs with $N = \lceil 4m/\varepsilon^2 \rceil$ is an $(\varepsilon, \delta)$ estimate of $|S|$.
:::

::: proof
Let $U$ be the set of the pairs $(j, a)$ with $1 \le j \le m$ and $a \in S_j$. It has $W$ elements. A trial draws the pair $(j, a)$ with the probability
$$
\frac{|S_j|}{W} \cdot \frac{1}{|S_j|} = \frac{1}{W} ,
$$
so it draws a uniform element of $U$. Call $(j, a)$ **first** if $j$ is the least index with $a \in S_j$. Each $a \in S$ has exactly one first pair, and the trial records a hit exactly when it draws a first pair. So there are $|S|$ first pairs, and $p = |S|/W$. Each $a \in S$ lies in at most $m$ of the sets, so $W \le m|S|$ and $p \ge 1/m$.

The trials are independent, so $H$ has the binomial law with the parameters $N$ and $p$. Hence $\mathbb{E} Z = W p = |S|$ and
$$
\frac{\operatorname{Var} Z}{|S|^2} = \frac{W^2 p (1 - p)}{N W^2 p^2}
    = \frac{1 - p}{N p} \le \frac{m}{N} \le \frac{\varepsilon^2}{4} .
$$
Chebyshev's inequality (@thm:chebyshev-inequality) with the deviation $\varepsilon |S|$ gives the probability at most $\frac14$. The median trick (@prop:bins-median-trick) with $\theta = |S|$ and the error $\varepsilon |S|$ gives the last claim.
:::

The proof never needs the sizes of the intersections. The rule of the first index counts each element of $S$ once, and the share of the first pairs is at least $1/m$, however much the sets overlap. So the number of trials depends on $m$ and $\varepsilon$, and not on $n$.

## Formulas in disjunctive normal form

For a formula in disjunctive normal form, drop the clauses that contain a variable and its negation, since they have no solutions. Let $S_j$ be the set of assignments that satisfy $C_j$, and let $w_j$ be the number of its literals. Then $|S_j| = 2^{n - w_j}$. A uniform element of $S_j$ fixes the literals of $C_j$ and draws the other variables with fair coins. The test $a \in S_i$ checks the literals of $C_i$. So one trial takes $O(mn)$ steps, and the median of $\lceil 8 \ln(1/\delta) \rceil$ runs, rounded up to an odd number, takes
$$
O\Big(\frac{m^2 n}{\varepsilon^2} \ln \frac1\delta\Big)
$$
steps. This is a fully polynomial randomized approximation scheme for the number of solutions. The program stores an assignment as the bits of a word, and a clause as two masks, the variables that must be $1$ and those that must be $0$.

```go file=examples/D15/counting/dnf.go region=kl-trial
// trial draws a clause j with the chance |S_j|/sum, a uniform assignment a in
// S_j, and reports whether j is the first clause that a satisfies.
func (k *klSampler) trial(rng *rand.Rand) bool {
    u := rng.Int64N(k.tot)
    j := sort.Search(len(k.cum), func(i int) bool { return k.cum[i] > u })
    c := k.f.Clauses[j]
    free := (uint64(1)<<uint(k.f.N) - 1) &^ (c.Pos | c.Neg)
    a := c.Pos | (rng.Uint64() & free)
    for i := 0; i < j; i++ {
        if k.f.Clauses[i].Sat(a) {
            return false
        }
    }
    return true
}

```

::: example ex:cntg-kl-three (Three clauses and four variables)
Take the formula
$$
(x_1 \wedge x_2) \vee (x_3 \wedge \neg x_2) \vee (x_3 \wedge x_4)
$$
in the variables $x_1, \dots, x_4$. Each clause has two literals, so $|S_1| = |S_2| = |S_3| = 4$ and $W = 12$. The first two clauses have no common solution, since one needs $x_2 = 1$ and the other $x_2 = 0$. The solutions of $S_1 \cap S_3$ have $x_1 = x_2 = x_3 = x_4 = 1$, one assignment. The solutions of $S_2 \cap S_3$ have $x_2 = 0$ and $x_3 = x_4 = 1$, two assignments. So inclusion and exclusion give $|S| = 12 - 1 - 2 = 9$, and $p = \frac{9}{12} = \frac34$ (@fig:cntg-karp-luby).

For $\varepsilon = \frac14$ and $\delta = \frac{1}{20}$ the theorem asks for $N = \lceil 4 \cdot 3 \cdot 16 \rceil = 192$ trials in each run, and for $25$ runs, the least odd number above $8 \ln 20 \approx 23.97$. The program `TestNumbersKarpLubyExample` makes five runs with the generator `rand.NewPCG(2026, 50)` and gets $8.6875$, $9.25$, $8.375$, $8.5625$ and $9.8125$, all multiples of $\frac{12}{192} = \frac{1}{16}$. A full median of $25$ further runs gives $9.125$.
:::

::: figure fig:cntg-karp-luby {fig=d15-cntg-karp-luby width=0.85}
The $16$ assignments of $x_1, \dots, x_4$ for the formula of @ex:cntg-kl-three, as the cells of a square: the row gives $x_1 x_2$ and the column gives $x_3 x_4$. The three sets $S_1$, $S_2$ and $S_3$ are outlined, and each of the $9$ solutions carries the index of its first clause. The $3$ pairs that are not first lie in $S_3$.
:::

The program `TestNumbersKarpLubyRandom` draws $1000$ random formulas with $4$ to $12$ variables and $1$ to $8$ clauses of $1$ to $4$ literals, with the generator `rand.NewPCG(2026, 51)`. It compares the median estimator with $\varepsilon = \frac14$ and $\delta = \frac{1}{20}$ to the exact count. None of the $1000$ estimates has a relative error above $\frac14$, and the largest relative error is $0.0500$. The theorem allows about $50$ failures. Chebyshev's inequality and the median trick are far from tight here.

::: remark rem:cntg-fair-coins (Only fair coins)
To draw $j$ with probability $|S_j|/W$, a program draws a uniform integer $z$ in $[0, W)$ and finds $j$ by the running sums of the sizes. A machine with only fair coins can draw $b = \lceil \log_2 W \rceil$ bits, and so a uniform $z$ in $[0, 2^b)$. If $z \ge W$, count the trial as a miss. Then a hit has the probability $|S|/2^b \ge |S|/(2W) \ge 1/(2m)$, the estimate is $2^b H/N$, and twice as many trials suffice. D14 Chapter 7 proves the scheme in this form.
:::

::: check chk:cntg-karp-luby

1. In @ex:cntg-kl-three, list the three pairs $(j, a)$ that are not first.
2. Why does the scheme fail for a formula in conjunctive normal form, a conjunction of disjunctions?
:::
