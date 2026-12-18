---
title: Consequences
---

The halting problem has many faces. Each result of this section says that some natural object cannot be computed, and each proof reduces it to @thm:halt-halting or repeats the diagonal argument.

## No bound on running times

A program that halts on $e$ does so after some number of steps. If that number could be bounded in advance, the universal program would only have to wait that long.

::: proposition prop:halt-time-bound (No computable bound on time)
There is no total computable function $b$ such that for every $e \in K$ the run of $P_e$ on $e$ halts within $b(e)$ steps.
:::

::: proof
Suppose that $b$ is such a function. To decide whether $e \in K$, compute $b(e)$, run $P_e$ on $e$ for $b(e)$ steps, and answer $1$ if the run has halted by then and $0$ if not. The run of $b(e)$ steps is computable: start from $\operatorname{init}_1(e, e)$ and apply $\operatorname{step}$ at most $b(e)$ times, testing $\operatorname{Halt}$ each time (@thm:murec-step-primitive). If $e \in K$, the run halts within $b(e)$ steps and the answer is $1$. If $e \notin K$, the run never halts and the answer is $0$. So $\chi_K$ is computable, which contradicts @thm:halt-halting.
:::

The running time $t(e)$ of $P_e$ on $e$ is itself a partial computable function with domain $K$: run $P_e$ on $e$ and count. What the proposition rules out is a total computable function above it. Nor is there a total computable $b$ that works for all but finitely many $e \in K$: changing $b$ at those finitely many places gives a total computable function that works for all $e \in K$.

## The busy beaver

Chapter 2 defined Radó's function $\Sigma(n)$, the largest number of $1$s that a machine with $n$ states leaves on the blank tape when it halts (@def:turm-busy-beaver). The search of Chapter 2 found $\Sigma(n)$ for $n \le 3$ and could not go on, because it cannot tell a machine that halts late from one that never halts. The next theorem says that no method can.

::: theorem thm:halt-busy-beaver (Radó)
For every total computable function $f \colon \mathbb{N} \to \mathbb{N}$ there is an $n_0$ with $\Sigma(n) > f(n)$ for all $n \ge n_0$. In particular $\Sigma$ is not computable, and neither is $S$.
:::

::: proof
Let $F(x) = x^2 + \sum_{i \le x} f(i)$. Then $F$ is total and computable, by a loop over $i \le x$. It satisfies $F(x) \ge f(x)$ and $F(x) \ge x^2$, and it is increasing, since $F(x + 1) - F(x) = 2x + 1 + f(x + 1) > 0$.

By @thm:turm-equivalence and @exr:turm-two-symbols-proof, some machine $M_F$ with the tape alphabet $\{ \sqcup, 1 \}$ computes $F$ in the sense of @def:turm-computable. We may assume that $M_F$ halts only by entering a state $h$ with no rows: replace each missing row $q, a$ by $q, a \mapsto a, \mathrm{R}, h'$, where $h'$ is a new state with the rows $h', b \mapsto b, \mathrm{L}, h$. Let $C$ be the number of states of $M_F$ other than $h$.

For $x \ge 1$, let $\mathrm{Wr}_x$ be the machine with the states $A_1, \dots, A_x, B$ and the rows $A_i, \sqcup \mapsto 1, \mathrm{L}, A_{i + 1}$ for $i < x$, $A_x, \sqcup \mapsto 1, \mathrm{L}, B$ and $B, \sqcup \mapsto \sqcup, \mathrm{R}, h$. On the blank tape it writes $1^x$ from right to left and stops with the head on the first $1$, after $x + 1$ steps. For $x = 0$, $\mathrm{Wr}_0$ has the state $B$ alone. Join three machines into one machine $M$: $\mathrm{Wr}_x$, then a copy of $M_F$ that starts where $\mathrm{Wr}_x$ enters $h$, then a second copy of $M_F$ that starts where the first enters $h$. On the blank tape, $M$ writes $1^x$, turns it into $1^{F(x)}$ and then into $1^{F(F(x))}$, each time with every other cell blank, as @def:turm-computable requires.

In the form of @def:turm-busy-beaver, the halting state of $M$ is $H$, and every row that $M$ lacks, which its run never uses, writes what it reads, moves right and goes to $H$. So $M$ has $n = x + 1 + 2C$ states, and
$$ \Sigma(x + 1 + 2C) \ge F(F(x)). $$ {#eq:halt-beaver-bound}
Now take $x$ so large that $x^2 > x + 1 + 2C$. Since $F$ is increasing and $F(x) \ge x^2$,
$$ F(F(x)) \ge F(x^2) > F(x + 1 + 2C) \ge f(x + 1 + 2C). $$
With @eq:halt-beaver-bound this gives $\Sigma(n) > f(n)$ for $n = x + 1 + 2C$, for every such $x$, so for every $n$ from some $n_0$ on.

If $\Sigma$ were computable, the theorem with $f = \Sigma$ would give $\Sigma(n) > \Sigma(n)$. Since $S(n) \ge \Sigma(n)$, the function $S$ also outgrows every total computable function, and it is not computable.
:::

@fig:halt-busy-beaver compares the known values with two fast functions. Up to $n = 4$ the values are small: $\Sigma(4) = 13$ is less than $2^4 = 16$. At $n = 5$, $\Sigma(5) = 4098$ is more than $34$ times $5! = 120$, and $S(5)$ is about $390\,000$ times it. The theorem says more than the picture can: whatever total computable $f$ is drawn beside $\Sigma$, the curve of $\Sigma$ ends above it.

::: figure fig:halt-busy-beaver {fig=f5-halt-busy-beaver width=0.85}
The busy beaver functions $\Sigma(n)$ and $S(n)$ for $n \le 5$, beside $2^n$ and $n!$, on a logarithmic scale. The values of $\Sigma$ and $S$ are those of the table in Chapter 2. From $n = 4$ to $n = 5$, $S$ grows from $107$ to $47\,176\,870$.
:::

The theorem also shows that no algorithm decides whether a Turing machine halts on the blank tape. If one did, a program could list the machines with $n$ states, keep those that halt on the blank tape, run them to the end and count their $1$s. That program would compute $\Sigma$.

## Functions with no total extension

A partial computable function can be undefined in an essential way. It may have no total computable extension at all.

::: theorem thm:halt-no-extension (A function with no computable extension)
The partial function $\psi(e) \simeq \varphi_e(e) + 1$ is partial computable, its domain is $K$, and no total computable function $g$ has $g(e) = \psi(e)$ for all $e \in K$.
:::

::: proof
$\psi(e) \simeq \Phi(e, e) + 1$ is partial computable by @thm:halt-universal, and it is defined exactly when $\varphi_e(e) \downarrow$. Let $g$ be total computable, and let $d$ be an index of $g$. Then $\varphi_d(d) = g(d)$ is defined, so $d \in K$. If $g$ extended $\psi$, then $g(d) = \psi(d) = \varphi_d(d) + 1 = g(d) + 1$, which is false.
:::

The theorem implies @thm:halt-halting. If $K$ were decidable, the function $g(e) = \psi(e)$ for $e \in K$ and $g(e) = 0$ otherwise would be a total computable extension.

The same argument shows that the total computable functions cannot be listed by a program. The primitive recursive functions can be listed, by their terms, and Chapter 3 diagonalized out of that list (@thm:prec-diagonal). The list of all programs contains every total computable function, but it also contains partial ones, and no program can sort them out.

::: proposition prop:halt-total-not-listable (The total functions cannot be listed)
There is no total computable function $h$ such that $\varphi_{h(i)}$ is total for every $i$ and every total computable function of one argument is $\varphi_{h(i)}$ for some $i$.
:::

::: proof
Suppose that $h$ is such a function, and let $g(x) = \Phi(h(x), x) + 1 = \varphi_{h(x)}(x) + 1$. Since each $\varphi_{h(x)}$ is total, $g$ is total, and it is computable by @thm:halt-universal. So $g = \varphi_{h(i)}$ for some $i$, and $g(i) = \varphi_{h(i)}(i) + 1 = g(i) + 1$, which is false.
:::

So the set $\{ e : \varphi_e \text{ total} \}$ is not decidable: if it were, a program could run through $e = 0, 1, 2, \dots$, keep the indices of total functions, and list them, against the proposition. Chapter 8 shows that it is not even listable.

::: check chk:halt-consequences
1. Write the rows of the machine $\mathrm{Wr}_2$ in the proof of @thm:halt-busy-beaver, and its run on the blank tape.
2. The proof of @prop:halt-total-not-listable, applied to the list $\varphi_0, \varphi_1, \dots$ of all programs, gives $g(x) \simeq \varphi_x(x) + 1$. Why is there no contradiction?
3. In the proof of @thm:halt-busy-beaver, why is $F$ needed? What goes wrong with $\Sigma(x + 1 + 2C) \ge f(f(x))$ for $f(x) = 0$?
:::
