---
title: The exponent 3
---

For the exponent $3$ we can prove the whole theorem, with both cases. The proof is an infinite descent in the ring $\mathbb{Z}[\omega]$ with $\omega = \zeta_3$ and $\lambda = 1 - \omega$. It is also a model for the second case of other exponents.

## The ring and its cubes

The ring $\mathbb{Z}[\omega]$ has unique factorization (@prop:cyfd-euclidean), and its units are $\pm1, \pm\omega, \pm\omega^2$. By @lem:cyfd-lambda the element $\lambda$ is a prime with residue field $\mathbb{F}_3$, and $\lambda^2$ is a unit times $3$. For $x \neq 0$ let $v(x)$ be the exponent of $\lambda$ in $x$. So $v(3) = 2$ and $v(9) = 4$, and $v(n)$ is even for every integer $n \neq 0$.

::: lemma lem:cyfd-cubes (Cubes modulo 9)
If $\lambda \nmid x$ in $\mathbb{Z}[\omega]$, then $x^3 \equiv 1$ or $x^3 \equiv -1 \pmod 9$.
:::

::: proof
The residue field has the classes $0, 1, -1$, so $x \equiv \pm1 \pmod\lambda$. We can replace $x$ by $-x$, so let $x = 1 + \lambda t$. Then $x - \omega = \lambda(t + 1)$, and $x - \omega^2 = \lambda t + (1 - \omega)(1 + \omega) = \lambda(t - \omega^2)$, because $1 + \omega = -\omega^2$. So
$$ x^3 - 1 = (x - 1)(x - \omega)(x - \omega^2) = \lambda^3 \, t(t + 1)(t - \omega^2) . $$
Modulo $\lambda$ the last three factors are $t$, $t + 1$ and $t - 1$, and one of them is $0$. So $\lambda^4$ divides $x^3 - 1$.
:::

::: lean lem:cyfd-cubes
:::

::: lemma lem:cyfd-unit-three (Units modulo 3)
If a unit $u$ of $\mathbb{Z}[\omega]$ is congruent to $1$ or $-1$ modulo $3$, then $u = 1$ or $u = -1$.
:::

::: proof
We have $\omega - 1 = -\lambda$ and $\omega^2 - 1 = -\lambda(1 + \omega)$, and both have $v = 1$. The numbers $\omega + 1 = -\omega^2$ and $\omega^2 + 1 = -\omega$ are units. None of them is divisible by $3$. The same is true for $-\omega$ and $-\omega^2$.
:::

::: lean lem:cyfd-unit-three
:::

## The theorem

The descent changes the equation. Even if we begin with $x^3 + y^3 = z^3$, the next equation has a unit on the right. So we prove the theorem for all units together. @fig:cyfd-descent shows the step that the proof repeats.

::: theorem thm:cyfd-three (The exponent 3) {lean="none: this library has the statement only for integers, not for the Eisenstein integers"}
Let $u$ be a unit of $\mathbb{Z}[\omega]$. Then the equation $x^3 + y^3 = uz^3$ has no solution in $\mathbb{Z}[\omega]$ with $xyz \neq 0$. In particular, there are no integers $x, y, z$ with $x^3 + y^3 = z^3$ and $xyz \neq 0$.
:::

::: proof
Suppose that there is a solution with $xyz \neq 0$. If a prime element divides two of the numbers $x, y, z$, then its cube divides the third term, and it divides the third number. We divide $x$, $y$, $z$ by it. After finitely many steps the three numbers are pairwise coprime. So $\lambda$ divides at most one of them, and there are three cases.

*Case A: $\lambda \nmid xyz$.* By @lem:cyfd-cubes the equation modulo $9$ is $\pm1 \pm 1 \equiv \pm u$. The left side is $0$ or $\pm2$. If it is $0$, then $9$ divides a unit, which is false. If it is $\pm2$, then $9$ divides $2 - u$ or $2 + u$. These numbers are not $0$, and their norm is at most $(2 + 1)^2 = 9$. But $\operatorname{N}(9) = 81$. So case A is impossible.

*Case B: $\lambda \mid z$.* We show that there is another solution $x_1^3 + y_1^3 = u_1z_1^3$ of the same kind, with pairwise coprime numbers, $\lambda \nmid x_1y_1$, and $v(z_1) = v(z) - 1$. Also $\lambda \mid z_1$. Then we can repeat the step for ever, which is impossible, because the positive integers $v(z), v(z_1), \dots$ cannot decrease for ever.

Modulo $9$ the left side $x^3 + y^3$ is $0$ or $\pm2$. It is divisible by $\lambda$, and $2$ is not. So $x^3 + y^3 \equiv 0 \pmod 9$, and $3v(z) \geq 4$. So $v(z) \geq 2$. Now we factor:
$$ (x + y)(x + \omega y)(x + \omega^2 y) = uz^3 . $$
The difference of two of the three factors is a unit times $\lambda y$, so it has $v = 1$. The exponents $v$ of the three factors have the sum $3v(z) \geq 6$. So one factor is divisible by $\lambda^2$, and then the other two have $v = 1$ exactly. If we replace $y$ by $\omega y$ or $\omega^2 y$, then $y^3$ does not change. So we can suppose that $\lambda^2$ divides $x + y$, and then $v(x + y) = 3v(z) - 2$.

A prime that is not an associate of $\lambda$ and that divides two of the factors divides $\lambda y$ and $\lambda x$, as in @lem:cyfd-coprime. So it divides $x$ and $y$, which is false. Hence the three numbers
$$ \frac{x + y}{\lambda} , \quad \frac{x + \omega y}{\lambda} , \quad \frac{x + \omega^2 y}{\lambda} $$
are pairwise coprime, and their product is $u(z/\lambda)^3$. By unique factorization each of them is a unit times a cube. We write
$$ x + y = \varepsilon_1\lambda a^3 , \quad x + \omega y = \varepsilon_2\lambda b^3 , \quad x + \omega^2 y = \varepsilon_3\lambda c^3 . $$ {#eq:cyfd-three-factors}
Here $a, b, c$ are pairwise coprime, $\lambda \nmid bc$, and $3v(a) = 3v(z) - 3$, so $v(a) = v(z) - 1 \geq 1$. Since $1 + \omega + \omega^2 = 0$, we have
$$ (x + y) + \omega(x + \omega y) + \omega^2(x + \omega^2 y) = 0 . $$
We insert @eq:cyfd-three-factors and divide by $\varepsilon_2\omega\lambda$. This gives units $\varepsilon$ and $u_1$ with
$$ b^3 + \varepsilon c^3 = u_1 a^3 . $$ {#eq:cyfd-descent}
The right side is divisible by $\lambda^3$, so by $3$. By @lem:cyfd-cubes $\pm1 \pm \varepsilon \equiv 0 \pmod 3$. So $\varepsilon = \pm1$ by @lem:cyfd-unit-three, and $\varepsilon = \varepsilon^3$. The new solution is $x_1 = b$, $y_1 = \varepsilon c$, $z_1 = a$.

*Case C: $\lambda \mid x$ or $\lambda \mid y$.* The equation is symmetric in $x$ and $y$, so let $\lambda \mid x$. Then $\lambda \nmid yz$, and $uz^3 = x^3 + y^3 \equiv y^3 \pmod{\lambda^3}$. By @lem:cyfd-cubes $\pm u \equiv \pm 1 \pmod 3$, so $u = \pm1$ and $u = u^3$. Hence $(uz)^3 + (-y)^3 = x^3$. This is a solution of the kind of case B, with the unit $1$. So case C is also impossible.
:::

::: figure fig:cyfd-descent {fig=t2-cyfd-descent width=0.95}
One step of the descent. The three factors have the exponents $3v(z) - 2$, $1$ and $1$ of $\lambda$. The cube roots $b$, $c$ and $a$ of the parts are a new solution, in which the exponent of $\lambda$ is smaller by $1$.
:::

The step uses unique factorization two times, once for the greatest common divisors and once for the cubes. It also uses that we know all units.

::: example ex:cyfd-three-sharp (Near misses)
- The equation $1^3 + 2^3 = 9$ has $v(9) = 4$. So $x^3 + y^3$ can be divisible by $\lambda^4$, but $4$ is not a multiple of $3$. The numbers $1 + 2 = 3$, $1 + 2\omega$ and $1 + 2\omega^2$ have the exponents $2$, $1$, $1$, as in the proof.
- For an integer $u$ that is not a unit there can be solutions. For example $1^3 + 1^3 = 2 \cdot 1^3$, and $17^3 + 37^3 = 6 \cdot 21^3$.
- With $xyz = 0$ there are solutions such as $x = -y$, $z = 0$. In $\mathbb{Z}[\omega]$ there is also $1^3 + (-\omega)^3 = 0$.
:::

The theorem says that the curve $x^3 + y^3 = 1$ has only the rational points $(1, 0)$ and $(0, 1)$. Section 9 counts the points of the same curve over finite fields, and there it has many.

::: check chk:cyfd-exponent-three
1. Compute $v(x + y)$, $v(x + \omega y)$ and $v(x + \omega^2 y)$ for $x = 1$, $y = 8$.
2. Why must the theorem allow a unit $u$, if we only want the equation $x^3 + y^3 = z^3$?
3. Show that $x^3 + y^3 = 3z^3$ has no solution in $\mathbb{Z}[\omega]$ with $\lambda \nmid xyz$.
:::
