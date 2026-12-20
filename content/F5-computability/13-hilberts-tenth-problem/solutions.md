---
title: Solutions
---

## Check yourself

::: answer chk:mrdp-problem
1. $a = 2x$ and $a = 3x + 1$.
2. $a \ne b$ exactly when $(a - b)^2 = x + 1$ for some $x$.
3. With $x_1$ in place of $x_1 + 2$, the value $x_1 = 1$ would give $a = x_2 + 2$, every number from $2$ on, primes included.
:::

::: answer chk:mrdp-goal
1. No. $K$ is c.e., so Diophantine by @thm:mrdp-mrdp, but $\overline{K}$ is not c.e. (@prop:cenum-k-ce), so it is not Diophantine by @thm:mrdp-ce.
2. Without it, the positive values of $1 - p^2$ are only $1$. The factor $a$ makes the value equal to $a$ where $p(a, x) = 0$.
3. A method over $\mathbb{Z}$ would give one over $\mathbb{N}$ by the four squares substitution of @sec:mrdp-problem, and there is none over $\mathbb{N}$.
:::

::: answer chk:mrdp-pell
1. $x_3(3) = 99$ and $y_3(3) = 35$, and $99^2 - 8 \cdot 35^2 = 9801 - 9800 = 1$.
2. By part 1 with $a - 1 = 4$, $y_{10}(5) \equiv 10 \equiv 2 \pmod 4$.
3. For $i = 0$ it fails: with $a = 2$ and $n = 1$, $x_0 \equiv x_2 \pmod{x_1}$, and $2$ is neither $0$ nor $4$.
:::

::: answer chk:mrdp-exponential
1. Equation (7), with $t \equiv j \pmod{4y}$ from $b \equiv 1 \pmod{4y}$ in (5). Equation (6), with $s \equiv x_j \pmod u$ from $b \equiv a \pmod u$ in (5).
2. Yes: $5 = 101_2$ and $13 = 1101_2$. Indeed $\binom{13}{5} = 1287$ is odd.
3. The digits $\binom{n}{i}$ must be smaller than the base, or carries mix them, and they can be up to $2^n$.
:::

::: answer chk:mrdp-bounded
1. Every prime $p \le Q$ divides $Q! = t$, and no prime divides both $t$ and $1 + kt$.
2. $288 = 15 \cdot 19 + 3$.
3. It needs one $Q$ that exceeds $u$ and bounds $|P|$ at all the witnesses, so that the remainders modulo each $p > Q$ are witnesses $x_i \le u$. Without $u$ there is no such $Q$. @cor:mrdp-bounded then drops the bound by making $u$ an unknown.
:::

::: answer chk:mrdp-theorem
1. The case $\forall z < t \, \psi$, through @cor:mrdp-bounded.
2. $L_1$ has the digits $1, 0, 0, 1, 0, 0, 1, 0$ and $M_1$ has $1, 0, 0, 1, 0, 0, 0, 0$.
3. A register that no instruction changes holds $0$ for the whole run, so $\mathrm{dec}(z, n + 1)$ always jumps to $n + 1$.
:::

## Exercises

::: solution exr:mrdp-odd-composites
$a = (2x + 3)(2y + 3)$: both factors are odd and at least $3$, and every odd composite has such a factorization.
:::

::: solution exr:mrdp-order
$x \le y$ is $\exists w \, (x + w = y)$. Then $z = \max(x, y)$ is $(z = x \wedge y \le x) \vee (z = y \wedge x \le y)$, and $\min$ is the same with $\le$ reversed. Use @prop:mrdp-closure.
:::

::: solution exr:mrdp-descent
The step is $(x, y) \mapsto (2x - 3y, 2y - x)$. It gives $(26, 15)$, $(7, 4)$, $(2, 1)$, $(1, 0)$, four steps, so $(97, 56) = (x_4(2), y_4(2))$.
:::

::: solution exr:mrdp-coprime
For $a, b \ge 1$, $\gcd(a, b) = 1$ exactly when $a x = b y + 1$ for some $x, y \in \mathbb{N}$. If $\gcd(a, b) = 1$, take $x \ge 1$ with $a x \equiv 1 \pmod b$. Conversely a common divisor divides $1$. Since $\gcd(a, 0) = a$, the set is $\{ (a, b) : \exists x \, \exists y \, a x = b y + 1 \} \cup \{ (0, 1) \}$, and the equation covers $(1, 0)$.
:::

::: solution exr:mrdp-not-divides
$x \nmid y$ exactly when $x = 0$ and $y \ge 1$, or $y = q x + r$ with $1 \le r < x$. Both parts are Diophantine, with $r = s + 1$ and $r + w + 1 = x$, and so is their union.
:::

::: solution exr:mrdp-double
With $m = n$, $x_{2n} = x_n^2 + d y_n^2 = 2 x_n^2 - 1$, by $d y_n^2 = x_n^2 - 1$, and $y_{2n} = 2 x_n y_n$. So $x_6(2) = 2 \cdot 676 - 1 = 1351$ and $y_6(2) = 2 \cdot 26 \cdot 15 = 780$.
:::

::: solution exr:mrdp-mod-a
Induction on $n$ with $x_{n + 1} = 2a x_n - x_{n - 1}$. Modulo $a - 1$, $2a \equiv 2$ and $x_0 = 1$, $x_1 = a \equiv 1$, and $2 - 1 = 1$. Modulo $a + 1$, $2a \equiv -2$ and $x_1 = a \equiv -1$, and $-2 (-1)^n - (-1)^{n - 1} = (-1)^{n + 1}$.
:::

::: solution exr:mrdp-power-two
$a$ is not a power of $2$ exactly when $a = 0$ or $a$ has an odd factor at least $3$. So the set is $\{ 0 \} \cup \{ (2x + 3)(y + 1) : x, y \in \mathbb{N} \}$, a union of two Diophantine sets. The powers of $2$ are $\{ a : \exists k \, a = 2^k \}$, Diophantine by @thm:mrdp-exponential and @prop:mrdp-closure.
:::

::: solution exr:mrdp-primes-bounded
$p$ is prime exactly when $p \ge 2$ and $\forall k \le p \, (k \le 1 \vee k = p \vee k \nmid p)$. The relation in brackets is Diophantine by @exr:mrdp-not-divides and @prop:mrdp-closure, so @cor:mrdp-bounded with $y = p$ makes the whole relation Diophantine.
:::

::: solution exr:mrdp-register-small
The run is $(1; 0, 3)$, $(2; 0, 2)$, so $s = 1$. We need $B/2 > 2$ and $B/2 > 3 + 1$, so $K = 4$ and $B = 16$. Then $I = 17$, $R_1 = 3 + 2 \cdot 16 = 35$, $Z_1 = 17$, $L_1 = 1$, $L_2 = 16$, $M_1 = 1$ and $X_1 = 16$. Condition (9) for $R_1$ reads $35 + 16 = 51 \equiv 3 + 16 \cdot 35 = 563 \pmod{256}$, which holds. `TestRegisterSmall` checks these numbers.
:::

::: solution exr:mrdp-pell-units
If $y \ge 1$, then $x^2 = 1 + d y^2 \ge a^2$, so $x + y \sqrt{d} \ge \varepsilon$. Let $\alpha = x + y \sqrt{d} \ge 1$, and choose $n$ with $\varepsilon^n \le \alpha < \varepsilon^{n + 1}$. Then $\beta = \alpha (a - \sqrt{d})^n = r + s \sqrt{d}$ with integers $r, s$, $r^2 - d s^2 = 1$ and $1 \le \beta < \varepsilon$. Its inverse $r - s \sqrt{d}$ lies in $(0, 1]$, so $r > 0$ and $s \ge 0$. By the first part $(r, s) = (1, 0)$, so $\alpha = \varepsilon^n$.
:::

::: solution exr:mrdp-gcd-y
If $m = 0$ or $n = 0$ the claim is clear, as $y_0 = 0$. Let $g = \gcd(m, n)$. By part 4 of @prop:mrdp-congruences, $y_g$ divides $y_m$ and $y_n$. Conversely write $u m = v n + g$ with $u, v \in \mathbb{N}$. Then $y_{um} = x_g y_{vn} + x_{vn} y_g$. A common divisor $c$ of $y_m$ and $y_n$ divides $y_{um}$ and $y_{vn}$, hence $x_{vn} y_g$. As $\gcd(x_{vn}, y_{vn}) = 1$, $c \mid y_g$.
:::

::: solution exr:mrdp-infinitely-many
Given $p(x_1, \dots, x_k)$, view it as a polynomial in $x_1, \dots, x_k, z$ in which $z$ does not occur. It has infinitely many zeros in $\mathbb{N}^{k + 1}$ exactly when $p$ has one zero in $\mathbb{N}^k$. So an algorithm for the new question would solve Hilbert's problem, against @thm:mrdp-tenth.
:::

::: solution exr:mrdp-positive
$p(x_1, \dots, x_k) = 0$ has a solution in $\mathbb{N}$ exactly when $p(x_1 - 1, \dots, x_k - 1) = 0$ has one in positive integers. An algorithm for positive integers would solve the problem over $\mathbb{N}$, against @thm:mrdp-tenth.
:::

::: solution exr:mrdp-matiyasevich1970
The identity holds at $n = 0$, and the value at $n + 1$ is $F_{n + 2} F_n - F_{n + 1}^2$, which equals minus the value at $n$. For the solutions use induction on $y$. If $y \le 1$, they are $(0, 1)$ and $(1, 1)$. If $y \ge 2$, then $1 \le x < y$, and $y > 2x$ would give $y(y - x) - x^2 > x^2 \ge 1$. So $(y - x, x)$ is a solution with $y - x \le x < y$, equal to $(F_n, F_{n + 1})$, and $(x, y) = (F_{n + 1}, F_{n + 2})$.

With $Q = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, $Q^n = F_n Q + F_{n - 1} \mathrm{Id}$, so $Q^{nl} \equiv F_{n - 1}^l \mathrm{Id} + l F_{n - 1}^{l - 1} F_n Q \pmod{F_n^2}$ and $F_{nl} \equiv l F_{n - 1}^{l - 1} F_n$. As in part 4 of @prop:mrdp-congruences, $F_n \mid F_m$ gives $m = nl$ for $n \ge 3$. Write $m = qn + r$ with $0 \le r < n$. If $q \ge 1$, the addition formula $F_{i + j} = F_i F_{j + 1} + F_{i - 1} F_j$ gives $F_m = F_{qn} F_{r + 1} + F_{qn - 1} F_r$. Here $F_n \mid F_{qn}$, and $\gcd(F_{qn}, F_{qn - 1}) = 1$ by the identity, so $F_n \mid F_r$. This holds for $q = 0$ too, and $F_r < F_n$ forces $r = 0$. Then $F_n^2 \mid F_m$ gives $F_n \mid l F_{n - 1}^{l - 1}$, so $F_n \mid l$.
:::

::: solution exr:mrdp-davis1973
If $p = rs$ with $1 < r < p$, then $r \mid (p - 1)!$. If $p$ is prime, no factor of $(p - 1)!$ is divisible by $p$. So $p$ is prime exactly when $p \ge 2$, $m = (p - 1)!$ and $\gcd(m, p) = 1$, which is Diophantine by @prop:mrdp-binomial and @exr:mrdp-coprime. The twin primes are the $p$ with $p$ and $p + 2$ prime, a conjunction. Whether this set is infinite is a statement $\forall n \, \exists p > n$, not a question of solvability, and by @exr:mrdp-infinitely-many no general method decides such questions.
:::

::: solution exr:mrdp-compute
1. `CheckPell` finds no failure. It checks the equation, the bounds, the addition formulas and parts 1, 3 and 4 of @prop:mrdp-congruences for every index up to $50$, and part 5 and @prop:mrdp-step-down modulo $x_m$ for $m \le 12$.
2. `Check` passes for every even input, and $s = 3x/2 + 1$: each two decrements take three steps, and the last test of line 1 takes one.
3. Condition (9) for $R_1$ fails, since the digits no longer follow the run.
:::

::: solution exr:mrdp-lean
```lean
import Mathlib.NumberTheory.PellMatiyasevic

example : (26 : ℤ) ^ 2 - 3 * 15 ^ 2 = 1 := by norm_num

example (n : ℕ) :
    Pell.xn (by norm_num : 1 < 2) n * Pell.xn (by norm_num : 1 < 2) n
      - 3 * Pell.yn (by norm_num : 1 < 2) n * Pell.yn (by norm_num : 1 < 2) n = 1 :=
  Pell.pell_eq (by norm_num : 1 < 2) n
```

In Mathlib, `Pell.pell_eq` states $x_n^2 - (a \cdot a - 1) y_n^2 = 1$ in $\mathbb{N}$, and for $a = 2$ the factor $2 \cdot 2 - 1$ reduces to $3$ by computation. This is the identity of @def:mrdp-pell-sequence, and $(26, 15)$ is the pair with $n = 3$.
:::
