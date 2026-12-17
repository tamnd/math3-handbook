---
title: Lebesgue-Stieltjes measures
---

Length is not the only way to weigh intervals. An increasing function $F$ can give the interval $(a, b]$ the weight $F(b) - F(a)$. Where $F$ is steep, short intervals weigh a lot; where $F$ is flat, they weigh nothing; and where $F$ jumps, a single point carries weight. N3 used such weights for the integral of Riemann and Stieltjes. This section turns them into measures, and every measure on the line that is finite on bounded sets arises in this way.

@fig:omeas-stieltjes shows a function $F$ with a smooth part and two jumps, and the measure it gives. On $[0, 3]$ the smooth part spreads mass with the density $F'$, and the jumps put the masses $0.3$ and $0.2$ at the points $1$ and $2$.

::: figure fig:omeas-stieltjes {fig=n6-omeas-stieltjes width=0.95}
Left: $F(x) = \frac14\big(1 - \cos\frac{\pi x}{3}\big) + 0.3\,[x \ge 1] + 0.2\,[x \ge 2]$ on $[0, 3]$, with $F = 0$ before $0$ and $F = 1$ after $3$. At each jump the filled dot is $F(x)$ and the hollow dot is the limit from the left. Right: the measure $\mu_F$, as the density $F'(x) = \frac{\pi}{12} \sin\frac{\pi x}{3}$ on $(0, 3)$ together with point masses $0.3$ at $1$ and $0.2$ at $2$.
:::

For this $F$, the interval $(0.5, 2]$ gets
$$ \mu_F((0.5, 2]) = F(2) - F(0.5) = 0.875 - 0.0335 = 0.8415. $$
The density contributes $\int_{0.5}^{2} F' = S(2) - S(0.5) = 0.375 - 0.0335 = 0.3415$, where $S(x) = \frac14(1 - \cos\frac{\pi x}{3})$ is the smooth part, and the two point masses contribute $0.5$. The interval $(0.5, 2)$, open at $2$, misses the mass at $2$ and gets $0.6415$.

## Right continuity

Which functions can give a measure? Suppose $\mu$ is a measure on the Borel sets, finite on bounded sets, and $\mu((a, b]) = F(b) - F(a)$ for all $a < b$. Then $F$ is increasing. The intervals $(a, b + \frac1n]$ decrease to $(a, b]$, so by continuity from above $F(b + \frac1n) \to F(b)$: $F$ is right continuous. The intervals $(b - \frac1n, b]$ decrease to $\{b\}$, so
$$ \mu(\{b\}) = F(b) - F(b-), $$ {#eq:omeas-atom}
the size of the jump of $F$ at $b$. These two conditions are all we need.

::: definition def:omeas-stieltjes (Lebesgue-Stieltjes measure)
Let $F : \mathbb{R} \to \mathbb{R}$ be increasing and right continuous. A **Lebesgue-Stieltjes measure** of $F$ is a measure $\mu_F$ on the Borel sets of $\mathbb{R}$ with
$$ \mu_F((a, b]) = F(b) - F(a) \quad \text{for all } a < b. $$ {#eq:omeas-stieltjes}
:::

::: definition def:omeas-distribution-function (Distribution function of a measure)
Let $\mu$ be a measure on the Borel sets of $\mathbb{R}$ that is finite on bounded sets. The **distribution function of the measure** $\mu$ is
$$ F_\mu(x) = \begin{cases} \mu((0, x]) & x \ge 0, \\ -\mu((x, 0]) & x < 0. \end{cases} $$ {#eq:omeas-distribution-function}
:::

For a probability measure P1 uses $\mu((-\infty, x])$ instead (@def:distribution-function), which differs from $F_\mu$ by the constant $\mu((-\infty, 0])$. Both choices give the same differences $F(b) - F(a)$, and those are what the measure sees.

## Existence and uniqueness

::: theorem thm:omeas-stieltjes (Lebesgue-Stieltjes measures)
1. For every increasing right continuous $F : \mathbb{R} \to \mathbb{R}$ there is exactly one Borel measure $\mu_F$ with @eq:omeas-stieltjes. Two such functions $F$ and $G$ give the same measure if and only if $F - G$ is constant.
2. Every Borel measure $\mu$ on $\mathbb{R}$ that is finite on bounded sets is $\mu_F$ for $F = F_\mu$.
:::

The proof follows the road of @sec:omeas-extension: define $\mu_0$ on the algebra $\mathcal{A}$ of finite disjoint unions of intervals $(a, b]$, show that it is a premeasure, and extend it. Only the countable additivity of $\mu_0$ needs work, and it uses the chain of intervals from @thm:omeas-interval with $F$ in place of length.

::: proof
*The premeasure.* Extend $F$ by $F(\infty) = \lim_{x \to \infty} F(x)$ and $F(-\infty) = \lim_{x \to -\infty} F(x)$, which exist in $[-\infty, \infty]$ since $F$ is increasing. For a disjoint union $A = \bigcup_{i=1}^{p} (a_i, b_i]$ let $\mu_0(A) = \sum_i (F(b_i) - F(a_i))$. If $(a, b]$ is cut at points $a < c_1 < \dots < c_r < b$ into $r + 1$ pieces, the sum over the pieces telescopes to $F(b) - F(a)$. Two ways to write $A$ as a disjoint union have a common refinement, so $\mu_0(A)$ does not depend on the way, and $\mu_0$ is finitely additive on $\mathcal{A}$.

*Countable additivity.* Let $(a, b] = \bigcup_j (a_j, b_j]$, a disjoint union, first with $a, b$ finite. For each $n$, the first $n$ pieces are disjoint and lie in $(a, b]$, so finite additivity gives $\sum_{j \le n} (F(b_j) - F(a_j)) \le F(b) - F(a)$, and in the limit $\sum_j \mu_0((a_j, b_j]) \le \mu_0((a, b])$.

For the other inequality fix $\varepsilon > 0$. Here we use right continuity. Choose $\delta > 0$ with $F(a + \delta) - F(a) < \varepsilon$, and for each $j$ choose $\eta_j > 0$ with $F(b_j + \eta_j) - F(b_j) < \varepsilon 2^{-j}$. The open intervals $(a_j, b_j + \eta_j)$ cover the compact interval $[a + \delta, b]$, so finitely many of them do. As in the proof of @thm:omeas-interval, pick from them a chain $(\alpha_1, \beta_1), \dots, (\alpha_N, \beta_N)$ with $\alpha_1 < a + \delta$, $\beta_N > b$ and $\alpha_{i+1} < \beta_i$. Since $F$ is increasing, $F(\beta_i) - F(\alpha_{i+1}) \ge 0$ and
$$ F(b) - F(a + \delta) \le F(\beta_N) - F(\alpha_1) \le \sum_{i=1}^{N} \big(F(\beta_i) - F(\alpha_i)\big) \le \sum_{j} \big(F(b_j + \eta_j) - F(a_j)\big). $$
The last sum is at most $\sum_j (F(b_j) - F(a_j)) + \varepsilon$. With the choice of $\delta$,
$$ \mu_0((a, b]) = F(b) - F(a) < \sum_j \mu_0((a_j, b_j]) + 2\varepsilon. $$
Let $\varepsilon \to 0$. If $a = -\infty$ or $b = \infty$, apply the bounded case to $(a, b] \cap (-n, n] = \bigcup_j (a_j, b_j] \cap (-n, n]$ and let $n \to \infty$; the left side tends to $F(b) - F(a)$. A general set of $\mathcal{A}$ is a finite disjoint union of intervals, and its countable decompositions split into decompositions of each interval. So $\mu_0$ is a premeasure. It is $\sigma$-finite, since $\mu_0((-n, n]) = F(n) - F(-n) < \infty$.

*Extension.* By @thm:omeas-extension, $\mu_0$ extends to a measure on $\sigma(\mathcal{A})$, the Borel sets, and the extension is unique. Any Borel measure with @eq:omeas-stieltjes agrees with $\mu_0$ on $\mathcal{A}$, so it is this extension. Adding a constant to $F$ does not change $\mu_0$. If $\mu_F = \mu_G$, then $F(x) - F(0) = G(x) - G(0)$ for all $x$, from the intervals $(0, x]$ or $(x, 0]$.

*Part 2.* $F_\mu$ is increasing, and it is right continuous by continuity from above, as at the start of this section. For $0 \le a < b$ we have $F_\mu(b) - F_\mu(a) = \mu((0, b]) - \mu((0, a]) = \mu((a, b])$, and the cases $a < 0 \le b$ and $a < b < 0$ are the same computation. By the uniqueness in part 1, $\mu = \mu_{F_\mu}$.
:::

The measure $\mu_F$ is defined on the Borel sets. As in @sec:omeas-extension it extends to the $\sigma$-algebra $\mathcal{M}_{\mu_F^*}$ of the outer measure, which depends on $F$.

## Examples

::: example ex:omeas-stieltjes-examples
1. $F(x) = x$ gives Lebesgue measure on the Borel sets, by @cor:omeas-length-unique.
2. $F = 1_{[0, \infty)}$ gives the Dirac measure $\delta_0$: by @eq:omeas-atom it gives the point $0$ the mass $1$, and $\mu_F((a, b]) = 0$ for every interval that misses $0$.
3. $F(x) = \lfloor x \rfloor$ gives the counting measure on $\mathbb{Z}$: each integer has mass $1$ and the open intervals $(n, n + 1)$ have mass $0$.
4. If $F$ has a continuous derivative $f \ge 0$, then $\mu_F((a, b]) = \int_a^b f$. Chapter 5 shows that $\mu_F(B) = \int_B f \, dm$ for every Borel set $B$.
:::

The Cantor function gives an example of a new kind. Extend the Cantor function $c$ of N3 (@prop:bv-cantor-function) by $0$ to the left of $0$ and by $1$ to the right of $1$. It is increasing and continuous, so it has a Lebesgue-Stieltjes measure $\mu_c$. @fig:omeas-cantor-measure shows $c$ and how $\mu_c$ spreads its mass.

::: figure fig:omeas-cantor-measure {fig=n6-omeas-cantor-measure width=0.95}
Left: the Cantor function $c$. Right: the mass of $\mu_c$ at stage $4$. Each of the $16$ intervals of $C_4$, of length $\frac1{81}$, gets the mass $\frac1{16}$, so the bars of average density have height $\frac{81}{16}$. The gaps get mass $0$. At stage $n$ the bars have height $(3/2)^n$ and total width $(2/3)^n$.
:::

::: proposition prop:omeas-cantor-measure
The measure $\mu_c$ has no atoms, gives the Cantor set $C$ the measure $1$, and gives its complement the measure $0$. So $\mu_c$ and Lebesgue measure live on disjoint sets: $\mu_c(\mathbb{R} \setminus C) = 0$ and $m(C) = 0$.
:::

::: proof
The function $c$ is continuous, so by @eq:omeas-atom no point has positive mass. The complement of $C$ is a countable union of open intervals on which $c$ is constant: the removed middle thirds, and the half lines $(-\infty, 0)$ and $(1, \infty)$. For an open interval $(a, b)$ on which $c$ is constant, $\mu_c((a, b)) = c(b-) - c(a) = 0$. So $\mu_c(\mathbb{R} \setminus C) = 0$, and $\mu_c(C) = c(1) - c(0) = 1$. And $m(C) = 0$ by @prop:omeas-cantor.
:::

So $\mu_c$ is neither a sum of point masses nor given by a density: no function $f$ can have $\int_B f \, dm = \mu_c(B)$ for every Borel set $B$, since $B = C$ would give $0 = 1$ once Chapter 5 shows that integrals over null sets vanish. Chapters 9 and 10 show that every Lebesgue-Stieltjes measure splits into three parts like these: point masses, a part with a density, and a part like $\mu_c$.

## Computing $\mu_F$ on a union of intervals

For a finite union of intervals $(a_i, b_i]$ we can compute $\mu_F$ exactly. If the intervals overlap, the sum $\sum_i (F(b_i) - F(a_i))$ counts the overlaps twice, so we first merge them into disjoint intervals.

::: example ex:omeas-stieltjes-merge
Let $F(x) = \frac{x}{2}$ on $[0, 1)$, $F = \frac34$ on $[1, 2)$, $F(x) = \frac34 + \frac{x - 2}{4}$ on $[2, 3)$, with $F = 0$ before $0$ and $F = 1$ from $3$ on. It jumps by $\frac14$ at $1$. Take the union $(\frac12, \frac32] \cup (0, 1]$. The plain sum is $(F(\frac32) - F(\frac12)) + (F(1) - F(0)) = \frac12 + \frac34 = \frac54$, which counts $(\frac12, 1]$, with its atom at $1$, twice. The union is $(0, \frac32]$, of measure $F(\frac32) - F(0) = \frac34$.
:::

::: algorithm alg:omeas-stieltjes (Lebesgue-Stieltjes measure of a finite union of intervals)
1. given $F$ and intervals $(a_1, b_1], \dots, (a_p, b_p]$
2. drop the empty intervals and sort the rest by $a_i$
3. set $s = 0$ and $i = 1$
4. while $i \le p$
5. | set $(a, b) = (a_i, b_i)$ and $j = i + 1$
6. | while $j \le p$ and $a_j \le b$: set $b = \max(b, b_j)$ and $j = j + 1$
7. | set $s = s + F(b) - F(a)$ and $i = j$
8. return $s$
:::

Steps 2 to 8 are these lines of the Go package. $F$ is given by its knots: points with the left limit and the value of $F$, joined by straight lines. All the numbers are exact fractions.

```go file=examples/N6/outer/outer.go region=stieltjes
var parts []Interval
for _, iv := range ivs {
    if iv.A.Cmp(iv.B) < 0 {
        parts = append(parts, iv)
    }
}
sort.Slice(parts, func(i, j int) bool { return parts[i].A.Cmp(parts[j].A) < 0 })
total := new(big.Rat)
for i := 0; i < len(parts); {
    a, b := parts[i].A, parts[i].B
    j := i + 1
    for j < len(parts) && parts[j].A.Cmp(b) <= 0 {
        if parts[j].B.Cmp(b) > 0 {
            b = parts[j].B
        }
        j++
    }
    total.Add(total, new(big.Rat).Sub(f.At(b), f.At(a)))
    i = j
}
```

The merged intervals are disjoint and lie in sorted order, so the answer is a sum over disjoint sets, as countable additivity requires. The tests of the package check @ex:omeas-stieltjes-merge, the union $(\frac12, 1] \cup (1, \frac52]$ of measure $\frac58$, and the measure of $(\frac12, 3]$ for $F = \lfloor x \rfloor$, which counts the integers $1, 2, 3$.

::: check chk:omeas-stieltjes
1. For the $F$ of @fig:omeas-stieltjes, find $\mu_F(\{1\})$, $\mu_F([1, 2))$ and $\mu_F((2, \infty))$.
2. Why must $F$ be right continuous and not left continuous, given that we use intervals $(a, b]$?
3. Find an increasing right continuous $F$ with $\mu_F = \delta_0 + \delta_1 + m|_{[0,1]}$, where $m|_{[0,1]}(B) = m(B \cap [0, 1])$.
:::
