---
title: When are all roots in the left half plane?
---

In Section 1.5 the integral law works if and only if both roots of $s^2 + p s + q$ have negative real parts, and this holds if and only if $p > 0$ and $q > 0$. For a polynomial of degree $4$ with a free gain $K$, such as $s^4 + 2 s^3 + 3 s^2 + 4 s + K$, we cannot write the roots down. Still, a finite list of signs decides where they lie. This section derives that list.

::: definition def:fbck-hurwitz (Hurwitz polynomial and Hurwitz matrix) {lean="none: no Lean tie is planned"}
A real polynomial of degree $n \ge 1$ is a **Hurwitz polynomial** if all its complex roots lie in the half plane $\operatorname{Re} s < 0$. A real $n \times n$ matrix is a **Hurwitz matrix** if its characteristic polynomial is a Hurwitz polynomial, so that all its eigenvalues lie in $\operatorname{Re} s < 0$.
:::

By @thm:lsys-order-n-basis, all solutions of $p(D) y = 0$ tend to $0$ exactly when $p$ is a Hurwitz polynomial. The proof in Section 1.5 shows this for $n = 2$, and the same proof works for each $n$.

## The roots move continuously

::: lemma lem:fbck-roots (Continuity of the roots) {lean="none: no Lean tie is planned"}
Let $p_k \to p$ coefficient by coefficient, where each $p_k$ has the degree $n$ and $p \ne 0$ has the degree $d \le n$. Let $\sigma_1, \dots, \sigma_d$ be the roots of $p$, each repeated by its multiplicity. Then for each $\varepsilon > 0$ and $R > 0$ there is a $k_0$ such that for $k \ge k_0$ the roots of $p_k$, repeated by multiplicity, can be numbered $\rho_{k, 1}, \dots, \rho_{k, n}$ with
$$ |\rho_{k, j} - \sigma_j| < \varepsilon \quad (j \le d) , \qquad |\rho_{k, j}| > R \quad (j > d) . $$
:::

So $d$ roots of $p_k$ go to the roots of $p$, and $n - d$ roots go to $\infty$. A degree that $p$ loses counts as a root at $\infty$.

::: proof
*Step 1: a subsequence.* Write $p_k(s) = \gamma_k \prod_j (s - \rho_{k, j})$ with the leading coefficient $\gamma_k \ne 0$. Put $\beta_{k, j} = (1 + |\rho_{k, j}|^2)^{-1/2}$ and $\alpha_{k, j} = \rho_{k, j} \beta_{k, j}$. Then $|\alpha_{k, j}|^2 + \beta_{k, j}^2 = 1$ and
$$ p_k(s) = c_k \prod_{j = 1}^n (\beta_{k, j} s - \alpha_{k, j}) , \qquad c_k = \gamma_k \prod_{j = 1}^n (1 + |\rho_{k, j}|^2)^{1/2} . $$
The unit sphere of $\mathbb{C}^2$ is compact. So a subsequence has $(\alpha_{k, j}, \beta_{k, j}) \to (\alpha_j, \beta_j)$ for each $j$, with $|\alpha_j|^2 + \beta_j^2 = 1$ and $\beta_j \ge 0$. Along it, the coefficients of $\pi_k = \prod_j (\beta_{k, j} s - \alpha_{k, j})$ converge to those of $\pi = \prod_j (\beta_j s - \alpha_j)$.

*Step 2: the limit.* The polynomial $\pi$ is not $0$, since each factor has $\beta_j \ne 0$ or the constant $-\alpha_j \ne 0$. Take a coefficient $\pi_m \ne 0$ of $\pi$. The same coefficient of $p_k = c_k \pi_k$ converges, and that of $\pi_k$ tends to $\pi_m$, so $c_k$ tends to a number $c$. Then $p = c \pi$, and $c \ne 0$ since $p \ne 0$. The factors with $\beta_j = 0$ are nonzero constants. The others are $\beta_j (s - \alpha_j / \beta_j)$. By unique factorization, $p$ has the degree $d = \#\{j : \beta_j > 0\}$, and its roots with multiplicity are the numbers $\alpha_j / \beta_j$ with $\beta_j > 0$. Renumber the factors so that $\beta_j > 0$ and $\alpha_j / \beta_j = \sigma_j$ for $j \le d$. For $j \le d$ we get $\rho_{k, j} = \alpha_{k, j} / \beta_{k, j} \to \sigma_j$. For $j > d$ we get $\beta_{k, j} \to 0$ and $|\alpha_{k, j}| \to 1$, so $|\rho_{k, j}| \to \infty$.

*Step 3: the whole sequence.* If the claim fails for some $\varepsilon$ and $R$, then there are infinitely many $k$ for which no numbering works. Steps 1 and 2, applied to these $k$, give a further subsequence along which a numbering works for large $k$. This is a contradiction.
:::

## Routh's step

Write $p(s) = a_0 s^n + a_1 s^{n - 1} + \dots + a_n$, and put $a_j = 0$ for $j < 0$ and $j > n$. Split $p = E + O$, where
$$ E(s) = a_0 s^n + a_2 s^{n - 2} + a_4 s^{n - 4} + \cdots , \qquad O(s) = a_1 s^{n - 1} + a_3 s^{n - 3} + \cdots . $$

::: theorem thm:fbck-routh (Routh's step) {lean="none: no Lean tie is planned"}
Let $p$ be a real polynomial of degree $n \ge 2$ with $a_0 > 0$. Then $p$ is a Hurwitz polynomial if and only if $a_1 > 0$ and
$$ q(s) = p(s) - \frac{a_0}{a_1} \, s \, O(s) $$
is a Hurwitz polynomial. Here $q$ has the degree $n - 1$ and the leading coefficient $a_1$.
:::

For $n = 1$, the root of $a_0 s + a_1$ is $-a_1 / a_0$, so $p$ is Hurwitz if and only if $a_1 > 0$.

*Plan of the proof.* We join $p$ to $q$ by the polynomials $p_t = p - t (a_0 / a_1) s O(s)$ for $0 \le t \le 1$. On the imaginary axis, $p_t$ has the same zeros for all $t$. So no root crosses the axis while $t < 1$, and the number of roots in $\operatorname{Re} s < 0$ stays the same. As $t \to 1$, one root runs to $-\infty$ along the real axis, and the others go to the roots of $q$ by @lem:fbck-roots.

::: proof
*Degree.* The polynomial $s O(s) = a_1 s^n + a_3 s^{n - 2} + \cdots$ has only powers $s^n, s^{n - 2}, \dots$. So $q$ has no term $s^n$, and its term in $s^{n - 1}$ is $a_1 s^{n - 1}$.

*Necessity of $a_1 > 0$.* The sum of the roots of $p$ is $-a_1 / a_0$. If $p$ is Hurwitz, this sum is real with a negative real part, so $a_1 > 0$. From now on let $a_1 > 0$, and put $c = a_0 / a_1$.

*The imaginary axis.* For real $\omega$, $(i \omega)^k$ is real for even $k$ and imaginary for odd $k$. The powers in $E(s) - t c s O(s)$ all have the parity of $n$, and those in $O(s)$ have the other parity. So one of $E(i \omega) - t c \, i \omega O(i \omega)$ and $O(i \omega)$ is real and the other is imaginary. Hence $p_t(i \omega) = 0$ if and only if $O(i \omega) = 0$ and $E(i \omega) = 0$. This condition does not depend on $t \in [0, 1]$. So $p$, $q$ and all $p_t$ have the same zeros on the imaginary axis.

*The count is constant for $t < 1$.* For $t < 1$, $p_t$ has the degree $n$ and the leading coefficient $(1 - t) a_0 > 0$. Let $N(t)$ be the number of its roots in $\operatorname{Re} s < 0$, with multiplicity. Assume that $p$ has no zero on the imaginary axis, and let $t_k \to t_* < 1$. Choose $\varepsilon$ less than the distance of each root of $p_{t_*}$ from the imaginary axis. @lem:fbck-roots with $d = n$ numbers the roots of $p_{t_k}$ for large $k$ so that each is within $\varepsilon$ of its partner. The partners lie on the same side of the axis, so $N(t_k) = N(t_*)$. Thus $N$ is a continuous function with integer values on $[0, 1)$, and it is constant.

*The limit $t \to 1$.* Let $q$ have no zero on the imaginary axis, and let $t_k \to 1$ from below. Then $p_{t_k} \to q$, which has the degree $n - 1$. Take $\varepsilon$ less than the distance of the roots of $q$ from the axis, and take $R$ larger than $\varepsilon$ plus each modulus of a root of $q$. By @lem:fbck-roots, for large $k$, the polynomial $p_{t_k}$ has $n - 1$ roots within $\varepsilon$ of the roots of $q$ and one root $r_k$ with $|r_k| > R$. The polynomial is real, so $\bar r_k$ is also a root, and its modulus exceeds $R$. So $\bar r_k = r_k$, and $r_k$ is real. The sum of all roots is $-a_1 / ((1 - t_k) a_0) \to -\infty$, and the other $n - 1$ roots stay bounded. So $r_k \to -\infty$.

*If $p$ is Hurwitz.* Then $p$ has no zero on the axis, so $N(t) = N(0) = n$ for all $t < 1$, and $q$ has no zero on the axis. Each root of $q$ is a limit of roots of $p_{t_k}$, which lie in $\operatorname{Re} s < 0$. So it lies in $\operatorname{Re} s \le 0$, and not on the axis. Thus $q$ is Hurwitz.

*If $q$ is Hurwitz.* Then $q$, and so also $p$, has no zero on the axis. For large $k$ the $n - 1$ roots of $p_{t_k}$ near the roots of $q$ lie in $\operatorname{Re} s < 0$, and so does $r_k$. So $N(t_k) = n$, hence $N(0) = n$, and $p$ is Hurwitz.
:::

@fig:fbck-roots follows the roots of $p_t$ for $p = s^4 + 2 s^3 + 3 s^2 + 4 s + 1$.

::: figure fig:fbck-roots {fig=c24-fbck-roots width=0.85}
Left: the roots of $p_t = (1 - t) s^4 + 2 s^3 + (3 - 2 t) s^2 + 4 s + 1$ for $0 \le t < 1$. The dots are the roots of $p$, at $t = 0$, and the rings are the roots of $q = 2 s^3 + s^2 + 4 s + 1$. One real root runs to $-\infty$. Right: the shaded box, enlarged. No path meets the imaginary axis.
:::

## Hurwitz's minors

Repeat the step: $p$ of degree $n$ gives $q$ of degree $n - 1$, and so on down to the degree $1$. So $p$ is Hurwitz if and only if each polynomial of this chain has a positive second coefficient. Hurwitz wrote the same test with determinants. The matrix of coefficients of $p$ is the $n \times n$ matrix $H(p)$ with the entries $H_{i j} = a_{2 j - i}$:
$$ H(p) = \begin{bmatrix} a_1 & a_3 & a_5 & \cdots \\ a_0 & a_2 & a_4 & \cdots \\ 0 & a_1 & a_3 & \cdots \\ 0 & a_0 & a_2 & \cdots \\ \vdots & & & \ddots \end{bmatrix} . $$
Let $\Delta_k(p)$ be the determinant of its upper left $k \times k$ block.

::: corollary cor:fbck-hurwitz-minors (Hurwitz's criterion) {lean="none: no Lean tie is planned"}
A real polynomial $p$ of degree $n \ge 1$ with $a_0 > 0$ is a Hurwitz polynomial if and only if $\Delta_k(p) > 0$ for $k = 1, \dots, n$.
:::

::: proof
For $n = 1$, $\Delta_1 = a_1$, and the claim is the case $n = 1$ above. Let $n \ge 2$. Since $\Delta_1(p) = a_1$, both sides fail for $a_1 \le 0$. So let $a_1 > 0$, and let $q = \sum_k b_k s^{n - 1 - k}$ with $c = a_0 / a_1$. Comparing coefficients in the definition of $q$ gives, for all integers $k$,
$$ b_k = a_{k + 1} - c \, a_{k + 2} \quad (k \text{ odd}) , \qquad b_k = a_{k + 1} \quad (k \text{ even}) . $$
These are $0$ for $k < 0$ and for $k > n - 1$, since $b_{-1} = a_0 - c a_1 = 0$.

*Row operations.* For each even $i$, subtract $c$ times row $i - 1$ from row $i$ of $H(p)$. Row $i - 1$ is odd and stays unchanged, so the operations do not change any $\Delta_k(p)$. For odd $i$ the entry $a_{2 j - i}$ equals $b_{2 j - i - 1}$, since $2 j - i - 1$ is even. For even $i$ the new entry $a_{2 j - i} - c a_{2 j - i + 1}$ equals $b_{2 j - i - 1}$, since $2 j - i - 1$ is odd. So the new matrix $H'$ has the entries $H'_{i j} = b_{2 j - i - 1}$.

*Expansion.* The first column of $H'$ is $(b_0, b_{-1}, b_{-2}, \dots) = (a_1, 0, 0, \dots)$. Also $H'_{i + 1, j + 1} = b_{2 j - i} = H_{i j}(q)$. The expansion along the first column gives
$$ \Delta_k(p) = a_1 \, \Delta_{k - 1}(q) \qquad (2 \le k \le n) . $$ {#eq:fbck-minors}
Now $q$ has the degree $n - 1$ and the leading coefficient $a_1 > 0$. By @thm:fbck-routh and by induction on $n$, $p$ is Hurwitz if and only if $\Delta_1(q), \dots, \Delta_{n - 1}(q) > 0$. By @eq:fbck-minors this means $\Delta_2(p), \dots, \Delta_n(p) > 0$.
:::

For $n = 2$ the test is $a_1 > 0$ and $a_2 > 0$. For $n = 3$ with $a_0 = 1$ it is $a_1 > 0$, $a_1 a_2 > a_3$ and $a_3 > 0$, since $\Delta_2 = a_1 a_2 - a_3$ and $\Delta_3 = a_3 \Delta_2$. The **Routh-Hurwitz criterion** is the name for @thm:fbck-routh and @cor:fbck-hurwitz-minors together.

## Examples

Let $p = s^4 + 2 s^3 + 3 s^2 + 4 s + K$. Here $c = 1 / 2$ and $s O(s) = 2 s^4 + 4 s^2$, so $q = 2 s^3 + s^2 + 4 s + K$. The next step has $c = 2$ and gives $q - 2 (s^3 + K s) = s^2 + (4 - 2 K) s + K$. The second coefficients $2$, $1$, $4 - 2 K$ and $K$ must be positive, so $p$ is Hurwitz exactly for $0 < K < 2$. The minors agree: $\Delta_1 = 2$, $\Delta_2 = 2$, $\Delta_3 = 8 - 4 K$ and $\Delta_4 = K (8 - 4 K)$. At $K = 2$ we get $p = (s^2 + 2) (s + 1)^2$, with the roots $\pm i \sqrt 2$ on the axis. For $K = 1$ a computer gives the roots $-0.10176 \pm 1.47110 i$, $-0.30921$ and $-1.48726$.

In exact rational arithmetic, Routh's step is a short loop. The coefficient of $s^{n - j}$ in $q$ is $a_j - c a_{j + 1}$ for even $j$ and $a_j$ for odd $j$, with $a_{n + 1} = 0$. The tests of the package check the range $0 < K < 2$ with this function, and they check the minors as well.

```go file=examples/C24/simulate/routh.go region=routh
func RouthStep(p Poly) Poly {
    c := new(big.Rat).Quo(p[0], p[1])
    q := make(Poly, len(p)-1)
    for j := 1; j < len(p); j++ {
        q[j-1] = new(big.Rat).Set(p[j])
        if j%2 == 0 {
            q[j-1].Sub(q[j-1], new(big.Rat).Mul(c, p.coef(j+1)))
        }
    }
    return q
}
```

All coefficients of a Hurwitz polynomial are positive. Indeed, it is $a_0$ times a product of factors $s + r$ with $r > 0$ and $s^2 + 2 \alpha s + \alpha^2 + \beta^2$ with $\alpha > 0$. For $n \ge 3$ the converse fails. The polynomial $s^3 + s^2 + 2 s + 8$ has positive coefficients, but $a_1 a_2 = 2 < 8 = a_3$. In fact it is $(s + 2)(s^2 - s + 4)$, with the roots $(1 \pm i \sqrt{15}) / 2$ in the right half plane.

::: check chk:fbck-routh
1. Is $s^3 + 3 s^2 + 3 s + 1$ a Hurwitz polynomial? Use the minors.
2. For which $K$ is $s^3 + 2 s^2 + 3 s + K$ a Hurwitz polynomial?
3. Why does @lem:fbck-roots need $p \ne 0$?
:::
