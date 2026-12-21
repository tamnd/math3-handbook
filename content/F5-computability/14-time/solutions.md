---
title: Solutions
---

## Check yourself

::: answer chk:pnp-time
1. $5 \cdot 6 / 2 + 1 = 16$, on $0000$, $0110$, $1001$ and $1111$.
2. $x = 2^n - 1$ has length $n$ and takes $2^n$ steps, so the time is $2^n$.
3. $R_1$ is named three times and $\ell(12) = 4$, so $1 + 3 \cdot 4 = 13$.
:::

::: answer chk:pnp-invariance
1. $O(t^2) = O(n^4)$, the exponent $4$.
2. If $i = j$ or $i = k$, writing $R_i$ would destroy an operand still being read.
3. $256$, with unit cost $13$.
:::

::: answer chk:pnp-feasible
1. A binary counter counts the $1$s in polynomial time. The converse writes $t$ symbols, about $2^k$ for a numeral of length $k$.
2. To find a code $u$ of $N$ with $p(|u|) < 2^{|u|}$.
3. Not as written, since it uses the time bound of $D$. Without clocks it becomes the proof of @thm:halt-halting.
:::

::: answer chk:pnp-cook-levin
1. By the invariant each row has exactly one head, so such windows never occur, and $f$ need not be defined on them.
2. $(2 + 1)^2 \cdot 12 = 108$.
3. $T \ge n + p(n)$ is needed to hold $x \# y$, and then halting within $T$ steps must mean halting within $p(n)$ steps.
:::

::: answer chk:pnp-relativize
1. With the oracle, one query of one step decides membership. Without it, @prop:pnp-bounded-halting-decidable applies.
2. So that the word added at stage $i$ does not change the answers that earlier machines saw.
:::

## Exercises

::: solution exr:pnp-successor
By @prop:turm-binary-successor the average is $2n + 2 + 2^{-n}$, against $t_{\mathrm{Succ}}(n) = 2n + 3$.
:::

::: solution exr:pnp-polynomial
The first claim is transitivity of $O$. For the complement, add rows at the halting configurations that swap $0$ and $1$, move right and come back, two more steps. For union and intersection, a machine with two tapes runs one machine on each copy of the input and combines the answers; @thm:pnp-multitape gives one tape.
:::

::: solution exr:pnp-bh
Pal takes $16$ steps on the palindrome $0110$, so the first word is not in $\mathrm{BH}$ and the second is.
:::

::: solution exr:pnp-pal-two-tapes
Rows of the form $p, (a, b) \mapsto (a', b'), (D_1, D_2), p'$ with $D_i \in \{ \mathrm{L}, \mathrm{R}, \mathrm{S} \}$. In $\mathit{copy}$, $(x, \sqcup) \mapsto (x, x)$, RR, and $(\sqcup, \sqcup) \mapsto (\sqcup, \sqcup)$, LL, $\mathit{rewind}$: $n + 1$ steps. In $\mathit{rewind}$, $(x, y)$ moves L, S over the $n$ symbols, and $(\sqcup, y)$ moves R, S to $\mathit{cmp}$: $n + 1$ steps. In $\mathit{cmp}$, $(x, x) \mapsto (\sqcup, x)$, RL, and $(x, y) \mapsto (\sqcup, y)$, RS, $\mathit{rej}$ for $x \ne y$; $\mathit{rej}$ erases the rest with RS. That is $n$ steps. On $(\sqcup, y)$, $\mathit{cmp}$ writes $1$ and $\mathit{rej}$ writes $0$, moving L to $\mathit{fin}$, and $\mathit{fin}$ moves R and halts: $2$ steps. The total is $3n + 4$ on every word.
:::

::: solution exr:pnp-simulation
$197 \cdot (128 + 392 + 4 + 5) + 131 = 104\,344$, about four times $26\,467$. The bound lets the markers move out in every round, which they do not.
:::

::: solution exr:pnp-np-sigma
For $A \cup B$ a certificate is a bit that names a verifier, then its certificate; for $A \cap B$, a pair. If $f$ reduces $A$ to $B$ in time $r(n)$, then $V_B(f(x), y)$ is a verifier for $A$ with certificates of length $p(r(|x|))$.
:::

::: solution exr:pnp-two-step
$9 \cdot 67 + 3 + 2(126 + 270) + 1 = 1399$. Parity halts on $1$ after $2$ steps, so the formula is satisfiable.
:::

::: solution exr:pnp-unit-add
$\mathrm{inc}$ and $\mathrm{add}$ make the longest register at most one digit longer, and the others make no register longer than the longest. So every register has at most $n + U$ digits, and each instruction costs at most $1 + 3(n + U)$.
:::

::: solution exr:pnp-bh-exp
With a binary counter, $t < 2^m$ simulated steps cost $O(m)$ each, $O(m 2^m)$ on three tapes and its square on one.
:::

::: solution exr:pnp-multitape-general
With $n \le t$ and $t + 1 \le 2t$, $(t + 1)(4t + 2k + 5) \le 8t^2 + (4k + 10)t \le (4k + 18) t^2$ and $2t + 3 \le 5t^2$. If $t < n$, the bound is at most $(t + 1)(4n + 2k + 5) + 2n + 3 = O(n (t + 1))$, so the time is $O((n + t)^2)$ in all cases.
:::

::: solution exr:pnp-register-div
Schoolbook division compares and subtracts the shifted $R_k$ once for each of the $b$ digits of $R_j$, $O(\lambda)$ steps each. So it costs $O(\lambda^2)$, as $\mathrm{mul}$ does, and the bound $c(n + C)^2$ remains.
:::

::: solution exr:pnp-two-way-tableau
Use the cells $-T, \dots, T$, and the local rule without the special case at cell $0$. There are $(T + 1)(2T + 1)s$ variables and
$$ (T + 1)(2T + 1) \Bigl( 1 + \frac{s(s - 1)}{2} \Bigr) + (2T + 1) + T \bigl( 2 g^2 (1 + 2q) + (2T - 1) g^3 (1 + 3q) \bigr) + 1 $$
clauses, still $O(T^2)$.
:::

::: solution exr:pnp-conp
Let $A$ be NP-complete with $A \in \mathrm{coNP}$. For $B \in \mathrm{NP}$, $B \le_{\mathrm{p}} A$ gives $\overline{B} \le_{\mathrm{p}} \overline{A} \in \mathrm{NP}$, so $\overline{B} \in \mathrm{NP}$ by @exr:pnp-np-sigma and $B \in \mathrm{coNP}$. So $\mathrm{NP} \subseteq \mathrm{coNP}$. If $B \in \mathrm{coNP}$, then $\overline{B} \in \mathrm{NP} \subseteq \mathrm{coNP}$, so $B \in \mathrm{NP}$.
:::

::: solution exr:pnp-bh-np-complete
The certificate is $y$, with $|y| = t$, checked as in @prop:pnp-bounded-halting-decidable. For $A \in \mathrm{NP}$ with $M$ and $p$ of @prop:pnp-np-sigma-one, $x \mapsto \langle M \rangle \# x \# 1^{p(|x|)}$ reduces $A$ to $\mathrm{BH}_N$.
:::

::: solution exr:pnp-cook1971
A falsifying assignment certifies that a formula is not a tautology. For $A \in \mathrm{coNP}$ let $f$ reduce $\overline{A}$ to CNF-SAT. Then $x \in A$ exactly when $\neg f(x)$ is a tautology, and De Morgan's laws turn $\neg f(x)$ into DNF in linear time.
:::

::: solution exr:pnp-baker1975
List the oracle machines $M_1, M_2, \dots$, each with a clock that stops it after $n^i$ steps, with every machine listed infinitely often so that every polynomial clock occurs. Let $n_0 = 0$ and $B_0 = \emptyset$. At stage $i$ choose $n_i > n_{i - 1}^{i - 1}$ with $n_i^i < 2^{n_i}$. $M_i$ queries at most $n_i^i$ words on $1^{n_i}$, all of length at most $n_i^i < n_{i + 1}$. If it answers $1$, let $B_i = B_{i - 1}$; otherwise add a word of length $n_i$ that it did not query. $B = \bigcup B_i$ agrees with $B_{i - 1}$ on the words that $M_i$ queries, so $M_i^B$ answers as at stage $i$ and is wrong on $1^{n_i}$. Each machine in polynomial time is some $M_i$, so $L_B \notin \mathrm{P}^B$.
:::

::: solution exr:pnp-compute
1. $8$, the words with an odd number of $1$s.
2. $8449$, $12\,147$, $16\,519$, $21\,565$, $27\,285$ and $33\,679$, as @eq:pnp-tableau-count gives. Since $337 (T + 1)^2 - N = 683 T + 268$, the ratio tends to $337 = 67 + 270$, the clauses (a) of a cell and (c) of an inner cell.
:::

::: solution exr:pnp-lean
```lean
import Mathlib.Computability.TuringMachine.Computable

open Turing Computability

example : Nonempty (TM2ComputableInPolyTime encodeBool encodeBool (id : Bool → Bool)) :=
  ⟨idComputableInPolyTime encodeBool⟩

example : (idComputableInPolyTime encodeBool).time = 1 := rfl
```
:::
