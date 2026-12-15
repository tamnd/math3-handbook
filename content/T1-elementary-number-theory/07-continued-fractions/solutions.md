---
title: Solutions
---

## Check yourself

::: answer chk:cfr-finite
1. $43/19 = [2; 3, 1, 4]$ and $19/43 = [0; 2, 3, 1, 4]$. Since $19/43 = 0 + 1/(43/19)$, the second expansion is the first one with a 0 put in front.
2. $[3; 4] = \frac{13}{4}$, so $[2; 3, 4] = 2 + \frac{4}{13} = \frac{30}{13}$ and $[1; 2, 3, 4] = 1 + \frac{13}{30} = \frac{43}{30}$.
3. $5/3 = [1; 1, 2] = [1; 1, 1, 1]$.
:::

::: answer chk:cfr-convergents
1. With $a_n = 2, 3, 1, 4$, the table gives $p_n = 2, 7, 9, 43$ and $q_n = 1, 3, 4, 19$. At $n = 3$, $p_3 q_2 - p_2 q_3 = 43 \cdot 4 - 9 \cdot 19 = 172 - 171 = 1 = (-1)^2$.
2. $x = 4$, $y = 9$ is a solution. As in @sec:cfr-convergents, all solutions are $x = 4 + 19t$, $y = 9 + 43t$ with $t \in \mathbb{Z}$.
3. For $n \geq 1$, $q_n = a_n q_{n-1} + q_{n-2} \geq q_{n-1}$, since $a_n \geq 1$ and $q_{n-2} \geq 0$. For $n \geq 2$, $q_{n-2} \geq 1$, so the inequality is strict.
:::

::: answer chk:cfr-infinite
1. $\sqrt 2 - 1 = [0; 2, 2, 2, \dots]$, and $1/\sqrt 2 = [0; 1, 2, 2, 2, \dots]$, since $1/x = [0; a_0, a_1, \dots]$ for $x > 1$.
2. $41/29 = p_4/q_4$, and $q_5 = 70$. So $1/(29 \cdot 99) < |\sqrt 2 - 41/29| < 1/(29 \cdot 70)$, that is, between $1/2871$ and $1/2030$. The true value is about $1/2378$.
3. The odd convergents $\frac32$ and $\frac{17}{12}$ are larger than $\sqrt 2$. The even ones, $1$ and $\frac75$, are smaller.
:::

::: answer chk:cfr-best
1. $\frac75 = p_2/q_2$ is a convergent with $n \geq 1$, so it is a best approximation. $\frac43$ is not: $|2\sqrt 2 - 3| \approx 0.172$ is smaller than $|3\sqrt 2 - 4| \approx 0.243$, with the smaller denominator 2.
2. $|\pi - 22/7| \approx 0.00126$ and $1/(2 \cdot 7^2) \approx 0.0102$. The criterion holds, and indeed $\frac{22}{7} = p_1/q_1$.
3. The convergents are $\frac11, \frac32, \frac75$, and the next denominator 12 exceeds 10. So $t = \lfloor (10 - 2)/5 \rfloor = 1$, and the intermediate fraction is $\frac{3 + 7}{2 + 5} = \frac{10}{7}$. Since $|\sqrt 2 - \frac75| \approx 0.01421$ and $|\sqrt 2 - \frac{10}{7}| \approx 0.01436$, the answer is $\frac75$.
:::

::: answer chk:cfr-periodic
1. $y = [\overline{2; 1}]$ satisfies $y = 2 + 1/(1 + 1/y) = 2 + y/(y + 1)$, so $y^2 - 2y - 2 = 0$ and $y = 1 + \sqrt 3$, with $P = Q = 1$ and $d = 3$.
2. The triples $(P_k, Q_k, a_k)$ are $(0, 1, 3)$, $(3, 5, 1)$, $(2, 2, 2)$, $(2, 5, 1)$, $(3, 1, 6)$, and then $(3, 5, 1)$ again. So $\sqrt{14} = [3; \overline{1, 2, 1, 6}]$.
3. No: its conjugate $(1 - \sqrt{13})/2 \approx -1.30$ is less than $-1$. So the expansion is not purely periodic. In fact $(1 + \sqrt{13})/2 = [2; \overline{3}]$, and $x_1 = (3 + \sqrt{13})/2$ is reduced.
:::

::: answer chk:cfr-famous
1. With $a_n = 2, 1, 2, 1, 1, 4$, the recurrence gives $p_n = 2, 3, 8, 11, 19, 87$ and $q_n = 1, 1, 3, 4, 7, 32$.
2. The expansion is infinite, so $e$ is irrational, and $A \neq 0$. A root of such an equation with $A \neq 0$ would be a quadratic irrational, with a periodic expansion by @thm:cfr-lagrange-periodic. A periodic expansion takes finitely many values, but the partial quotients $2k$ of $e$ are unbounded.
3. $\log_2 \frac43 + \log_2 \frac98 + \log_2 \frac{16}{15} = \log_2 \frac{4 \cdot 9 \cdot 16}{3 \cdot 8 \cdot 15} = \log_2 \frac{576}{360} = \log_2 \frac85$.
:::

## Exercises

::: solution exr:cfr-expand-rationals
$355/113 = [3; 7, 16]$, with the convergents $3, \frac{22}{7}, \frac{355}{113}$. Next, $89/55 = [1; 1, 1, 1, 1, 1, 1, 1, 2]$, with the convergents $1, 2, \frac32, \frac53, \frac85, \frac{13}{8}, \frac{21}{13}, \frac{34}{21}, \frac{89}{55}$, quotients of Fibonacci numbers. Last, $-17/5 = -4 + \frac35$, so $-17/5 = [-4; 1, 1, 2]$, with the convergents $-4, -3, -\frac72, -\frac{17}{5}$.
:::

::: solution exr:cfr-sqrt-small
For $\sqrt 3$ the triples $(P_k, Q_k, a_k)$ are $(0, 1, 1)$, $(1, 2, 1)$, $(1, 1, 2)$, so $\sqrt 3 = [1; \overline{1, 2}]$. The convergents are $\frac11, \frac21, \frac53, \frac74, \frac{19}{11}, \frac{26}{15}, \frac{71}{41}$, and $p^2 - 3q^2$ takes the values $-2, 1, -2, 1, -2, 1, -2$.

For $\sqrt 7$ the triples are $(0, 1, 2)$, $(2, 3, 1)$, $(1, 2, 1)$, $(1, 3, 1)$, $(2, 1, 4)$, so $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$. The convergents are $\frac21, \frac31, \frac52, \frac83, \frac{37}{14}, \frac{45}{17}, \frac{82}{31}, \frac{127}{48}$, and $p^2 - 7q^2$ takes the values $-3, 2, -3, 1, -3, 2, -3, 1$. In both cases the value 1 comes at the end of each period.
:::

::: solution exr:cfr-linear
$43/19 = [2; 3, 1, 4]$ has $p_2/q_2 = 9/4$, and $43 \cdot 4 - 19 \cdot 9 = 1$. Multiply by 5: $x = 20$, $y = 45$ solves $43x - 19y = 5$. As in @sec:cfr-convergents, Euclid's lemma gives all solutions $x = 20 + 19t$, $y = 45 + 43t$ with $t \in \mathbb{Z}$.

For $89/55$, the convergent before the last is $34/21$, and $89 \cdot 21 - 34 \cdot 55 = -1$. So $89 \cdot (-21) + 55 \cdot 34 = 1$, and all solutions are $x = -21 + 55t$, $y = 34 - 89t$ with $t \in \mathbb{Z}$.
:::

::: solution exr:cfr-value
Let $y = [\overline{2; 3}]$. Then $y = 2 + 1/(3 + 1/y) = 2 + y/(3y + 1)$, so $3y^2 - 6y - 2 = 0$ and $y = 1 + \sqrt{15}/3$, the positive root. Then
$$
[1; \overline{2, 3}] = 1 + \frac1y = 1 + \frac{3}{3 + \sqrt{15}} = 1 + \frac{3(\sqrt{15} - 3)}{6} = \frac{-1 + \sqrt{15}}{2} .
$$
As a check, $(\sqrt{15} - 1)/2 \approx 1.4365$, and the expansion starts $1, 2, 3, 2, 3$.
:::

::: solution exr:cfr-constant
The value $x = [a; a, a, \dots]$ satisfies $x = a + 1/x$, since the expansion of $x_1$ is that of $x$. So $x^2 - ax - 1 = 0$, and $x > 0$ gives $x = \bigl(a + \sqrt{a^2 + 4}\bigr)/2$. For $a = 1$ this is $\varphi = (1 + \sqrt 5)/2$, and for $a = 2$ it is $(2 + \sqrt 8)/2 = 1 + \sqrt 2$.
:::

::: solution exr:cfr-sqrt-families
Since $a^2 < a^2 + 1 < (a + 1)^2$, the integer part of $\sqrt{a^2 + 1}$ is $a$. Then $x_1 = 1/(\sqrt{a^2 + 1} - a) = \sqrt{a^2 + 1} + a$, with integer part $2a$, and $x_1 - 2a = \sqrt{a^2 + 1} - a = 1/x_1$. So $x_2 = x_1$, and $\sqrt{a^2 + 1} = [a; \overline{2a}]$.

Since $a^2 < a^2 + 2 < (a + 1)^2$ for $a \geq 1$, again $a_0 = a$. Now $x_1 = 1/(\sqrt{a^2 + 2} - a) = (\sqrt{a^2 + 2} + a)/2$. The numerator lies between $2a$ and $2a + 2$, so $a_1 = a$, and $x_1 - a = (\sqrt{a^2 + 2} - a)/2$. Then $x_2 = 2/(\sqrt{a^2 + 2} - a) = \sqrt{a^2 + 2} + a$, so $a_2 = 2a$ and $x_3 = 1/(\sqrt{a^2 + 2} - a) = x_1$. So $\sqrt{a^2 + 2} = [a; \overline{a, 2a}]$.

For $a \geq 2$, the same steps give $\sqrt{a^2 - 1} = [a - 1; \overline{1, 2a - 2}]$. Here $x_1 = (\sqrt{a^2 - 1} + a - 1)/(2a - 2)$ has integer part 1, and $x_2 = \sqrt{a^2 - 1} + a - 1$. For $a = 2$ this is $\sqrt 3 = [1; \overline{1, 2}]$.
:::

::: solution exr:cfr-between
Write $\delta = p_{n+1} q_n - p_n q_{n+1} = \pm 1$. The determinant is $\pm 1$, so there are integers $u$ and $v$ with $p = u p_n + v p_{n+1}$ and $q = u q_n + v q_{n+1}$. Then
$$
p q_n - p_n q = v \delta, \qquad p_{n+1} q - p q_{n+1} = u \delta .
$$
Since $p/q$ lies strictly between the two convergents, $p/q - p_n/q_n$ and $p_{n+1}/q_{n+1} - p/q$ both have the sign of $\delta$. So $u \geq 1$ and $v \geq 1$, and $q = u q_n + v q_{n+1} \geq q_n + q_{n+1} > q_{n+1}$. The least denominator belongs to $u = v = 1$, the fraction $(p_n + p_{n+1})/(q_n + q_{n+1})$.
:::

::: solution exr:cfr-reverse
For $n = 0$, $p_0/p_{-1} = a_0 = [a_0]$. For $n \geq 1$, the recurrence gives
$$
\frac{p_n}{p_{n-1}} = a_n + \frac{p_{n-2}}{p_{n-1}} = a_n + \frac{1}{p_{n-1}/p_{n-2}} ,
$$
and induction on $n$ gives the claim. Here $a_0 \geq 1$ makes all $p_n \geq 1$. The same argument works for $q_n/q_{n-1}$, starting from $q_1/q_0 = a_1$. For $67/29 = [2; 3, 4, 2]$, $p_3/p_2 = 67/30 = [2; 4, 3, 2]$ and $q_3/q_2 = 29/13 = [2; 4, 3]$.
:::

::: solution exr:cfr-periods
A loop over $d$ with `Sqrt` takes under a second. Among the non-squares $d \leq 10^5$, 11486 periods have odd length. The longest period has length 750, at $d = 95131$. For $d \leq 200$, the longest has length 22, at $d = 166$, as in @fig:cfr-sqrt-periods.
:::

::: solution exr:cfr-best-converse
Let $p/q$ be a best approximation. Since $q \geq 1 = q_0$ and $q_n \to \infty$, there is a largest $n$ with $q_n \leq q$, and then $q < q_{n+1}$. Suppose $p/q \neq p_n/q_n$. Then @thm:cfr-best-approximation gives $|qx - p| > |q_n x - p_n|$. But $q_n \leq q$, so this contradicts the definition of a best approximation. So $p/q = p_n/q_n$.

The convergent $p_0/q_0 = a_0$ is not always one. For $x = \varphi \approx 1.618$, $|1 \cdot x - 2| \approx 0.382$ is smaller than $|1 \cdot x - 1| \approx 0.618$. In general $a_0$ fails exactly when $a_1 = 1$.
:::

::: solution exr:cfr-two-consecutive
By @prop:cfr-alternating, $x$ lies strictly between the two convergents, so by @prop:cfr-determinant
$$
\left| x - \frac{p_n}{q_n} \right| + \left| x - \frac{p_{n+1}}{q_{n+1}} \right| = \left| \frac{p_{n+1}}{q_{n+1}} - \frac{p_n}{q_n} \right| = \frac{1}{q_n q_{n+1}} .
$$
Suppose both errors are at least $1/(2q^2)$ for their $q$. Then $1/(q_n q_{n+1}) \geq 1/(2q_n^2) + 1/(2q_{n+1}^2)$. But $1/(2q_n^2) + 1/(2q_{n+1}^2) \geq 1/(q_n q_{n+1})$, since the difference is $(1/q_n - 1/q_{n+1})^2/2$. So equality holds everywhere, and $|x - p_n/q_n| = 1/(2q_n^2)$. This makes $x$ rational, a contradiction.
:::

::: solution exr:cfr-gauss-measure
The fractional part $y$ of $1/x$ is at most $t$ exactly when $1/(k + t) \leq x < 1/k$ for some integer $k \geq 1$. These events exclude each other, so, with $G(s) = \log_2(1 + s)$,
$$
P(y \leq t) = \sum_{k \geq 1} \Bigl( G\bigl(\tfrac1k\bigr) - G\bigl(\tfrac{1}{k + t}\bigr) \Bigr) = \sum_{k \geq 1} \Bigl( \log_2 \frac{k + 1}{k} - \log_2 \frac{k + 1 + t}{k + t} \Bigr) .
$$
The sum over $k \leq K$ telescopes to $\log_2(K + 1) - \log_2 \frac{K + 1 + t}{1 + t}$, which tends to $\log_2(1 + t)$. Similarly, $\lfloor 1/x \rfloor = k$ exactly when $1/(k + 1) < x \leq 1/k$, with probability
$$
\log_2 \frac{k + 1}{k} - \log_2 \frac{k + 2}{k + 1} = \log_2 \frac{(k + 1)^2}{k(k + 2)} = \log_2 \Bigl( 1 + \frac{1}{k(k + 2)} \Bigr) .
$$
So if $x = [0; a_1, a_2, \dots]$ has this distribution, then so do all its complete quotients minus their integer parts, and each $a_n$ has the Gauss-Kuzmin law exactly. Kuzmin's theorem says that the distribution of $x_n - a_n$ tends to this one for every reasonable starting distribution, such as the uniform one.
:::

::: solution exr:cfr-hurwitz-proof
Suppose $|x - p_k/q_k| \geq 1/(\sqrt 5\, q_k^2)$ for $k = n$ and $k = n + 1$. As in @exr:cfr-two-consecutive,
$$
\frac{1}{q_n q_{n+1}} = \left| x - \frac{p_n}{q_n} \right| + \left| x - \frac{p_{n+1}}{q_{n+1}} \right| \geq \frac{1}{\sqrt 5} \left( \frac{1}{q_n^2} + \frac{1}{q_{n+1}^2} \right) .
$$
Multiplying by $\sqrt 5\, q_n q_{n+1}$ gives $\lambda + 1/\lambda \leq \sqrt 5$ for $\lambda = q_{n+1}/q_n$. So $\lambda^2 - \sqrt 5 \lambda + 1 \leq 0$, and $\lambda$ lies between the roots $1/\varphi$ and $\varphi$. Since $\lambda$ is rational, $\lambda < \varphi$.

If the bound failed for $k = n + 2$ too, the same argument would give $\mu = q_{n+2}/q_{n+1} < \varphi$. But $\mu = a_{n+2} + q_n/q_{n+1} \geq 1 + 1/\lambda > 1 + 1/\varphi = \varphi$. So one of each three consecutive convergents satisfies the bound, and there are infinitely many such fractions.
:::

::: solution exr:cfr-galois
Step 1. Let $x$ be reduced, with $a_0 = \lfloor x \rfloor \geq 1$. Then $x_1 = 1/(x - a_0) > 1$, and conjugating gives $x_1' = 1/(x' - a_0)$. Since $x' < 0$, $x' - a_0 < -1$, so $-1 < x_1' < 0$. So $x_1$ is reduced, and by induction so is each $x_k$.

Step 2. From $x' = a_0 + 1/x_1'$ we get $-1/x_1' = a_0 - x'$, which lies between $a_0$ and $a_0 + 1$, since $-1 < x' < 0$. So $a_0 = \lfloor -1/x_1' \rfloor$ and $x = a_0 + 1/x_1$ are fixed by $x_1$.

Step 3. By @thm:cfr-lagrange-periodic, $x_j = x_{j+l}$ for some $j \geq 0$ and $l \geq 1$. If $j \geq 1$, then $x_{j-1}$ and $x_{j-1+l}$ are reduced by step 1, and step 2 gives $x_{j-1} = x_{j-1+l}$. Going down, $x_0 = x_l$, so the expansion of $x$ is purely periodic.

Step 4. Let $x = [\overline{a_0; \dots, a_{k-1}}]$. Then $a_0 = a_k \geq 1$, so $x > 1$. Also $x = [a_0; \dots, a_{k-1}, x]$, so by @thm:cfr-recurrence $x$ is a root of $f(t) = q_{k-1} t^2 + (q_{k-2} - p_{k-1}) t - p_{k-2}$. The other root is $x'$. Now $f(0) = -p_{k-2} < 0$, and $f(-1) = (q_{k-1} - q_{k-2}) + (p_{k-1} - p_{k-2}) > 0$, since $a_0 \geq 1$. So $f$ has a root in $(-1, 0)$, and it is $x'$, since $x > 1$. So $x$ is reduced.

For the reversed period, the matrix product of @sec:cfr-convergents gives
$$
\begin{pmatrix} p_{k-1} & p_{k-2} \\ q_{k-1} & q_{k-2} \end{pmatrix} = \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix} \cdots \begin{pmatrix} a_{k-1} & 1 \\ 1 & 0 \end{pmatrix} .
$$
Each factor is symmetric, so the transpose is the product in reversed order. So $z = [\overline{a_{k-1}; \dots, a_0}]$ satisfies $z = (p_{k-1} z + q_{k-1})/(p_{k-2} z + q_{k-2})$, that is, $p_{k-2} z^2 + (q_{k-2} - p_{k-1}) z - q_{k-1} = 0$. Put $z = -1/t$ and multiply by $-t^2$: this gives $f(t) = 0$. The roots of $f$ are $x$ and $x'$, so $-1/z$ is $x$ or $x'$. Since $z > 1$, $-1/z$ lies in $(-1, 0)$, so $-1/z = x'$ and $z = -1/x'$.
:::

::: solution exr:cfr-niven
Expand $(a - bx)^n$: $f(x) = \frac{1}{n!} \sum_{j=n}^{2n} c_j x^j$ with integers $c_j$. So $f^{(j)}(0) = 0$ for $j < n$ and for $j > 2n$, and $f^{(j)}(0) = j!\, c_j/n!$ is an integer for $n \leq j \leq 2n$. Also $f(\pi - x) = f(x)$, since $a - b(a/b - x) = bx$. So $f^{(j)}(\pi) = (-1)^j f^{(j)}(0)$ is an integer too, and so are $F(0)$ and $F(\pi)$.

Since $f^{(2n+2)} = 0$, we have $F'' + F = f$. So
$$
\frac{d}{dx} \bigl( F'(x) \sin x - F(x) \cos x \bigr) = F''(x) \sin x + F(x) \sin x = f(x) \sin x ,
$$
and $\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$, an integer.

For $0 < x < \pi$, we have $x^n < \pi^n$ and $0 < a - bx < a$, so $0 < f(x) \sin x < \pi^n a^n/n!$. So the integral lies strictly between 0 and $\pi (\pi a)^n/n!$, which is less than 1 for large $n$. No integer lies strictly between 0 and 1, so $\pi$ is irrational.
:::
