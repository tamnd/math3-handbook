---
title: Consequences
---

Each result of this section says that some natural object cannot be computed, by a reduction to @thm:halt-halting or by the diagonal argument.

## No bound on running times

A program that halts on $e$ does so after some number of steps. If that number could be bounded in advance, the universal program would only have to wait that long.

::: proposition prop:halt-time-bound (No computable bound on time)
There is no total computable function $b$ such that for every $e \in K$ the run of $P_e$ on $e$ halts within $b(e)$ steps.
:::

::: proof
Suppose that $b$ is such a function. To decide whether $e \in K$, compute $b(e)$, run $P_e$ on $e$ for $b(e)$ steps, and answer $1$ if the run has halted by then and $0$ if not. The run of $b(e)$ steps is computable: start from $\operatorname{init}_1(e, e)$ and apply $\operatorname{step}$ at most $b(e)$ times, testing $\operatorname{Halt}$ each time (@thm:murec-step-primitive). If $e \in K$, the run halts within $b(e)$ steps and the answer is $1$. If $e \notin K$, the run never halts and the answer is $0$. So $\chi_K$ is computable, which contradicts @thm:halt-halting.
:::

::: lean prop:halt-time-bound
:::

The running time of $P_e$ on $e$ is itself partial computable, with domain $K$; what the proposition rules out is a total computable bound.

## The busy beaver

Chapter 2 defined Radó's function $\Sigma(n)$, the largest number of $1$s that a machine with $n$ states leaves on the blank tape when it halts (@def:turm-busy-beaver). The search of Chapter 2 gives only lower bounds, and Lin proved them exact for $n = 3$. A search cannot do more, because it cannot tell a machine that halts late from one that never halts. The next theorem says that no method can.

::: theorem thm:halt-busy-beaver (Radó) {lean="none: this library has no busy beaver function yet"}
For every total computable function $f \colon \mathbb{N} \to \mathbb{N}$ there is an $n_0$ with $\Sigma(n) > f(n)$ for all $n \ge n_0$. In particular $\Sigma$ is not computable, and neither is $S$.
:::

::: proof
Let $F(x) = x^2 + \sum_{i \le x} f(i)$. Then $F$ is total and computable, by a loop over $i \le x$. It satisfies $F(x) \ge f(x)$ and $F(x) \ge x^2$, and it is increasing, since $F(x + 1) - F(x) = 2x + 1 + f(x + 1) > 0$.

By @thm:turm-equivalence and @exr:turm-two-symbols-proof, some machine $M_F$ with the tape alphabet $\{ \sqcup, 1 \}$ computes $F$ in the sense of @def:turm-computable. We may assume that $M_F$ halts only by entering a state $h$ with no rows: replace each missing row $q, a$ by $q, a \mapsto a, \mathrm{R}, h'$, where $h'$ is a new state with the rows $h', b \mapsto b, \mathrm{L}, h$. Let $C$ be the number of states of $M_F$ other than $h$.

For $x \ge 1$, let $\mathrm{Wr}_x$ be the machine with the states $A_1, \dots, A_x, B$ and the rows $A_i, \sqcup \mapsto 1, \mathrm{L}, A_{i + 1}$ for $i < x$, $A_x, \sqcup \mapsto 1, \mathrm{L}, B$ and $B, \sqcup \mapsto \sqcup, \mathrm{R}, h$. On the blank tape it writes $1^x$ from right to left and stops with the head on the first $1$, after $x + 1$ steps. For $x = 0$, $\mathrm{Wr}_0$ has the one state $B$. Join three machines into one machine $M$: $\mathrm{Wr}_x$, then a copy of $M_F$ that starts where $\mathrm{Wr}_x$ enters $h$, then a second copy of $M_F$ that starts where the first enters $h$. On the blank tape, $M$ writes $1^x$, turns it into $1^{F(x)}$ and then into $1^{F(F(x))}$, each time with every other cell blank, as @def:turm-computable requires.

In the form of @def:turm-busy-beaver, the halting state of $M$ is $H$, and every row that $M$ lacks, which its run never uses, writes what it reads, moves right and goes to $H$. So $M$ has $n = x + 1 + 2C$ states, and
$$ \Sigma(x + 1 + 2C) \ge F(F(x)). $$ {#eq:halt-beaver-bound}
Now take $x$ so large that $x^2 > x + 1 + 2C$. Since $F$ is increasing and $F(x) \ge x^2$,
$$ F(F(x)) \ge F(x^2) > F(x + 1 + 2C) \ge f(x + 1 + 2C). $$
With @eq:halt-beaver-bound this gives $\Sigma(n) > f(n)$ for $n = x + 1 + 2C$, for every such $x$, so for every $n$ from some $n_0$ on.

If $\Sigma$ were computable, the theorem with $f = \Sigma$ would give $\Sigma(n) > \Sigma(n)$. Since $S(n) \ge \Sigma(n)$, the function $S$ also outgrows every total computable function, and it is not computable.
:::

@fig:halt-busy-beaver compares the known values with two fast functions. Up to $n = 4$ the values are small: $\Sigma(4) = 13$ is less than $2^4 = 16$. At $n = 5$, $\Sigma(5) = 4098$ is more than $34$ times $5! = 120$, and $S(5)$ is about $393\,000$ times it.

::: figure fig:halt-busy-beaver {fig=f5-halt-busy-beaver width=0.85}
The busy beaver functions $\Sigma(n)$ and $S(n)$ for $n \le 5$, beside $2^n$ and $n!$, on a logarithmic scale. The values of $\Sigma$ and $S$ are those of the table in Chapter 2.
:::

## Functions with no total extension

A partial computable function can be undefined in an essential way. It may have no total computable extension at all.

::: theorem thm:halt-no-extension (A function with no computable extension)
The partial function $\psi(e) \simeq \varphi_e(e) + 1$ is partial computable, its domain is $K$, and no total computable function $g$ has $g(e) = \psi(e)$ for all $e \in K$.
:::

::: proof
$\psi(e) \simeq \Phi(e, e) + 1$ is partial computable by @thm:halt-universal, and it is defined exactly when $\varphi_e(e) \downarrow$. Let $g$ be total computable, and let $d$ be an index of $g$. Then $\varphi_d(d) = g(d)$ is defined, so $d \in K$. If $g$ extended $\psi$, then $g(d) = \psi(d) = \varphi_d(d) + 1 = g(d) + 1$, which is false.
:::

::: lean thm:halt-no-extension
:::

The set $\{ e : \varphi_e \text{ total} \}$ is not decidable either (@exr:halt-total-set), and Chapter 8 shows that it is not even listable.

::: check chk:halt-consequences
1. Write the rows of the machine $\mathrm{Wr}_2$ in the proof of @thm:halt-busy-beaver, and its run on the blank tape.
2. Apply the proof of @thm:halt-no-extension to $\psi$ itself, which is partial computable. Why is there no contradiction?
3. In the proof of @thm:halt-busy-beaver, why is $F$ needed? What goes wrong with $\Sigma(x + 1 + 2C) \ge f(f(x))$ for $f(x) = 0$?
:::
