---
title: Exercises
---

::: exercise exr:shth-and {level=1}
Let $A = \{1\}$ in $\{0, 1\}^n$, the AND of the $n$ bits. Find $\mu_p(A)$ and its derivative, and check @eq:shth-margulis-russo. Find $p_c$ and $W(\varepsilon)$, and show that $W(\varepsilon)/\lambda_c \to \ln((1 - \varepsilon)/\varepsilon)/\ln 2$.
:::

::: exercise exr:shth-dictator {level=1}
Let $A = \{ x : x_1 = 1 \}$ in $\{0, 1\}^n$. Find all $p$-biased coefficients of $1_A$ and all $\operatorname{Inf}_i^{(p)}[A]$. Check @cor:shth-influence-fourier, and show that part 1 of @cor:shth-window is an equality.
:::

::: exercise exr:shth-phi {level=1}
Let $p = \frac{1}{4}$. Write $x_1 x_2$ on $\{0, 1\}^2$ in the basis $\varphi_S$, and check Parseval's identity for it.
:::

::: exercise exr:shth-or-coefficients {level=2}
Let $A$ be the OR of $n$ bits, $f = 1_A$ and $0 < p < 1$. Use $1 - x_i = (1 - p) - \sigma \varphi(x_i)$ to find all $p$-biased coefficients of $f$. Check @cor:shth-influence-fourier with $\operatorname{Inf}_i^{(p)}[A] = (1 - p)^{n - 1}$.
:::

::: exercise exr:shth-signed {level=2}
Let $A \subseteq \{0, 1\}^n$ be any set, $f = 1_A$ and $0 < p < 1$. Show that $\frac{d}{dp} \mu_p(A) = \sigma^{-1} \sum_{i = 1}^n \hat{f}(\{i\})$, with the coefficients at this $p$. Check the formula on the exclusive OR of two bits.
:::

::: exercise exr:shth-union {level=1}
Show that @lem:shth-union is an equality for the OR of $n$ bits when $\min(1, kq)$ is replaced by $r = 1 - (1 - q)^k$. Then let $A = \{ x : x_1 = x_2 = 1 \}$ on $2$ bits, $k = 2$ and $q = \frac{1}{2}$, and show that $1 - \mu_r(A) < (1 - \mu_q(A))^k$.
:::

::: exercise exr:shth-transitive {level=2}
Let $n \ge 2$ and $N = \binom{n}{2}$.

1. Show that the permutations of the $n$ vertices move each pair to each other pair.
2. Show that the $n$ rotations $v \mapsto v + c \bmod n$ of the vertices have $\lfloor n/2 \rfloor$ orbits on the pairs. For which $n$ is this group transitive on the pairs?
3. Show that $n^2/4 \le N < n^2/2$, and that $\ln N/\ln n \to 2$.
:::

::: exercise exr:shth-no-symmetry {level=2}
Let $1 \le k \le n$ and $A = \{ x : x_1 = \dots = x_k = 1 \}$. Compute $p(1 - p) \mathbf{I}^{(p)}[A]$ and $\mu(1 - \mu)$. Show that their quotient does not depend on $n$, so that @eq:shth-kkl fails for large $n$. Which part of the proof of @thm:shth-kkl breaks? Show also that for fixed $k$ the sequence has a coarse threshold.
:::

::: exercise exr:shth-tribes {level=2}
Let $A$ be the tribes of $s$ blocks of width $w$, as in @sec:shth-kkl, with $w$ fixed and $s \to \infty$.

1. Show that $s \, p_t^w \to \ln(1/(1 - t))$ and $p_t/p_c \to (\log_2(1/(1 - t)))^{1/w}$. Compute the limit of $W(0.1)/p_c$ for $w = 1$, $2$ and $3$.
2. Show that $\mu'(p_c) = w \, s(2^{1/s} - 1)/(2 p_c)$ and that $\ln(1/p_c)/\ln n \to 1/w$. Deduce the limit $\frac{1}{2} \ln 2$ of @sec:shth-kkl.
:::

::: exercise exr:shth-runs {level=2}
Let $r = \lceil \log_2 n \rceil$ and let $A \subseteq \{0, 1\}^n$ be the set of points with $r$ consecutive ones, with the bits on a circle. Show that $\mu_{1/4}(A) \le n 4^{-r} \le 1/n$, so $p_c > \frac{1}{4}$ for $n \ge 3$. Use $\lfloor n/r \rfloor$ disjoint blocks to show $p_c < \frac{3}{4}$ for large $n$. Conclude that the sequence has a sharp threshold.
:::

::: exercise exr:shth-hamilton-six {level=2 compute=true}
Count the graphs on $6$ labelled vertices with a Hamilton cycle by their number of edges, by a program over all $2^{15}$ graphs. Check that there are $60$ with $6$ edges, and that there are $12$ Hamilton cycles on $5$ vertices. Find $p_c$ and $W(0.1)$.
:::

::: exercise exr:shth-triangle-second {level=3}
Let $X$ be the number of triangles in $G(n, p)$ and $M = \binom{n}{3}$.

1. Show that $\mathbb{E} X = M p^3$ and $\mathbb{E}[X^2] \le \mathbb{E} X + 3M(n - 3) p^5 + (\mathbb{E} X)^2$.
2. Use $\Pr[X > 0] \ge (\mathbb{E} X)^2/\mathbb{E}[X^2]$ to show that $\liminf \mu_{c/n}(T_n) \ge a/(1 + a)$ with $a = c^3/6$.
3. With part 1 of @prop:shth-triangle, show $\liminf n W(\varepsilon) \ge (6 \ln(1/\varepsilon))^{1/3} - (6\varepsilon/(1 - \varepsilon))^{1/3}$. Compute it for $\varepsilon = 0.1$, and show that the threshold is coarse without @prop:gnp-cycles-poisson.
:::

::: exercise exr:shth-isoperimetric {level=4 source=odonnell2014}
Let $A \subseteq \{0, 1\}^n$ be an up-set and $0 < p < 1$, with $0 \log_p 0 = 0$. Prove that $p \, \frac{d}{dp} \mu_p(A) \ge \mu \log_p \mu$, where $\mu = \mu_p(A)$. The book of O'Donnell has a form of this for every set, with $\min(\mu, 1 - \mu)$ in place of $\mu$ and an error term as $p \to 0$ [@odonnell2014, Exercise 10.27(c)].

1. Check it for $n = 0$.
2. Split $A$ by the last bit into up-sets $A_0 \subseteq A_1$ on $n - 1$ bits, with $a = \mu_p(A_0) \le b = \mu_p(A_1)$. Show that the induction step follows from $D(a) \ge 0$, where, with $m = (1 - p) a + p b$,
$$ D(a) = m \ln m - (1 - p) a \ln a - p b \ln b - p (b - a) \ln p . $$
3. Show that $D(0) = D(b) = 0$ and that $D$ is concave on $(0, b]$.
4. Show equality for $A = \{ x : x_i = 1 \text{ for } i \in S \}$.
:::

::: exercise exr:shth-compare {level=2}
Let $A$ be a nonempty up-set and $0 < p < q < 1$. Use @exr:shth-isoperimetric to show that $\mu_p(A) \le \mu_q(A)^{\ln p/\ln q}$. What does this give for $p = q^2$, and when is it an equality?
:::

::: exercise exr:shth-lean {level=2 lean=true}
Prove in Lean with Mathlib the formula of Margulis and Russo for two bits, in the coordinate $p$ of the first bit. Here $a$, $b$, $c$ and $d$ are the values of a function at $00$, $10$, $01$ and $11$.

```lean
import Mathlib

def mu2 (a b c d p q : ℝ) : ℝ :=
  (1 - p) * (1 - q) * a + p * (1 - q) * b + (1 - p) * q * c + p * q * d

theorem russo_two_bits (a b c d q p : ℝ) :
    HasDerivAt (fun p => mu2 a b c d p q) ((1 - q) * (b - a) + q * (d - c)) p := by
  sorry
```
:::

## Talk about it

- The paper of Friedgut and Kalai has the title "Every monotone graph property has a sharp threshold". Use the triangle and @cor:shth-graphs to say what the title means.
- Why does this chapter compare the window with $\lambda_c$ and not with $p_c$? Use the AND and the OR.
- *Teach it.* Explain in ten minutes why symmetry makes a threshold sharp: first the formula of Margulis and Russo, then @thm:shth-kkl, then the integration of the logit. Use the majority of $101$ bits as the example.
