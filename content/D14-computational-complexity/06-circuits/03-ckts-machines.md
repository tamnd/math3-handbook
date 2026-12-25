---
title: From machines to circuits
---

## A machine with several tapes

@lem:ckts-table turns $t$ steps into $O(t^2)$ gates, although only the cells under the heads change in a step. The timetable of @sec:npcr-short avoids the copies of all other cells.

::: theorem thm:ckts-from-machines (Circuits from machines) {lean="none: Mathlib has neither machines with several tapes nor Boolean circuits"}
Let $T(n) \geq n + 1$, and let $A \in \mathrm{DTIME}(T)$. Then $A$ is decided by a family of circuits with $O(T(n) \log T(n))$ gates.
:::

Here $\log m$ means at least $1$, as in @def:tihi-dtime.

::: proof
A machine that decides $A$ in time $c \, T$ is a nondeterministic machine with $\delta_0 = \delta_1$. Let $Z$ be its machine from @lem:npcr-timetable. Fix $n$, and let $L$ be the number of steps of $Z$ in the first $c \, T(n)$ rounds. Then $L = O(T(n) \log T(n))$, and after $L$ steps the state of $Z$ holds the answer. For $s = 1, \dots, L + 1$ let $K_s$ be the snapshot of $Z$ before step $s$, coded with $w$ bits: the state and the symbols under the heads.

The positions of the heads before step $s$ depend only on $n$ and $s$. For $i = 1, 2$ let $p_i(s) < s$ be the last step before $s$ with the $i$-th work head on the same cell. Then $K_s$ is a function of at most $3w + 1$ bits:

1. the state is a function of $K_{s-1}$;
2. the $i$-th work symbol is what $Z$ has written in step $p_i(s)$, so it is a function of $K_{p_i(s)}$, and it is a blank if there is no such step;
3. the input symbol is a letter $x_j$ with a fixed $j$, or a blank.

The snapshot $K_1$ is a function of $x_1$, or constant for $n = 0$. So there is a constant $b$ such that at most $b$ gates compute $K_s$ from the earlier snapshots and the input. At most $b$ more gates read the answer in $K_{L+1}$. The circuit has at most $b (L + 2)$ gates.
:::

The theorem does not ask that $T$ is constructible, because a circuit has to exist only. A machine that writes the circuits must know $T(n)$.

::: example ex:ckts-snapshots (A machine with three steps)
A machine accepts a word $x$ of length $3$ exactly if $x_2 = 1$ and $x_1 = x_3$. In step $1$ it writes $x_1$ on its work tape and moves the work head to the right. In step $2$ it keeps $x_2$ in its state and moves the work head back. In step $3$ it sees $x_3$ and the stored $x_1$, and it decides.

So $K_3$ needs the state from $K_2$, the work symbol from $K_1$, since $p(3) = 1$, and the letter $x_3$ (@fig:ckts-snapshots). The snapshots contain much that is not needed here, and the whole circuit shrinks to two gates: $x_2 \wedge (x_1 \leftrightarrow x_3)$.
:::

::: figure fig:ckts-snapshots {fig=d14-ckts-snapshots width=0.85}
The circuit of the machine in @ex:ckts-snapshots. Each snapshot is computed from the snapshot before, from the last snapshot with the work head on the same cell, and from one letter of the input.
:::

::: corollary cor:ckts-lower-bound (Lower bounds for circuits separate classes) {lean="none: Mathlib has no Boolean circuits"}
$\mathrm{P} \subseteq \mathrm{P/poly}$. If some set in $\mathrm{NP}$ is not in $\mathrm{P/poly}$, then $\mathrm{P} \neq \mathrm{NP}$.
:::

By @prop:ckts-closure we can take $\mathrm{SAT}$ for this set. The function "is the formula $x$ of length $n$ satisfiable" is a finite object for each $n$, without machines and time. This was a reason to look for lower bounds for circuits.

## The circuit value problem

::: definition def:ckts-cvp (The circuit value problem, P-complete) {lean="none: Mathlib has no Boolean circuits and no space classes"}
The [[circuit-value-problem|**circuit value problem**]] $\mathrm{CVP}$ is the set of all $\langle C, x \rangle$ such that $C$ is the code of a circuit with $|x|$ inputs and one output, and $C(x) = 1$. A set $B$ is [[p-complete-problem|**P-complete**]] if $B \in \mathrm{P}$ and $A \leq_{\ell} B$ for each $A \in \mathrm{P}$.
:::

The reductions work in logarithmic space (@def:spcx-log-reduction), because with $\leq_p$ each set in $\mathrm{P}$ other than $\emptyset$ and $\{0, 1\}^*$ would be complete.

::: theorem thm:ckts-cvp (The circuit value problem is P-complete) {lean="none: Mathlib has no Boolean circuits and no space classes"}
$\mathrm{CVP}$ is P-complete. So $\mathrm{CVP} \in \mathrm{L}$ exactly if $\mathrm{P} = \mathrm{L}$, and $\mathrm{CVP} \in \mathrm{NL}$ exactly if $\mathrm{P} = \mathrm{NL}$.
:::

::: proof
A machine evaluates a circuit gate by gate in polynomial time, so $\mathrm{CVP} \in \mathrm{P}$. Let $A \in \mathrm{P}$. A machine of F5 with one tape decides $A$ in at most $t = n^k + k$ steps on words of length $n$. The reduction maps $x$ to $\langle C_{n,t}, x \rangle$ with the circuit of @lem:ckts-table. The code is computed in space $O(\log (n + t)) = O(\log n)$, where counters up to $n$ and $t$ take the place of the words $1^n$ and $1^t$. Then the machine copies $x$. The last claim follows from @prop:spcx-log-composition, since $\mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{P}$.
:::

The proof uses the larger circuit on purpose. The timetable gives one gate of the smaller circuit in time polynomial in $\log T$. This does not bound the space by $O(\log T)$. In the table the number of a gate is a simple expression in its row and column.

## A generator in the place of coins

A machine with coins has a word $x$ and a random word $r$. We want to replace $r$ by $G(u)$, where the *seed* $u$ is so short that we can try all seeds. The machine must not see the difference. For a fixed $x$, the map $r \mapsto M(x, r)$ is a circuit, and it depends on $x$ as on an advice. So we ask that no small circuit sees the difference.

::: proposition prop:ckts-generator (A generator removes coins) {lean="none: Mathlib has neither circuits nor machines with coins"}
Let $c, n_0 \geq 1$ be integers, and for each $n \geq 1$ let $G_n \colon \{0, 1\}^{s(n)} \to \{0, 1\}^n$ be a function. Suppose:

1. $s(n) \leq c \log n + c$, and a machine computes $1^{s(n)}$ from $1^n$, and $G_n(u)$ from $1^n$ and $u$, in time polynomial in $n$;
2. for each $n \geq n_0$ and each circuit $C$ with $n$ inputs and at most $n$ gates
$$ \Bigl| \Pr_{u} \bigl[ C(G_n(u)) = 1 \bigr] - \Pr_{r} \bigl[ C(r) = 1 \bigr] \Bigr| \leq \frac{1}{10} , $$ {#eq:ckts-generator}
where $u$ is uniform in $\{0, 1\}^{s(n)}$ and $r$ is uniform in $\{0, 1\}^n$.

Then $\mathrm{BPP} = \mathrm{P}$.
:::

::: proof
Let $A \in \mathrm{BPP}$, with a machine $M$ that uses $p(n)$ coins (@def:bppr-machine, @def:bppr-classes). The set of all $\langle x, r \rangle$ such that $|r| = p(|x|)$ and $M(x, r)$ accepts is in $\mathrm{P}$. So by @lem:ckts-table there is a polynomial $q$ such that a circuit with at most $q(n)$ gates computes the answer $M(x, r)$ from $x$ and $r$, for $|x| = n$. Fix $x$, that is, replace the inputs for $x$ by constants. This gives a circuit with at most $q(n)$ gates and the inputs $r$.

Let $m = \max(q(n), p(n), n_0, 1)$. We regard this circuit as a circuit with $m$ inputs that ignores all but the first $p(n)$. It has at most $m$ gates, so @eq:ckts-generator holds for it with $m$ in the place of $n$. A deterministic machine goes through all seeds $u \in \{0, 1\}^{s(m)}$. For each it runs $M(x, r)$, where $r$ consists of the first $p(n)$ letters of $G_m(u)$. It accepts if more than half of the runs accept.

If $x \in A$, then at least $\frac23$ of all $r$ lead to acceptance, so at least $\frac23 - \frac1{10} = \frac{17}{30} > \frac12$ of the seeds do. If $x \notin A$, these are at most $\frac13 + \frac1{10} = \frac{13}{30} < \frac12$ of the seeds. The number of seeds is polynomial in $m$, and $m$ is polynomial in $n$. So $A \in \mathrm{P}$.
:::

A generator against circuits with $n$ gates is enough for all polynomials, because we may use a longer word than $M$ needs. The seed grows only by a constant factor.

Where do such generators come from? N. Nisan and A. Wigderson found that one hard function is enough. Take $n$ subsets of the letters of the seed, such that any two have only few letters in common. The $i$-th letter of $G_n(u)$ is the value of the hard function at the letters of $u$ in the $i$-th subset. This is the [[nisan-wigderson-generator|**Nisan-Wigderson generator**]]. We state the theorem without proof [@nisanwigderson1994].

::: theorem thm:ckts-nisan-wigderson (Nisan and Wigderson) {lean="none: stated only; Mathlib has no Boolean circuits"}
Let $A \in \mathrm{E}$ and $\varepsilon > 0$. Suppose that for all large $n$ each circuit with $n$ inputs and at most $2^{\varepsilon n}$ gates gives the right answer to "$x \in A$" for at most $\bigl( \frac12 + 2^{-\varepsilon n} \bigr) 2^n$ words $x$ of length $n$. Then there is a generator with the properties of @prop:ckts-generator. So $\mathrm{BPP} = \mathrm{P}$.
:::

Here the function is hard for most inputs. R. Impagliazzo and Wigderson replaced this by a condition on the worst input [@impagliazzowigderson1997].

::: theorem thm:ckts-impagliazzo-wigderson (Impagliazzo and Wigderson) {lean="none: stated only; Mathlib has no Boolean circuits"}
Let $A \in \mathrm{E}$ and $\varepsilon > 0$. Suppose that for all large $n$ each circuit that decides $A$ for the words of length $n$ has more than $2^{\varepsilon n}$ gates. Then $\mathrm{BPP} = \mathrm{P}$.
:::

The words "for all large $n$" matter. If the condition holds only for infinitely many $n$, then we know only that the generator is good for infinitely many lengths, and @prop:ckts-generator cannot be used for the others. On 25 December 2026 no set in $\mathrm{E}$ with this property was known, although most functions have it, as the next section shows.

::: check chk:ckts-machines
1. In @ex:ckts-snapshots, on which letters do $K_1$, $K_2$ and $K_3$ depend?
2. Why can the constant $\frac{1}{10}$ in @prop:ckts-generator not be replaced by $\frac16$? Which constants work?
3. A generator has $s(n) = 3 \log n$ for the powers of $2$. How many runs does the machine of @prop:ckts-generator make for $m = 1024$?
:::
