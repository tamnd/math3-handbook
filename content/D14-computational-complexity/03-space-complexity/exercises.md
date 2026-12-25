---
title: Exercises
---

::: exercise exr:spcx-palindromes {level=1}
Show that the set of all palindromes over $\{0, 1\}$ is in $\mathrm{L}$. How many cells do your counters need for $n = 1000$?
:::

::: exercise exr:spcx-addition {level=1}
The input is a pair of two numbers $x$ and $y$ with $n$ binary digits each. Compute the digits of $x + y$ in logarithmic space, with the highest digit first.
:::

::: exercise exr:spcx-l-complement {level=1}
Let $A, B \in \mathrm{L}$. Show that the complement of $A$, the union $A \cup B$ and the intersection $A \cap B$ are in $\mathrm{L}$. Which of the three proofs does not work for $\mathrm{NL}$?
:::

::: exercise exr:spcx-tqbf-values {level=1}
Which formulas are true? In each case give a winning plan for E or for A.

1. $\forall x \, \exists y \, \forall z \, \bigl( (x \vee \neg y \vee z) \wedge (\neg x \vee y) \bigr)$
2. $\forall x \, \exists y \, \forall z \, \bigl( (y \vee z) \wedge (x \vee \neg y \vee \neg z) \bigr)$
3. $\exists y \, \forall x \, \forall z \, \bigl( (x \vee \neg y \vee z) \wedge (\neg x \vee y) \bigr)$
:::

::: exercise exr:spcx-two-sat {level=2}
Show that 2-SAT is NL-complete. Use the implication graph of @prop:ckl-two-sat and @thm:spcx-immerman-szelepcsenyi.
:::

::: exercise exr:spcx-strongly-connected {level=2}
A directed graph is strongly connected if there is a path from each vertex to each other vertex. Show that the set of the strongly connected graphs is NL-complete.
:::

::: exercise exr:spcx-loglog {level=2}
Let $w_m = \operatorname{bin}(1) \# \operatorname{bin}(2) \# \dots \# \operatorname{bin}(m) \#$, where each of the three symbols is written as two bits. Show that $\{ w_m : m \geq 1 \}$ is in $\mathrm{SPACE}(\log \log n)$ and is not regular. (As always, a logarithm means at least $1$.)
:::

::: exercise exr:spcx-complete-sets {level=2}
1. Let $K_{\mathrm{P}}$ be the set of all $\langle \langle \alpha, x \rangle, 1^t \rangle$ for which $M_\alpha$ accepts $x$ in at most $t$ steps. Show that $K_{\mathrm{P}} \in \mathrm{P}$ and that $A \le_{\ell} K_{\mathrm{P}}$ for each $A \in \mathrm{P}$.
2. Conclude that $\mathrm{L} = \mathrm{P}$ exactly if $K_{\mathrm{P}} \in \mathrm{L}$.
3. Find a similar NL-complete set $K_{\mathrm{NL}}$ with machines, without the graph problem $\mathrm{PATH}$. Why is it not enough to bound the number of cells of the machine?
:::

::: exercise exr:spcx-nspace-hierarchy {level=2}
Let $g$ be space-constructible with $g(n) \geq \log n$, and let $f(n) \geq 1$ with $f(n) = o(g(n))$. Show that $\mathrm{NSPACE}(f) \subsetneq \mathrm{NSPACE}(g)$.
:::

::: exercise exr:spcx-padding {level=2}
Show that $\mathrm{L} = \mathrm{NL}$ implies $\mathrm{SPACE}(n) = \mathrm{NSPACE}(n)$.
:::

::: exercise exr:spcx-mod-three-game {level=2}
Let $m \geq 1$. In the game $\forall x_1 \, \exists x_2 \, \forall x_3 \, \exists x_4 \dots \forall x_{2m-1} \, \exists x_{2m}$ the player E wins if $x_1 + x_2 + \dots + x_{2m}$ is divisible by $3$. For which $m$ has E a winning plan? What changes if E chooses first in each pair, so that the quantifiers are $\exists x_1 \, \forall x_2 \dots \exists x_{2m-1} \, \forall x_{2m}$?
:::

::: exercise exr:spcx-power-sums {level=2}
Let $p$ be a prime and $i \geq 0$. Compute $\sum_{\lambda \in \mathbb{F}_p} \lambda^i$, with $0^0 = 1$. Then find the sum of $P(\lambda \tau + v)$ over $\lambda = 1, \dots, p - 1$ for $P(x) = x^{p-1}$ in one variable.
:::

::: exercise exr:spcx-squaring {level=3}
Regular expressions over a finite alphabet $\Delta$ are built from letters and $\varepsilon$ by union, concatenation and star. We also allow the square $E^2$, which means $EE$. Let $\mathrm{EQ}_\Delta$ be the set of all pairs of such expressions that describe the same language.

1. Show that $\mathrm{EQ}_\Delta$ can be decided in space $2^{O(n)}$.
2. Let a machine with one tape decide $A$ and use only the first $2^N$ cells of its tape, with $N = n + c$. Choose an alphabet $\Delta$ that depends only on the machine. Construct from an input $x$ of length $n \geq 1$ an expression $E_x$ over $\Delta$ of length $O(n^2)$ that describes all of $\Delta^*$ exactly if $x \in A$. It describes the words that are *not* the list of the configurations of a rejecting run.
3. Conclude that $\mathrm{EQ}_\Delta \notin \mathrm{SPACE}(2^{n^{1/3}})$ for some $\Delta$. So $\mathrm{EQ}_\Delta \notin \mathrm{PSPACE}$ for this $\Delta$.
:::

::: exercise exr:spcx-three-registers {level=3}
Three registers $R_1, R_2, R_3$ hold bits. An instruction has the form $R_i \leftarrow R_i + R_j \cdot c$ modulo $2$, where $i \neq j$ and $c$ is a variable $x_l$ or the constant $1$. A formula is built from variables and the constant $1$ by $\wedge$, $\oplus$ (sum modulo $2$) and $\neg$. Take a formula $f$ of depth $d$ and $i \neq j$. Show that some program with at most $4^d$ instructions adds $R_j \cdot f(x)$ to $R_i$ and leaves the two other registers as they were at the start. How much memory does it take to run the program?
:::

::: exercise exr:spcx-one-tape-tree {level=3}
Let $M$ be a machine with one tape, on which the input is written, and let it decide $A$ in time $T(n) \geq n$.

1. Go through the proof of @thm:spcx-williams for $M$. Show that each interval has at most two children.
2. Show that no choice of $b \geq 2$ makes the bound $b + \frac Tb \log b$ smaller than $\frac12 \sqrt{T \log T}$, for $T \geq 16$. So fewer children are not enough to improve the theorem.
:::

::: exercise exr:spcx-one-tape-root {level=4}
Let $M$ be as in @exr:spcx-one-tape-tree. Suppose that $\operatorname{bin}(T(n))$ can be computed in space $O(\sqrt{T(n)})$. Show that $A \in \mathrm{SPACE}(\sqrt T)$. Cut the tape at borders with a distance of about $\sqrt T$, chosen so that the head crosses them at most about $\sqrt T$ times in all. List the states at these crossings, and check each piece of the tape for itself.
:::

::: exercise exr:spcx-count-calls {level=2 compute=true}
Use the type `Registers` of the package `examples/D14/space` to count the calls of `Add` for full binary trees of height $0$ to $4$ with $p = 5$. Find a formula for the numbers. Then try $p = 3$, and find a vertex with two leaves for which the result is wrong.
:::

::: exercise exr:spcx-lean-sum {level=2 lean=true}
Prove @lem:spcx-dirty-sum in Lean for polynomials in one variable, with $\tau = 1$ and $v = 0$.

```lean
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.FieldTheory.Finite.Basic

open Polynomial

theorem sum_eval (p : ℕ) [Fact p.Prime] (P : (ZMod p)[X]) (h : P.natDegree < p - 1) :
    ∑ x ∈ Finset.univ.erase 0, P.eval x = -P.eval 0 := by
  sorry
```
:::
