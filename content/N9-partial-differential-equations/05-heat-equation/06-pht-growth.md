---
title: Uniqueness on the whole space
---

## A maximum principle with a bound on the growth

On $\mathbb{R}^n$ the only boundary is the start, $t = 0$. Is a solution bounded by its start? The proof of the last section needs a largest point, and on an unbounded set there may be none: heat could come in from infinity. So we need a condition that bounds $u$ for large $|x|$. The bound may be weak. It is the same one as for the data in @thm:pht-cauchy.

We use a comparison function that grows faster than the solution is allowed to. For $S > 0$ let
$$ \Phi_S(x, t) = \frac{1}{(S - t)^{n/2}} \exp\Big( \frac{|x|^2}{4(S - t)} \Big) , \qquad x \in \mathbb{R}^n , \; t < S . $$ {#eq:pht-barrier}
This is the kernel with $t - S$ in place of $t$, up to a constant factor, so the same calculation shows that $\Phi_S$ solves the heat equation. It becomes infinite at $t = S$, and it is smallest at $x = 0$, $t = 0$ for the times $t \ge 0$. @fig:pht-growth shows it against a bound for $u$.

::: figure fig:pht-growth {fig=n9-pht-growth width=0.8}
The bound $A e^{ax^2}$ with $A = 1$ and $a = \frac14$ (dashed), and the comparison function $\mu \Phi_S(x, 0)$ with $n = 1$, $S = \frac12$ and $\mu = 0.1$, $0.01$, $0.001$ (solid). The vertical scale is logarithmic. Each solid curve crosses the dashed one, and from then on it is larger, at every time $t \ge 0$. When $\mu$ falls, the crossing moves outward.
:::

::: theorem thm:pht-growth (Maximum principle with a bound on the growth)
Let $T > 0$, let $u$ be continuous on $\mathbb{R}^n \times [0, T]$, and let $u_t$, $u_{x_i}$ and $u_{x_i x_j}$ be continuous on $\mathbb{R}^n \times (0, T]$. Suppose that $u_t \le \Delta u$ there and that, with constants $A, a > 0$,
$$ u(x, t) \le A e^{a|x|^2} \qquad \text{for all } x \in \mathbb{R}^n , \; 0 \le t \le T . $$ {#eq:pht-growth-solution}
Then
$$ \sup_{\mathbb{R}^n \times [0, T]} u = \sup_{\mathbb{R}^n} u(\cdot, 0) . $$ {#eq:pht-growth-maximum}
:::

::: proof
Let $M = \sup u(\cdot, 0)$. If $M = \infty$ there is nothing to prove. The plan. Step 1 proves $u \le M$ on a short time interval, whose length depends only on $a$. There $u - \mu \Phi_S$ is below $M$ on the boundary of a large ball, and we apply @thm:pht-maximum. Step 2 repeats this from the end of each interval.

Step 1. Suppose first that $T \le \frac{1}{8a}$, and put $S = \frac{3}{16a}$. Then $S - t$ lies between $\frac{1}{16a}$ and $\frac{3}{16a}$ for $0 \le t \le T$, and
$$ \frac{1}{4(S - t)} \ge \frac{1}{4S} = \frac{4a}{3} > a . $$
Let $\mu > 0$ and $v = u - \mu \Phi_S$. Then $v_t \le \Delta v$. For $|x| = r$ and $0 \le t \le T$,
$$ v(x, t) \le A e^{ar^2} - \mu S^{-n/2} e^{4ar^2/3} . $$
The right side tends to $-\infty$ as $r \to \infty$. So it is at most $M$ for all $r \ge r_0$, where $r_0$ depends on $\mu$.

Let $r \ge r_0$, and let $U$ be the open ball $|x| < r$. On the bottom $v \le u \le M$, and on the sides $v \le M$ by the choice of $r$. By @thm:pht-maximum, $v \le M$ on $\overline{U_T}$. Since every point $(x, t)$ lies in such a cylinder for large $r$,
$$ u(x, t) \le M + \mu \Phi_S(x, t) \qquad \text{for all } x \in \mathbb{R}^n , \; 0 \le t \le T . $$
Here $\mu > 0$ was arbitrary, and the left side does not depend on it. For fixed $(x, t)$ let $\mu \to 0$. So $u \le M$.

Step 2. For a general $T$ divide $[0, T]$ into intervals $[t_{j-1}, t_j]$ with the length at most $\frac{1}{8a}$. The function $u(x, t_{j-1} + t)$ satisfies the hypotheses with the same $A$ and $a$. So $\sup_x u(x, t) \le \sup_x u(x, t_{j-1})$ for $t_{j-1} \le t \le t_j$, by Step 1. By induction this is at most $M$.
:::

The theorem needs @eq:pht-growth-solution only from above. If $u_t \ge \Delta u$ and $u \ge -Ae^{a|x|^2}$, then $-u$ gives $\inf u = \inf u(\cdot, 0)$. For the uniqueness of a solution we need the bound on both sides, for $|u|$. The constants $A$ and $a$ may be as large as we like, but they must be the same for all $t \in [0, T]$.

::: example ex:pht-growth (What the bound excludes, and what it allows)
Let $u$ solve the heat equation on $\mathbb{R} \times [0, T]$ with $u(x, 0) = 0$. If $|u| \le 10^6 e^{100 x^2}$ for all $x$ and $0 \le t \le T$, then $u = 0$. A bound of the form $e^{|x|^3}$ is not enough for the proof, since no $\Phi_S$ is larger. The next section shows that it is not enough for the result either.
:::

## The Cauchy problem is well posed

Now we can answer the question of Chapter 1 for the heat equation: is the Cauchy problem well posed? One must say for which data and in which class of solutions. Here is a statement with both. Let $0 < T < T_a = \frac{1}{4a}$, with $T_a = \infty$ for $a = 0$.

*Data.* $g$ is continuous on $\mathbb{R}^n$ with $|g(x)| \le A e^{a|x|^2}$ for some $A$.

*Solutions.* Let $\mathcal{E}_T$ be the set of all functions $u$ that are continuous on $\mathbb{R}^n \times [0, T]$, have continuous derivatives $u_t$, $u_{x_i}$, $u_{x_i x_j}$ on $\mathbb{R}^n \times (0, T]$, and satisfy a bound $|u(x, t)| \le B e^{b|x|^2}$ on $\mathbb{R}^n \times [0, T]$. The constants $B$ and $b$ may depend on $u$.

::: corollary cor:pht-well-posed (The Cauchy problem for the heat equation)
For $g$ and $T$ as above, the problem
$$ u_t = \Delta u \ \text{ on } \mathbb{R}^n \times (0, T] , \qquad u(x, 0) = g(x) $$
has exactly one solution in the class $\mathcal{E}_T$, and @eq:pht-solution gives it for $t > 0$. The solution depends continuously on the data: let $u_1, u_2$ be the solutions for $g_1$ and $g_2$.

1. If $\sup |g_1 - g_2|$ is finite, then on $\mathbb{R}^n \times [0, T]$
$$ |u_1 - u_2| \le \sup |g_1 - g_2| . $$ {#eq:pht-stability}
2. If $|g_1(x) - g_2(x)| \le \delta e^{a|x|^2}$ for all $x$, then
$$ |u_1(x, t) - u_2(x, t)| \le \delta \, (1 - 4at)^{-n/2} \exp\Big( \frac{a|x|^2}{1 - 4at} \Big) , \qquad 0 \le t \le T . $$ {#eq:pht-stability-weight}
:::

::: proof
Existence. Let $u$ be given by @eq:pht-solution for $t > 0$, and let $u(x, 0) = g(x)$. By @thm:pht-cauchy it is continuous on $\mathbb{R}^n \times [0, T]$, smooth for $t > 0$, and solves the equation. By @eq:pht-solution-growth $|u|$ is at most $B e^{b|x|^2}$, with $b = \frac{a}{1 - 4aT}$ and $B = A(1 - 4aT)^{-n/2}$. So $u \in \mathcal{E}_T$.

Uniqueness. Let $u$ and $\tilde u$ be two solutions in $\mathcal{E}_T$, and let $w = u - \tilde u$. Then $w_t = \Delta w$ and $w(\cdot, 0) = 0$. If $|u| \le B e^{b|x|^2}$ and $|\tilde u| \le \tilde B e^{\tilde b|x|^2}$, then $|w| \le (B + \tilde B) e^{c|x|^2}$ with $c = \max(b, \tilde b, 1)$. So @thm:pht-growth applies to $w$ and to $-w$, and gives $w \le 0$ and $-w \le 0$.

Dependence. By uniqueness $u_1 - u_2$ is given by @eq:pht-solution with the data $g_1 - g_2$. Part 4 of @thm:pht-cauchy gives @eq:pht-stability, and part 2 is @eq:pht-solution-growth for the data $g_1 - g_2$.
:::

::: remark rem:pht-well-posed-source (With a source)
With a source $f$ as in @thm:pht-duhamel the result is the same, and @eq:pht-full-solution gives the solution. That theorem bounds the second term by $T \sup |f|$, so $u \in \mathcal{E}_T$. Two solutions with the same source have a difference that solves the equation without a source, so the proof of uniqueness does not change. In @eq:pht-stability the term $T \sup |f_1 - f_2|$ is added on the right side.
:::

Let $X$ be the set of bounded continuous functions on $\mathbb{R}^n$, and $Y$ the set of bounded functions in $\mathcal{E}_T$, both with the distance $\sup |u_1 - u_2|$. Then the Cauchy problem is well posed in the sense of @def:pcl-well-posed for every $T$, and the constant in the estimate is $1$. Data that grow like $e^{a|x|^2}$ have a solution for a finite time only, and @pit:pht-blow-up shows that no better result holds.

The class $\mathcal{E}_T$ belongs to the answer. "Bounded" is a smaller class, and also gives uniqueness. Without any bound on the growth, uniqueness is false.

::: check chk:pht-growth
1. Verify for $n = 1$ that $\Phi_S$ solves $u_t = u_{xx}$.
2. Let $u$ be a bounded solution on $\mathbb{R}^n \times [0, T]$ with $u(x, 0) \ge 0$. Which bound of @thm:pht-growth do you need for $u \ge 0$? Does it hold?
3. The function $u(x, t) = x$ is a solution on $\mathbb{R}$ with an unbounded start. Is it the only solution in $\mathcal{E}_T$ with $g(x) = x$?
:::
