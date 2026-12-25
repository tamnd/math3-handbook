---
title: The priority method
---

The sets of Kleene and Post need $\emptyset'$ at each step. To make $A$ and $B$ c.e., the construction must decide at each stage with what it has computed so far, and it can never take a number out again. Friedberg [@friedberg1957] and Muchnik [@muchnik1956] found, independently, how to do this.

::: theorem thm:tdeg-friedberg-muchnik (Friedberg and Muchnik) {lean="none: the proof uses the priority method, and it is long"}
There are c.e. sets $A$ and $B$ with $A \not\le_T B$ and $B \not\le_T A$. So $\mathbf{0} < \deg(A) < \mathbf{0}'$, and this answers Post's problem.
:::

::: definition def:tdeg-requirement (Requirements and priority) {lean="none: this library has no constructions by the priority method yet"}
The *requirements* are $R_{2e}$: $\chi_A \ne \varphi^B_e$, and $R_{2e + 1}$: $\chi_B \ne \varphi^A_e$, for $e \in \mathbb{N}$. $R_i$ has *higher priority* than $R_j$ if $i < j$. In the construction below, $R_i$ holds a *witness* $x_i$, a number on which it tries to make $\chi \ne \varphi$. When $R_i$ acts, it records the *restraint* $r_i$, the use of its run. A requirement is *initialized* when it loses its witness. It is *injured* when it is initialized after it has acted.
:::

A **priority method** is a construction that settles conflicts between requirements by a priority order. @fig:tdeg-requirements lists the first requirements.

::: figure fig:tdeg-requirements {fig=f5-tdeg-requirements width=0.95}
The first eight requirements, in order of priority from left to right. Each one reads one set as its oracle and may put its witness into the other. $R_i$ may injure only the requirements to its right.
:::

Let $\varphi^{Y}_e(x)[s]$ denote the run of oracle program $e$ on $x$ for at most $s$ steps, with the oracle $Y$. For even $i = 2e$ the *own* set of $R_i$ is $A$ and its oracle set is $B$; for odd $i = 2e + 1$ they are $B$ and $A$. A number is *fresh* at a stage if it is at least $1$ and larger than every number used so far: every witness, every member of $A$ or $B$, and every restraint.

::: algorithm alg:tdeg-friedberg-muchnik (Friedberg-Muchnik construction)
At the start $A_0 = B_0 = \emptyset$, and no requirement has a witness. At stage $s = 1, 2, \dots$:

1. Each $R_i$ with $i < s$ and no witness gets a fresh witness.
2. $R_i$ *requires attention* if $i < s$, $R_i$ has not acted since it got its witness $x_i$, and $\varphi^{Y}_e(x_i)[s]$ halts with output $0$, where $e = \lfloor i / 2 \rfloor$ and $Y$ is the oracle set of $R_i$ at this stage.
3. If some $R_i$ requires attention, let $i$ be the least such. Put $x_i$ into the own set of $R_i$, let $r_i$ be the use of the run, and initialize every $R_j$ with $j > i$.

$A$ is the union of the $A_s$, and $B$ the union of the $B_s$.
:::

```go file=examples/F5/priority/priority.go region=act
own, oracle := sets[i%2], sets[1-i%2]
r := hier.Run(opp[i/2], func(y int) bool { return oracle[y] }, s, wit[i])
if !r.Halted || r.Out != 0 {
    continue // R_i does not require attention
}
own[wit[i]] = true // now χ(x) = 1 ≠ 0 = φ(x) for x = wit[i]
ev := Event{Stage: s, Req: i, X: wit[i], Use: Use(r)}
fresh = max(fresh, ev.Use) // later witnesses lie above the use
// initialize the lower requirements
for j := i + 1; j < n; j++ {
    if run.Acted[j] {
        ev.Injured = append(ev.Injured, j) // R_j is injured
    }
    wit[j], run.Acted[j] = 0, false
}
```

An action of $R_i$ keeps the computation $\varphi^Y_e(x_i) = 0$: all later witnesses of lower requirements are fresh, so they lie above $r_i$, and only a higher requirement can put a number below $r_i$ into $Y$. A number that enters $A$ or $B$ stays there, even when its requirement is injured. A priority construction in which each requirement is injured only finitely often uses **finite injury**, and the next result shows that this one does.

::: proposition prop:tdeg-finite-injury (Finite injury) {lean="none: this library has no constructions by the priority method yet"}
For every $i$, $R_i$ acts at only finitely many stages, it is initialized at only finitely many stages, and it is met.
:::

::: proof
By induction on $i$ we show for every $i$: $R_i$ acts at only finitely many stages. Let $i \ge 0$, and suppose this holds for all $j < i$; for $i = 0$ there is no such $j$. Take a stage $s_0 > i$ after which no $R_j$ with $j < i$ acts. $R_i$ is initialized only when some $R_j$ with $j < i$ acts, so it is not initialized after $s_0$. So it keeps one witness $x$ from stage $s_0 + 1$ on, acts at most once more, and acts finitely often. It is initialized finitely often too.

Now let $i = 2e$, with final witness $x$; the odd case is the same. Since $x$ is final, no $R_j$ with $j < i$ acts after $R_i$ gets $x$. Each number is the witness of only one requirement, since witnesses are fresh.

*Case 1: $R_i$ acts with $x$*, at stage $s_1$, with use $r$. Then $x \in A$, and $\varphi^{B_{s_1}}_e(x) = 0$. After $s_1$, the numbers put into $B$ are witnesses of requirements $R_j$ with $j > i$, chosen after $s_1$, so they are fresh and larger than $r$. So $B$ and $B_{s_1}$ agree below $r$, and $\varphi^B_e(x) = 0 \ne 1 = \chi_A(x)$ by @prop:ahier-use.

*Case 2: $R_i$ never acts with $x$.* Then $x \notin A$, so $\chi_A(x) = 0$. Suppose that $\varphi^B_e(x) = 0$. Its run asks finitely many questions, and $B_s$ agrees with $B$ on them for all large $s$. So for all large $s$, $\varphi^{B_s}_e(x)[s]$ halts with output $0$, and $R_i$ requires attention. For large $s$ no $R_j$ with $j < i$ requires attention. Otherwise the least requirement that requires attention, the only one that acts at $s$, would be some $R_k$ with $k < i$. So $R_i$ acts with $x$, a contradiction. Hence $\varphi^B_e(x)$ is undefined or not $0$, and in both cases $\varphi^B_e(x) \ne \chi_A(x)$.
:::

::: proof (Proof of @thm:tdeg-friedberg-muchnik)
Each stage is a finite computation, since all runs stop after $s$ steps. So $A$ and $B$ are c.e. By @prop:tdeg-finite-injury every requirement is met, so $\chi_A \ne \varphi^B_e$ and $\chi_B \ne \varphi^A_e$ for every $e$. Thus $A \not\le_T B$ and $B \not\le_T A$. If $A$ were decidable, then $A \le_T B$. If $K \le_T A$, then $B \le_T K \le_T A$, since $B$ is c.e. Both are false, so $\mathbf{0} < \deg(A) < \mathbf{0}'$.
:::

## A run

`FriedbergMuchnik` runs the construction with the four programs of `Opponents` in place of $\varphi_0, \dots, \varphi_3$, so with the requirements $R_0, \dots, R_7$. @fig:tdeg-run shows $12$ stages, and @fig:tdeg-injury shows the life of each witness.

- Stages $1$ and $2$: $R_0$ gets the witness $1$ and $R_1$ gets $2$, the least fresh numbers, since fresh numbers are at least $1$. `Wait` finds no member of the empty oracle and does not halt.
- Stages $3$ and $4$: `Zero` halts at once, so $R_2$ puts its witness $3$ into $A$ and $R_3$ puts $4$ into $B$, with use $0$.
- Stage $5$: `Wait` on $2$ with the oracle $A = \{ 3 \}$ asks about $2$ and $3$ and halts. $R_1$ puts $2$ into $B$ with restraint $4$, and it injures $R_2$ and $R_3$. The numbers $3$ and $4$ stay in $A$ and $B$.
- Stage $6$: `Wait` on $1$ with $B = \{ 2, 4 \}$ halts with use $3$. $R_0$ puts $1$ into $A$, below the restraint $4$, and injures $R_1$.
- Stages $7$ to $10$: $R_2$ acts with the witness $11$, $R_1$ with $10$ and use $12$, which injures $R_2$ again, then $R_2$ with $21$ and $R_3$ with $27$.

`NextIn` outputs a number $y \ge x \ge 1$, never $0$, so $R_4$ and $R_5$ never act. They are met with the witness outside the set. `Loop` never halts, so $R_6$ and $R_7$ never act either. At the end $A = \{ 1, 3, 11, 21 \}$ and $B = \{ 2, 4, 10, 27 \}$. $R_1$ is injured once, $R_2$ twice and $R_3$ once.

::: figure fig:tdeg-run {fig=f5-tdeg-run width=1.0}
The run of `FriedbergMuchnik` against `Opponents` for $12$ stages. Each row is a stage with an action: the requirement that acts, the number it puts into $A$ or $B$, and the use of its run. The last column lists the requirements that it injures.
:::

::: figure fig:tdeg-injury {fig=f5-tdeg-injury width=1.0}
The same run as a time line, with a row for each of $R_0, \dots, R_3$. A bar shows how long a witness is held, a dot marks an action, and a cross marks an injury. The witness that $R_2$ holds at the end is its fourth one.
:::

::: check chk:tdeg-friedberg-muchnik
1. At stage $6$ the run of `Wait` on $2$ still gives $0$ with the new $A = \{ 1, 3 \}$. Why is $R_1$ initialized all the same?
2. Why must the witness of $R_i$ be fresh, and not any number outside $A$?
3. Which requirement is never injured?
:::
