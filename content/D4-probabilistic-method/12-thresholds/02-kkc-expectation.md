---
title: The expectation threshold
---

The easiest lower bound for a threshold is the first moment method of Chapter 4. If the mean number of minimal elements inside $X_p$ is at most $1/2$, then by Markov's inequality $\mu_p(\mathcal{F}) \le 1/2$, and so $p \le p_c(\mathcal{F})$. The opening showed that this bound can be weak. A vertex in no chosen triple stops a perfect matching long before the mean number of matchings reaches $1$. The fix is to count other sets, not the minimal elements.

## Covers

::: definition def:kkc-cover (Cover, $p$-small, expectation threshold)
Let $\mathcal{F}$ be a nontrivial up-set of subsets of a finite set $X$, with the family $\mathcal{H}$ of minimal elements. A *cover* of $\mathcal{F}$ is a family $\mathcal{G}$ of subsets of $X$ such that each $S \in \mathcal{H}$ contains a member of $\mathcal{G}$. Its *cost* at $p$ is $\sum_{T \in \mathcal{G}} p^{|T|}$. The up-set is *$p$-small* when it has a cover of cost at most $1/2$ at $p$. The **expectation threshold** $q(\mathcal{F})$ is the largest $p \in [0, 1]$ at which $\mathcal{F}$ is $p$-small.
:::

::: lean def:kkc-cover
:::

The cost is a mean: since $\mathbb{P}(T \subseteq X_p) = p^{|T|}$, the cost of $\mathcal{G}$ at $p$ is the mean number of members of $\mathcal{G}$ that lie inside $X_p$. So $\mathcal{F}$ is $p$-small when there is a family such that each member of $\mathcal{F}$ contains one of its members, with a mean count of at most $1/2$. The family $\mathcal{H}$ is a cover, and its cost is the first moment bound of the opening. The $N$ points of $X$, as sets of size $1$, also form a cover, since each minimal element is nonempty.

We check that the largest $p$ exists. A member of a cover that lies inside no minimal element covers nothing and can be dropped. So we may take the covers whose members lie inside minimal elements. There are finitely many, and the cost of each is a polynomial in $p$ that does not decrease on $[0, 1]$. So the least cost $c(p)$ at $p$ is continuous and does not decrease. At $p = 0$ the cover $\mathcal{H}$ has cost $0$, since each $S \in \mathcal{H}$ is nonempty. At $p = 1$ each cover costs at least $1$. So $\mathcal{F}$ is $p$-small exactly for the $p$ in a closed interval $[0, q]$ with $0 < q < 1$, and this $q$ is $q(\mathcal{F})$.

::: theorem thm:kkc-q-le-pc (The expectation threshold is a lower bound)
Let $\mathcal{F}$ be a nontrivial up-set. If $\mathcal{F}$ is $p$-small, then $\mu_p(\mathcal{F}) \le 1/2$. In particular $q(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: proof
Let $\mathcal{G}$ be a cover of cost at most $1/2$ at $p$. If $X_p \in \mathcal{F}$, then $X_p$ contains a minimal element $S$, and $S$ contains a member $T$ of $\mathcal{G}$. So the event $X_p \in \mathcal{F}$ lies inside the union of the events $T \subseteq X_p$ over $T \in \mathcal{G}$. By the union bound (@thm:union-bound),
$$ \mu_p(\mathcal{F}) \le \sum_{T \in \mathcal{G}} \mathbb{P}(T \subseteq X_p) = \sum_{T \in \mathcal{G}} p^{|T|} \le \frac{1}{2} . $$
The up-set is $q$-small at $q = q(\mathcal{F})$, so $\mu_q(\mathcal{F}) \le 1/2 = \mu_{p_c}(\mathcal{F})$. Since $\mu_p(\mathcal{F})$ is strictly increasing in $p$, this gives $q(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: lean thm:kkc-q-le-pc
:::

::: example ex:kkc-q-small (Expectation thresholds of the three up-sets)
Take the up-sets of @ex:kkc-three-families. For $\mathcal{F}_1$ the minimal element is $\{1, 2\}$, and the covers to try are $\{\{1, 2\}\}$, $\{\{1\}\}$, $\{\{2\}\}$ and $\{\emptyset\}$. The least cost is $p^2$, so $q(\mathcal{F}_1) = 1/\sqrt{2} = p_c(\mathcal{F}_1)$. For $\mathcal{F}_2$ the minimal elements are $\{1\}$, $\{2\}$ and $\{3\}$, and a cover of cost below $1$ must hold all three. Its cost is $3p$, so $q(\mathcal{F}_2) = 1/6$, below $p_c(\mathcal{F}_2) \approx 0.2063$. For $\mathcal{F}_3$ the three perfect matchings of $K_4$ are disjoint. A cheap cover takes each matching itself, at cost $p^2$, or one of its edges, at cost $p$. For $p < 1$ the matchings are cheaper, so the least cost is $3 p^2$ while $3 p^2 \le 1$, and $q(\mathcal{F}_3) = 1/\sqrt{6} \approx 0.4082$.
:::

In the example $p_c/q$ is at most $1.24$. The gap grows with the size of the minimal elements. The last two rows of the table use the up-set of the subsets of a grid that meet every row, which we study at the end of this section. The program of the next part finds the values of $q$, except in the last row, where there are $27$ minimal elements. There, the proof of @prop:kkc-log-gap shows that each cover has $\sum_T 3^{-|T|} \ge 1$. We may take $|T| \le 3$, so for $p \le 1/3$ the cost is at least $(3p)^3$, and $q = 54^{-1/3}$. @fig:kkc-cover shows two covers of this up-set.

| Up-set | $\ell$ | $q$ | $p_c$ |
|---|---|---|---|
| contains $\{1, 2\}$ | $2$ | $0.7071$ | $0.7071$ |
| meets $\{1, 2, 3\}$ | $1$ | $0.1667$ | $0.2063$ |
| perfect matching of $K_4$ | $2$ | $0.4082$ | $0.4542$ |
| perfect matching of $K_6$ | $3$ | $0.3218$ | $0.3857$ |
| meets both rows of a $2 \times 2$ grid | $2$ | $0.3536$ | $0.4588$ |
| meets all rows of a $3 \times 3$ grid | $3$ | $0.2646$ | $0.4092$ |

::: figure fig:kkc-cover {fig=d4-kkc-cover width=1}
Two copies of the $3 \times 3$ grid, with the rows in boxes, for the up-set of the sets that meet every row. On the left, a minimal element: one point in each row. There are $27$ of them, and the cover by all of them costs $27 p^3$, which is at most $1/2$ for $p \le 54^{-1/3} \approx 0.2646$. On the right, the cover by the three points of the top row: each minimal element contains one of them, and the cost is $3p$, at most $1/2$ for $p \le 1/6$.
:::

## Computing $q$

A program finds the least cost $c(p)$ by dynamic programming over the sets of minimal elements. Let $\mathcal{H} = \{h_0, \dots, h_{m-1}\}$. By the remark before @thm:kkc-q-le-pc we may take each member $T$ of a cover inside some $h_j$. For such a $T$ let $\mathrm{cov}(T)$ be the set of the indices $i$ with $T \subseteq h_i$.

::: algorithm alg:kkc-expectation-threshold (The least cost of a cover)
1. for each $j < m$ and each $T \subseteq h_j$, store the pair $\big( \mathrm{cov}(T), p^{|T|} \big)$ in the list of $j$
2. let $[m] = \{0, \dots, m - 1\}$, set $best[\emptyset] = 0$, and set $best[c] = \infty$ for each other $c \subseteq [m]$
3. for each $c \ne [m]$, in increasing order as a binary number: let $j$ be the least index not in $c$; for each pair $(d, w)$ in the list of $j$, set $best[c \cup d] = \min(best[c \cup d], best[c] + w)$
4. return $best[[m]]$
:::

Since $j \in d$ and $j \notin c$, the set $c \cup d$ is larger than $c$ as a binary number. So each $best[c]$ is final when step 3 reaches $c$. Each finite value $best[c]$ is the cost of some family that covers the $h_i$ with $i \in c$, so the result is at least $c(p)$. Conversely, let $\mathcal{G}$ be a cover of least cost with its members inside minimal elements. Start from $c = \emptyset$, and at each step let $j$ be the least index not in $c$. Some $T \in \mathcal{G}$ lies inside $h_j$, and $T$ is not used yet, since $j \notin c$. Step 3 moves from $c$ to $c \cup \mathrm{cov}(T)$ at cost $p^{|T|}$. This walk ends at $[m]$ after it uses distinct members of $\mathcal{G}$, so $best[[m]] \le c(p)$.

```go file=examples/D4/thresholds/thresholds.go region=cover-dp
type piece struct {
    cov  int     // the minimal elements that contain T
    cost float64 // p^|T|
}
pieces := make([][]piece, m) // pieces[j]: the sets T inside h[j]; one of them covers h[j]
for j, s := range h {
    for t := s; ; t = (t - 1) & s {
        cov := 0
        for i, u := range h {
            if t&^u == 0 {
                cov |= 1 << i
            }
        }
        pieces[j] = append(pieces[j], piece{cov, math.Pow(p, float64(size(t)))})
        if t == 0 {
            break
        }
    }
}
full := 1<<m - 1
best := make([]float64, full+1) // best[c]: the least cost of a family that covers the members in c
for c := 1; c <= full; c++ {
    best[c] = math.Inf(1)
}
for c := 0; c < full; c++ {
    j := bits.TrailingZeros(uint(^c)) // the first member that c does not cover
    for _, pc := range pieces[j] {
        d := c | pc.cov
        best[d] = min(best[d], best[c]+pc.cost)
    }
}
```

The program takes at most $2^m \sum_j 2^{|h_j|}$ steps, so it suits small families. Then $q(\mathcal{F})$ is the root of $c(p) = 1/2$, and the bisection of @alg:kkc-critical finds it, since $c$ is continuous and does not decrease. The tests compare the result with a search over all covers on $40$ random families.

## Perfect matchings of $K_n$

Let $n$ be even, and let $\mathcal{F}$ be the up-set of the edge sets of $K_n$ that hold a perfect matching. Two covers give lower bounds for $q(\mathcal{F})$. Each perfect matching has an edge at the vertex $1$, so the $n - 1$ edges at $1$ form a cover of cost $(n - 1) p$. The $(n - 1)!! = (n - 1)(n - 3) \cdots 1$ perfect matchings form a cover of cost $(n - 1)!! \, p^{n/2}$. So
$$ q(\mathcal{F}) \ge \max \Big\{ \frac{1}{2(n - 1)} , \big( 2 (n - 1)!! \big)^{-2/n} \Big\} . $$ {#eq:kkc-pm-q-low}
By Stirling's formula $\big( (n - 1)!! \big)^{2/n}$ is close to $n/e$ for large $n$, so the second bound is close to $e/n$. In @sec:kkc-conjecture we show $q(\mathcal{F}) < \big( (n - 1)!! \big)^{-2/n}$. The bounds in Stirling's formula give $(n - 1)!! > (n/e)^{n/2}$, so $n \, q(\mathcal{F})$ stays below $e$.

The critical probability is larger by a factor of order $\ln n$. A graph with an isolated vertex has no perfect matching. At $p = \ln n / n$ the probability that $G(n, p)$ has no isolated vertex tends to $e^{-1}$ (@thm:gnp-isolated-poisson with $c = 0$). Since $e^{-1} < 1/2$, we get $\mu_p(\mathcal{F}) < 1/2$ at $p = \ln n / n$ for all large $n$, and so $p_c(\mathcal{F}) > \ln n / n$. By @prop:gnp-hamilton, $n \, p_c(\mathcal{F}) - \ln n$ tends to $-\ln \ln 2 \approx 0.367$. @fig:kkc-gap compares the two thresholds.

::: figure fig:kkc-gap {fig=d4-kkc-gap width=1}
The two thresholds of the perfect matchings of $K_n$, times $n$, against $n$. The band holds $n \, q$: its lower edge is $n \big( 2(n - 1)!! \big)^{-2/n}$ from @eq:kkc-pm-q-low, and its upper edge is $n \big( (n - 1)!! \big)^{-2/n}$ from @sec:kkc-conjecture. Both stay below $e$, the dotted line. The dots show $n \, p_c$: exact at $n = 4$ ($1.82$) and $n = 6$ ($2.31$), and for $n = 8, \dots, 20$ the median of $4000$ samples (seed 2026), which reaches $3.56$ at $n = 20$. The dashed curve is the limit $\ln n - \ln \ln 2$.
:::

## A gap of order $\log \ell$

The next example shows that the ratio $p_c / q$ can grow like $\ln \ell$. So the logarithmic factor in the theorem of @sec:kkc-park-pham cannot be removed.

::: proposition prop:kkc-log-gap (The rows of a grid) {lean="none: real estimates of `q` and `p_c` for the grid; the proof is long"}
Let $n \ge 2$, let $X = [n] \times [n]$, and let $\mathcal{F}_n$ be the up-set of the subsets of $X$ that meet each row $\{i\} \times [n]$. Then $\ell(\mathcal{F}_n) = n$,
$$ \frac{1}{2n} \le q(\mathcal{F}_n) < \frac{1}{n} , \qquad \frac{L}{n + L} \le p_c(\mathcal{F}_n) \le \frac{\ln (2n / \ln 2)}{n} , \qquad L = \ln \frac{n}{\ln 2} . $$
In particular $p_c(\mathcal{F}_n) / q(\mathcal{F}_n) > n L / (n + L)$, which grows like $\ln n$.
:::

::: proof
The minimal elements are the *transversals*, the $n^n$ sets with one point in each row. So $\ell(\mathcal{F}_n) = n$.

The $n$ points of the first row form a cover of cost $np$, so $q(\mathcal{F}_n) \ge 1/(2n)$. For the upper bound, let $S$ be a uniform random transversal: in each row pick one of the $n$ points, uniformly and independently. Let $T \subseteq X$. If $T$ has two points in a row, then $\mathbb{P}(T \subseteq S) = 0$. Otherwise the points of $T$ lie in $|T|$ distinct rows, and $\mathbb{P}(T \subseteq S) = n^{-|T|}$. Now let $\mathcal{G}$ be any cover. Each transversal contains a member of $\mathcal{G}$, so
$$ 1 \le \mathbb{E}\big[ \#\{ T \in \mathcal{G} : T \subseteq S \} \big] = \sum_{T \in \mathcal{G}} \mathbb{P}(T \subseteq S) \le \sum_{T \in \mathcal{G}} n^{-|T|} . $$
So each cover has cost at least $1$ at $p = 1/n$. The least cost does not decrease in $p$, so $\mathcal{F}_n$ is not $p$-small for $p \ge 1/n$, and $q(\mathcal{F}_n) < 1/n$.

The rows are disjoint, so $\mu_p(\mathcal{F}_n) = \big( 1 - (1 - p)^n \big)^n$. Hence $p = p_c$ solves $(1 - p)^n = a$, where $a = 1 - 2^{-1/n} = 1 - e^{-x}$ with $x = (\ln 2)/n$. From $x/(1 + x) \le 1 - e^{-x} \le x$ we get
$$ \frac{\ln 2}{2n} \le \frac{\ln 2}{n + \ln 2} \le a \le \frac{\ln 2}{n} , $$
where the first step uses $\ln 2 < n$. From $(1 - p)^n \le e^{-np}$ we get $a \le e^{-n p_c}$, so $p_c \le \ln(1/a)/n \le \ln(2n/\ln 2)/n$. From $\ln(1 - p) \ge -p/(1 - p)$ we get $a \ge e^{-n p_c / (1 - p_c)}$. So $n p_c / (1 - p_c) \ge \ln(1/a) \ge L$, which gives $p_c \ge L/(n + L)$. The ratio bound follows from $q < 1/n$.
:::

The upper bound for $q$ uses the idea of @sec:kkc-conjecture: a random minimal element that favors no small set makes each cover costly. The lower bound for $p_c$ is the coupon collector (@prop:coupon-collector), with the rows as the coupons. The same proof gives $p_c(\mathcal{F}_n) \le 2 q(\mathcal{F}_n) \ln(2n/\ln 2)$, since $q \ge 1/(2n)$. So for this up-set, $p_c$ and $q \ln \ell$ have the same order.

::: check chk:kkc-expectation
1. Let $\mathcal{F}$ be the family of the subsets of $\{1, 2, 3\}$ with at least $2$ points. Find $q(\mathcal{F})$ and $p_c(\mathcal{F})$.
2. Why does a cover with the empty set as a member never show that $\mathcal{F}$ is $p$-small?
3. Show that $q(\mathcal{F}) \ge 1/(2N)$ for each nontrivial up-set on a set of $N$ points.
:::
