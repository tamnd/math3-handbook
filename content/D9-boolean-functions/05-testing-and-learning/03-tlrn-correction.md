---
title: Self-correction and a short list
---

Suppose that the BLR test accepts $f$ with probability $0.95$. By @thm:tlrn-blr, $f$ agrees with some parity $\chi_S$ on at least $95$ % of the points. We do not know $S$, and we do not know where the $5$ % of errors are. This section shows two things. First, we can compute $\chi_S(x)$ at any point $x$ with a few queries to $f$, even at a point where $f$ is wrong. This method is **self-correction**. Second, few parities can be close to $f$ at all.

## Votes

Let $f$ be $\delta$-close to $\chi_S$, and let $E = \{x : f(x) \ne \chi_S(x)\}$ be the set of errors, so $\lvert E \rvert \le \delta 2^n$. To guess $\chi_S(x)$, choose $y$ uniformly and output $f(y) f(xy)$. We call this output a *vote*. If neither $y$ nor $xy$ is in $E$, then the vote is $\chi_S(y) \chi_S(xy) = \chi_S(x) \chi_S(y)^2 = \chi_S(x)$.

::: proposition prop:tlrn-self-correction (Self-correction) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be $\delta$-close to $\chi_S$, and let $x \in \{-1, 1\}^n$.

1. One vote, with $y$ uniform, equals $\chi_S(x)$ with probability at least $1 - 2\delta$.
2. Let $0 \le \delta < \frac{1}{4}$ and $k \ge 1$. Take $k$ votes with independent uniform $y_1, \dots, y_k$, and output the value that more than half of them give, or $1$ at a tie. The output differs from $\chi_S(x)$ with probability at most $\exp(-2k(\frac{1}{2} - 2\delta)^2)$.
:::

::: proof
Part 1. Write $xE = \{xe : e \in E\}$. The vote is wrong only if exactly one of $y$ and $xy$ is in $E$, since two errors cancel. The point $xy$ is in $E$ exactly when $y \in xE$, because $x x = (1, \dots, 1)$. So the vote is wrong exactly when $y$ is in the symmetric difference $E \mathbin{\triangle} xE$, and

$$ \Pr_y[\text{the vote is wrong}] = \frac{\lvert E \mathbin{\triangle} xE \rvert}{2^n} \le \frac{\lvert E \rvert + \lvert xE \rvert}{2^n} \le 2\delta . $$

Part 2. Let $Z_j = 1$ when vote $j$ is wrong and $Z_j = 0$ otherwise. The $Z_j$ are independent, with values in $[0, 1]$, and each has mean $p \le 2\delta < \frac{1}{2}$. The output can be wrong only if at least half of the votes are wrong, that is, $\sum_j Z_j \ge \frac{k}{2}$. With $s = k(\frac{1}{2} - p) > 0$, this event is $\sum_j (Z_j - p) \ge s$. The one-sided bound of Hoeffding (@thm:hoeffding) gives probability at most $\exp(-2s^2/k) = \exp(-2k(\frac{1}{2} - p)^2)$. This is at most $\exp(-2k(\frac{1}{2} - 2\delta)^2)$, because $\frac{1}{2} - p \ge \frac{1}{2} - 2\delta > 0$.
:::

The bound in part 1 does not depend on $x$. This is the point of the method: the bound holds at $x \in E$ too. The bound $1 - 2\delta$ is sharp when $E$ and $xE$ do not meet. When $x$ is the unit point $(1, \dots, 1)$, the two sets are equal, and the vote $f(y)^2 = 1$ is always right.

For $\delta = \frac{1}{8}$ we have $\frac{1}{2} - 2\delta = \frac{1}{4}$, and the bound is $\exp(-k/8)$. So $k \ge 8 \ln(1/\eta)$ votes give failure probability at most $\eta$. For $\eta = 0.01$ this is $k \ge 36.84$, so $37$ votes, or $74$ queries. For $\delta \ge \frac{1}{4}$ the method gives nothing: then $2\delta \ge \frac{1}{2}$, and one vote can be wrong half the time.

```go file=examples/D9/learn/learn.go region=correction
var good int64
for y := range v {
    if v[y]*v[x^y] == walsh.Chi(s, x) {
        good++
    }
}
```

::: example ex:tlrn-correction (Votes at the errors)
Take $n = 5$ and $f = \chi_{\{1, 2\}}$ with the sign changed at four points. At these points the coordinates equal to $-1$ form the sets $\emptyset$, $\{1, 2, 3\}$, $\{3, 4\}$ and $\{1, 4, 5\}$. Then $\delta = \frac{4}{32} = \frac{1}{8}$, and $\hat{f}(\{1, 2\}) = 1 - \frac{2}{8} = \frac{3}{4}$ by @prop:tlrn-distance. The program computes the exact probability that one vote is right at each $x$. At the unit point, the first of the four, it is $1$. At each of the other three error points it is $\frac{7}{8}$. The smallest value over all $32$ points is $\frac{3}{4} = 1 - 2\delta$, as part 1 allows.
:::

The condition $\delta < \frac{1}{4}$ also makes the nearest parity unique. If $f$ were $\delta$-close to $\chi_S$ and to $\chi_T$ with $S \ne T$, the triangle inequality would give $\operatorname{dist}(\chi_S, \chi_T) \le 2\delta < \frac{1}{2}$. But two distinct parities differ at exactly half of the points (@exr:tlrn-two-parities). So the target $\chi_S$ of the votes is well defined.

## Few large coefficients

The BLR proof found one large coefficient. For a function far from all parities, several coefficients can be of medium size. Parseval's identity limits their number.

::: proposition prop:tlrn-large-coefficients (Few large coefficients) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ with $\mathbb{E}[f^2] \le 1$, and let $\theta > 0$. At most $1/\theta^2$ sets $S$ have $\lvert \hat{f}(S) \rvert \ge \theta$. For a Boolean $f$ and $0 \le \delta < \frac{1}{2}$, at most $1/(1 - 2\delta)^2$ functions $\pm \chi_S$ are $\delta$-close to $f$.
:::

::: proof
Let $L$ be the set of the $S$ with $\lvert \hat{f}(S) \rvert \ge \theta$. By Parseval's identity (@thm:wcub-parseval),

$$ \lvert L \rvert \theta^2 \le \sum_{S \in L} \hat{f}(S)^2 \le \sum_{S} \hat{f}(S)^2 = \mathbb{E}[f^2] \le 1 . $$

For the second claim, @prop:tlrn-distance and the remark after it say that $\pm \chi_S$ is $\delta$-close to $f$ exactly when $\pm \hat{f}(S) \ge 1 - 2\delta$. Then $\lvert \hat{f}(S) \rvert \ge \theta$ with $\theta = 1 - 2\delta > 0$. At most one sign works for each $S$: if $\hat{f}(S) \ge \theta$ and $-\hat{f}(S) \ge \theta$, the sum gives $0 \ge 2\theta$, which is false. Apply the first claim.
:::

The bound is sharp. The bent function $\mathrm{IP}_{2k}$ of @prop:wcub-bent has $\lvert \hat{f}(S) \rvert = 2^{-k}$ for all $4^k$ sets $S$. With $\theta = 2^{-k}$, all $4^k = 1/\theta^2$ sets have $\lvert \hat{f}(S) \rvert \ge \theta$. For $\mathrm{IP}_6$ the program finds $64$ coefficients, each $\pm \frac{1}{8}$.

The proposition says that the list of the parities close to $f$ is short. It does not say how to find the list. Computing all $2^n$ coefficients exactly needs the whole table, that is, $2^n$ queries. @sec:tlrn-goldreich-levin finds the list with a count of queries that is polynomial in $n$ and $1/\theta$.

::: check chk:tlrn-correction

1. Let $f$ be $0.1$-close to $\chi_S$. Give a lower bound on the probability that one vote at $x$ is right.
2. Why does the method fail for $\delta = \frac{1}{4}$?
3. A real $f$ has $\mathbb{E}[f^2] = 1$. How many coefficients can have absolute value at least $0.3$?
:::
