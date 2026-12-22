---
title: Solutions
---

## Check yourself

::: answer chk:padl-opening
1. $(4 + 7t)^2 - 2 \equiv 14 + 56t = 7(2 + 8t) \pmod{49}$, so $t \equiv 5 \pmod 7$ and $x = 39$. In the next step $39^2 - 2 = 1519 = 49 \cdot 31$, and $31 + 78t \equiv 0 \pmod 7$ gives $t = 4$ and $x = 39 + 4 \cdot 49 = 235$. These are $49 - 10$ and $343 - 108$.
2. The squares modulo $5$ are $0$, $1$ and $4$. So already the first congruence $x^2 \equiv 2 \pmod 5$ has no solution.
3. The partial sums are $\frac{3^n - 1}{2}$. They differ from $-\frac12$ by $\frac{3^n}{2}$, so the sum is $-\frac12$.
:::

::: answer chk:padl-absolute-values
1. $\lvert x \rvert_2 = \frac12$, $\lvert x \rvert_3 = \frac19$, $\lvert x \rvert_5 = 25$, $\lvert x \rvert_\infty = \frac{18}{25}$, and all others are $1$. The product is $\frac{1}{18} \cdot 25 \cdot \frac{18}{25} = 1$.
2. A power $\lvert x \rvert_\infty^s$ has $\lvert 6 \rvert > 1$. So the absolute value is $\lvert x \rvert_p^s$ with a prime $p$ that divides $6$. Both $p = 2$ with $s = 1$ and $p = 3$ with $3^{-s} = \frac12$ are possible, so the place is not determined.
3. Every nonzero element $x$ of a finite field has $x^m = 1$ for some $m \geq 1$. So $\lvert x \rvert^m = 1$ and $\lvert x \rvert = 1$.
:::

::: answer chk:padl-field
1. $-\frac12 = \frac{1}{1 - 3} = 1 + 3 + 9 + \cdots$, so all digits are $1$. We add $1$ and get $\frac12$ with the digits $2, 1, 1, 1, \dots$.
2. $v_5\bigl(\frac{10}{3}\bigr) = 1$, $v_5\bigl(\frac{3}{10}\bigr) = -1$ and $v_5\bigl(\frac79\bigr) = 0$. So $\frac{10}{3}$ is in $\mathbb{Z}_5$ but is not a unit, $\frac{3}{10}$ is not in $\mathbb{Z}_5$, and $\frac79$ is a unit.
3. The ball is $\{x : \lvert x - a \rvert_p \leq p^{-k}\}$, so it is closed. It is also $\{x : \lvert x - a \rvert_p < p^{-k + 1}\}$, because the values are powers of $p$. So it is open. It is the union of the $p$ balls $a + jp^k + p^{k + 1}\mathbb{Z}_p$ with $0 \leq j < p$.
:::

::: answer chk:padl-hensel
1. Only for $11$. We use @prop:padl-squares. The number $5$ is not a square modulo $3$ or modulo $7$. In $\mathbb{Q}_5$ its valuation is odd. Modulo $11$ we have $4^2 = 16 \equiv 5$.
2. $\lvert f(1) \rvert_2 = \frac{1}{16}$ and $\lvert f'(1) \rvert_2 = \lvert 2 \rvert_2 = \frac12$, so $t = \frac14$. There is exactly one root at distance less than $\frac12$ from $1$. Its distance from $1$ is $\frac{1}{16} : \frac12 = \frac18$, so it is $9$ modulo $16$.
3. Let $u \equiv 1 + 9t \pmod{27}$ and $a = 1 + 3t$. Then $a^3 = 1 + 9t + 27t^2 + 27t^3 \equiv u \pmod{27}$. For $f(x) = x^3 - u$ we have $\lvert f(a) \rvert_3 \leq \frac{1}{27}$ and $\lvert f'(a) \rvert_3^2 = \lvert 3a^2 \rvert_3^2 = \frac19$. So @thm:padl-hensel gives a root. The cube of a unit $\pm(1 + 3t)$ is $\pm1$ modulo $9$, so $4$ is not a cube.
:::

::: answer chk:padl-series
1. By @thm:cheb-legendre-formula of T1 the valuation $v_p(n!)$ tends to $\infty$. So $n! \to 0$ in $\mathbb{Q}_p$, and the series converges. In $\mathbb{R}$ it diverges, because the terms are at least $1$.
2. The absolute values of the coefficients are $\frac13, 1, \frac13, \frac19, \dots$. So $N = 1$, and there is at most one zero. There is one: the equation $f(x) = 0$ is $x = g(x)$ with $g(x) = -(3 + 3x^2 + 9x^3 + \cdots)$. The function $g$ maps $\mathbb{Z}_3$ to itself, and $\lvert g(x) - g(y) \rvert_3 \leq \frac13\lvert x - y \rvert_3$. So the sequence $0, g(0), g(g(0)), \dots$ is a Cauchy sequence, and its limit is a zero.
3. We have $x = z + z' = \pm(\alpha^{13} + \beta^{13})$. With $\alpha\beta = 2$ we get $\alpha^m + \beta^m = u_{m + 1} - 2u_{m - 1}$, because $(\alpha - \beta)(\alpha^m + \beta^m) = \alpha^{m + 1} - \beta^{m + 1} - \alpha\beta(\alpha^{m - 1} - \beta^{m - 1})$. For $m = 13$ this is $-91 - 2 \cdot 45 = -181$. So $x = \pm181$.
:::

::: answer chk:padl-local-global
1. The prime $2$ divides $6$ and $10$. With $z$ replaced by $2z$ we get $3x^2 + 5y^2 - 30z^2 = 0$. The prime $3$ divides $3$ and $30$, and with $3y$ for $y$ we get $x^2 + 15y^2 - 10z^2 = 0$. The prime $5$ divides $15$ and $10$, and with $5x$ for $x$ we get $5x^2 + 3y^2 - 2z^2 = 0$. The coefficients $5, 3, -2$ are squarefree and pairwise coprime. This equation has the solution $(1, 1, 2)$, so the first one has a nonzero solution too.
2. At $2$ and at $3$. For $p = 3$ the number $-ab = -1$ is not a square modulo $3$. For $p = 2$ let $(x, y, z)$ be a solution in $\mathbb{Z}_2$ with one unit in it. If $z$ is a unit, then $3z^2 \equiv 3 \pmod 4$, but a sum of two squares is $0$, $1$ or $2$ modulo $4$. If $z$ is even, then $x^2 + y^2 \equiv 0 \pmod 4$, so $x$ and $y$ are even, a contradiction. In $\mathbb{R}$ and for all other primes there are nonzero solutions.
:::

::: answer chk:padl-places
1. We have $\operatorname{N}(x) = 5$. So $(x)$ is a prime $\mathfrak{p}$ of norm $5$, and $\lvert x \rvert_{\mathfrak{p}} = \frac15$. The one infinite place is complex and gives $\lvert 2 + i \rvert^2 = 5$. All other values are $1$, and the product is $1$.
2. One over $\mathbb{Q}_2$, since $-1 \not\equiv 1 \pmod 8$. One over $\mathbb{Q}_3$, since $-1$ is not a square modulo $3$. Two over $\mathbb{Q}_5$, since $-1 \equiv 2^2 \pmod 5$. These are the numbers of primes of $\mathbb{Q}(i)$ over $2$, $3$ and $5$.
3. In $\mathbb{Q}_3$ there is $a$ with $a^2 = -2$, because $-2 \equiv 1 \pmod 3$. So $x^4 + 1 = (x^2 - 1)^2 - a^2x^2 = (x^2 + ax - 1)(x^2 - ax - 1)$. Both factors have the discriminant $a^2 + 4 = 2$, which is not a square in $\mathbb{Q}_3$. So there are two factors of degree $2$. By @prop:padl-roots-of-unity the field $\mathbb{Q}_{17}$ contains all roots of $x^{16} = 1$, so $x^4 + 1$ has four factors of degree $1$.
:::

## Exercises

::: solution exr:padl-digits
Since $2 \cdot 1 \equiv 7 \pmod 5$, the first digit is $1$, and $(\frac72 - 1)/5 = \frac12$. Then $\frac12 \equiv 3$, and $(\frac12 - 3)/5 = -\frac12$. Then $-\frac12 \equiv 2$, and $(-\frac12 - 2)/5 = -\frac12$. So the digits are $1, 3, 2, 2, 2, \dots$. Check: $1 + 3 \cdot 5 + 2 \cdot \frac{25}{1 - 5} = 16 - \frac{25}{2} = \frac72$.
:::

::: solution exr:padl-sizes
$50 = 2 \cdot 5^2$, so $\lvert 50 \rvert_5 = \frac{1}{25}$ and $\bigl\lvert \frac{3}{50} \bigr\rvert_5 = 25$.
:::

::: solution exr:padl-squares-seven
The nonzero squares modulo $7$ are $1, 2, 4$. By @prop:padl-squares only $2$ is a square in $\mathbb{Q}_7$.
:::

::: solution exr:padl-geometric
The partial sums are $\frac{1 - 7^n}{1 - 7}$, and $7^n \to 0$. So the sum is $-\frac16$. By @thm:padl-expansion all its digits are $1$.
:::

::: solution exr:padl-seventeen
Since $17 \equiv 1 \pmod 8$, there is a unit $x_0 \in \mathbb{Z}_2$ with $x_0^2 = 17$. Let $x$ be an integer with $x^2 \equiv 17 \pmod{2^k}$. Then $x$ is odd, and $2^k$ divides $(x - x_0)(x + x_0)$. Both factors are even, and their difference $2x_0$ is not divisible by $4$. So exactly one factor is divisible by $4$, the other one has the valuation $1$, and the first is divisible by $2^{k - 1}$. This means $x \equiv \pm x_0 \pmod{2^{k - 1}}$. Conversely these $x$ are solutions. The two classes modulo $2^{k - 1}$ are different, because $2^{k - 1}$ with $k \geq 3$ does not divide $2x_0$. Each of them consists of two classes modulo $2^k$. So there are four solutions.
:::

::: solution exr:padl-factorials
We have $n \cdot n! = (n + 1)! - n!$. So the partial sum up to $n = m$ is $(m + 1)! - 1$. Since $m! \to 0$ in $\mathbb{Q}_p$, the limit is $-1$.
:::

::: solution exr:padl-product
Let $x = \pm\prod_p p^{k_p}$ be the factorization, where only finitely many $k_p$ are not $0$. Then $\lvert x \rvert_p = p^{-k_p}$, which is $1$ if $k_p = 0$, and $\lvert x \rvert_\infty = \prod_p p^{k_p}$. The product of all of them is $1$.
:::

::: solution exr:padl-squares
Let $x = y^2$ with $y = p^mw$ and a unit $w$. Then $k = 2m$ is even and $u = w^2$. For odd $p$, $u$ is a square modulo $p$. For $p = 2$ we write $w = 1 + 2t$, and $w^2 = 1 + 4t(t + 1) \equiv 1 \pmod 8$, since $t(t + 1)$ is even.

Conversely let $k = 2m$. It is enough to show that $u$ is a square, because then $x = (p^m)^2u$ is one. Let $f(x) = x^2 - u$. For odd $p$ let $a^2 \equiv u \pmod p$. Then $f'(a) = 2a$ is a unit, and @thm:padl-hensel gives a root. For $p = 2$ and $u \equiv 1 \pmod 8$ we take $a = 1$. Then $\lvert f(1) \rvert_2 \leq \frac18 < \frac14 = \lvert f'(1) \rvert_2^2$, and again there is a root.

The number of classes: the class of $x$ modulo the squares is given by $k$ modulo $2$ and by the class of $u$. For odd $p$ the units have $2$ classes, since half of the nonzero residues modulo $p$ are squares. For $p = 2$ the quotient of two units is $1$ modulo $8$ exactly when they agree modulo $8$, so there are $4$ classes, those of $1, 3, 5, 7$. This gives $4$ and $8$ classes.
:::

::: solution exr:padl-circle
Let $x^2 + y^2 = 3$, and choose $m \geq 0$ such that $x' = 3^mx$ and $y' = 3^my$ are in $\mathbb{Z}_3$, with $m$ as small as possible. Then $x'^2 + y'^2 = 3^{2m + 1}$ is divisible by $3$. The squares modulo $3$ are $0$ and $1$, so $x'$ and $y'$ are both divisible by $3$. If $m \geq 1$, then $m$ was not the smallest. If $m = 0$, then $9$ divides $x^2 + y^2 = 3$, a contradiction.
:::

::: solution exr:padl-not-isomorphic
By the Chinese remainder theorem there is an integer $r$ that is not divisible by $p$ and satisfies $pr \equiv 1 \pmod q$, or $pr \equiv 1 \pmod 8$ if $q = 2$. Let $n = pr$. By @prop:padl-squares $n$ is a square in $\mathbb{Q}_q$. It is not a square in $\mathbb{Q}_p$, because $v_p(n) = 1$. An isomorphism of the fields sends $1$ to $1$ and so $n$ to $n$, and it sends squares to squares. So there is none.
:::

::: solution exr:padl-periodic
Let the digits of $x$ be periodic from the place $k$ on with the period $m$. Let $s$ be the integer with the first $k$ digits and $t$ the integer with the digits of one period. Then
$$ x = s + p^kt(1 + p^m + p^{2m} + \cdots) = s + \frac{p^kt}{1 - p^m} , $$
a rational number.

Conversely let $x = \frac ab$ with integers $a$, $b > 0$ and $p \nmid b$. Let $x_0 = x$ and $x_{i + 1} = (x_i - a_i)/p$, where $a_i$ is the digit with $a_i \equiv x_i \pmod p$. Then $a_0, a_1, \dots$ are the digits of $x$. By induction $bx_i$ is an integer: $bx_i - ba_i$ is an integer that is divisible by $p$ in $\mathbb{Z}_p$, so it is divisible by $p$ in $\mathbb{Z}$. Let $M = \max(\lvert a \rvert, b)$ with the usual absolute value. If $\lvert bx_i \rvert \leq M$, then $\lvert bx_{i + 1} \rvert \leq (M + (p - 1)b)/p \leq M$. So the integers $bx_i$ take only finitely many values, and there are $i < j$ with $x_i = x_j$. Each $x_i$ determines the next one and the digit $a_i$. So the digits are periodic from the place $i$ on.
:::

::: solution exr:padl-equivalent
Assume part 3, and let $x \in F$. If $\lvert x \rvert_1 > 1$, then $\lvert 1/x \rvert_1 < 1$, so $\lvert x \rvert_2 > 1$. Since the first absolute value is not trivial, there is $y$ with $\lvert y \rvert_1 > 1$, and then $\lvert y \rvert_2 > 1$.

Let $x \neq 0$ and let $t$ be the real number with $\lvert x \rvert_1 = \lvert y \rvert_1^t$. Let $\frac mn > t$ with integers $m$ and $n > 0$. Then $\lvert x^ny^{-m} \rvert_1 < 1$. So $\lvert x^ny^{-m} \rvert_2 < 1$, and $\lvert x \rvert_2 < \lvert y \rvert_2^{m/n}$. For $\frac mn < t$ we get $\lvert x \rvert_2 > \lvert y \rvert_2^{m/n}$ in the same way. So $\lvert x \rvert_2 = \lvert y \rvert_2^t$ with the same $t$. Let $s = \log\lvert y \rvert_1/\log\lvert y \rvert_2 > 0$. Then $\lvert x \rvert_1 = \lvert y \rvert_1^t = \lvert y \rvert_2^{st} = \lvert x \rvert_2^s$. The number $s$ does not depend on $x$.
:::

::: solution exr:padl-quadratic-extensions
A quadratic extension of a field of characteristic $0$ is $\mathbb{Q}_p(\sqrt d)$, where $d \in \mathbb{Q}_p^\times$ is not a square. Suppose that $\mathbb{Q}_p(\sqrt d)$ contains a square root of $d'$, where $d'$ is not a square. Then $d' = (u + w\sqrt d)^2$ with $u, w \in \mathbb{Q}_p$, so $2uw = 0$. Since $d'$ is not a square, $w \neq 0$ and $u = 0$, and $d' = dw^2$. Conversely if $d' = dw^2$, the two fields are the same. So the quadratic extensions correspond to the classes of $\mathbb{Q}_p^\times$ modulo the squares other than the class of $1$. By @prop:padl-squares there are $4 - 1 = 3$ for odd $p$ and $8 - 1 = 7$ for $p = 2$.
:::

::: solution exr:padl-density
*The integers.* Let $x_p \in \mathbb{Z}_p$ for $p \in S$ and let $k \geq 1$. By @prop:padl-ring there are integers $c_p \equiv x_p \pmod{p^k}$. By the Chinese remainder theorem there is an integer $c$ with $c \equiv c_p \pmod{p^k}$ for all $p \in S$. So $\lvert c - x_p \rvert_p \leq p^{-k}$ for all $p \in S$.

*The rational numbers.* Let $x_\infty \in \mathbb{R}$, $x_p \in \mathbb{Q}_p$ for $p \in S$, and $\varepsilon > 0$. Let $D = \prod_{p \in S}p^m$ with $m$ so large that $Dx_p \in \mathbb{Z}_p$ for all $p \in S$. By the first part there is an integer $c$ that is so close to $Dx_p$ that $\lvert \frac cD - x_p \rvert_p < \varepsilon$ for all $p \in S$. Let $N = \prod_{p \in S}p^k$ with $p^{-k} < \varepsilon$ for all $p \in S$, and let $\ell$ be a prime that is not in $S$. For all integers $i \geq 0$ and $j$ the number $Nj/\ell^i$ has $\lvert Nj/\ell^i \rvert_p < \varepsilon$ for $p \in S$. For fixed $i$ these numbers have the distance $N/\ell^i$ on the real line, and this is less than $\varepsilon$ for large $i$. So there is $j$ such that $y = \frac cD + \frac{Nj}{\ell^i}$ satisfies $\lvert y - x_\infty \rvert_\infty < \varepsilon$. By the strong triangle inequality $\lvert y - x_p \rvert_p < \varepsilon$ for all $p \in S$.
:::

::: solution exr:padl-exponential
For $x = 0$ the series converges. Let $x \neq 0$ and $v = v_p(x)$. Let $s_p(n)$ be the sum of the digits of $n$ in base $p$. By @thm:cheb-legendre-formula of T1
$$ v_p\Bigl(\frac{x^n}{n!}\Bigr) = nv - \frac{n - s_p(n)}{p - 1} = n\Bigl(v - \frac{1}{p - 1}\Bigr) + \frac{s_p(n)}{p - 1} . $$
If $v > \frac{1}{p - 1}$, this tends to $\infty$. So the terms tend to $0$, and the series converges by @lem:padl-terms. If $v \leq \frac{1}{p - 1}$, then for $n = p^k$ the value is at most $\frac{1}{p - 1}$, since $s_p(p^k) = 1$. So the terms do not tend to $0$, and the series diverges. The condition $v > \frac{1}{p - 1}$ is $\lvert x \rvert_p < p^{-1/(p - 1)}$. For odd $p$ this means $x \in p\mathbb{Z}_p$, and for $p = 2$ it means $x \in 4\mathbb{Z}_2$.
:::

::: solution exr:padl-skolem
Let $z_m$ be the column with the entries $u_m, \dots, u_{m + d - 1}$. The recurrence gives $z_{m + 1} = Az_m$ with an integer matrix $A$, whose first $d - 1$ rows shift the entries and whose last row is $(c_d, \dots, c_1)$. Its determinant is $\pm c_d \neq 0$. With $w = (1, 0, \dots, 0)$ we have $u_m = wA^mz_0$.

Let $p$ be an odd prime that does not divide $c_d$. Then $A$ modulo $p$ is an element of the finite group $\mathrm{GL}_d(\mathbb{F}_p)$. So there is $M \geq 1$ with $A^M = I + pB$, where $B$ is an integer matrix. Let $0 \leq r < M$. For $s \geq 0$ we have
$$ u_{r + Ms} = wA^r(I + pB)^sz_0 = \sum_{k \geq 0}\binom sk p^kb_k , \qquad b_k = wA^rB^kz_0 \in \mathbb{Z} . $$
The $k$-th term is a polynomial in $s$, and its coefficients are integers divided by $k!$ and multiplied by $p^k$. Their valuation is at least $k - \frac{k - 1}{p - 1} \geq \frac k2$ for $k \geq 1$, since $p \geq 3$. So by @lem:padl-terms we can order the sum by powers of $s$, as in the proof of @thm:padl-nagell. The result is a power series $f_r(s)$ with coefficients in $\mathbb{Z}_p$ that tend to $0$, and $f_r(s) = u_{r + Ms}$ for all integers $s \geq 0$.

If all coefficients of $f_r$ are $0$, then $u_m = 0$ for all $m$ in $\{r, r + M, r + 2M, \dots\}$. Otherwise @thm:padl-strassmann says that $f_r$ has finitely many zeros, so finitely many $m \equiv r \pmod M$ have $u_m = 0$. There are $M$ values of $r$, and this proves the claim.
:::

::: solution exr:padl-compute
`Root` of @alg:padl-newton with $f(x) = x^2 - 2$, $a = 3$, $p = 7$ and $n = 100$ gives the root modulo $7^{100}$. The digits from the lowest place on are:

| Places | | |
| --- | --- | --- |
| 0 to 19 | $3126121246$ | $6211021146$ |
| 20 to 39 | $1326635563$ | $4501630462$ |
| 40 to 59 | $4464244261$ | $3413142660$ |
| 60 to 79 | $3551120661$ | $1244423663$ |
| 80 to 99 | $6144221305$ | $6636114520$ |

The digits $0, 1, \dots, 6$ occur $7$, $20$, $16$, $12$, $17$, $7$ and $21$ times. The test of the package squares the result and compares it with $2$ modulo $7^{100}$.
:::

::: solution exr:padl-lean
If $x$, $y$ or $x + y$ is $0$, the claim holds. Otherwise $\lvert x \rvert_p = p^{-v_p(x)}$, and the powers of $p$ are monotone in the exponent.

```lean
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.NumberTheory.Padics.PadicNorm

example (p : ℕ) [Fact p.Prime] (x y : ℚ) :
    padicNorm p (x + y) ≤ max (padicNorm p x) (padicNorm p y) := by
  rcases eq_or_ne x 0 with rfl | hx
  · simp
  rcases eq_or_ne y 0 with rfl | hy
  · simp
  rcases eq_or_ne (x + y) 0 with h | h
  · rw [h, padicNorm.zero]
    exact le_max_of_le_left (padicNorm.nonneg x)
  have hp : (1 : ℚ) ≤ p := by exact_mod_cast (Fact.out : p.Prime).one_lt.le
  have hv := padicValRat.min_le_padicValRat_add (p := p) h
  rw [padicNorm.eq_zpow_of_ne_zero h, padicNorm.eq_zpow_of_ne_zero hx,
    padicNorm.eq_zpow_of_ne_zero hy, le_max_iff]
  rcases min_le_iff.mp hv with h1 | h1
  · exact Or.inl (zpow_le_zpow_right₀ hp (neg_le_neg h1))
  · exact Or.inr (zpow_le_zpow_right₀ hp (neg_le_neg h1))
```
:::
