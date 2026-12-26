---
title: Exercises
---

::: exercise exr:bppr-freivalds-error {level=1}
In Freivalds' test take the entries of $r$ uniformly from $\{0, 1, \dots, 2^b - 1\}$ in place of $\{0, 1\}$.

1. Show that one test misses an error with probability at most $2^{-b}$.
2. Compare one test with $b = 30$ and $30$ tests with $b = 1$ for $n = 1000$: how many multiplications does each make?
:::

::: exercise exr:bppr-rp-closure {level=1}
Let $A, B \in \mathrm{RP}$. Show that $A \cup B$ and $A \cap B$ are in $\mathrm{RP}$.
:::

::: exercise exr:bppr-bpp-complement {level=1}
Show that $\mathrm{BPP}$ and $\mathrm{ZPP}$ are closed under complement. Why does the same proof fail for $\mathrm{RP}$ and for $\mathrm{PP}$?
:::

::: exercise exr:bppr-runs {level=1}
Each run of a machine is wrong with probability at most $\frac13$. How many runs are enough, by Hoeffding's inequality, so that the majority is wrong with probability at most $10^{-9}$? Find with the function `VoteError` the least odd number of runs that is enough.
:::

::: exercise exr:bppr-weak-rp {level=2}
A machine that runs in polynomial time never accepts an $x \notin A$. It accepts each $x \in A$ of length $n \geq 1$ with probability at least $\frac1n$, so its error can be as large as $1 - \frac1n$.

1. Show that $A \in \mathrm{RP}$.
2. Show the same with $n^{-c}$ in place of $\frac1n$, for an integer $c \geq 1$.
3. What goes wrong with $2^{-n}$ in place of $\frac1n$?
:::

::: exercise exr:bppr-zpp-root {level=2}
Let $p$ be an odd prime. Exactly half of the numbers $1, \dots, p - 1$ are not squares modulo $p$, and $z$ is one of them exactly if $z^{(p - 1)/2} \equiv -1 \pmod p$. There is a deterministic algorithm (Tonelli) that runs in polynomial time and computes a square root of $a$ modulo $p$ from $p$, a square $a$ and a number $z$ that is not a square.

1. Let $2^\tau$ be the least power of two with $2^\tau \geq p$. Choose $z$ uniformly from $\{0, \dots, 2^\tau - 1\}$. Show that $z < p$ and $z$ is not a square modulo $p$ with probability at least $\frac16$.
2. Let $p$ be an odd prime and $a$ a nonzero square modulo $p$. Let $r$ be the smaller of its two square roots in $\{1, \dots, p - 1\}$. Let $A$ be the set of the triples $\langle p, a, i \rangle$ of this kind such that the binary digit number $i$ of $r$ is $1$. Show that $A \in \mathrm{ZPP}$.
3. Bound the expected number of choices of $z$ in a machine without a clock.
:::

::: exercise exr:bppr-np-in-bpp {level=2}
Show: if $\mathrm{NP} \subseteq \mathrm{BPP}$, then $\mathrm{NP} = \mathrm{RP}$. (Find a satisfying assignment one variable at a time.)
:::

::: exercise exr:bppr-pp-complement {level=2}
Let $M$ be a machine for $A \in \mathrm{PP}$ that uses $m \geq 2$ coins on $x$. A new machine runs $M$ and then tosses $m$ more coins. If all of these are $0$, it rejects. Otherwise it gives the answer of $M$.

1. Show that the new machine accepts $x$ with probability greater than $\frac12$ if $x \in A$, and with probability *less* than $\frac12$ if $x \notin A$.
2. Conclude that $\mathrm{PP}$ is closed under complement.
:::

::: exercise exr:bppr-promise {level=2}
1. Prove @prop:bppr-promise-complete.
2. The set $Y$ of the proposition is a set of words. Explain why the proof does not show that $Y \in \mathrm{BPP}$.
:::

::: exercise exr:bppr-bpp-bpp {level=2}
Let $\mathrm{BPP}^{A}$ be the class of the sets that a probabilistic machine with the oracle $A$ (@def:phie-relativized) decides in polynomial time with the errors of $\mathrm{BPP}$. Show that $\mathrm{BPP}^A = \mathrm{BPP}$ for each $A \in \mathrm{BPP}$. In short, $\mathrm{BPP}^{\mathrm{BPP}} = \mathrm{BPP}$.
:::

::: exercise exr:bppr-mixing-same {level=2}
Let $G$ be $d$-regular with $n$ vertices and $\lambda = \lambda(G)$.

1. Show that a vertex of a nonempty set $S$ has on average at most $\lambda + (d - \lambda) \frac{|S|}{n}$ edges to vertices of $S$, a loop counted once.
2. Compare this with the count in @ex:bppr-mixing for the five vertices with $x = 0$.
3. Let $G$ have no loops and no parallel edges. Which bound follows for the number of vertices of a complete subgraph, if $n > d - \lambda$?
:::

::: exercise exr:bppr-diameter {level=2}
Let $G$ be $d$-regular with $n \geq 2$ vertices, and let $\sigma = \lambda(G)/d$ with $0 < \sigma < 1$.

1. Show: if $\sigma^t < \frac1n$, then there is a walk of exactly $t$ steps between any two vertices.
2. Conclude that any two vertices have a distance of at most $\frac{\ln n}{\ln (1/\sigma)} + 1$.
3. Which bound do you get for the graph $G_{1000}$ of @sec:bppr-gabber-galil, with a million vertices?
:::

::: exercise exr:bppr-independent {level=2}
Let $S$ be a set of vertices with $e(S, S) = 0$ in a $d$-regular graph with $n$ vertices.

1. Show that $|S| \leq \frac{\lambda}{d + \lambda} \, n$.
2. Which bound does this give for the graph $G_5$ of @sec:bppr-gabber-galil? Find the true maximum. (Which vertices of $G_5$ have no loop?)
:::

::: exercise exr:bppr-matching {level=3}
Let $X$ be an $m \times m$ matrix of variables. For $k \leq m$ let $e_k$ be the sum of the products of $k$ different eigenvalues of $X$, and let $p_i$ be the trace of $X^i$.

1. Show $k \, e_k = \sum_{i = 1}^k (-1)^{i - 1} e_{k - i} \, p_i$. (Look at the logarithmic derivative of $\prod_j (1 + x_j t)$.)
2. Find an arithmetic circuit of size polynomial in $m$, without divisions, for $m! \det X$.
3. Use @thm:gmx-tutte-matrix and @thm:bppr-pit to show that the set of the graphs with a perfect matching is in $\mathrm{RP}$. Which differences do you see to @alg:gmx-tutte-test?
:::

::: exercise exr:bppr-gap-diameter {level=3}
Let $G$ be a connected $d$-regular graph with $n \geq 2$ vertices, and let $\Delta$ be the largest distance between two vertices.

1. Show that each eigenvalue $\mu$ of $A$ other than the first satisfies $d - \mu \geq \frac{1}{n \Delta}$.
2. Suppose that there is a loop at each vertex. Show $d + \mu \geq 2$, and give a bound for $\lambda(G)$.
3. A small $\Delta$ does not give a large gap. For $m \geq 4$ take two complete graphs with $m$ vertices, remove an edge $uv$ from the first and an edge $u'v'$ from the second, and add the edges $uu'$ and $vv'$. Show that $\Delta = 3$, but $d - \mu \leq \frac4m$ for some eigenvalue $\mu$ other than the first.
:::

::: exercise exr:bppr-lower-bound {level=4 source=nilli1991}
Let $d \geq 3$ be fixed, and let $G$ be a $d$-regular graph with $n$ vertices, loops and parallel edges allowed. Show that
$$ \lambda(G) \geq 2 \sqrt{d - 1} \, \bigl( 1 - \varepsilon_n \bigr) $$
with numbers $\varepsilon_n$ that depend only on $n$ and $d$ and tend to $0$ as $n \to \infty$. (Count walks of length $2k$ that return to their start, and compare with the trace of $A^{2k}$.)
:::

::: exercise exr:bppr-eigenvalues {level=2 compute=true}
Compute $\lambda(G_n)$ for the graphs of @sec:bppr-gabber-galil for $n = 2, \dots, 40$. Do the values increase with $n$? How large is the largest one, compared to $5 \sqrt 2$?
:::

::: exercise exr:bppr-lean {level=2 lean=true}
Prove in Lean the bound for the vote in @thm:bppr-amplification. Mathlib has the inequality of Hoeffding for sums of variables as `ProbabilityTheory.HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun`, and `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc` for one bounded variable.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory

theorem vote_error {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hind : iIndepFun X μ) (hm : ∀ i, Measurable (X i))
    (h01 : ∀ i ω, X i ω ∈ Set.Icc (0 : ℝ) 1) (p : ℝ) (hp : p ≤ 1 / 2)
    (hX : ∀ i, μ[X i] ≤ p) (k : ℕ) :
    μ.real {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ≤
      Real.exp (-2 * k * (1 / 2 - p) ^ 2) := by
  sorry
```
:::
