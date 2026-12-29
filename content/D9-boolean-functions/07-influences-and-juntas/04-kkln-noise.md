---
title: The theorem of Benjamini, Kalai and Schramm
---

In @def:nstb-sensitive a sequence $(f_m)$ of Boolean functions is noise sensitive if the covariance of $f_m(x)$ and $f_m(y)$ tends to $0$ for each correlation $\rho \in (0, 1)$. By part 1 of @prop:nstb-sensitive, this holds if and only if $W^{[1, k]}[f_m] \to 0$ for each $k$. In this section we connect this to the influences. The result looks strange at first: when $\sum_i \operatorname{Inf}_i[f]^2$ is small, even a small noise makes $f(y)$ almost independent of $f(x)$. It is not enough that each influence is small, as the majority shows.

The quantity that matters is $\sum_i \operatorname{Inf}_i[f]^2$. For $\mathrm{Maj}_n$ with odd $n$ all influences are equal to $\mathbf{I}[\mathrm{Maj}_n]/n$. By part 3 of @thm:infl-majority, the sum of their squares is $\mathbf{I}[\mathrm{Maj}_n]^2/n \ge \frac{1}{2}$, and it tends to $2/\pi$. For the tribes function with $w = 10$ and $n = 7090$ it is $0.00678$, and by part 4 of @prop:infl-tribes it tends to $0$ along the tribes functions.

## Small influences and the low weights

::: proposition prop:kkln-noise (Small influences give noise sensitivity) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$, let $0 < \rho \le 1$ and let $k \ge 1$. Then

$$ \begin{aligned} W^{[1, k]}[f] &\le \rho^{2 - 2k} \sum_{i=1}^n \operatorname{Inf}_i[f]^{2/(1 + \rho^2)} \\ &\le \rho^{2 - 2k} \, n^{\rho^2/(1 + \rho^2)} \Big( \sum_{i=1}^n \operatorname{Inf}_i[f]^2 \Big)^{1/(1 + \rho^2)} . \end{aligned} $$ {#eq:kkln-noise}

1. Let $(f_m)$ be a sequence of Boolean functions on $n_m$ bits with $n_m \to \infty$. If there is an $a > 0$ with $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ for all $m$, then the sequence is noise sensitive.
2. If each $f_m$ is increasing and $\sum_i \operatorname{Inf}_i[f_m]^2$ does not tend to $0$, then the sequence is not noise sensitive.
:::

::: proof
Fix $i$ and put $g = D_i f$. By @eq:infl-derivative, @eq:nstb-noise-operator and Parseval's identity, $\lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2$, as in the proof of @lem:kkln-derivative. A set $S$ with $1 \le |S| \le k$ has $\rho^{2|S| - 2} \ge \rho^{2k - 2}$, since $\rho \le 1$. Each $S$ lies in $|S| \ge 1$ of the sums over $S \ni i$, so

$$ \sum_{i=1}^n \lVert T_\rho D_i f \rVert_2^2 = \sum_{S \ne \emptyset} |S| \, \rho^{2|S| - 2} \hat{f}(S)^2 \ge \rho^{2k - 2} \, W^{[1, k]}[f] . $$

Put $p = 1 + \rho^2$, so $1 < p \le 2$. Part 1 of @thm:hypc-main with $q = 2$ gives $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_p$, since $\sqrt{(p - 1)/(q - 1)} = \rho$. Here $f$ is Boolean, so $|g|$ has the values $0$ and $1$, and $\mathbb{E}|g|^p = \Pr[g \ne 0] = \operatorname{Inf}_i[f]$. So $\lVert g \rVert_p^2 = \operatorname{Inf}_i[f]^{2/p}$. This gives the first line of @eq:kkln-noise.

For the second line put $a_i = \operatorname{Inf}_i[f]^{2/p}$, so $a_i^p = \operatorname{Inf}_i[f]^2$. Part 1 of @prop:lsp-inclusions for the counting measure on $\{1, \dots, n\}$, with the exponents $1$ and $p$, gives $\sum_i a_i \le n^{1 - 1/p} (\sum_i a_i^p)^{1/p}$. Here $1 - 1/p = \rho^2/(1 + \rho^2)$. For $p = 2$ this is the inequality of Cauchy and Schwarz.

Part 1. Fix $k \ge 1$ and put $u = \rho^2 = \min(a, 1)/2$. Then $u < a$, and @eq:kkln-noise gives $W^{[1, k]}[f_m] \le u^{1 - k} n_m^{(u - a)/(1 + u)}$. The exponent of $n_m$ is negative, and $u$ does not depend on $m$, so the bound tends to $0$. By part 1 of @prop:nstb-sensitive the sequence is noise sensitive.

Part 2. By @prop:infl-monotone, $\hat{f}_m(\{i\}) = \operatorname{Inf}_i[f_m]$, so $W^1[f_m] = \sum_i \operatorname{Inf}_i[f_m]^2$. This does not tend to $0$, so the sequence is not noise sensitive by part 1 of @prop:nstb-sensitive with $k = 1$.
:::

For $a \le 1$ the exponent in part 1 is $-a/(2 + a)$. So $W^{[1, k]}[f_m]$ is at most a constant times $n_m^{-a/(2 + a)}$, for each fixed $k$.

The Boolean values matter in the step $\lVert g \rVert_p^2 = \operatorname{Inf}_i[f]^{2/p}$. For a real $f$ the proof gives $W^{[1, k]}[f] \le \rho^{2 - 2k} \sum_i \lVert D_i f \rVert_p^2$, and this norm is not a power of $\operatorname{Inf}_i[f]$. The gain is the exponent: $2/(1 + \rho^2) > 1$, so $\operatorname{Inf}_i^{2/(1 + \rho^2)}$ is much smaller than $\operatorname{Inf}_i$ when $\operatorname{Inf}_i$ is small. With $\operatorname{Inf}_i$ in place of it, as the inequality of Poincaré gives, the sum is $\mathbf{I}[f]$, and nothing tends to $0$.

For $k = 1$ let $\rho \to 0$. Then the first line of @eq:kkln-noise becomes $W^1[f] \le \sum_i \operatorname{Inf}_i[f]^2$, which also follows from @prop:infl-monotone. For larger $k$ the bound needs a large $n$. A program finds these numbers for the tribes function with $w = 10$ and $n = 7090$, where all influences are $0.000978$. For $u = \rho^2$, the best bound is the least value of $u^{1 - k} \, n \operatorname{Inf}_1^{2/(1 + u)}$ over $0 < u \le 1$.

| $k$ | $W^{[1, k]}[f]$ | best bound from @eq:kkln-noise | best $u$ |
| --- | --- | --- | --- |
| $1$ | $0.00678$ | $0.00678$ | $u \to 0$ |
| $2$ | $0.0373$ | $0.236$ | $0.085$ |
| $3$ | $0.119$ | $1.70$ | $0.21$ |

For $k = 3$ the bound is above $1$, so it says nothing at this $n$.

## The theorem in general

The hypothesis $\sum_i \operatorname{Inf}_i^2 \le n^{-a}$ asks for a rate. Benjamini, Kalai and Schramm proved that the limit $0$ is enough. We state their theorem and do not prove it here.

::: theorem thm:kkln-bks (Benjamini, Kalai and Schramm) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $(f_m)$ be a sequence of Boolean functions with $\sum_i \operatorname{Inf}_i[f_m]^2 \to 0$ as $m \to \infty$. Then the sequence is noise sensitive.
:::

This is the **theorem of Benjamini, Kalai and Schramm**, Theorem 1.3 of [@benjaminikalaischramm1999]. Their paper uses events $A \subseteq \{0, 1\}^n$, and its influence $I_k(A)$ is our $\operatorname{Inf}_k$ of the function that is $-1$ on $A$. Their definition of a noise sensitive sequence is not the one of @def:nstb-sensitive. Their Remark 1.1 gives an equivalent condition. Let $y$ flip each bit of $x$ with the probability $\delta$. The condition is that the variance of $\Pr[y \in A \mid x]$ tends to $0$ for each $\delta \in (0, \frac{1}{2})$. With $\rho = 1 - 2\delta$ and $f = 1 - 2 \cdot 1_A$, that variance is $\frac{1}{4} \sum_{S \ne \emptyset} \rho^{2|S|} \hat{f}(S)^2$, by @eq:nstb-noise-operator. By @eq:nstb-covariance, this is $\frac{1}{4} \operatorname{Cov}(f(x), f(y'))$ for a $\rho^2$-correlated pair $(x, y')$. So the two definitions agree.

Theorem 1.5 of [@benjaminikalaischramm1999] gives a rate under the hypothesis of part 1, with $a \le \frac{1}{2}$. Keller and Kindler found a bound without such a hypothesis. Theorem 4 in the arXiv version of [@kellerkindler2013] is for functions with the values $0$ and $1$. In our form it says: there is a constant $C > 0.234$ such that for each Boolean $f$ and $0 < \rho < 1$,

$$ \operatorname{Cov}(f(x), f(y)) \le 80 \, \Big( \frac{1}{4} \sum_{i=1}^n \operatorname{Inf}_i[f]^2 \Big)^{C (1 - \rho)} , $$

where $(x, y)$ is a $\rho$-correlated pair. The factor $80$ is $4 \cdot 20$, since the covariance of $f$ is $4$ times that of $(1 - f)/2$. We do not prove this bound.

For increasing functions, part 2 of @prop:kkln-noise is a converse of the theorem, and Theorem 1.4 of [@benjaminikalaischramm1999] has the same statement. So an increasing sequence is noise sensitive if and only if $\sum_i \operatorname{Inf}_i^2 \to 0$. The same paper also finds a test with weighted majority functions. By its Theorem 1.7, an increasing sequence is noise sensitive if and only if its largest correlation with a weighted majority function tends to $0$. See the paper for the exact form of the correlation. The paper applies its theorems to the crossing events of percolation (its Theorem 1.2), and [@garbansteif2014] is a book on this subject.

The example of parity shows that part 2 needs the hypothesis "increasing". The parity $\chi_{[n]}$ has all influences equal to $1$, and it is noise sensitive, since $W^{[1, k]}[\chi_{[n]}] = 0$ for $n > k$.

::: check chk:kkln-noise

1. Compute both sides of the first line of @eq:kkln-noise for $f = x_1$ and $k = 1$. Is it an equality?
2. Why does part 1 of @prop:kkln-noise need $n_m \to \infty$?
3. Is the sequence $\mathrm{Maj}_n$, for odd $n$, noise sensitive? Use part 2.
:::
