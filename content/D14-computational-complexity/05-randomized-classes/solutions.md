---
title: Solutions
---

## Check yourself

::: answer chk:bppr-opening
1. Each entry of $Dr$ is $r_1 + r_2 + r_3$. It is $0$ only for $r = (0, 0, 0)$. So one vector does not find an error.
2. For a fixed $r \neq 0$ there are matrices $D \neq 0$ with $Dr = 0$. An opponent who knows $r$ can take $C = AB - D$ with such a $D$.
3. At most one of the ten values of $r_j$ gives $(Dr)_i = 0$. So the test finds the error with probability at least $\frac{9}{10}$.
:::

::: answer chk:bppr-classes
1. Yes. Run the machine $7$ times and accept if one run accepts. An $x \in A$ is missed with probability at most $0.9^7 = 0.478\ldots < \frac12$.
2. For $\mathrm{BPP}$ and $\mathrm{ZPP}$: exchange the answers "accept" and "reject". For $\mathrm{RP}$ the two conditions are different. For $\mathrm{PP}$ the value $\frac12$ goes to the wrong side.
3. With probability at most $\frac{1}{10}$, by the inequality of Markov.
:::

::: answer chk:bppr-amplify
1. The error is at most $\exp(-2k \cdot \frac{1}{16}) = e^{-k/8}$. This is less than $e^{-10}$ for $k = 81$.
2. Hoeffding's inequality needs independent variables. With the same coins all runs give the same answer, and the vote changes nothing.
3. $Y = A$ and $N = \overline{A}$.
:::

::: answer chk:bppr-identity
1. The gates $x$, $x \times x$, the square of this, the square again, and the sum of the last gate and $x$ give $x^8 + x$.
2. For each nonzero polynomial with the constant term $0$, for example $x_1$.
3. The value modulo $1$ is always $0$, so this round finds nothing. The theorem is not affected, because the proof counts only the rounds in which $k$ is a prime that does not divide $v$.
:::

::: answer chk:bppr-sigma-two
1. If $a$ is the missing word, then the two shifts miss a common word exactly if $a \oplus u_1 = a \oplus u_2$, that is, $u_1 = u_2$. These are $16$ of the $256$ pairs.
2. For members in the bound $2^m \cdot m^{-m} < 1$. For non-members in $m \cdot |S_x| < 2^m$.
3. The theorem gives $\mathrm{NP} \subseteq \mathrm{BPP} \subseteq \Pi_2^p$. But $\mathrm{NP} \subseteq \Pi_2^p$ holds without any hypothesis: put a quantifier $\forall$ in front whose word is not used.
:::

::: answer chk:bppr-walks
1. The matrix has all four entries $1$, with the eigenvalues $2$ and $0$. So $\lambda(G) = 0$.
2. The matrix is symmetric only for an undirected graph. The proof of the gap uses the orthonormal eigenvectors and the sums of squares. Also, in a directed graph the walk can leave the vertices from which $t$ can be reached.
3. A block starts where the block before it has ended, and this can be any vertex of $C$.
:::

::: answer chk:bppr-expanders
1. $e(S, V) = d |S|$ exactly, since the root in the first bound is $0$. This is the definition of a $d$-regular graph.
2. No. The second eigenvalue $2 \cos \frac{2 \pi}{n}$ tends to $2$, so $\lambda / d$ tends to $1$.
3. $n = 3$. The nine vertices have the numbers $0, \dots, 8$, and $s_0 = s_1 = s_2 = s_3 = 2$, $s_4 = 1$.
:::

::: answer chk:bppr-gabber-galil
1. In the row: $(0, 1)$, $(2, 1)$, and twice $(1, 1)$, because $2y + 1 = 3 \equiv 0$. In the column: $(1, 0)$, $(1, 2)$, and twice $(1, 1)$.
2. In $F(0, 0) = 0$. The point $(0, 0)$ is mapped to itself by all maps, and no weights help there.
3. Only item 1 of the last case gives more than $3.525$. There $K(z) = \frac{3}{\sqrt 2} \cos \alpha + \frac{2}{\sqrt 2} \cos \beta$, so $\alpha$ and $\beta$ are near $0$. These are the points for which $|a|$ and $|b|$ are small compared to $n$.
:::

::: answer chk:bppr-coins
1. The number $L$ of coins is at most $3 \log n$, so there are at most $n^3$ runs.
2. There are $2^{(\log n)^2} = n^{\log n}$ coin words, and the time is about $n^{\log n + 2}$. This is more than each polynomial.
3. Not by the theorems of this chapter. $\mathrm{PIT}$ is in $\mathrm{coRP}$, but it is not known to be complete for $\mathrm{BPP}$.
:::

::: answer chk:bppr-link-mixing
1. It is $1$. After one step the law is uniform. At time $0$ the distance is $\frac12 > \frac14$.
2. Without a loop $G$ can have two sides, as an edge or a cycle of even length. Then the walk changes the side at each step, and its law never comes near the uniform one.
:::

## Exercises

::: solution exr:bppr-freivalds-error
1. In the proof of @prop:bppr-freivalds, fix all entries but $r_j$. At most one of the $2^b$ values of $r_j$ makes $(Dr)_i = 0$. So a test misses the error with probability at most $2^{-b}$.
2. One test makes $3n^2$ multiplications, that is $3 \cdot 10^6$, and $30$ tests make $9 \cdot 10^7$. Both have an error of at most $2^{-30}$. But with $b = 30$ the numbers in $Br$ and $A(Br)$ are longer by $30$ binary digits. On a computer with words of $64$ bits, one test with a large $b$ is faster as long as the numbers fit into a word.
:::

::: solution exr:bppr-rp-closure
Let $M_A$ and $M_B$ be the machines. For the union run both, with new coins, and accept if one accepts. An $x \in A \cup B$ is accepted with probability at least $\frac12$ by one of them. An $x$ outside both is never accepted.

For the intersection run $M_A$ twice and $M_B$ twice. Accept if at least one run of $M_A$ and at least one run of $M_B$ accept. For $x \in A \cap B$ this happens with probability at least $\frac34 \cdot \frac34 = \frac{9}{16} > \frac12$. If $x$ is not in one of the sets, its machine never accepts.
:::

::: solution exr:bppr-bpp-complement
Exchange the accepting and the rejecting state. For $\mathrm{BPP}$ the probability of acceptance becomes $1 - q$, and $q \geq \frac23$ and $q \leq \frac13$ exchange their roles. For $\mathrm{ZPP}$ the answer "?" stays, and the other two answers are still never wrong.

For $\mathrm{RP}$ the new machine accepts an $x \notin A$ always, but it can accept an $x \in A$ too, with probability up to $\frac12$. For $\mathrm{PP}$ the new machine accepts $x \notin A$ with probability at least $\frac12$, but the definition asks for more than $\frac12$.
:::

::: solution exr:bppr-runs
The error is at most $e^{-2k/36} = e^{-k/18}$. We need $\frac{k}{18} \geq 9 \ln 10 = 20.72\ldots$, so $k \geq 373.02$. So $374$ runs are enough.

The function `VoteError` gives exact values. For odd $k$ the error falls when $k$ grows, and the first odd $k$ with an error of at most $10^{-9}$ is $305$. The test `TestVote` checks this.
:::

::: solution exr:bppr-weak-rp
1. Run the machine $n$ times and accept if one run accepts. For $x \in A$ all runs reject with probability at most $\bigl( 1 - \frac1n \bigr)^n \leq \frac1e < \frac12$. An $x \notin A$ is never accepted.
2. Take $n^c$ runs. Then $\bigl( 1 - n^{-c} \bigr)^{n^c} \leq \frac1e$.
3. One needs about $2^n$ runs, and this is not polynomial. In fact, each set in $\mathrm{NP}$ has a machine that never accepts wrongly and accepts each member with probability at least $2^{-q(n)}$ for a polynomial $q$: choose a certificate with coins.
:::

::: solution exr:bppr-zpp-root
1. There are $\frac{p - 1}{2}$ numbers that are not squares, and all are below $p \leq 2^\tau$. Since $\tau$ is least and $p$ is odd, $2^\tau < 2p$. For $p = 3$ we have $2^\tau = 4$ and the probability is $\frac14$. For $p \geq 5$ it is more than $\frac{p - 1}{4p} \geq \frac15$. In each case it is at least $\frac16$.
2. The machine first tests if $p$ is a prime, in polynomial time [@agrawal2004], and if $a$ is a nonzero square, by $a^{(p - 1)/2} \equiv 1$. If not, it rejects. Then it chooses $z$ up to $4$ times and tests each $z$ with the power $z^{(p - 1)/2}$. If no choice is good, it answers "?". This has probability at most $\bigl( \frac56 \bigr)^4 = 0.482\ldots < \frac12$. With a good $z$ it computes a square root $b$ with Tonelli's algorithm. The two square roots are $b$ and $p - b$. It takes the smaller one and looks at the digit number $i$. This answer is always right.
3. The number of choices until the first good $z$ has a mean of at most $6$. So the expected time is at most six times the time of one choice with its test, and the time for the rest.
:::

::: solution exr:bppr-np-in-bpp
$\mathrm{RP} \subseteq \mathrm{NP}$ holds always. $\mathrm{RP}$ is closed under reductions in polynomial time, so for the other inclusion it is enough to show $\mathrm{SAT} \in \mathrm{RP}$ [@ko1982].

Let $M$ be a machine for $\mathrm{SAT} \in \mathrm{BPP}$. Let $\varphi$ have $m \geq 1$ variables. By a vote of enough runs, a number polynomial in $m$, we get a machine $M'$ with an error of at most $\frac{1}{2m}$ on each question below.

The new machine sets the variables one after another. When $x_1, \dots, x_{i - 1}$ have values, it asks $M'$ if the formula with these values and $x_i = 1$ can be satisfied. If the answer is yes, it puts $x_i = 1$, otherwise $x_i = 0$. At the end it computes the value of $\varphi$ for the assignment, and it accepts exactly if this is true.

If $\varphi$ cannot be satisfied, it never accepts. Let $\varphi$ be satisfiable. If all $m$ answers of $M'$ are right, then at each step the formula stays satisfiable, and the assignment at the end is good. Consider the first question with a wrong answer. Up to there the questions are the ones of the run without errors, which are $m$ fixed formulas. So by the union bound the probability of a wrong answer is at most $m \cdot \frac{1}{2m} = \frac12$.
:::

::: solution exr:bppr-pp-complement
1. Let $N$ of the $2^m$ coin words lead $M$ to acceptance. The new machine accepts with probability $q' = \frac{N}{2^m} \bigl( 1 - 2^{-m} \bigr)$. If $x \in A$, then $N \geq 2^{m - 1} + 1$ and
$$ q' \geq \Bigl( \frac12 + 2^{-m} \Bigr) \bigl( 1 - 2^{-m} \bigr) = \frac12 + 2^{-m - 1} - 2^{-2m} > \frac12 , $$
because $m + 1 < 2m$. If $x \notin A$, then $N \leq 2^{m - 1}$ and $q' \leq \frac12 (1 - 2^{-m}) < \frac12$.
2. Exchange the two answers of the new machine. It accepts $x$ with probability $1 - q'$. This is greater than $\frac12$ exactly for $x \notin A$. A machine with fewer than two coins can toss two more that it does not use.
:::

::: solution exr:bppr-promise
1. *In $\mathrm{prBPP}$.* A machine with coins simulates $M$ on $x$ for at most $t$ steps, and it takes the coins of $M$ from its own coins. It keeps the state, the heads and the visited cells of $M$ as one word. In $t$ steps $M$ visits at most $t$ cells of each tape, so this word has a length polynomial in $|\langle M, x, 1^t \rangle|$. For each step it searches the table of $M$ and writes the word again, in time polynomial in this length. It accepts if $M$ accepts within this time, and it rejects in all other cases. The probability is the one in the definition of $Y$ and $N$, and the time is polynomial in the length of $\langle M, x, 1^t \rangle$.

*A reduction.* Let $(Y', N')$ be in $\mathrm{prBPP}$ with a machine $M$ that halts within $p(n)$ steps. The function $x \mapsto \langle M, x, 1^{p(|x|)} \rangle$ is computable in polynomial time, since $M$ is fixed and $p$ is a polynomial. It maps $Y'$ into $Y$ and $N'$ into $N$.

2. A machine for the set $Y$ must reject *all* other words with probability at least $\frac23$, also a word $\langle M, x, 1^t \rangle$ for which $M$ accepts with probability $\frac12$ or $0.6$. The simulation accepts such words with probability $\frac12$ or $0.6$.
:::

::: solution exr:bppr-bpp-bpp
The inclusion $\mathrm{BPP} \subseteq \mathrm{BPP}^A$ holds, since a machine need not ask. Let $M$ be an oracle machine that decides $B$ with the oracle $A$ in time $p(n)$. A majority vote brings its error to at most $\frac16$; the proof of @thm:bppr-amplification does not change with an oracle. So let $M$ have this error, still with $p(n)$ for the time.

Let $M_A$ be a machine for $A \in \mathrm{BPP}$. By a vote with polynomially many runs we get an error of at most $\frac{1}{6 p(n)}$ on each question of length at most $p(n)$. The new machine simulates $M$ on $x$. In place of a question to the oracle it uses this vote.

Fix the coins of $M$. With right answers $M$ asks at most $p(n)$ questions, and these are fixed words. If some answer of the vote is wrong, then the first wrong one is an answer to one of these questions. By the union bound this has probability at most $p(n) \cdot \frac{1}{6 p(n)} = \frac16$. So the new machine is wrong with probability at most $\frac16 + \frac16 = \frac13$, and $B \in \mathrm{BPP}$.
:::

::: solution exr:bppr-mixing-same
1. The average is $\frac{e(S, S)}{|S|}$. By @lem:bppr-mixing with $T = S$,
$$ e(S, S) \leq \frac{d |S|^2}{n} + \lambda |S| \Bigl( 1 - \frac{|S|}{n} \Bigr) . $$
Divide by $|S|$: the average is at most $\lambda + (d - \lambda) \frac{|S|}{n}$.
2. The count is $\frac{24}{5} = 4.8$ edges at each vertex. The bound is $5.325 + \frac{8 - 5.325}{5} = 5.86$.
3. Let $S$ be the set of the $m$ vertices of a complete subgraph. The average is $m - 1$. So $m \bigl( 1 - \frac{d - \lambda}{n} \bigr) \leq \lambda + 1$, and
$$ m \leq \frac{(\lambda + 1) \, n}{n - d + \lambda} . $$
For large $n$ this is about $\lambda + 1$.
:::

::: solution exr:bppr-diameter
1. By @lem:bppr-converge the probability to be at $v$ after $t$ steps from $u$ is at least $\frac1n - \sigma^t > 0$. So there is a walk of $t$ steps.
2. Let $t$ be the least integer with $t > \frac{\ln n}{\ln(1/\sigma)}$. Then $\sigma^t < \frac1n$, and $t \leq \frac{\ln n}{\ln(1/\sigma)} + 1$. The distance is at most the length of a walk.
3. By @thm:bppr-gabber-galil and @lem:bppr-converge we can use $\sigma = \frac{5 \sqrt 2}{8} = 0.88388$. With $\ln 10^6 = 13.816$ and $\ln \frac1\sigma = 0.12343$ the quotient is $111.9$. So two of the million vertices have a distance of at most $112$.
:::

::: solution exr:bppr-independent
1. The first bound of @lem:bppr-mixing with $T = S$ and $e(S, S) = 0$ gives $\frac{d |S|^2}{n} \leq \lambda |S| \bigl( 1 - \frac{|S|}{n} \bigr)$. For $S \neq \emptyset$ divide by $|S|$: $(d + \lambda) \frac{|S|}{n} \leq \lambda$.
2. With $\lambda = 5.3254$ the bound is $25 \cdot \frac{5.3254}{13.3254} = 9.99$, so $|S| \leq 9$. A vertex $(x, y)$ of $G_5$ has a loop exactly if $2y$, $2y + 1$, $2x$ or $2x + 1$ is $0$ modulo $5$, that is, if $x$ or $y$ is $0$ or $2$. So only the nine vertices with $x, y \in \{1, 3, 4\}$ can be in $S$. A search through the subsets of these nine vertices shows that the maximum is $4$, for example $(1, 3)$, $(1, 4)$, $(3, 1)$, $(4, 1)$.
:::

::: solution exr:bppr-matching
1. Let $x_1, \dots, x_m$ be the eigenvalues, and let $E(t) = \prod_j (1 + x_j t) = \sum_k e_k t^k$. As formal power series in $t$,
$$ \frac{E'(t)}{E(t)} = \sum_j \frac{x_j}{1 + x_j t} = \sum_{i \geq 1} (-1)^{i - 1} p_i \, t^{i - 1} , \qquad p_i = \sum_j x_j^i , $$
and $\sum_j x_j^i$ is the trace of $X^i$. Compare the coefficients of $t^{k - 1}$ in $E'(t) = E(t) \cdot \sum_i (-1)^{i-1} p_i t^{i-1}$.
2. Put $E_k = k! \, e_k$. Multiply the identity by $(k - 1)!$:
$$ E_k = \sum_{i = 1}^k (-1)^{i - 1} \frac{(k - 1)!}{(k - i)!} \, E_{k - i} \, p_i , \qquad E_0 = 1 . $$
All factors are integers. The circuit computes $X^2, \dots, X^m$ with $O(m^4)$ gates, then the traces $p_i$, and then $E_1, \dots, E_m$ with $O(m^2)$ products. The integer factors are at most $m^m$ and have $O(m \log m)$ binary digits. Each is computed from the constant $1$ with $O(m \log m)$ gates by doubling and adding. So the size is polynomial in $m$, and $E_m = m! \, e_m = m! \det X$.
3. Let $G$ have $m$ vertices. Put the entries of its Tutte matrix, $0$ or $\pm x_{ij}$, into the circuit. The result is $m! \det T(G)$. By @thm:gmx-tutte-matrix it is a nonzero polynomial exactly if $G$ has a perfect matching. So $G \mapsto C_G$ is a reduction, computable in polynomial time, of the graphs without a perfect matching to $\mathrm{PIT}$. By @thm:bppr-pit the set of these graphs is in $\mathrm{coRP}$, and the set of the graphs with a perfect matching is in $\mathrm{RP}$.

@alg:gmx-tutte-test computes the rank by elimination modulo a prime, where it can divide. This is much faster. The identity test needs no division and no known prime, and it uses nothing about determinants but the small circuit.
:::

::: solution exr:bppr-gap-diameter
1. In the proof of @lem:bppr-walk-gap for the upper end, take a shortest path from $a$ to $b$. It has $l \leq \Delta$ edges, and $\frac1n \leq l (d - \mu)$. So $d - \mu \geq \frac{1}{n \Delta}$. No loop is needed for this part.
2. For a unit eigenvector $f$, the formula for the lower end gives $d + \mu \geq 2 \sum_v \ell_v f_v^2 \geq 2$. So
$$ \lambda(G) \leq d - \min \Bigl( 2, \frac{1}{n \Delta} \Bigr) = d - \frac{1}{n \Delta} . $$
3. The graph is $(m - 1)$-regular with $2m$ vertices. *The distances.* Let $w$ and $w'$ be other vertices of the two parts. In one part the only pair without an edge is $u, v$ or $u', v'$, with distance $2$. The path $w, u, u', w'$ has length $3$, and so do $u, u', w', v'$ and $v, v', w', u'$. The other pairs are nearer. The distance from $w$ to $w'$ is $3$, since each path must use $uu'$ or $vv'$. So $\Delta = 3$.

*The gap.* Let $f = 1$ on the first part and $f = -1$ on the second. This is orthogonal to $\mathbf{1}$, and $\|f\|^2 = 2m$. In @eq:bppr-dirichlet only the edges $uu'$ and $vv'$ count, each with $4$. So $\langle (d I - A) f, f \rangle = 8$. Write $f$ in the basis of the eigenvectors other than the first. Then $\frac{8}{2m}$ is a mean of the numbers $d - \mu$ with weights, so some $d - \mu$ is at most $\frac4m$.
:::

::: solution exr:bppr-lower-bound
A. Nilli [@nilli1991] proves a sharper bound for the second largest eigenvalue. The following count is enough for $\lambda$, the largest absolute value.

*Closed walks.* Fix a vertex $v$ and $k \geq 1$. The entry of $A^{2k}$ at $(v, v)$ is the number of walks of length $2k$ from $v$ to $v$, where a walk is a sequence of edges. We find many of them. Take a sequence of $2k$ signs, $k$ times "forward" and $k$ times "back", in which no beginning has more "back" than "forward". The number of these sequences is the Catalan number $C_k = \frac{1}{k + 1} \binom{2k}{k}$. The walk keeps a stack of the edges that it used forward and has not yet used back. At "back" it uses the top edge of the stack again and removes it. At "forward" it uses an edge at the present vertex that is not the top edge of the stack, and puts it on the stack. There are at least $d - 1$ choices. At the end the stack is empty and the walk is at $v$. This works also for loops and for parallel edges.

From the sequence of edges we can find the signs: a step is "back" exactly if it uses the top edge of the stack. So different choices give different walks, and the entry is at least $C_k (d - 1)^k$.

*The trace.* The trace of $A^{2k}$ is the sum of the numbers $\mu^{2k}$ over all eigenvalues. So
$$ d^{2k} + (n - 1) \lambda^{2k} \geq n \, C_k (d - 1)^k . $$
Let $k$ be the largest integer with $d^{2k} \leq n$. For $n \geq d^2$ we have $k \geq 1$. Then $C_k (d - 1)^k \geq 2$, since $d \geq 3$, and
$$ \lambda^{2k} \geq C_k (d - 1)^k - \frac{d^{2k}}{n} \geq C_k (d - 1)^k - 1 \geq \frac12 C_k (d - 1)^k . $$
The number $\binom{2k}{k}$ is the largest of the $2k + 1$ numbers $\binom{2k}{i}$, whose sum is $4^k$. So $C_k \geq \frac{4^k}{(k + 1)(2k + 1)}$, and
$$ \lambda \geq 2 \sqrt{d - 1} \; \bigl( 2 (k + 1)(2k + 1) \bigr)^{-1/(2k)} . $$
When $n$ grows, $k$ grows without bound, and the last factor tends to $1$. It depends only on $n$ and $d$, and we call it $1 - \varepsilon_n$. For $n < d^2$ put $\varepsilon_n = 1$.
:::

::: solution exr:bppr-eigenvalues
The function `OtherEigenvalue` of `examples/D14/random` gives the values of @fig:bppr-eigenvalues. Some of them are:

| $n$ | $2$ | $4$ | $6$ | $7$ | $8$ | $9$ | $10$ | $16$ | $20$ | $40$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lambda(G_n)$ | $4$ | $4.828$ | $5.545$ | $5.777$ | $5.623$ | $5.850$ | $5.894$ | $6.054$ | $6.145$ | $6.356$ |

They do not always increase: the value for $n = 8$ is less than that for $n = 7$. The largest value up to $40$ is $6.358$, for $n = 39$, and the bound $5 \sqrt 2$ is $7.071$.
:::

::: solution exr:bppr-lean
The variables $X_i - \mathbb{E}[X_i]$ are independent. Each lies in an interval of length $1$, so Hoeffding's lemma applies with the constant $\frac14$. If the sum of the $X_i$ is at least $\frac k2$, then the sum of the new variables is at least $k(\frac12 - p)$.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory

theorem vote_error {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hind : iIndepFun X μ) (hm : ∀ i, Measurable (X i))
    (h01 : ∀ i ω, X i ω ∈ Set.Icc (0 : ℝ) 1) (p : ℝ) (hp : p ≤ 1 / 2)
    (hX : ∀ i, μ[X i] ≤ p) (k : ℕ) :
    μ.real {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ≤
      Real.exp (-2 * k * (1 / 2 - p) ^ 2) := by
  have hshift (c : ℕ → ℝ) : iIndepFun (fun i ω => X i ω - c i) μ :=
    hind.comp (fun i x => x - c i) (fun i => measurable_id.sub_const (c i))
  have hind' : iIndepFun (fun i ω => X i ω - μ[X i]) μ := hshift fun i => μ[X i]
  have hsub : ∀ i < k,
      HasSubgaussianMGF (fun ω => X i ω - μ[X i]) ((‖(1 : ℝ) - 0‖₊ / 2) ^ 2) μ :=
    fun i _ => hasSubgaussianMGF_of_mem_Icc (hm i).aemeasurable (.of_forall (h01 i))
  have hε : 0 ≤ (k : ℝ) * (1 / 2 - p) := mul_nonneg k.cast_nonneg (by linarith)
  have key := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun hind' hsub hε
  have hc : (((‖(1 : ℝ) - 0‖₊ / 2) ^ 2 : NNReal) : ℝ) = 1 / 4 := by
    push_cast
    norm_num
  rw [hc] at key
  have hset : {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ⊆
      {ω | (k : ℝ) * (1 / 2 - p) ≤ ∑ i ∈ Finset.range k, (X i ω - μ[X i])} := by
    intro ω hω
    have hsum : ∑ i ∈ Finset.range k, μ[X i] ≤ k * p := by
      simpa using Finset.sum_le_card_nsmul (Finset.range k) (fun i => μ[X i]) p (fun i _ => hX i)
    simp only [Set.mem_ofPred_eq, Finset.sum_sub_distrib] at hω ⊢
    linarith
  refine (measureReal_mono hset).trans (key.trans (le_of_eq ?_))
  congr 1
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  · have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
    rw [div_eq_iff (by positivity)]
    ring
```
:::
