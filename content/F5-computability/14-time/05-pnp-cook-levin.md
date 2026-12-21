---
title: The bounded tableau
---

Church's theorem wrote the run of a machine as a sentence of first-order logic that is valid exactly when the run halts (@prop:rice-tableau-sentence). The run may be as long as it likes, so the sentence needs quantifiers. With a bound $T$ on the steps, the run fits in a finite table, and a formula of propositional logic can describe it. This is the tableau of D12 (@def:ckl-tableau), written here for the one-way machines of @thm:turm-one-way.

Let $M$ be a one-way machine with the tape alphabet $\Gamma$ and the state set $Q$, and let $g = |\Gamma| \ge 2$ and $q = |Q|$. A *cell symbol* is a pair $(\mathord{-}, a)$, a cell without the head, or $(p, a)$, the head in the state $p$, for $a \in \Gamma$ and $p \in Q$. There are $s = g(q + 1)$ of them. The symbol $(p, a)$ is *halting* if $\delta(p, a)$ is undefined. In $T$ steps the head visits only the cells $0, \dots, T$, so a row of $T + 1$ cell symbols holds every configuration that matters.

The *local rule* $f$ gives the symbol of cell $x$ after a step from the symbols $l$, $c$ and $r$ of the cells $x - 1$, $x$ and $x + 1$ before it, when at most one of them holds the head. At cell $0$ there is no $l$, and at cell $T$ there is no $r$.

1. If $c = (p, a)$ is halting, then $f = c$. If $\delta(p, a) = (b, \mathrm{L}, p')$ at cell $0$, then $f = (p', b)$. Otherwise $\delta(p, a) = (b, D, p')$ gives $f = (\mathord{-}, b)$.
2. If $c = (\mathord{-}, a)$ and $l = (p, e)$ with $\delta(p, e) = (b, \mathrm{R}, p')$, then $f = (p', a)$.
3. If $c = (\mathord{-}, a)$ and $r = (p, e)$ with $\delta(p, e) = (b, \mathrm{L}, p')$, then $f = (p', a)$.
4. In all other cases $f = c$.

::: theorem thm:pnp-bounded-tableau (The bounded tableau)
Let $u$ be a word, $m \ge 0$ and $T \ge 1$ with $|u| + m \le T + 1$. Let $\varphi$ be the CNF formula with a variable $z_{t, x, \sigma}$ for $0 \le t, x \le T$ and each cell symbol $\sigma$, and with these clauses.

(a) For each $t$ and $x$: the clause $\bigvee_{\sigma} z_{t, x, \sigma}$, and $\neg z_{t, x, \sigma} \vee \neg z_{t, x, \tau}$ for $\sigma \ne \tau$.

(b) For each $x$: the unit clause of the start symbol of cell $x$ if $x < |u|$ or $x \ge |u| + m$, and $z_{0, x, \sigma_0} \vee z_{0, x, \sigma_1}$ for the cells $|u| \le x < |u| + m$. Here the start symbol of cell $x$ has the tape symbol $u_x$ for $x < |u|$ and $\sqcup$ for $x \ge |u| + m$, and $\sigma_0$, $\sigma_1$ have $0$ and $1$. At cell $0$ these symbols carry the start state $q_0$, and elsewhere no head.

(c) For each $t < T$, each $x$ and each triple $(l, c, r)$ with at most one head: $\neg z_{t, x - 1, l} \vee \neg z_{t, x, c} \vee \neg z_{t, x + 1, r} \vee z_{t + 1, x, f(l, c, r)}$, without $l$ at $x = 0$ and without $r$ at $x = T$.

(d) The clause $\bigvee z_{T, x, \sigma}$ over all $x$ and all halting $\sigma$.

Then $\varphi$ is satisfiable exactly when $M$ halts on $u y$ within $T$ steps for some $y \in \{ 0, 1 \}^m$.
:::

::: proof
For a word $y$ let $h$ be the number of steps of $M$ on $u y$, with $h = \infty$ if it does not halt, and let $R_t$ be the row of cell symbols of the configuration after $\min(t, h)$ steps, on the cells $0, \dots, T$. The invariant is: $R_t$ has exactly one head, at a cell $\le \min(t, h)$. It holds for $t = 0$, and each step moves the head by at most one cell. We claim that $f$, applied to the windows of $R_t$ for $t < T$, gives $R_{t + 1}$. If $t \ge h$, the head is on a halting symbol, and cases 1 and 4 copy every cell. If $t < h$, the head is at a cell $\le t \le T - 1$, and case 1 writes the cell it leaves, or keeps it at cell $0$. Cases 2 and 3 put it on the cell it enters, which is at most $t + 1 \le T$. Every other cell is copied. The cell $T + 1$ never holds the head, so the missing $r$ at $x = T$ loses nothing.

If $M$ halts on $u y$ with $h \le T$, set $z_{t, x, \sigma}$ true exactly when cell $x$ of $R_t$ is $\sigma$. Clauses (a) and (b) hold, (c) holds by the claim, and (d) holds since $R_T$ is the halting configuration. Conversely, let an assignment satisfy $\varphi$. By (a) each cell of each row has exactly one symbol, and by (b) row $0$ is $R_0$ for the word $y$ that it holds in the cells $|u|, \dots, |u| + m - 1$. By induction on $t$, row $t$ is $R_t$: its windows have at most one head by the invariant, so (c) forces row $t + 1$ to be $R_{t + 1}$ by the claim. By (d), $R_T$ has a halting symbol. If $h > T$, then $R_T$ is the configuration after $T$ steps, and its head is on a symbol with a row of $\delta$. So $h \le T$.
:::

::: proposition prop:pnp-tableau-size (Size of the tableau)
The formula $\varphi$ of @thm:pnp-bounded-tableau has $(T + 1)^2 s$ variables and
$$ N = (T + 1)^2 \Bigl( 1 + \frac{s(s - 1)}{2} \Bigr) + (T + 1) + T \bigl( 2 g^2 (1 + 2q) + (T - 1) g^3 (1 + 3q) \bigr) + 1 $$ {#eq:pnp-tableau-count}
clauses, and $N \le (T + 1)^2 \bigl( s^2 + g^3 (1 + 3q) \bigr)$.
:::

::: proof
The four terms count (a), (b), (c) and (d). For (c), a pair or triple of cell symbols with at most one head has no head, $g^2$ or $g^3$ choices, or one head in one of $2$ or $3$ places, $q g^2$ or $q g^3$ choices. The cells $0$ and $T$ have pairs, and the $T - 1$ others have triples. For the bound, $1 + s(s - 1)/2 \le s^2 / 2$ since $s \ge 2$, and $T(T - 1) \le (T + 1)^2$. For $T \ge 1$ we have $T \le (T + 1)^2 / 4$ and $T + 2 \le 3(T + 1)^2 / 4$. With $g \ge 2$ and $q \ge 1$ this gives
$$ (T + 2) + 2T g^2 (1 + 2q) \le (T + 1)^2 \Bigl( \frac{3}{4} + \frac{g^2 (1 + 2q)}{2} \Bigr) \le (T + 1)^2 \frac{g^2 (q + 1)^2}{2} = (T + 1)^2 \frac{s^2}{2} . $$
The middle step uses $(q + 1)^2 = 1 + 2q + q^2$ and $3/4 \le g^2 q^2 / 2$.
:::

The test `TestNumbers` checks the bound for $2 \le g \le 6$, $1 \le q \le 8$ and $1 \le T \le 40$. For a fixed machine the formula has $O(T^2)$ clauses of at most $s$ literals each.

::: theorem thm:pnp-cook-levin (Cook, Levin)
CNF-SAT, the set of satisfiable formulas in CNF (@def:bool-cnf, @def:bool-sat), is NP-complete.
:::

::: proof
CNF-SAT is in NP by @prop:ckl-sat-in-np. Let $A \in \mathrm{NP}$, and let $M$ and $p$ be the machine and the polynomial built in the proof of @prop:pnp-np-sigma-one, part 1 ⇒ 2. On a word $x \# y$ with $|y| = p(|x|)$ this $M$ halts within $p(|x|)$ steps or not at all. By @thm:turm-one-way, part 2, we may take $M$ one-way with the same steps. For $x$ of length $n$ put $u = x \#$, $m = p(n)$ and $T = n + 1 + p(n)$, so that $|u| + m = T$. Then $x \in A$ exactly when $M$ halts on $u y$ within $T$ steps for some $y \in \{ 0, 1 \}^m$, which is exactly when $\varphi$ is satisfiable. By @prop:pnp-tableau-size, $\varphi$ has $O(T^2)$ clauses of at most $s$ literals, and a machine writes them with variable numbers in binary in time polynomial in $n$. So $x \mapsto \varphi$ is a reduction in polynomial time from $A$ to CNF-SAT.
:::

Cook proved the theorem in 1971 [@cook1971], for reductions with an oracle. Levin proved it independently for search problems [@levin1973]. The proof of D12 (@thm:ckl-cook-levin) is the same construction for a machine with accepting and rejecting states, and its legal windows (@def:ckl-window) are the clauses (c).

::: algorithm alg:pnp-tableau (Write the bounded tableau)
Input: a one-way machine $M$, a word $u$, a number $m$ of free cells and $T \ge 1$ with $|u| + m \le T + 1$.

1. List the cell symbols and number the variables $z_{t, x, \sigma}$.
2. For each $t$ and $x$, write the clauses (a).
3. For each $x$, write the clause (b).
4. For each $t < T$, each $x$ and each window $(l, c, r)$ with at most one head, compute $f(l, c, r)$ and write the clause (c).
5. Write the clause (d), and return the formula.
:::

```go file=examples/F5/time/tableau.go region=next
```

The function `Build` writes the formula, and `Solve` runs the DPLL program of F2 (@alg:bool-dpll) on it. Our example is the one-way machine Parity with the states $E$, $O$ and $H$ and the rows
$$ E 0 \to 0 \mathrm{R} E, \quad E 1 \to 1 \mathrm{R} O, \quad O 0 \to 0 \mathrm{R} O, \quad O 1 \to 1 \mathrm{R} E, \quad E \sqcup \to \sqcup \mathrm{R} E, \quad O \sqcup \to \sqcup \mathrm{L} H . $$
It halts on $w$ exactly when $w$ has an odd number of $1$s, after $|w| + 1$ steps. Here $g = 3$, $q = 3$ and $s = 12$. @fig:pnp-tableau shows its run on $1011$, and @fig:pnp-clauses shows the clauses of one cell.

::: figure fig:pnp-tableau {fig=f5-pnp-tableau width=1.0}
The rows $R_0, \dots, R_5$ of Parity on $1011$ with $T = 5$, on the cells $0, \dots, 5$. The cell with the head shows the state. The run halts after $5$ steps in $H$, so the halt clause (d) holds in row $5$.
:::

::: figure fig:pnp-clauses {fig=f5-pnp-clauses width=1.0}
The clauses of the cell $x = 1$ of the run of @fig:pnp-tableau. The window at $t = 1$ has $l = (\mathord{-}, 1)$, $c = (O, 0)$ and $r = (\mathord{-}, 1)$, and the local rule gives $(\mathord{-}, 0)$ in row $2$. Each cell has $67$ clauses (a), each inner cell $270$ clauses (c) for one step, and the cells $0$ and $T$ have $63$.
:::

With $u$ empty, $m = 4$ free cells and $T = 5$, the formula has $432$ variables and $8449$ clauses, as @eq:pnp-tableau-count gives. DPLL finds it satisfiable in $9$ calls, with $y = 1110$ in the free cells. With $m = 3$ it is unsatisfiable for $T = 3$ and satisfiable for $T = 4$, since a word of length $3$ needs $4$ steps. The tableau of D12 for the same machine with accepting and rejecting states and four free cells has $540$ variables and $11\,653$ clauses. The test `TestD12` checks on all $16$ words of length $4$ that the two formulas and the run agree.

::: check chk:pnp-cook-levin
1. Why are windows with two heads left out of (c)?
2. How many variables does the formula for Parity have with $T = 2$?
3. Why does the proof of @thm:pnp-cook-levin need a machine that halts within $p(|x|)$ steps or not at all?
:::
