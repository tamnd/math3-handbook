---
title: The bounded tableau
---

Church's theorem wrote a run as a first-order sentence (@prop:rice-tableau-sentence). With a bound $T$ on the steps a propositional formula suffices, the tableau of D12 (@def:ckl-tableau), here for one-way machines (@thm:turm-one-way).

Let $M$ be a one-way machine with $g = |\Gamma| \ge 2$ tape symbols and $q = |Q|$ states. A *cell symbol* is $(\mathord{-}, a)$, a cell without the head, or $(p, a)$, the head in the state $p$; there are $s = g(q + 1)$ of them. $(p, a)$ is *halting* if $\delta(p, a)$ is undefined. In $T$ steps the head visits only the cells $0, \dots, T$.

The *local rule* $f$ gives the symbol of cell $x$ after a step from the symbols $l$, $c$ and $r$ of the cells $x - 1$, $x$ and $x + 1$, when at most one holds the head. Cell $0$ has no $l$, and cell $T$ no $r$.

1. If $c = (p, a)$ is halting, then $f = c$. If $\delta(p, a) = (b, \mathrm{L}, p')$ at cell $0$, then $f = (p', b)$. Otherwise $\delta(p, a) = (b, D, p')$ gives $f = (\mathord{-}, b)$.
2. If $c = (\mathord{-}, a)$ and $l = (p, e)$ with $\delta(p, e) = (b, \mathrm{R}, p')$, then $f = (p', a)$.
3. If $c = (\mathord{-}, a)$ and $r = (p, e)$ with $\delta(p, e) = (b, \mathrm{L}, p')$, then $f = (p', a)$.
4. In all other cases $f = c$.

::: theorem thm:pnp-bounded-tableau (The bounded tableau)
Let $u$ be a word, $m \ge 0$ and $T \ge 1$ with $|u| + m \le T + 1$. Let $\varphi$ be the CNF formula with a variable $z_{t, x, \sigma}$ for $0 \le t, x \le T$ and each cell symbol $\sigma$, and with these clauses.

(a) For each $t$ and $x$: the clause $\bigvee_{\sigma} z_{t, x, \sigma}$, and $\neg z_{t, x, \sigma} \vee \neg z_{t, x, \tau}$ for $\sigma \ne \tau$.

(b) For each $x$: the unit clause $z_{0, x, \sigma}$ with $\sigma$ holding $u_x$ if $x < |u|$ and $\sqcup$ if $x \ge |u| + m$, and $z_{0, x, \sigma_0} \vee z_{0, x, \sigma_1}$ with $\sigma_i$ holding $i$ otherwise. These symbols carry $q_0$ at cell $0$ and no head elsewhere.

(c) For each $t < T$, each $x$ and each triple $(l, c, r)$ with at most one head: $\neg z_{t, x - 1, l} \vee \neg z_{t, x, c} \vee \neg z_{t, x + 1, r} \vee z_{t + 1, x, f(l, c, r)}$, without $l$ at $x = 0$ and without $r$ at $x = T$.

(d) The clause $\bigvee z_{T, x, \sigma}$ over all $x$ and all halting $\sigma$.

Then $\varphi$ is satisfiable exactly when $M$ halts on $u y$ within $T$ steps for some $y \in \{ 0, 1 \}^m$.
:::

::: proof
For a word $y$ let $h$ be the number of steps of $M$ on $u y$, with $h = \infty$ if it does not halt. Let $R_t$ be the row of cell symbols after $\min(t, h)$ steps, on the cells $0, \dots, T$. The invariant is: $R_t$ has exactly one head, at a cell $\le \min(t, h)$; each step moves the head by at most one cell. We claim that $f$ maps the windows of $R_t$ to $R_{t + 1}$ for $t < T$. If $t \ge h$, cases 1 and 4 copy every cell. If $t < h$, the head is at a cell $\le t \le T - 1$; case 1 writes the cell it leaves or keeps the head at cell $0$, cases 2 and 3 move it, and case 4 copies the rest. The cell $T + 1$ never holds the head, so the missing $r$ at $x = T$ loses nothing.

If $h \le T$, set $z_{t, x, \sigma}$ true exactly when cell $x$ of $R_t$ is $\sigma$. Then (a) and (b) hold, (c) by the claim, and (d) since $R_T$ is the halting configuration. Conversely, let an assignment satisfy $\varphi$. By (a) each cell of each row has exactly one symbol, and by (b) row $0$ is $R_0$ for the word $y$ that it holds in the cells $|u|, \dots, |u| + m - 1$. By induction on $t$, row $t$ is $R_t$: its windows have at most one head by the invariant, so (c) forces row $t + 1$ to be $R_{t + 1}$ by the claim. By (d), $R_T$ has a halting symbol. If $h > T$, then $R_T$ is the configuration after $T$ steps, and its head is on a symbol with a row of $\delta$. So $h \le T$.
:::

::: proposition prop:pnp-tableau-size (Size of the tableau)
The formula $\varphi$ of @thm:pnp-bounded-tableau has $(T + 1)^2 s$ variables and
$$ N = (T + 1)^2 \Bigl( 1 + \frac{s(s - 1)}{2} \Bigr) + (T + 1) + T \bigl( 2 g^2 (1 + 2q) + (T - 1) g^3 (1 + 3q) \bigr) + 1 $$ {#eq:pnp-tableau-count}
clauses, and $N \le (T + 1)^2 \bigl( s^2 + g^3 (1 + 3q) \bigr)$.
:::

::: proof
The four terms count (a), (b), (c) and (d). In (c) the cells $0$ and $T$ have pairs, $g^2$ without a head and $2 q g^2$ with one, and the $T - 1$ others have triples, $g^3 + 3 q g^3$. For the bound, $1 + s(s - 1)/2 \le s^2 / 2$ and $T(T - 1) \le (T + 1)^2$. Since $T \le (T + 1)^2 / 4$ and $T + 2 \le 3(T + 1)^2 / 4 \le (T + 1)^2 g^2 q^2 / 2$, the remaining terms are at most $(T + 1)^2 s^2 / 2$.
:::

This proves the theorem of Cook and Levin, that CNF-SAT is NP-complete (@thm:ckl-cook-levin). CNF-SAT is in NP by @prop:ckl-sat-in-np. Let $A \in \mathrm{NP}$, and let $M$ and $p$ be built as in the proof of @prop:pnp-np-sigma-one, 1 ⇒ 2, so that $M$ halts on $x \# y$ within $p(|x|)$ steps or not at all. By @thm:turm-one-way, part 2, $M$ may be one-way. For $|x| = n$ put $u = x \#$, $m = p(n)$ and $T = n + 1 + p(n)$, so that $|u| + m = T$. Then $x \in A$ exactly when the formula $\varphi$ is satisfiable. It has $O(T^2)$ clauses of at most $s$ literals, written in time polynomial in $n$, so $x \mapsto \varphi$ reduces $A$ to CNF-SAT in polynomial time.

The legal windows of D12 (@def:ckl-window) are the clauses (c).

::: algorithm alg:pnp-tableau (Write the bounded tableau)
Input: a one-way machine $M$, a word $u$, a number $m$ of free cells and $T \ge 1$ with $|u| + m \le T + 1$.

1. Number the variables $z_{t, x, \sigma}$, and write the clauses (a), (b) and (d).
2. For each $t < T$, each $x$ and each window $(l, c, r)$ with at most one head, compute $f(l, c, r)$ and write the clause (c).
:::

```go file=examples/F5/time/tableau.go region=next
if c.State != "" {
    a, ok := tb.M.Delta[tm.Key{State: c.State, Sym: c.C}]
    switch {
    case !ok:
        return c // the run has halted: the cell is copied
    case a.Move == tm.L && l == nil:
        return Sym{a.Next, a.Write} // a move left at cell 0 stays
    default:
        return Sym{"", a.Write} // the head leaves the cell
    }
}
if l != nil && l.State != "" {
    a, ok := tb.M.Delta[tm.Key{State: l.State, Sym: l.C}]
    if ok && a.Move == tm.R {
        return Sym{a.Next, c.C} // the head comes from the left
    }
}
if r != nil && r.State != "" {
    a, ok := tb.M.Delta[tm.Key{State: r.State, Sym: r.C}]
    if ok && a.Move == tm.L {
        return Sym{a.Next, c.C} // the head comes from the right
    }
}
return c
```

`Build` writes the formula, and `Solve` runs DPLL (@alg:bool-dpll). Our example is the one-way machine Parity. It moves right in the states $E$ and $O$ and switches between them at each $1$. At a blank, $E$ moves on forever and $O$ moves left into the halting state $H$. So it halts on $w$ exactly when $w$ has an odd number of $1$s, after $|w| + 1$ steps. Here $g = 3$, $q = 3$ and $s = 12$ (@fig:pnp-tableau, @fig:pnp-clauses).

::: figure fig:pnp-tableau {fig=f5-pnp-tableau width=1.0}
The rows $R_0, \dots, R_5$ of Parity on $1011$, on the cells $0, \dots, 5$, with the state at the head. The run halts after $5$ steps in $H$, so clause (d) holds.
:::

::: figure fig:pnp-clauses {fig=f5-pnp-clauses width=1.0}
The cell $x = 1$ of @fig:pnp-tableau. The window at $t = 1$ has $l = (\mathord{-}, 1)$, $c = (O, 0)$ and $r = (\mathord{-}, 1)$, and the local rule gives $(\mathord{-}, 0)$ in row $2$. Each cell has $67$ clauses (a), each inner cell $270$ clauses (c) for one step, and the cells $0$ and $T$ have $63$.
:::

With $u$ empty, $m = 4$ and $T = 5$, the formula has $432$ variables and $8449$ clauses, and DPLL finds $y = 1110$ in $9$ calls. D12's tableau for the same case has $540$ variables and $11\,653$ clauses, and `TestD12` checks that both formulas agree with the run on all $16$ words of length $4$.

::: check chk:pnp-cook-levin
1. Why are windows with two heads left out of (c)?
2. How many variables does the formula for Parity have with $T = 2$?
3. Why does the proof of @thm:ckl-cook-levin above need a machine that halts within $p(|x|)$ steps or not at all?
:::
