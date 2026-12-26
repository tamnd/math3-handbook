---
title: Linear congruences
---

A unit $a$ can be divided by, so $ax \equiv b \pmod n$ has the one solution $x \equiv a^{-1} b$. This section handles every $a$, units and zero divisors alike.

::: definition def:zn-linear-congruence (Linear congruence)
Let $n \geq 2$ and let $a$ and $b$ be integers. A **linear congruence** is a congruence $ax \equiv b \pmod n$ in the unknown $x$. Its solutions modulo $n$ are the classes $x$ of $\mathbb{Z}/n\mathbb{Z}$ with $ax = b$.
:::

::: lean def:zn-linear-congruence
:::

Look at $6x \equiv 4 \pmod{10}$. Multiplication by 6 sends $0, 1, \dots, 9$ to $0, 6, 2, 8, 4, 0, 6, 2, 8, 4$. The values are the even classes, each taken twice, and @fig:zn-linear shows the two arrows that end at 4. So the congruence has the two solutions 4 and 9, while $6x \equiv 5 \pmod{10}$ has none.

::: figure fig:zn-linear {fig=t1-zn-linear width=0.5}
The map $x \mapsto 6x$ on $\mathbb{Z}/10\mathbb{Z}$. Each arrow goes from $x$ on the outer ring to $6x$ on the inner ring. Only the five even classes are hit, each by two arrows. The blue arrows from 4 and 9 end at 4, the solutions of $6x \equiv 4 \pmod{10}$.
:::

::: theorem thm:zn-linear-congruence (Solving a linear congruence)
Let $n \geq 2$, and let $d = \gcd(a, n)$. The congruence $ax \equiv b \pmod n$ has a solution if and only if $d \mid b$. In that case it has exactly $d$ solutions modulo $n$. If $x_0$ is one of them, they are
$$ x_0, \quad x_0 + \frac{n}{d}, \quad x_0 + 2 \frac{n}{d}, \quad \dots, \quad x_0 + (d - 1) \frac{n}{d} . $$
:::

::: proof
If $ax - b = ny$ for integers $x$ and $y$, then $d$ divides $ax - ny = b$. Conversely, let $d \mid b$. By Bézout's identity (@thm:bezout) there are $u$ and $v$ with $au + nv = d$. Multiply by $b/d$: then $x_0 = u b/d$ satisfies $a x_0 \equiv b \pmod n$.

Now let $x$ be any integer. Then $ax \equiv b$ holds exactly when $a(x - x_0) \equiv 0 \pmod n$, that is, when $n \mid a(x - x_0)$. Divide by $d$: this says $\frac{n}{d} \mid \frac{a}{d}(x - x_0)$. Since $\gcd(a/d, n/d) = 1$, @lem:div-coprime-divides turns this into $\frac{n}{d} \mid x - x_0$. So the solutions are the numbers $x_0 + k n/d$. For $k = 0, 1, \dots, d - 1$ they are different modulo $n$, and every other $k$ gives one of these classes again.
:::

The proof is an algorithm. Divide $a$, $b$ and $n$ by $d$, solve the new congruence modulo $n/d$, which has a unit coefficient, and list the $d$ classes modulo $n$ above the solution. F1 proved the same fact for the equation $ax + ny = b$ (@prop:div-linear-solvable). The theorem is that fact read modulo $n$.

::: example ex:zn-linear-91 (A congruence with seven solutions)
Solve $91x \equiv 35 \pmod{133}$. Euclid's algorithm gives $133 = 91 + 42$, $91 = 2 \cdot 42 + 7$ and $42 = 6 \cdot 7$, so $d = 7$. Since $7 \mid 35$, there are seven solutions. Divide by 7: $13x \equiv 5 \pmod{19}$. The inverse of 13 modulo 19 is 3, since $39 = 2 \cdot 19 + 1$, so $x \equiv 15 \pmod{19}$. The solutions modulo 133 are 15, 34, 53, 72, 91, 110 and 129.
:::

## Systems with one modulus

Two linear congruences in two unknowns with the same modulus can be solved as in school, by elimination, but only multiplication by units is safe. For example, take
$$ x + 2y \equiv 5, \qquad 3x + 4y \equiv 1 \pmod{11} . $$
Subtract three times the first from the second: $-2y \equiv -14$, so $2y \equiv 14$ and $y \equiv 7$, since 2 is a unit. Then $x \equiv 5 - 14 = -9 \equiv 2$. Check: $3 \cdot 2 + 4 \cdot 7 = 34 = 3 \cdot 11 + 1$. A1 solves such systems over any field with Gaussian elimination. Over $\mathbb{Z}/n\mathbb{Z}$ with composite $n$, a pivot must be a unit, and that can fail.

::: pitfall pit:zn-divide-modulus (Divide the modulus too)
From $12x \equiv 18 \pmod{30}$ one may want to divide by 6 and write $2x \equiv 3 \pmod{30}$. That congruence has no solution, since $2x - 3$ is odd. The right step divides the modulus too: $2x \equiv 3 \pmod 5$, so $x \equiv 4 \pmod 5$. Modulo 30 this gives the six solutions 4, 9, 14, 19, 24 and 29, as @thm:zn-linear-congruence says for $d = 6$.
:::

::: check chk:zn-linear
1. How many solutions has $15x \equiv 25 \pmod{35}$? Find them.
2. For which $b$ does $8x \equiv b \pmod{12}$ have a solution?
3. Solve $x + y \equiv 3$, $x - y \equiv 1 \pmod 7$.
:::
