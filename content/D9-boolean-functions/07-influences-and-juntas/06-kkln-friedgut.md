---
title: Friedgut's theorem
---

A Boolean $k$-junta has $\mathbf{I}[f] \le k$, since its influences are at most $1$ and are $0$ outside $k$ bits. Friedgut's theorem is a converse: a small total influence makes $f$ close to a junta. The proof joins three facts from earlier. The weight of $f$ above a degree $k$ is small by the total influence. The bits of small influence carry little weight on the sets of at most $k$ elements, by @lem:kkln-derivative. And the best junta on the other bits is near $f$, by @prop:kkln-best-junta.

## The weight that leaves J

::: lemma lem:kkln-outside-weight (The weight that leaves the large bits) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$, let $k \ge 1$ and $\tau > 0$, and let $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Then $|J| \le \mathbf{I}[f]/\tau$ and

$$ \sum_{S \not\subseteq J, \, |S| \le k} \hat{f}(S)^2 \le 3^{k - 1} \, \tau^{1/2} \, \mathbf{I}[f] . $$ {#eq:kkln-outside-weight}
:::

::: proof
Each $i \in J$ adds at least $\tau$ to $\mathbf{I}[f]$, so $\tau |J| \le \mathbf{I}[f]$. A set $S \not\subseteq J$ contains some $i \notin J$. So each term of @eq:kkln-outside-weight appears in at least one of the sums $\sum_{S \ni i, \, |S| \le k} \hat{f}(S)^2$ with $i \notin J$. By the second form of @lem:kkln-derivative, each such sum is at most $3^{k - 1} \operatorname{Inf}_i[f]^{3/2}$. For $i \notin J$, $\operatorname{Inf}_i[f] < \tau$, so $\operatorname{Inf}_i[f]^{3/2} \le \tau^{1/2} \operatorname{Inf}_i[f]$. The sum over $i \notin J$ is at most $3^{k - 1} \tau^{1/2} \mathbf{I}[f]$.
:::

So the sets outside $J$ fall into two classes, those with at most $k$ elements and those with more. @fig:kkln-lattice shows the classes for the function of the worked example of @sec:kkln-juntas.

::: figure fig:kkln-lattice {fig=d9-kkln-lattice width=0.8}
The subsets of $\{1, 2, 3, 4\}$ for $J = \{1, 2\}$ and $k = 2$. The sets inside $J$ are blue, the sets of at most $2$ elements that leave $J$ are orange, and the sets of more than $2$ elements are white. For the function of @sec:kkln-juntas the three classes carry the weights $\frac{10}{16}$, $\frac{4}{16}$ and $\frac{2}{16}$.
:::

## The theorem

::: theorem thm:kkln-friedgut (Friedgut) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $0 < \varepsilon \le 1$. Then $f$ is $\varepsilon$-close to a Boolean junta of at most $27^{\mathbf{I}[f]/\varepsilon}$ bits. More exactly, let $I = \mathbf{I}[f]$.

1. If $I \le \varepsilon$, then $f$ is $\frac{1}{2} \varepsilon$-close to a constant.
2. If $I > \varepsilon$, let $k = \lceil I/\varepsilon \rceil - 1$, $\tau = \varepsilon^2 \, 9^{1 - k} / I^2$ and $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Then $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, the function $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ is $\varepsilon$-close to $f$, and $|J| \le I^3 \, 9^{k - 1} / \varepsilon^2$.
:::

This is **Friedgut's junta theorem**. By the notes of [@odonnell2014, Chapter 9], it dates from Friedgut's paper of 1998 [@friedgut1998]. The plan of the proof has four steps.

1. The weight above degree $k$ is at most $\varepsilon$, by the total influence.
2. The weight on the sets of at most $k$ elements that leave $J$ is at most $\varepsilon$, by @lem:kkln-outside-weight.
3. So the weight outside $J$ is at most $2 \varepsilon$, and @prop:kkln-best-junta gives the distance $\varepsilon$.
4. The count of $J$ from @lem:kkln-outside-weight is at most $27^{I/\varepsilon}$.

::: proof
Part 1. By @thm:infl-poincare, $\operatorname{Var}(f) \le I \le \varepsilon$. Take $J = \emptyset$. The weight outside $\emptyset$ is $\sum_{S \ne \emptyset} \hat{f}(S)^2 = \operatorname{Var}(f)$. By @eq:kkln-best-junta, the constant $\operatorname{sgn} \mathbb{E}[f]$ has distance at most $\frac{1}{2} \operatorname{Var}(f) \le \frac{1}{2} \varepsilon$ from $f$. This case includes $I = 0$, where $f$ is constant. A constant is a $0$-junta, and $1 \le 27^{I/\varepsilon}$.

Part 2, Step 1. Put $d = I/\varepsilon > 1$. Then $k = \lceil d \rceil - 1 \ge 1$ and $k < d \le k + 1$. By @prop:infl-fourier, $I = \sum_S |S| \hat{f}(S)^2$. Each set with $|S| > k$ has $|S| \ge k + 1 \ge d$, so $d \, W^{> k}[f] \le I$ and $W^{> k}[f] \le I/d = \varepsilon$. This is the argument of @prop:tlrn-influence.

Step 2. By @lem:kkln-outside-weight, the sets $S \not\subseteq J$ with $|S| \le k$ carry at most $3^{k - 1} \tau^{1/2} I = 3^{k - 1} \cdot \varepsilon \, 3^{1 - k} I^{-1} \cdot I = \varepsilon$.

Step 3. A set $S \not\subseteq J$ has $|S| \le k$ or $|S| > k$. So $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, and by @eq:kkln-best-junta the function $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ has distance at most $\frac{1}{2} \cdot 2 \varepsilon = \varepsilon$ from $f$. It depends only on $J$.

Step 4. By @lem:kkln-outside-weight, $|J| \le I/\tau = I^3 \, 9^{k - 1}/\varepsilon^2$. Here $I^3/\varepsilon^2 = d^3 \varepsilon \le d^3$ and $k - 1 < d - 1$, so $|J| < d^3 \, 9^{d - 1}$. The function $x^3 \, 3^{-x}$ on $x > 0$ has its largest value at $x = 3/\ln 3$, and this value is $(3/(e \ln 3))^3 < 1.02$. So $d^3 < 1.02 \cdot 3^d < 9 \cdot 3^d$, and $|J| < 9^{d - 1} \cdot 9 \cdot 3^d = 27^d$.
:::

The proof gives explicit constants: the degree $k < I/\varepsilon$, the cut $\tau$, and the bound $I^3 \, 9^{k - 1}/\varepsilon^2$. O'Donnell proves the same theorem with $\tau = \varepsilon^2 \, 9^{-k}/I^2$ and $k = I/\varepsilon$, and so with the bound $I^3 \, 9^k / \varepsilon^2$ [@odonnell2014, Theorem 9.28]. His Remark 9.29 replaces the base $9$ by $(2/\eta + 1)^2$ for any $\eta > 0$, at the price of the factor $I^{2 + \eta}/\varepsilon^{1 + \eta}$ in place of $I^3/\varepsilon^2$. So the base of the exponential is not the point. The point is that the number of bits does not depend on $n$.

```go file=examples/D9/kkl/kkl.go region=friedgut
q := new(big.Rat).Quo(total, eps)
c := new(big.Int).Quo(q.Num(), q.Denom()) // floor(I/eps)
if !q.IsInt() {
    c.Add(c, big.NewInt(1))
}
k := int(c.Int64()) - 1
I, _ := total.Float64()
e, _ := eps.Float64()
tau := e * e * math.Pow(9, float64(1-k)) / (I * I)
return k, tau, I / tau
```

## A worked example

Let $I = 2$ and $\varepsilon = \frac{1}{10}$. Then $I/\varepsilon = 20$, $k = 19$ and $\tau = \frac{1}{100} \cdot 9^{-18}/4 \approx 1.67 \cdot 10^{-20}$. The bound on $|J|$ is $800 \cdot 9^{18} \approx 1.2008 \cdot 10^{20}$, and $27^{20} \approx 4.2391 \cdot 10^{28}$. So the theorem says something only for $n > 10^{20}$. Two facts make the number large. The degree $k$ grows as $I/\varepsilon$, since the total influence controls the high weight only by Markov's inequality. And @lem:kkln-derivative loses a factor $3$ at each degree: the noise with $\rho = 1/\sqrt{3}$ multiplies the weight at degree $j$ by $3^{-j}$.

The bound is far from the truth for many functions. @fig:kkln-bits shows $f = \mathrm{Maj}(x_1, x_2, \mathrm{Tribes}_{3, 5}(x_3, \dots, x_{17}))$. Its influences are $\frac{1}{2}$ for $x_1$ and $x_2$, and $\frac{1}{2} \cdot \frac{2401}{16384} \approx 0.0733$ for the other $15$ bits, since such a bit matters only when $x_1 \ne x_2$. So $\mathbf{I}[f] \approx 2.0991$. For $\varepsilon = \frac{1}{4}$ the proof takes $k = 8$ and $\tau \approx 2.97 \cdot 10^{-9}$, so $J$ has all $17$ bits. But the best function of $x_1$ and $x_2$ already has distance $\frac{1}{2}(1 - (7/8)^5) \approx 0.2435 \le \frac{1}{4}$ from $f$. It is wrong only when $x_1 \ne x_2$ and the tribes are $-1$.

::: figure fig:kkln-bits {fig=d9-kkln-bits width=0.8}
The influences of $f = \mathrm{Maj}(x_1, x_2, \mathrm{Tribes}_{3, 5}(x_3, \dots, x_{17}))$ in decreasing order, on a logarithmic axis. The dashed line is the cut $\tau$ of @thm:kkln-friedgut for $\varepsilon = \frac{1}{4}$, far below all $17$ influences. A cut at $0.1$ would keep $x_1$ and $x_2$, and their best function is $0.2435$-close to $f$.
:::

The theorem is about the worst case, and @sec:kkln-sharp shows that in the worst case the number of bits grows exponentially with $\mathbf{I}[f]$. Its use is qualitative: a family of functions with a bounded total influence is close to a family of juntas of a bounded size, whatever $n$ is. Chapter 8 states criteria of a similar kind for the thresholds of graph properties.

::: check chk:kkln-friedgut

1. In @lem:kkln-outside-weight, why does a set $S$ with two coordinates outside $J$ cause no trouble?
2. Find $k$, $\tau$ and the bound on $|J|$ for $I = 1$ and $\varepsilon = \frac{1}{2}$.
3. Why is the factor $\frac{1}{2}$ of @eq:kkln-best-junta needed to reach the distance $\varepsilon$ and not $2 \varepsilon$?
:::
