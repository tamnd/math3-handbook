---
title: Moser's procedure Fix and entropy compression
---

Now let $\varphi$ be a formula in conjunctive normal form with the variables $x_1, \dots, x_n$ and the clauses $C_1, \dots, C_m$. Each clause has $k$ literals with $k$ distinct variables. A clause $C$ is false under exactly one of the $2^k$ assignments of its variables. For a clause $C$ let $\Gamma[C]$ be the list of the clauses that share a variable with $C$, with $C$ itself included, in the order of their indices. For the ring formula, $\Gamma[C_1] = (C_1, C_2, C_8)$ and $\Gamma[C_5] = (C_4, C_5, C_6)$.

## The procedure

Moser's procedure resamples a false clause $C$ and then repairs, by calls inside the call, all clauses of $\Gamma[C]$ that the new values made false. As it runs, it writes a record of bits. Let $b$ be a number with $2^b \ge |\Gamma[C]|$ for every clause $C$. The place of a clause in a list $\Gamma[C]$ is a number from $0$ to $|\Gamma[C]| - 1$, and it is written in binary with $b$ bits.

::: algorithm alg:alll-fix (Moser's procedure Fix) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Input: a formula $\varphi$ with the lists $\Gamma[C]$, and the number $b$. Output: values of $x_1, \dots, x_n$ that satisfy $\varphi$, and a record of bits.

The main procedure Solve:

1. Give each variable the value $0$ or $1$, independently and uniformly.
2. For $i = 1, \dots, m$ in turn: if $C_i$ is false, write $1$ and call Fix$(C_i)$; otherwise write $0$.
3. Return the values and the record.

The procedure Fix$(C)$:

1. Give the $k$ variables of $C$ new values, independently and uniformly.
2. While some clause of $\Gamma[C]$ is false: let $D$ be the first such clause in $\Gamma[C]$, write $1$ and the place of $D$ in $\Gamma[C]$ with $b$ bits, and call Fix$(D)$.
3. Write $0$ and return.
:::

The program `lll.go` in `examples/D15/lll` follows the algorithm. In the program the clauses count from $0$, the record is the slice `Log`, and `Limit` stops a run right after a given call has drawn its values. We use this stop in the proof below.

```go file=examples/D15/lll/lll.go region=fix
// Solve draws all values. Then for i = 0, 1, ... it calls fix on the clause i if this clause is false when its
// turn comes. The log gets one bit for each i: 1 if fix is called on the clause i, and 0 if not.
func (s *Fixer) Solve() {
    for v := range s.X {
        s.X[v] = s.Next()
    }
    for c := range s.F.Clauses {
        if s.stop() {
            return
        }
        call := s.F.False(c, s.X)
        s.Log = append(s.Log, call)
        if call {
            s.fix(c)
        }
    }
}

// fix draws new values for the variables of the clause c. Then, while some clause of Γ[c] is false, it writes
// 1 and the place j of the first false clause in B bits, and calls fix on it. At the end it writes 0.
func (s *Fixer) fix(c int) {
    s.Calls = append(s.Calls, c)
    for _, l := range s.F.Clauses[c] {
        s.X[Var(l)] = s.Next()
    }
    for !s.stop() {
        j := s.firstFalse(c)
        if j < 0 {
            s.Log = append(s.Log, false)
            return
        }
        s.Log = append(s.Log, true)
        for i := s.B - 1; i >= 0; i-- {
            s.Log = append(s.Log, j>>i&1 == 1)
        }
        s.fix(s.Nbr[c][j])
    }
}
```

A call can make clauses false that were true, but only clauses of its own list, and it repairs them before it returns. This is the invariant of the procedure.

::: proposition prop:alll-fix-invariant (What a call of Fix keeps) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
If a call Fix$(C)$ returns, then at its return the clause $C$ is true, and each clause that was true at the start of the call is true at its return. If Solve stops, its values satisfy $\varphi$.
:::

::: proof
A call that returns makes finitely many calls inside it. We use induction on this number. Each call Fix$(D)$ inside Fix$(C)$ returns and makes fewer calls inside it, so by the induction hypothesis it keeps true each clause that is true at its start.

The call Fix$(C)$ returns only when all clauses of $\Gamma[C]$ are true. Since $C$ is in $\Gamma[C]$, the clause $C$ is true at the return. Now let $D'$ be a clause that is true at the start of the call. If $D'$ is in $\Gamma[C]$, it is true at the return, as all of $\Gamma[C]$ is. If not, $D'$ shares no variable with $C$, so the new values of step 1 leave it true. Each call inside then starts with $D'$ true and keeps it true. So $D'$ is true at the return.

For Solve, we show by induction on $i$ that $C_1, \dots, C_i$ are true after the turn of $i$. If $C_i$ is true at its turn, nothing changes. If not, Fix$(C_i)$ makes $C_i$ true and keeps $C_1, \dots, C_{i-1}$ true. After the turn of $m$ all clauses are true.
:::

So Fix is a Las Vegas algorithm: when Solve stops, its output is correct. Only the number $T$ of calls of Fix is random.

::: example ex:alll-fix-run (Fix on the ring)
Run Solve on the ring formula with $b = 2$, since each list $\Gamma[C_i]$ has $3$ clauses, and with the bits of `rand.NewPCG(2026, 50)` of @ex:alll-ring-run. The lists that we need are $\Gamma[C_1] = (C_1, C_2, C_8)$, $\Gamma[C_2] = (C_1, C_2, C_3)$ and $\Gamma[C_5] = (C_4, C_5, C_6)$.

1. The clause $C_1$ is false at its turn. Solve writes $1$, and call 1, Fix$(C_1)$, draws $111$. Now $C_2$ is false, at the place $1$ of $\Gamma[C_1]$. Call 1 writes $1$ and $01$, and call 2, Fix$(C_2)$, draws $110$ for $(x_3, x_4, x_5)$. All of $\Gamma[C_2]$ is true, so call 2 writes $0$. All of $\Gamma[C_1]$ is true, so call 1 writes $0$.
2. The clauses $C_2$, $C_3$ and $C_4$ are true at their turns, and Solve writes $000$.
3. The clause $C_5$ is false. Solve writes $1$, and call 3 draws $100$, the old values. The clause $C_5$ is at the place $1$ of $\Gamma[C_5]$, so call 3 writes $101$, and call 4 draws $110$. Then calls 4 and 3 write $0$ each, and Solve writes $000$ for $C_6$, $C_7$ and $C_8$.

The record is $1\,101\,0\,0\,000\,1\,101\,0\,0\,000$, of $18$ bits. The calls are on $C_1, C_2, C_5, C_5$, as in the run of @ex:alll-ring-run, and the final values are `1111000111000100`. @fig:alll-fix shows the calls as a tree.
:::

::: figure fig:alll-fix {fig=d15-alll-fix width=0.8}
The run of @ex:alll-fix-run. The top row is Solve, with the bit that it writes at the turn of each clause. Below it are the four calls of Fix, numbered in their order. Each edge from a call to a call inside it carries the bits $1$ and the place in the list, and each call writes $0$ when it returns.
:::

Now stop the same run right after call 4 has drawn its values. The record so far is `1101000001101`, of $13$ bits, and the values are `1111000111000100`. From these two strings alone we can rebuild all the bits that the run has read.

1. Read the record as Solve and Fix write it. The first $1$ is a call on $C_1$. The next bits $1$ and $01$ are a call on the place $1$ of $\Gamma[C_1]$, which is $C_2$. The two bits $0$ end calls 2 and 1. The bits $000$ are the turns of $C_2$, $C_3$ and $C_4$. Then $1$ is a call on $C_5$, and $1$ and $01$ are a call on the place $1$ of $\Gamma[C_5]$, which is $C_5$. So the calls are on $C_1, C_2, C_5, C_5$.
2. Go back from call 4. Each call is made only when its clause is false, and no value changes between this test and the draw. So before call 4, $(x_9, x_{10}, x_{11})$ was $100$, the false values of $C_5$, and call 4 drew the present values $110$. In the same way call 3 drew $100$, and before it the values were $100$ again. Call 2 drew $110$ for $(x_3, x_4, x_5)$, and before it these were $100$. Call 1 drew $111$, and before it $(x_1, x_2, x_3)$ was $100$.

So the start was `1000000110000100`, and the calls drew $111$, $110$, $100$ and $110$. The code here has $13 + 16 = 29$ bits for $16 + 12 = 28$ random bits, so it compresses nothing. The ring has lists of $3$ clauses, which is too many for $k = 3$. The theorem below needs lists so short that each call writes fewer bits than it reads.

## The theorem

In a run stopped right after call $t$ has drawn its values, let $R$ be the record so far and let $x$ be the values at that moment. Let $\operatorname{code}(r)$ be the string $R$ followed by the $n$ bits of $x$, where $r$ is the string of the bits that the run has read.

::: theorem thm:alll-entropy-compression (Moser's theorem by entropy compression) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let $k \ge 3$, and let each clause of $\varphi$ share a variable with at most $2^{k-3} - 1$ other clauses. Run Solve with $b = k - 3$ on uniform random bits, and let $T$ be the number of calls of Fix. Then for every integer $t \ge m$,

$$
\mathbb{P}(T \ge t) < 2^{m - t}.
$$

So $T$ is finite with probability $1$, $\mathbb{E}\,T < m + 1$, Solve returns values that satisfy $\varphi$, and $\varphi$ is satisfiable.
:::

Each list $\Gamma[C]$ has at most $2^{k-3}$ clauses, so its places fit in $b = k - 3$ bits. A call reads $k$ bits, and it writes at most $1 + (k - 3) + 1 = k - 1$ bits. It saves one bit, and this is enough.

The proof has four steps.

1. Stop the run right after call $t$, and let the code be $\operatorname{code}(r)$.
2. Show that the code is injective: the bits $r$ can be rebuilt from it.
3. Count the bits of the code.
4. Apply @lem:alll-incompressible, and sum over $t$.

::: proof
Fix an integer $t \ge 1$. Solve reads $n$ bits at the start and each call reads $k$ bits, so a run with $T \ge t$ has read $N = n + tk$ bits when call $t$ has drawn its values. Whether $T \ge t$ holds is decided by the first $N$ bits. Let $B_t \subseteq \{0, 1\}^N$ be the set of the first $N$ bits of the runs with $T \ge t$. For $r \in B_t$ stop the run right after call $t$ has drawn its values, and form $\operatorname{code}(r)$.

Step 2. Let $r \in B_t$. The last $n$ bits of $\operatorname{code}(r)$ are the values $x$, and the rest is the record $R$. Read $R$ from the start, as in @ex:alll-fix-run. At the top level, a bit for the turn of $C_i$ is $0$, or it is $1$ and starts a call on $C_i$. Inside a call on $C$, a bit $0$ ends the call, and a bit $1$ with the next $b$ bits starts a call on the clause at that place of $\Gamma[C]$. So $R$ gives the clauses $D_1, \dots, D_t$ of the calls, in order. Now take $s = t, t - 1, \dots, 1$ in turn. Call $s$ is made only when $D_s$ is false, and no value changes between this test and the draw of call $s$. Only one assignment of the $k$ variables of $D_s$ makes $D_s$ false. So the bits drawn by call $s$ are the present values of the variables of $D_s$, and the values before the draw are the present values with $D_s$ made false. At the end we have the $n$ values of the start and the $tk$ drawn bits, which together are $r$. So $\operatorname{code}$ is injective on $B_t$.

Step 3. The top level writes one bit for each turn that it reaches, at most $m$ bits. Each call inside a call costs $1 + b = k - 2$ bits. Call 1 is made by Solve, so at most $t - 1$ calls are inside calls. Each call that returns writes one $0$, and call $t$ has not returned, so there are at most $t - 1$ of these bits. Hence

$$
\begin{aligned}
|\operatorname{code}(r)| &\le n + m + (t - 1)(k - 2) + (t - 1) \\
&= N - (t - m) - (k - 1) < N - (t - m).
\end{aligned}
$$

Step 4. Let $t \ge m$, so that $c = t - m \ge 0$. By step 3 the event $T \ge t$ is the event that $r \in B_t$ and $|\operatorname{code}(r)| < N - c$. The first $N$ bits of a uniform sequence are uniform on $\{0, 1\}^N$, so @lem:alll-incompressible gives $\mathbb{P}(T \ge t) < 2^{m-t}$. This tends to $0$, so $\mathbb{P}(T = \infty) = 0$. Then

$$
\mathbb{E}\,T = \sum_{t \ge 1} \mathbb{P}(T \ge t) < m + \sum_{j \ge 1} 2^{-j} = m + 1,
$$

since the first $m$ terms are at most $1$ each. With probability $1$ the run makes finitely many calls, so Solve stops, and by @prop:alll-fix-invariant its values satisfy $\varphi$. So $\varphi$ is satisfiable.
:::

The time of a run is more than its number of calls. Each pass through step 2 of Fix tests at most $2^{k-3}$ clauses, and it ends in a call or in the return. So a run makes at most $2T$ such passes, and at most $m + 2^{k-2}\,T$ tests of clauses. Its mean is at most $m + 2^{k-2}(m + 1)$.

::: example ex:alll-k10 (A formula with $k = 10$)
The function `RandomCNF` draws a clause as $10$ distinct random variables with random signs. It draws a clause again if the clause would meet more than $127 = 2^7 - 1$ others, or if another clause would then meet more than $127$. With `rand.NewPCG(2026, 10)` it gives a formula with $n = 1200$ variables and $m = 1024$ clauses. Its longest list $\Gamma[C]$ has $110$ clauses, so $b = 7$.

A call reads $10$ bits and writes at most $9$. Step 3 of the proof gives $|\operatorname{code}(r)| \le 2215 + 9t$, and the run has read $N = 1200 + 10t$ bits. These lines cross at $t = 1015$, as @fig:alll-bits shows. The program `TestNumbersK10` runs Solve with the bits of `rand.NewPCG(2026, 105)`. Two clauses are false at their turns, and each of the two calls makes its clause true at once. So the record has $1024 + 2 = 1026$ bits, and the run reads $1200 + 2 \cdot 10 = 1220$ bits.

Over $10^4$ runs with `rand.NewPCG(2026, 11)` the mean number of calls is $1.0383 \pm 0.0202$ (95% interval). The mean number of false clauses at the start is $m/2^k = 1$. Most runs need about one call for each clause that is false at the start, and far fewer than the bound $m + 1 = 1025$.
:::

::: figure fig:alll-bits {fig=d15-alll-bits width=0.8}
The formula of @ex:alll-k10 with $n = 1200$ and $m = 1024$, with the bits counted in thousands. The solid line is the number $1200 + 10t$ of bits read when call $t$ has drawn its values. The dashed line is the bound $2215 + 9t$ on the code. They cross at $t = 1015$, and to the right of this point the code is shorter than the bits it encodes.
:::

The program `TestFixRandom` tests the theorem on random formulas. For each $k = 6, \dots, 10$ it takes $d = 2^{k-3} - 1$, $m = 2^k$ and $n = \lfloor k^2 m / \lfloor 2d/3 \rfloor \rfloor$, so that a clause meets about $2d/3$ others on average. It draws $1000$ formulas with `RandomCNF`, and it runs Solve once on each. All formulas and bits come from one generator, `rand.NewPCG(2026, 84)`. A root call is a call made by Solve.

| $k$ | $n$ | $m$ | calls | root calls | largest $T$ | mean $T$ (95%) |
| --- | --- | --- | --- | --- | --- | --- |
| $6$ | $576$ | $64$ | $1037$ | $985$ | $6$ | $1.0370 \pm 0.0661$ |
| $7$ | $627$ | $128$ | $1053$ | $995$ | $6$ | $1.0530 \pm 0.0652$ |
| $8$ | $819$ | $256$ | $1022$ | $952$ | $6$ | $1.0220 \pm 0.0660$ |
| $9$ | $987$ | $512$ | $1008$ | $962$ | $6$ | $1.0080 \pm 0.0645$ |
| $10$ | $1219$ | $1024$ | $1024$ | $966$ | $5$ | $1.0240 \pm 0.0652$ |

Every run returned values that satisfy its formula. For every run the test rebuilt the bits from the code at $t = T$, as in step 2 of the proof, and for the first $20$ runs of each $k$ also at every $t \le T$. In each case the bits came out right.

Moser's paper proves the theorem with $2^{k-5}$ in place of $2^{k-3}$ [@moser2009]. The form with $2^{k-3}$ is the one of his talk at STOC 2009, as Fortnow reports it [@fortnow2009kolmogorov], and Tao gives a proof of the same strength [@tao2009entropy]. Moser and Tardos then proved the full lemma @thm:lll-moser-tardos with the witness trees of D4 Chapter 5 [@mosertardos2010].

::: check chk:alll-entropy

1. In @ex:alll-fix-run, suppose that call 3 had drawn $110$ instead of $100$. What would the full record be, and how many bits would it have?
:::
