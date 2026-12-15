---
title: "Roots of every order"
---

In S12, Chapter 7, you met the [[cube-root|cube root]]. Every real number $a$ has exactly one cube root $\sqrt[3]{a}$ (@thm:sqr-one-cube-root), also when $a$ is negative: $\sqrt[3]{-8} = -2$. The square root undoes the square, and the cube root undoes the cube. The fourth power, the fifth power and all higher powers have their roots too. Which number has the fourth power 81? Both 3 and $-3$ do. Which number has the fifth power $-32$? Only $-2$. The even powers behave like squares, and the odd powers behave like cubes. @fig:rtx-even-odd shows why.

::: figure fig:rtx-even-odd {fig=s18-rtx-even-odd width=1}
(a) The even powers $y = x^2$ and $y = x^4$. They are symmetric about the $y$-axis, and a line $y = c$ with $c > 0$ meets each of them twice. (b) The odd powers $y = x^3$ and $y = x^5$. They rise from left to right, and every horizontal line meets each of them once.
:::

## Powers keep the order

::: proposition prop:rtx-power-order (Powers keep the order)
Let $n \ge 1$ be a whole number.

1. If $0 \le a < b$, then $a^n < b^n$.
2. If $n$ is odd and $a < b$, then $a^n < b^n$ for all real numbers $a$ and $b$.
3. If $n$ is even, then $(-a)^n = a^n$ for every real $a$.
:::

::: proof
1. For $n = 1$ there is nothing to prove. Suppose that $a^k < b^k$ for some $k$. Multiply this inequality by $a \ge 0$, and multiply $a < b$ by $b^k > 0$. We get $a^{k+1} \le a b^k < b^{k+1}$. So the statement passes from $k$ to $k + 1$, and so it holds for every $n$.
2. If $0 \le a < b$, use part 1. If $a < b \le 0$, then $0 \le -b < -a$, so $(-b)^n < (-a)^n$ by part 1. For odd $n$ this says $-b^n < -a^n$, so $a^n < b^n$. If $a < 0 < b$, then $a^n < 0 < b^n$, since an odd power has the sign of its base.
3. $(-a)^n = (-1)^n a^n$, and $(-1)^n = 1$ for even $n$.
:::

Part 1 says that $x \mapsto x^n$ is an [[increasing-function|increasing function]] on the numbers $x \ge 0$. So two numbers that are 0 or positive never have the same $n$-th power. This one fact gives all the rules of the next section.

## The $n$-th root

::: definition def:rtx-nth-root ($n$-th root)
Let $n \ge 2$ be a whole number.

1. For $a \ge 0$, the **n-th root** of $a$ is the number that is 0 or positive and whose $n$-th power is $a$.
2. For odd $n$ and every real $a$, the $n$-th root of $a$ is the real number whose $n$-th power is $a$.

We write it $\sqrt[n]{a}$. The number $n$ is the **index of the root**, and an expression with a root sign, such as $\sqrt[4]{5}$ or $2\sqrt[3]{x}$, is a **radical**.
:::

For $n = 2$ we write $\sqrt{a}$ and not $\sqrt[2]{a}$: this is the square root of S15. For $n = 3$ we get the cube root of S12. By @prop:rtx-power-order the number of the definition is unique. As for square roots, its existence comes from the real number line. For even $n$ and $a < 0$, the root $\sqrt[n]{a}$ has no meaning, because an even power is never negative.

For odd $n$, the number $-\sqrt[n]{a}$ has the $n$-th power $-a$, so $\sqrt[n]{-a} = -\sqrt[n]{a}$. So $\sqrt[4]{81} = 3$, $\sqrt[5]{-32} = -2$, $\sqrt[6]{1\,000\,000} = 10$ and $\sqrt[4]{\frac{1}{16}} = \frac{1}{2}$. The expression $\sqrt[4]{-16}$ has no meaning.

## The equation $x^n = c$

::: proposition prop:rtx-equation (The solutions of $x^n = c$)
Let $n \ge 2$ be a whole number and $c$ a real number.

1. If $n$ is odd, the equation $x^n = c$ has exactly one solution, $x = \sqrt[n]{c}$.
2. If $n$ is even and $c > 0$, it has exactly two solutions, $x = \sqrt[n]{c}$ and $x = -\sqrt[n]{c}$.
3. If $n$ is even and $c = 0$, its only solution is $x = 0$. If $n$ is even and $c < 0$, it has no solution.
:::

::: proof
1. The number $\sqrt[n]{c}$ is a solution by its definition. By part 2 of @prop:rtx-power-order, two different numbers have different odd powers. So there is no other solution.
2. Let $r = \sqrt[n]{c} > 0$. Then $r^n = c$, and $(-r)^n = r^n = c$ by part 3 of @prop:rtx-power-order. If $x$ is any solution, then $|x|^n = x^n = c$, and $|x| \ge 0$. By part 1, $|x| = r$. So $x = r$ or $x = -r$.
3. If $x \ne 0$, then $x^n = |x|^n > 0$ for even $n$. So $x^n = 0$ only for $x = 0$, and $x^n = c < 0$ never.
:::

This is @prop:surd-square-equation of S15 for all even $n$. @fig:rtx-count shows the three cases for even $n$.

::: figure fig:rtx-count {fig=s18-rtx-count width=0.75}
The graph of $y = x^4$ with the lines $y = 2$, $y = 0$ and $y = -1$. They meet the graph in two points, one point and no point. So $x^4 = 2$ has the two solutions $\pm\sqrt[4]{2}$, $x^4 = 0$ has one, and $x^4 = -1$ has none.
:::

::: example ex:rtx-nth-equations
Solve (a) $x^4 = 81$, (b) $x^5 + 32 = 0$, (c) $x^6 = -64$ and (d) $3x^4 = 48$.

(a) The index 4 is even and $81 > 0$, so $x = 3$ or $x = -3$.

(b) $x^5 = -32$, and 5 is odd, so $x = \sqrt[5]{-32} = -2$.

(c) The index 6 is even and $-64 < 0$. There is no solution.

(d) $x^4 = 16$, so $x = 2$ or $x = -2$.
:::

## The root of a power

In S15 you proved that $\sqrt{a^2} = |a|$. The same holds for every even index, and an odd index needs no absolute value.

::: proposition prop:rtx-root-of-power (The root of a power)
Let $n \ge 2$ be a whole number and $a$ a real number. If $n$ is even, then $\sqrt[n]{a^n} = |a|$. If $n$ is odd, then $\sqrt[n]{a^n} = a$.
:::

::: proof
For even $n$, the number $|a|$ is 0 or positive, and $|a|^n = a^n$ by part 3 of @prop:rtx-power-order. So $|a|$ is the $n$-th root of $a^n$. For odd $n$, the number $a$ has the $n$-th power $a^n$, and the odd root is unique.
:::

So $\sqrt[4]{(-3)^4} = 3$, not $-3$, while $\sqrt[3]{(-3)^3} = -3$.

::: check chk:rtx-nth-roots
1. Compute $\sqrt[4]{625}$, $\sqrt[5]{-1}$, $\sqrt[3]{-\frac{64}{27}}$ and $\sqrt[6]{0.000001}$.
2. Which of these have a meaning: $\sqrt[4]{-1}$, $\sqrt[7]{-1}$, $\sqrt[8]{0}$?
3. Solve $x^4 = 625$, $x^3 = -0.008$ and $x^8 + 1 = 0$.
4. Simplify $\sqrt[6]{x^6}$ and $\sqrt[5]{x^5}$ for every real $x$.
:::
