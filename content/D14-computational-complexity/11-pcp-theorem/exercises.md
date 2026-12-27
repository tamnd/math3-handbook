---
title: Exercises
---

::: exercise exr:pcpg-log-questions {level=1}
Let $\mathrm{PCP}(0, O(\log n))$ be the union of the classes $\mathrm{PCP}(0, c \lceil \log_2(n + 2) \rceil)$ over all constants $c \geq 1$. Show that $\mathrm{PCP}(0, O(\log n)) = \mathrm{P}$.
:::

::: exercise exr:pcpg-log-coins {level=1}
Show that $\mathrm{PCP}(O(\log n), 0) = \mathrm{P}$. What changes for $\mathrm{PCP}(\mathrm{poly}(n), 0)$?
:::

::: exercise exr:pcpg-small-cycles {level=1}
Let $n \geq 1$. The cycle with $n$ vertices is a loop for $n = 1$ and a pair of parallel edges for $n = 2$. Find its unsat value for two and for three colours with the constraint "different".
:::

::: exercise exr:pcpg-four-ones {level=1}
Write the equation $x_1 + x_2 + x_3 + x_4 = 1$ over $\mathbb{F}_2$ as a $3$-CNF formula with one more variable $z$. Which part of the clauses does an assignment violate at least if it violates the equation?
:::

::: exercise exr:pcpg-length {level=1}
Let $V$ be a verifier with $r$ coins and $q$ questions for the set $A$. Show that a nondeterministic machine decides $A$ in time $2^{r(n)} \cdot p(n)$ for some polynomial $p$. What does this say about $\mathrm{PCP}(\mathrm{poly}(n), O(1))$?
:::

::: exercise exr:pcpg-constants {level=1}
(a) Compute $\log_{10} \kappa$, $\log_{10} \beta$ and the number of digits of $t$ for one round. (b) Show that $\log_{10} h > 10^{388}$ and $K > 2^{2^h}$. (c) How large would $t$ be if $\beta$ were $1$?
:::

::: exercise exr:pcpg-two-queries {level=2}
(a) Let $I$ be an instance with $q$ bits in each constraint. Construct in polynomial time, for constant $q$, a constraint graph $G$ with the alphabet $\{0, 1\}^q$ for which $\mathrm{val}(I) = 1$ implies $\mathrm{UNSAT}(G) = 0$ and $\mathrm{val}(I) \leq 1 - \varepsilon$ implies $\mathrm{UNSAT}(G) \geq \frac{\varepsilon}{q}$. (Assume $q \geq 1$; the alphabet needs two letters.) (b) Show that the gap problem with $2$ bits and any gap $0 < \varepsilon < 1$ is solved in polynomial time.
:::

::: exercise exr:pcpg-three-bits {level=2}
(a) Show that each $A \in \mathrm{NP}$ has a verifier with $O(\log n)$ coins and $3$ questions that has completeness $1$ and rejects each proof for $x \notin A$ with probability at least $\frac{\varepsilon}{2}$, where $\varepsilon$ is the constant of @cor:pcpg-max-three-sat. (b) Suppose that each $A \in \mathrm{NP}$ has a verifier with $O(\log n)$ coins, $3$ questions and completeness $1$ that accepts each proof for $x \notin A$ with probability less than $\frac18$. Show that $\mathrm{P} = \mathrm{NP}$.
:::

::: exercise exr:pcpg-no-expander {level=2}
Show that @thm:pcpg-powering needs $\lambda < d$. For $m \geq 2$ let $G_m$ consist of $m$ disjoint triangles with one more loop at each vertex, and let the alphabet have two letters. The loops are always satisfied. The edges of the first triangle demand different letters, and the other edges demand equal letters. (a) Compute $d$, $\lambda(G_m)$ and $\mathrm{UNSAT}(G_m)$. (b) Show that $\mathrm{UNSAT}(G_m^t) \leq \frac1m$ for all $t \geq 1$. (c) Show that no $\beta > 0$ satisfies @eq:pcpg-powering for all $G_m$ and all $t$.
:::

::: exercise exr:pcpg-self-correction {level=2}
Let $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ with $\mathrm{dist}(f) \leq \frac18$. (a) Show that only one linear function $\ell$ has the distance $\mathrm{dist}(f)$ from $f$. (b) Let $0 < \varepsilon < 1$. Find $\ell(x)$ for a given $x$ with probability at least $1 - \varepsilon$, with $2 \lceil 8 \ln \frac1\varepsilon \rceil$ questions to $f$. (c) How many questions are enough to find the whole function $\ell$ with probability at least $0.99$?
:::

::: exercise exr:pcpg-tensor-rank {level=2}
Let $f(y) = u \cdot y$ and $g(B) = w \cdot B$ be linear tables, and let $M = w - u u^T$ have the rank $r$. Show that Test 2 of @sec:pcpg-exponential rejects with probability exactly $\frac12 (1 - 2^{-r})$. Which values can occur for $M \neq 0$, and how does this agree with @ex:pcpg-two-equations?
:::

::: exercise exr:pcpg-random-functions {level=2 compute=true}
(a) Show that the mean of the probability of rejection over all functions $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ is exactly $\frac12$. (b) Draw $20$ random functions for each $k = 4, 6, 8, 10$. Print the mean probability of rejection and the mean distance to the linear functions. (c) Explain with Hoeffding's inequality why the distance tends to $\frac12$.
:::

::: exercise exr:pcpg-parseval {level=2 lean=true}
Prove in Lean the sum of squares in @eq:pcpg-parseval, without the factor $2^{-k}$. For a function $f$ with real values on $\mathbb{F}_2^n$, the sum over $\alpha$ of $\bigl( \sum_x f(x) \chi_\alpha(x) \bigr)^2$ is $2^n \sum_x f(x)^2$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (a x : Fin n → ZMod 2) : ℝ := if ∑ i, a i * x i = 0 then 1 else -1

theorem parseval {n : ℕ} (f : (Fin n → ZMod 2) → ℝ) :
    ∑ a, (∑ x, f x * chi a x) ^ 2 = 2 ^ n * ∑ x, f x ^ 2 := by
  sorry
```
:::

::: exercise exr:pcpg-lower-curve {level=3}
Let $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ have the distance $\eta$ from a nearest linear function $\ell$, and let $S$ be the set of the points $x$ with $f(x) \neq \ell(x)$. (a) Let $T$ be the probability that $x$, $y$ and $x + y$ are all in $S$. Show that the probability of rejection is $\delta = 3 \eta - 6 \eta^2 + 4 T$ with $0 \leq T \leq \eta^2$. (b) Conclude that $\delta \geq \max(\eta, 3 \eta - 6 \eta^2)$. For which $\eta$ is the second bound the better one? (c) Find $T$ for the two functions of @ex:pcpg-linearity.
:::

::: exercise exr:pcpg-square-root {level=3}
This exercise shows why the window in @sec:pcpg-powering has about $\sqrt t$ steps. Let $M$ and $M'$ have binomial distributions with the probability $\frac12$ and with $k$ and $k + J$ trials, $k, J \geq 1$. (a) Show that $\sum_m \min(\Pr[M = m], \Pr[M' = m]) \leq \frac{4 (2k + J)}{J^2}$. (b) Let $k \geq 100$ and $J \geq 10 \sqrt k$. Show that the sum is at most $0.12$. (c) Which step of the proof of @lem:pcpg-loops fails for a window of this length?
:::

::: exercise exr:pcpg-colour-gap {level=3}
Use @cor:pcpg-max-three-sat to show a gap for $3$-colouring. Construct from a formula $\varphi$ with $m \geq 1$ clauses, each with three literals on three different variables, a graph $H$ without loops and with $24m$ edges, some of them parallel. If $\varphi$ is satisfiable, $H$ has a colouring with three colours. If each assignment violates at least $\varepsilon m$ clauses, then each assignment of three colours gives equal colours to the ends of at least $\varepsilon m$ edges. (Hint: use one triangle for the colours "true", "false" and "base" and one triangle for each variable, and repeat their edges so often that a violation there costs as much as all clauses that it can spoil.)
:::

::: exercise exr:pcpg-three-elements {level=3}
Let $f \colon \mathbb{F}_3^k \to \mathbb{F}_3$. The linearity test again rejects if $f(x) + f(y) \neq f(x + y)$. Let $\delta$ be the probability of rejection. Show that some linear function $x \mapsto \alpha \cdot x$ agrees with $f$ on at least the part $1 - \delta$ of the points. (Hint: put $F(x) = \omega^{f(x)}$ with $\omega = e^{2 \pi i / 3}$, and write "the test accepts" as a mean of three powers.)
:::

::: exercise exr:pcpg-long-code {level=3}
Here is a tester without equations. For a circuit $C$ with $k$ inputs, the added proof is a table $L$ with one bit for each function $\varphi \colon \{0, 1\}^k \to \mathbb{F}_2$. The honest table for the word $a$ is $L(\varphi) = \varphi(a)$. Regard $C$ and the coordinate $x_i$ as such functions. The test chooses functions $\varphi, \psi, \chi$ and $i \leq k$ uniformly and checks

1. $L(\varphi) + L(\psi) = L(\varphi + \psi)$;
2. $L(\varphi) L(\psi) = L(\chi + \varphi \psi) + L(\chi)$;
3. $L(\varphi + C) + L(\varphi) = 1$;
4. $L(\varphi + x_i) + L(\varphi) = a_i$.

Show that this is an assignment tester with $8$ bits and the strength $\frac{1}{20}$. How long is the added proof?
:::
