---
title: Tribes
---

The opening asked how small the power of every voter can be in a fair rule. The inequality of Poincaré gives a lower bound: a function with $\operatorname{Var}(f) = 1$ has $\mathbf{I}[f] \ge 1$, so some coordinate has influence at least $\frac{1}{n}$. This section gives a nearly fair rule with a total influence of only about $\ln n$. Then each influence is about $\frac{\ln n}{n}$.

::: definition def:infl-tribes (Tribes) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $w, s \ge 1$ and $n = ws$. Divide the coordinates into $s$ *tribes* $T_c = \{c w + 1, \dots, c w + w\}$ for $c = 0, \dots, s - 1$. The **tribes function** $\mathrm{Tribes}_{w, s} : \{-1, 1\}^n \to \{-1, 1\}$ is $-1$ (true) when, for some $c$, all coordinates in $T_c$ are $-1$. Otherwise it is $1$ (false).
:::

So the result is true when one tribe agrees on true. In the language of formulas, $\mathrm{Tribes}_{w, s}$ is an OR of $s$ disjoint ANDs of $w$ bits. @fig:infl-tribes shows $w = 3$ and $s = 5$. The function is increasing, and it does not change when the tribes change places, or the members of one tribe change places.

::: figure fig:infl-tribes {fig=d9-infl-tribes width=0.85}
$\mathrm{Tribes}_{3, 5}$ as a formula: an OR of five ANDs of three bits. Filled dots are true. Only the third tribe agrees on true, so the result is true. Its three members are the pivotal coordinates of this profile.
:::

The figure shows the rule for pivotal coordinates. Let $i \in T_c$. If another tribe agrees on true, the result is true for both values of $x_i$. If another member of $T_c$ is false, the tribe $T_c$ is false for both values of $x_i$, and the other tribes decide. So $i$ is a pivotal coordinate exactly when the other $w - 1$ members of $T_c$ are true and no other tribe agrees on true. The tribes use disjoint coordinates, so they are independent, and

$$ \Pr[\mathrm{Tribes}_{w, s} = 1] = (1 - 2^{-w})^s , \qquad \operatorname{Inf}_i[\mathrm{Tribes}_{w, s}] = 2^{1 - w} (1 - 2^{-w})^{s - 1} . $$ {#eq:infl-tribes}

::: example ex:infl-tribes-three-five (Five tribes of three)
For $w = 3$ and $s = 5$, a tribe agrees on true with probability $\frac{1}{8}$. So $\Pr[\text{false}] = (\frac{7}{8})^5 = \frac{16807}{32768}$ and $\Pr[\text{true}] = \frac{15961}{32768} \approx 0.4871$. Each of the $15$ coordinates has

$$ \operatorname{Inf}_i = \frac{1}{4} \Big( \frac{7}{8} \Big)^4 = \frac{2401}{16384} \approx 0.1465 , \qquad \mathbf{I} = 15 \cdot \frac{2401}{16384} = \frac{36015}{16384} \approx 2.198 . $$

The majority of $15$ has $\mathbf{I} = 15 \binom{14}{7} / 2^{14} \approx 3.142$, and the parity has $15$. A count over all $2^{15}$ profiles gives the same two fractions as the formula.
:::

For a fair rule we want $(1 - 2^{-w})^s$ near $\frac{1}{2}$. For each $w \ge 1$, let $s_w$ be the largest $s$ with $(1 - 2^{-w})^s \ge \frac{1}{2}$. This $s$ exists, since the powers decrease to $0$, and $s_w \ge 1$, since $1 - 2^{-w} \ge \frac{1}{2}$. Put $n_w = w s_w$.

::: proposition prop:infl-tribes (Influences of tribes) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $w \ge 1$, $q = 1 - 2^{-w}$, $s = s_w$ and $f = \mathrm{Tribes}_{w, s}$ on $n = n_w$ bits. Then:

1. $(2^w - 1) \ln 2 - 1 < s \le 2^w \ln 2$;
2. $\frac{1}{2} - 2^{-w} < \Pr[f = -1] \le \frac{1}{2}$;
3. each coordinate has $\frac{2^{-w}}{q} \le \operatorname{Inf}_i[f] < \frac{2^{-w}}{q^2}$;
4. as $w \to \infty$, $\operatorname{Inf}_i[f] = \frac{\ln n}{n} (1 + o(1))$ and $\mathbf{I}[f] = (\ln n)(1 + o(1))$.
:::

::: proof
Put $u = 2^{-w}$ and $L = -\ln q = -\ln(1 - u)$. The series $-\ln(1 - u) = \sum_{k \ge 1} u^k / k$ lies between its first term and $\sum_{k \ge 1} u^k$. So $u \le L \le \frac{u}{1 - u} = \frac{u}{q}$.

Part 1. The condition $q^s \ge \frac{1}{2}$ is $s L \le \ln 2$. So $s_w$ is the largest integer with $s \le \frac{\ln 2}{L}$. Then $s \le \frac{\ln 2}{L} \le \frac{\ln 2}{u} = 2^w \ln 2$. Also $s > \frac{\ln 2}{L} - 1 \ge \frac{q \ln 2}{u} - 1 = (2^w - 1) \ln 2 - 1$.

Part 2. By the choice of $s$, $q^s \ge \frac{1}{2} > q^{s + 1}$, so $\frac{1}{2} \le q^s < \frac{1}{2q}$. By @eq:infl-tribes, $\Pr[f = -1] = 1 - q^s$. So $\Pr[f = -1] \le \frac{1}{2}$, and $\Pr[f = -1] > 1 - \frac{1}{2q} = \frac{1}{2} - \frac{u}{2q} \ge \frac{1}{2} - u$, since $q \ge \frac{1}{2}$.

Part 3. By @eq:infl-tribes, $\operatorname{Inf}_i[f] = 2u q^{s - 1} = \frac{2u}{q} q^s$. Part 2 gives $\frac{u}{q} \le \operatorname{Inf}_i[f] < \frac{u}{q^2}$.

Part 4. By part 1, $s u \to \ln 2$ as $w \to \infty$. Also $q \to 1$, so part 3 gives $s \operatorname{Inf}_i[f] \to \ln 2$. Next, $\ln n = \ln w + \ln s = w \ln 2 + \ln w + \ln(s u)$. The last term tends to $\ln \ln 2$, and $\ln w / w \to 0$. So $\ln n / w \to \ln 2$. Then

$$ \frac{n \operatorname{Inf}_i[f]}{\ln n} = \frac{w}{\ln n} \cdot s \operatorname{Inf}_i[f] \to \frac{1}{\ln 2} \cdot \ln 2 = 1 . $$

This is the first claim of part 4. The second follows, since all $n$ influences are equal.
:::

The program finds $s_w$ with integers only. The condition $(1 - 2^{-w})^s \ge \frac{1}{2}$ is $2 (2^w - 1)^s \ge 2^{ws}$. The loop keeps `pow` $= 2 (2^w - 1)^s$, and `q` is $2^w - 1$.

```go file=examples/D9/influence/influence.go region=tribes-s
s := 0
pow := big.NewInt(2) // 2 (2^w - 1)^s for s = 0
for {
    next := new(big.Int).Mul(pow, q)
    if next.Cmp(new(big.Int).Lsh(big.NewInt(1), uint(w*(s+1)))) < 0 {
        return s
    }
    pow, s = next, s+1
}
```

With exact fractions it gives the table. The tests compare $s_w$ with the column $s$, and compare @eq:infl-tribes with a count over the cube for five small pairs $(w, s)$.

| $w$ | $s_w$ | $n_w$ | $\Pr[\text{true}]$ | $\operatorname{Inf}_i$ | $\mathbf{I}$ | $\frac{n \operatorname{Inf}_i}{\ln n}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $0.5$ | $1$ | $1$ | |
| $2$ | $2$ | $4$ | $0.4375$ | $0.375$ | $1.500$ | $1.082$ |
| $3$ | $5$ | $15$ | $0.4871$ | $0.1465$ | $2.198$ | $0.812$ |
| $4$ | $10$ | $40$ | $0.4755$ | $0.06993$ | $2.797$ | $0.758$ |
| $5$ | $21$ | $105$ | $0.4866$ | $0.03312$ | $3.478$ | $0.747$ |
| $6$ | $44$ | $264$ | $0.4999$ | $0.01588$ | $4.191$ | $0.752$ |
| $7$ | $88$ | $616$ | $0.4985$ | $0.007897$ | $4.865$ | $0.757$ |
| $8$ | $177$ | $1416$ | $0.4998$ | $0.003923$ | $5.555$ | $0.766$ |
| $9$ | $354$ | $3186$ | $0.4995$ | $0.001959$ | $6.241$ | $0.774$ |
| $10$ | $709$ | $7090$ | $0.4998$ | $0.0009779$ | $6.934$ | $0.782$ |
| $11$ | $1419$ | $15609$ | $0.4999$ | $0.0004886$ | $7.626$ | $0.790$ |
| $12$ | $2838$ | $34056$ | $0.4999$ | $0.0002442$ | $8.318$ | $0.797$ |

The last column tends to $1$ slowly. The proof shows why: it is about $\frac{w \ln 2}{\ln n}$, and $\ln n$ exceeds $w \ln 2$ by about $\ln(w \ln 2)$. For $w = 12$ this gives $\frac{8.318}{10.436} \approx 0.797$.

The nearly balanced family exists only for the lengths $n_w = 1, 4, 15, 40, 105, 264, 616, 1416, \dots$ of the table. For other $n$, take the largest $w$ with $n_w \le n$, and use $\mathrm{Tribes}_{w, s_w}$ on the first $n_w$ coordinates. The other coordinates are dummy coordinates, with influence $0$. The quotient $n_{w + 1} / n_w$ falls from $3.75$ at $w = 2$ to $2.17$ at $w = 12$, and it tends to $2$. For fixed $w$ the worst length is $n = n_{w + 1} - 1$, since $n / \ln n$ increases for $n \ge 3$. A test of the program computes $n \operatorname{Inf}_i / \ln n$ at these lengths for $w = 2, \dots, 12$. All values lie between $1.52$ and $1.99$. So for each $n$ with $4 \le n \le 73800$ there is a Boolean function with $\Pr[\text{true}] \in (\frac{1}{2} - 2^{-w}, \frac{1}{2}]$ and with $\operatorname{MaxInf}[f] < 2 \frac{\ln n}{n}$. As $w \to \infty$ this factor at the worst length tends to $2$, since $n_{w + 1} / n_w \to 2$ and $\ln n_{w + 1} / \ln n_w \to 1$.

::: check chk:infl-tribes

1. Find $\Pr[\mathrm{Tribes}_{2, 2} = -1]$ and the influence of each coordinate, by @eq:infl-tribes.
2. In $\mathrm{Tribes}_{w, s}$, a profile has two tribes that agree on true. How many pivotal coordinates does it have?
3. Why does $s_w$ grow like $2^w \ln 2$ and not like $2^w$?
:::
