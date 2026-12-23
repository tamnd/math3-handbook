---
title: Exponentiation is Diophantine
---

A polynomial has a fixed degree, so it grows at most like a fixed power of its inputs. The relation $m = n^k$ grows faster than any of them, and the Pell sequences let a polynomial system express it all the same.

::: definition def:mrdp-exponential-diophantine (Exponential Diophantine relation)
An **exponential Diophantine relation** is a relation $R \subseteq \mathbb{N}^n$ of the form $R(a) \iff \exists x_1 \cdots \exists x_k \, E(a, x) = F(a, x)$, where $E$ and $F$ are built from the variables and constants in $\mathbb{N}$ by $+$, $\cdot$ and $u^v$.
:::

::: lean def:mrdp-exponential-diophantine
:::

Each Diophantine relation is exponential Diophantine. The next theorem gives the converse: replace each subterm $u^v$, innermost first, by a new unknown $w$ with $w = u^v$, and use @prop:mrdp-closure.

::: theorem thm:mrdp-exponential (Exponentiation is Diophantine)
The relation $\{ (a, k, y) : a \ge 2, \, k \ge 1, \, y = y_k(a) \}$ and the relation $\{ (m, n, k) : m = n^k \}$ are Diophantine. Hence every exponential Diophantine relation is Diophantine.
:::

::: proof
Step 1. All unknowns range over $\mathbb{N}$, and $d = a^2 - 1$. We show that for $a \ge 2$ and $k \ge 1$, $y = y_k(a)$ holds exactly when there are unknowns with
$$ \begin{gathered} x^2 - d y^2 = 1 , \quad u^2 - d v^2 = 1 , \quad s^2 - (b^2 - 1) t^2 = 1 , \quad v = (r + 1) y^2 , \\ b = 1 + 4 p y = a + q u , \quad s = x + c u , \quad t = k + 4 w y , \quad y = k + e . \end{gathered} $$
Write the equations in the order (1) to (8). The constraints $a \ge 2$ and $k \ge 1$ are $a = g + 2$ and $k = h + 1$.

Suppose the equations hold. By @thm:mrdp-pell-solutions, $(x, y) = (x_i, y_i)$, $(u, v) = (x_n, y_n)$ and $(s, t) = (x_j(b), y_j(b))$ for some $i, n, j$, where $x_i$ stands for $x_i(a)$; (5) gives $b \ge a \ge 2$. By (8), $y \ge 1$, so $i \ge 1$. By (4), $y_i^2 \mid y_n$ and $v > 0$, so $n \ge 1$, and part 4 of @prop:mrdp-congruences gives $y \mid n$. Hence $i \le y_i \le n$. By (5) and part 1, $t \equiv j \pmod{4y}$, so $j \equiv k \pmod{4y}$ by (7). By (5) and part 2, $s \equiv x_j \pmod u$, so $x_j \equiv x_i \pmod{x_n}$ by (6). Let $j'$ be the remainder of $j$ modulo $4n$. Then $x_{j'} \equiv x_j$ by part 5, and @prop:mrdp-step-down gives $j' = i$ or $j' = 4n - i$. As $4y \mid 4n$, $k \equiv \pm i \pmod{4y}$. Since $1 \le i \le y$ and $1 \le k \le y$, $k \equiv -i$ is impossible, and $k \equiv i$ forces $k = i$. So $y = y_k(a)$.

Conversely, let $y = y_k(a)$ and $x = x_k(a)$. Take $N = 2ky$, $u = x_N$ and $v = y_N$. The congruence $y_{kl} \equiv l \, x_k^{l - 1} y_k \pmod{y_k^3}$ from the proof of part 4, with $l = 2y$, gives $y^2 \mid v$, and $v \ge 1$, which gives $r$. Now $v$ is even by part 1, so $u^2 = 1 + d v^2$ is odd, and $\gcd(u, y) = 1$ since $y \mid v$ and $\gcd(u, v) = 1$. By the Chinese remainder theorem there is $b \ge a$ with $b \equiv 1 \pmod{4y}$ and $b \equiv a \pmod u$, which gives $p$ and $q$. Let $s = x_k(b)$ and $t = y_k(b)$. Then $t \equiv k \pmod{4y}$ by part 1, and $t \ge k$, which gives $w$. Also $s \equiv x \pmod u$ by part 2, and $s \ge x$ because $x_k(a)$ grows with $a$, which gives $c$. Finally $e = y - k \ge 0$.

Step 2. Let $n, k \ge 1$, let $z = y_{k + 1}(n + 1)$, $a = z + n^2 + 1$ and $M = 2an - n^2 - 1$. Then $n^k < (2n + 1)^k \le z < M$, by the bound $(2a - 1)^k \le y_{k + 1}(a)$ for the base $n + 1$. Part 3 of @prop:mrdp-congruences with $m = n \le a$ gives $x_k(a) - y_k(a)(a - n) \equiv n^k \pmod M$. So $m = n^k$ holds exactly when there are $z, a, M, x, y, f, g, h$ with $z = y_{k + 1}(n + 1)$, $a = z + n^2 + 1$, $M = 2an - n^2 - 1$, $x = x_k(a)$, $y = y_k(a)$ and
$$ x + y n + M f = m + y a + M g , \qquad m + h + 1 = M . $$
The second equation says $m < M$, and the first says $m \equiv x - y(a - n) \pmod M$, which pins $m$ down. The relations $z = y_{k + 1}(n + 1)$ and $y = y_k(a)$ are Diophantine by Step 1, and $x = x_k(a)$ adds $x^2 - d y^2 = 1$. The cases $n = 0$ or $k = 0$ are $m = 1$ if $k = 0$, and $m = 0$ if $n = 0 < k$. Combine all cases by @prop:mrdp-closure.
:::

::: lean thm:mrdp-exponential
:::

The witnesses are huge. For $a = 2$ and $k = 2$, `PellWitness` gives $y = 4$, $N = 16$, $u = 708158977$, $b = 10622384657$, and $s$ has $21$ digits. For $2^3$, `PowWitness` gives $z = 204$, $a = 209$, $M = 831$, $x = 36516689$, $y = 174723$, $f = 0$, $g = 420$ and $h = 822$.

## Binomials, factorials and products

::: proposition prop:mrdp-binomial (Binomials, factorials, products) {lean="none: the proof is long and is left to a later pass"}
The following relations are Diophantine: $m = \binom{n}{k}$; $m = x!$; $m = \prod_{k = 1}^{y} (a + b k)$ with $b \ge 1$; and $a \preceq b$, meaning that each binary digit $1$ of $a$ is a digit $1$ of $b$.
:::

::: proof
Binomial. Let $u = 2^n + 1$. Then $(u + 1)^n = \sum_i \binom{n}{i} u^i$, and each $\binom{n}{i} \le 2^n < u$, so $\binom{n}{k}$ is the digit of place $k$ of $(u + 1)^n$ in base $u$. So $m = \binom{n}{k}$ exactly when $u = 2^n + 1$, $(u + 1)^n = w u^{k + 1} + m u^k + v$, $v < u^k$ and $m < u$ for some $u, v, w$. This is exponential Diophantine, so Diophantine by @thm:mrdp-exponential.

Factorial. Let $r > (2x)^{x + 1}$. Then
$$ \frac{r^x}{\binom{r}{x}} = \frac{x!}{\prod_{i < x} (1 - i / r)} \le \frac{x!}{1 - x^2 / r} = x! + \frac{x! \, x^2}{r - x^2} < x! + 1 , $$
using $\prod_{i < x} (1 - i/r) \ge 1 - x^2 / r$ and $x! \, x^2 + x^2 < (2x)^{x + 1}$ for $x \ge 1$. So $x! = \lfloor r^x / \binom{r}{x} \rfloor$, that is, $m \binom{r}{x} \le r^x < (m + 1) \binom{r}{x}$ with $r = (2x)^{x + 1} + 1$. This also holds for $x = 0$.

Product. Let $M = b (a + b y)^y + 1$, so $\gcd(b, M) = 1$ and there is $q$ with $b q \equiv a \pmod M$. Then
$$ b^y \, y! \binom{q + y}{y} = \prod_{k = 1}^{y} (b q + b k) \equiv \prod_{k = 1}^{y} (a + b k) \pmod M , $$
and the product is less than $M$. So it is the remainder of $b^y y! \binom{q + y}{y}$ modulo $M$, a Diophantine condition by the first two parts.

Masking. This $a \preceq b$ is not the formula $x \preceq y$ of Chapter 9, which says $x \le y$. Lucas's theorem says that $\binom{b}{a} \equiv \prod_i \binom{b_i}{a_i} \pmod 2$, where $a_i$ and $b_i$ are the binary digits [@lucas1878]. It follows from $(1 + X)^b \equiv \prod_i (1 + X^{2^i})^{b_i} \pmod 2$, since $(1 + X)^2 \equiv 1 + X^2$. The factor $\binom{0}{1}$ is $0$ and the others are $1$, so $a \preceq b$ exactly when $\binom{b}{a}$ is odd, that is, $\binom{b}{a} = 2w + 1$ for some $w$.
:::

The Go package checks the three formulas against direct computation for $n \le 20$, $x \le 12$ and $a, b, y \le 6$, and checks $a \preceq b$ against the bitwise test for $a, b \le 64$.

::: check chk:mrdp-exponential
1. In Step 1, which equation forces $j \equiv k \pmod{4y}$, and which forces $x_j \equiv x_i \pmod u$?
2. Is $5 \preceq 13$? Compute $\binom{13}{5} \bmod 2$.
3. Why does the binomial trick need $u > 2^n$?
:::
