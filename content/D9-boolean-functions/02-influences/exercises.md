---
title: Exercises
---

::: exercise exr:infl-or {level=1}
The function $\mathrm{OR}_n$ is $1$ only at the point $(1, \dots, 1)$. Find $\operatorname{Inf}_i[\mathrm{OR}_n]$ and $\mathbf{I}[\mathrm{OR}_n]$. Show that @thm:infl-edge-isoperimetry is an equality for $-\mathrm{OR}_n$, which has the same influences, and compare $\mathbf{I}[\mathrm{OR}_n]$ with $\operatorname{Var}(\mathrm{OR}_n)$.
:::

::: exercise exr:infl-parity {level=1}
Let $|S| = k$. Find all influences of the parity $\chi_S$ and its total influence, first by pivotal coordinates and then by @prop:infl-fourier.
:::

::: exercise exr:infl-zero {level=1}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ have $\operatorname{Inf}_i[f] = 0$. Show that $f$ does not depend on $x_i$, that is, $f(x^{i \to 1}) = f(x^{i \to -1})$ for every $x$.
:::

::: exercise exr:infl-majority-seven {level=1}
Find the influence of one voter in $\mathrm{Maj}_7$ by a count of profiles. Then find $\mathbf{I}[\mathrm{Maj}_7]$, and compare it with the bounds $\sqrt{7/2}$ and $\sqrt{7}$ and with $\sqrt{14 / \pi}$.
:::

::: exercise exr:infl-subcube {level=1}
Let $A$ be a subcube of $\{-1, 1\}^n$ of codimension $k$: $k$ coordinates are fixed, and $n - k$ are free. Count the edges inside $A$ and the boundary edges, and check @eq:infl-degree-count. For the function $f$ that is $-1$ on $A$ and $1$ outside, find each $\operatorname{Inf}_i[f]$ and $\mathbf{I}[f]$.
:::

::: exercise exr:infl-random {level=2}
Choose each of the $2^n$ values of $f$ at random, independently, $1$ or $-1$ with probability $\frac{1}{2}$. Find the mean of $\mathbf{I}[f]$ in two ways: by pivotal coordinates, and by the mean of $\hat{f}(S)^2$ and @prop:infl-fourier.
:::

::: exercise exr:infl-level-one {level=2}
Show that every Boolean $f$ has $\sum_{i=1}^n \hat{f}(\{i\})^2 \le 1$. What does this say about the influences of an increasing Boolean function? How many of its coordinates can have an influence of at least $t$, for $t > 0$? What bound on $\mathbf{I}[f]$ follows, and how does it compare with @thm:infl-majority?
:::

::: exercise exr:infl-balanced-search {level=2 compute=true}
A Boolean $f$ is *balanced* if $\mathbb{E}[f] = 0$.

1. Write a program that runs through all balanced Boolean functions on $4$ bits, and then on $5$ bits, and finds the smallest value of $\operatorname{MaxInf}[f]$. How many functions reach it? Compare with the bound $\frac{1}{n}$ of @thm:infl-poincare.
2. A function is *symmetric* if it depends only on the number of coordinates $-1$. Search the balanced symmetric functions on $4$ and on $5$ bits. Which one is best?
:::

::: exercise exr:infl-poincare-equality {level=2}
Check @thm:infl-poincare with equality for $f = x_1$ and for $f = (x_1 + x_2) / \sqrt{2}$. Find all Boolean functions with $\operatorname{Var}(f) = \mathbf{I}[f]$.
:::

::: exercise exr:infl-symmetric-threshold {level=2}
A function $f$ on $\{-1, 1\}^n$ is *symmetric* if $f(x_{\sigma(1)}, \dots, x_{\sigma(n)}) = f(x)$ for each permutation $\sigma$ of $[n]$.

1. Show that a symmetric $f$ has equal influences.
2. Show that an increasing symmetric Boolean function is a threshold function $T_t$: $T_t(x) = -1$ exactly when at least $t$ coordinates are $-1$, for some $t \in \{0, 1, \dots, n + 1\}$.
3. Show that $\operatorname{Inf}_i[T_t] = \binom{n-1}{t-1} / 2^{n-1}$, and find the $t$ with the largest influence.
:::

::: exercise exr:infl-recursive-majority {level=2}
Let $R_0(x_1) = x_1$, and let $R_h$ on $3^h$ bits be $\mathrm{Maj}_3$ of three copies of $R_{h-1}$ on disjoint blocks of bits. So $R_2$ is the rule of the committees in @sec:infl-opening. Show that each coordinate of $R_h$ has the influence $2^{-h}$, and find $\mathbf{I}[R_h]$ as a power of $n = 3^h$.
:::

::: exercise exr:infl-entropy {level=3}
This exercise proves $2 e(A) \le |A| \log_2 |A|$ of @thm:infl-edge-isoperimetry with entropy. Let $A \subseteq \{-1, 1\}^n$ be nonempty, and let $X = (X_1, \dots, X_n)$ be uniform on $A$, so that $H(X) = \log_2 |A|$. Write $X_{-i}$ for the list of the coordinates other than $X_i$. Here $H$ is the entropy to the base $2$. You may use two facts of information theory. The chain rule says that $H(X) = \sum_i H(X_i \mid X_1, \dots, X_{i-1})$. More conditions never raise a conditional entropy.

1. Show that $\sum_{i=1}^n H(X_i \mid X_{-i}) \le H(X)$.
2. Show that $H(X_i \mid X_{-i})$ is the probability that $X^{\oplus i} \in A$.
3. Conclude that $2 e(A) \le |A| \log_2 |A|$.
:::

::: exercise exr:infl-transitive {level=3}
A permutation $\sigma$ of $[n]$ is a *symmetry* of $f$ if $f(x^{\sigma}) = f(x)$ for all $x$, where $(x^{\sigma})_j = x_{\sigma(j)}$. The symmetries form a group. It is *transitive* if for all $i, j$ some symmetry maps $i$ to $j$.

1. Show that $\operatorname{Inf}_{\sigma(i)}[f] = \operatorname{Inf}_i[f]$ for each symmetry $\sigma$ and each $i$.
2. Conclude that a Boolean $f$ with a transitive group of symmetries has $\operatorname{Inf}_i[f] = \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$ for every $i$.
3. Show that the symmetries of $\mathrm{Tribes}_{w, s}$ form a transitive group.
:::

::: exercise exr:infl-mean-zero {level=3}
1. Show that a Boolean function of degree at most $1$ is a constant, a dictator $x_i$ or its negation $-x_i$.
2. Let $f$ be Boolean with $\mathbb{E}[f] = 0$. Show that $\mathbf{I}[f] \ge 1$, with equality only for $f = \pm x_i$.
:::

::: exercise exr:infl-subcube-equality {level=4}
You show that among all sets of $2^k$ points of $\{-1, 1\}^n$, exactly the subcubes have the fewest boundary edges.

1. By @thm:infl-edge-isoperimetry, a set with $a = 2^k$ points has $|\partial A| \ge 2^k (n - k)$, and subcubes reach it. Let $A$ reach it. Go through the proof with induction on $n$. Show that equality forces three facts: equality for $A_1$, and for $A_{-1}$ when it is nonempty; each point of $A_{-1}$ has its copy in $A_1$; and $g(t) = 0$ for $t = a_{-1} / a_1$.
2. Show that $g(t) > 0$ for $0 < t < 1$. So $a_{-1} = 0$ or $a_{-1} = a_1$.
3. In each of the two cases, show that $A$ is a subcube.
:::

::: exercise exr:infl-lean-majority {level=2 lean=true}
In Lean, write the majority of three bits with `true` for $-1$. Show that the first bit is a pivotal coordinate at exactly $4$ of the $8$ inputs, so that its influence is $\frac{1}{2}$.

```lean
def maj3 (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)

example : (Finset.univ.filter
    (fun p : Bool × Bool × Bool => maj3 p.1 p.2.1 p.2.2 ≠ maj3 (!p.1) p.2.1 p.2.2)).card = 4 := by
  sorry
```
:::

## Talk about it

- The majority of $9$ and the three committees are both fair. Explain to a friend why one of them gives each voter more power, with the numbers $70/256$ and $1/4$.
- Tribes give every voter a power of about $\ln n / n$. Is a rule with such small powers good for an election? What could go wrong in practice?
- *Teach it.* Explain the induction of @thm:infl-edge-isoperimetry at a blackboard on the three points of @ex:infl-three-eighths. Cut by one coordinate, count the three kinds of inside edges, and compute $t$.
- Project: compute $\operatorname{MaxInf}[\mathrm{Tribes}_{w, s}] \cdot n / \ln n$ for the lengths $n$ between $n_w$ and $n_{w+1}$ with dummy coordinates, as in @sec:infl-tribes. Then try to build, by a search with random changes, balanced functions on $8$ bits with a smaller maximal influence than tribes.
