---
title: "Tychonoff's example"
---

## A rod that warms up with no cause

A rod has the temperature $0$ everywhere at the time $0$, and it has no source. We now write down a solution of the heat equation for this rod that is not $0$ at later times. Andrey Tychonoff found it in 1935, and it is known as **Tychonoff's example** [@tychonoff1935b]. It does not contradict @thm:pht-growth, since it grows too fast as $|x| \to \infty$.

The idea is to exchange the roles of $x$ and $t$. Prescribe the temperature at the point $x = 0$ for all times, say $\varphi(t)$, with $u_x(0, t) = 0$. Look for a power series $u(x, t) = \sum_k c_k(t) x^k$. The equation $u_{xx} = u_t$ gives $(k + 2)(k + 1) c_{k+2} = c_k'$, and with $c_0 = \varphi$, $c_1 = 0$ we get
$$ u(x, t) = \sum_{k=0}^\infty \frac{\varphi^{(k)}(t)}{(2k)!} \, x^{2k} . $$ {#eq:pht-tychonoff}
We want a function $\varphi$ that is $0$ for $t \le 0$ and not $0$ later. No function with a convergent Taylor series at $0$ can do this. But the smooth function
$$ \varphi(t) = e^{-1/t^2} \ \text{ for } t > 0 , \qquad \varphi(t) = 0 \ \text{ for } t \le 0 $$ {#eq:pht-flat}
does. All its derivatives at $0$ are $0$ (@ex:tay-flat). The question is whether the series converges, because the derivatives of this function are large. The derivative of the order $k$ is of the size $k!$ times a power of $\frac1t$, and the factor $(2k)!$ is just enough.

::: lemma lem:pht-flat-derivatives (The derivatives of the flat function)
For all $k \ge 0$ and $t > 0$,
$$ |\varphi^{(k)}(t)| \le k! \Big( \frac8t \Big)^k e^{-1/(2t^2)} \le k! \, 8^k \Big( \frac ke \Big)^{k/2} , $$ {#eq:pht-flat-bound}
where the last factor is $1$ for $k = 0$.
:::

::: proof
Fix $t > 0$. The function $z \mapsto e^{-1/z^2}$ is holomorphic for $z \ne 0$, and for real $z > 0$ it is $\varphi$. We use Cauchy's estimate on the circle $|z - t| = \frac t8$. On this circle $z = t(1 + w)$ with $|w| = \frac18$, and
$$ \Big| \frac{1}{(1 + w)^2} - 1 \Big| = \frac{|2w + w^2|}{|1 + w|^2} \le \frac{\frac28 + \frac1{64}}{(\frac78)^2} = \frac{17}{49} < \frac12 . $$
So the real part of $\frac{1}{(1+w)^2}$ is at least $\frac12$, and the real part of $\frac{1}{z^2}$ is at least $\frac{1}{2t^2}$. Hence $|e^{-1/z^2}| \le e^{-1/(2t^2)}$ on the circle. By @thm:cif-estimates with the radius $\frac t8$ we get the first inequality.

For the second one put $s = \frac1t$. The function $s^k e^{-s^2/2}$ on $s > 0$ has its maximum where $ks^{k-1} = s^{k+1}$, so at $s = \sqrt k$. The value there is $k^{k/2} e^{-k/2}$.
:::

::: theorem thm:pht-tychonoff (Tychonoff's example)
Let $\varphi$ be the function @eq:pht-flat. The series @eq:pht-tychonoff converges for all $(x, t) \in \mathbb{R}^2$, and its sum $u$ has the following properties.

1. $u$ has continuous partial derivatives of all orders on $\mathbb{R}^2$, and $u_t = u_{xx}$.
2. $u(x, t) = 0$ for all $x$ and all $t \le 0$. But $u(0, t) = e^{-1/t^2} > 0$ for $t > 0$.
3. $|u(x, t)| \le \exp\big( \frac{8x^2}{t} - \frac{1}{2t^2} \big) \le e^{32x^4}$ for all $x$ and all $t > 0$.
4. On $\mathbb{R} \times [0, T]$, for any $T > 0$, there are no constants $A, a$ with $|u(x, t)| \le A e^{a|x|^2}$.
:::

::: proof
The plan. Step 1 shows that the series, and each series that comes from it by differentiation, converges uniformly on every strip $|x| \le R$. This gives part 1, also at the points with $t = 0$. The other parts follow from the formula and the lemma.

Step 1. Let $m_k = k! \, 8^k (\frac ke)^{k/2}$ be the bound in @eq:pht-flat-bound. It holds for all real $t$, since $\varphi^{(k)}(t) = 0$ for $t \le 0$. Differentiate one term $i$ times in $t$ and $j$ times in $x$. The result is $0$ if $2k < j$, and otherwise, for $|x| \le R$,
$$ \Big| \varphi^{(k+i)}(t) \, \frac{x^{2k - j}}{(2k - j)!} \Big| \le m_{k+i} \, \frac{R^{2k - j}}{(2k - j)!} . $$
The right side does not depend on $(x, t)$. We show with the ratio test that its sum over $k$ converges. With $l = k + i \ge 1$,
$$ \frac{m_{l+1}}{m_l} = 8(l + 1) \, \sqrt{\frac{l + 1}{e}} \, \Big( 1 + \frac1l \Big)^{l/2} \le 8(l + 1)^{3/2} , $$
since $(1 + \frac1l)^l \le e$. So the ratio of two neighboring bounds is at most
$$ \frac{8(k + i + 1)^{3/2} R^2}{(2k - j + 1)(2k - j + 2)} , $$
and this tends to $0$ as $k \to \infty$. The denominator has the order $k^2$ and wins against $k^{3/2}$.

By the test of Weierstrass (@thm:weierstrass-m-test) all these series converge uniformly on $[-R, R] \times \mathbb{R}$. Their terms are continuous. By @thm:uniform-limit-derivative, applied to the partial sums in one variable at a time, the sum $u$ has all partial derivatives, they are the sums of the differentiated series, and they are continuous. Since $R$ was arbitrary, this holds on $\mathbb{R}^2$. In particular
$$ u_{xx} = \sum_{k=1}^\infty \varphi^{(k)}(t) \, \frac{x^{2k-2}}{(2k-2)!} = \sum_{k=0}^\infty \varphi^{(k+1)}(t) \, \frac{x^{2k}}{(2k)!} = u_t . $$

Part 2. For $t \le 0$ all the terms are $0$. For $x = 0$ only the term $k = 0$ remains.

Part 3. We have $(2k)! \ge (k!)^2$, since $\binom{2k}{k} \ge 1$. So $\frac{k!}{(2k)!} \le \frac{1}{k!}$, and by the lemma
$$ |u(x, t)| \le e^{-1/(2t^2)} \sum_{k=0}^\infty \frac{1}{k!} \Big( \frac{8x^2}{t} \Big)^k = \exp\Big( \frac{8x^2}{t} - \frac{1}{2t^2} \Big) . $$
As a function of $s = \frac1t$ the exponent $8x^2 s - \frac{s^2}{2}$ has its maximum $32x^4$ at $s = 8x^2$.

Part 4. If such constants existed, then @thm:pht-growth for $u$ and for $-u$ would give $u = 0$ on $\mathbb{R} \times [0, T]$, against part 2.
:::

So a Cauchy problem on $\mathbb{R}$ that has one solution has infinitely many: if $u_1$ is one, then $u_1 + bu$ is another for each number $b$. All of them are smooth. The bound on the growth in @cor:pht-well-posed is a real condition.

The exponent $4$ in part 3 is not the best one. For $e^{-1/t^p}$ with $p > 1$ in place of $e^{-1/t^2}$ the same proof gives a bound $\exp(C|x|^{q})$ with $q = \frac{2p}{p - 1}$. For large $p$ this is as near to $2$ as we like. So among the powers of $|x|$ the exponent $2$ is the border between uniqueness and its failure (@exr:pht-tychonoff-1935).

## Numbers

::: example ex:pht-tychonoff (The series at one time)
Take $t = 0.3$. Then $u(0, t) = e^{-1/0.09} = 1.5 \cdot 10^{-5}$. The numbers of the table are partial sums of @eq:pht-tychonoff, computed with $60$ decimal digits, and the last row is the sum of the series.

| Terms up to | $x = 3$ | $x = 4$ | $x = 5$ |
|---|---|---|---|
| $k = 5$ | $87.1$ | $1.31 \cdot 10^3$ | $1.12 \cdot 10^4$ |
| $k = 10$ | $290$ | $6.95 \cdot 10^4$ | $4.05 \cdot 10^6$ |
| $k = 20$ | $10.3$ | $4.76 \cdot 10^5$ | $7.09 \cdot 10^8$ |
| $k = 40$ | $3.60$ | $-71.2$ | $-7.68 \cdot 10^9$ |
| all | $3.60$ | $0.204$ | $0.729$ |

The terms are large and have both signs, and they cancel nearly completely. At $x = 5$ the largest term is about $2.7 \cdot 10^{11}$, and the sum is $0.729$. So about $12$ digits are lost in the addition, even if every term is exact to the last digit. @fig:pht-tychonoff shows the partial sums.

At the fixed time $0.3$ the sum itself stays small. Where is the growth, then? It is in short bursts at small times. The largest value of $u(x, t)$ over $0 < t \le 1$ is about $23$ for $x = 3$, at $t = 0.16$, and about $5 \cdot 10^3$ for $x = 4$, at $t = 0.084$. The farther out, the earlier and the higher is the burst. No bound $Ae^{a|x|^2}$ can hold for all times at once.
:::

::: figure fig:pht-tychonoff {fig=n9-pht-tychonoff width=0.85}
Partial sums of @eq:pht-tychonoff at $t = 0.3$ against $x$, with the terms up to $k = 5$, $10$, $20$ and $40$ (thin), and the sum of the series (thick). The vertical scale is linear from $-1$ to $1$ and logarithmic beyond, in both directions. The bend of a thin curve away from the thick one moves to the right as terms are added.
:::

Where does the heat come from? Not from inside the rod: the rod has no source, and each piece of it obeys the equation. For small $t$ the solution oscillates wildly far out, with hot and cold places next to each other, and as $t \to 0$ they move to infinity. One may say that the heat comes in from infinity. A real rod is finite, so this solution has no meaning for it. Mathematics has to exclude it by a condition, and physics does it with the word "bounded".

Another condition also works. A temperature above the absolute zero is positive, and David Widder proved in 1944 that a solution $u \ge 0$ is fixed by its start, with no bound on the growth [@widder1944]. @exr:pht-widder leads through the proof.

::: check chk:pht-tychonoff
1. Show that $u(x, t) = \sum_k \frac{\varphi^{(k)}(t)}{(2k)!} x^{2k}$ is a polynomial in $x$ and $t$ for $\varphi(t) = t^2$, and check the equation.
2. For which step of the proof is the bound in @eq:pht-flat-bound that does not contain $t$ needed?
3. The function $v = u_x$ is also a solution with the start $0$. What is $v(0, t)$? Is $v = 0$?
:::
