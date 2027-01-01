---
title: Without a memory
---

A controller of @thm:stbz-output-feedback has its own state $z$. The simplest controllers have no state: the input is a fixed linear function of the output,
$$ u = Jy , \qquad J \in \mathbb{R}^{m \times p} . $$ {#eq:stbz-static}
This is **static output feedback**. With $y = Cx$ the closed loop is $x' = (A + BJC) x$, so we look for a $J$ that makes $A + BJC$ a Hurwitz matrix. For $C = I$ this is state feedback, and Sections 4.2 to 4.4 answer the question. For other $C$ the answer can be no, even when a dynamic controller exists.

## The double integrator once more

Take $x_1' = x_2$, $x_2' = u$ with $y = x_1$, as in Section 4.5. The static law $u = j x_1$ with a number $j$ gives $x_1'' = j x_1$ and the characteristic polynomial $s^2 - j$. Its roots are $\pm \sqrt j$ for $j > 0$, $\pm i \sqrt{-j}$ for $j < 0$, and $0$ twice for $j = 0$. In no case do both roots have negative real parts. The controller of @ex:stbz-separation-double has a state of dimension $2$, and it works. So here the memory of the controller is necessary. A nonlinear static law does not help either.

::: proposition prop:stbz-static-fails (No static law for the double integrator) {lean="none: no Lean tie is planned"}
Let $g \colon \mathbb{R} \to \mathbb{R}$ be continuous with $g(0) = 0$, and take the closed loop of $x'' = u$ with the law $u = g(x)$:
$$ x' = v , \qquad v' = g(x) . $$ {#eq:stbz-static-loop}
Put $G(x) = \int_0^x g$ and $E(x, v) = \frac12 v^2 - G(x)$. Then $E$ is constant along each solution. For each $v_0 \ne 0$, no solution from $(0, v_0)$ tends to $(0, 0)$. Hence the origin is not asymptotically stable for @eq:stbz-static-loop.
:::

Here $g$ is only continuous, so one start can have several solutions (@sec:exu-peano). We use @def:lyap-asymptotic with "each solution" in place of "the solution". So the origin is asymptotically stable if it is stable, and if each solution from each start near $0$ exists for all $t \ge 0$ and tends to $0$. The proposition speaks about every solution, so it needs no uniqueness.

::: proof
By the fundamental theorem of calculus, $G$ is $C^1$ with $G' = g$, so $E$ is $C^1$. Let $(x, v)$ be a solution on an interval. It is $C^1$, and by the chain rule
$$ \frac{d}{dt} E(x(t), v(t)) = v v' - g(x) x' = v g(x) - g(x) v = 0 . $$
So $E$ is constant along the solution.

Let $v_0 \ne 0$. If a solution from $(0, v_0)$ does not exist on all of $[0, \infty)$, the definition already fails. Let $(x, v)$ be a solution from $(0, v_0)$ on $[0, \infty)$. Then $E(x(t), v(t)) = E(0, v_0) = \frac12 v_0^2 > 0$ for all $t \ge 0$. If $(x(t), v(t)) \to (0, 0)$, then $E(x(t), v(t)) \to E(0, 0) = 0$, since $E$ is continuous. This contradicts the constant value $\frac12 v_0^2$. The points $(0, v_0)$ lie in every ball about the origin, so the origin is not asymptotically stable.
:::

The hypothesis $g(0) = 0$ makes the origin an equilibrium. Without it, $v' = g(0) \ne 0$ at the origin, the constant $(0, 0)$ is no solution, and the question does not arise. The proof shows only that the motion does not die out. Stability itself need not fail: for $g(x) = -x$ the orbits are the circles $x^2 + v^2 = v_0^2$, and the origin is stable. For $g(x) = x$ it is unstable. @fig:stbz-static shows the closed orbits for two laws.

::: figure fig:stbz-static {fig=c24-stbz-static width=0.9}
Orbits of the closed loop @eq:stbz-static-loop through $(0, v_0)$ for $v_0 = 0.3$, $1.5$ and $2$, run through clockwise. (a) The law $g(x) = -x$: circles. (b) The law $g(x) = -x^3$: the curves $\frac12 v^2 + \frac14 x^4 = \frac12 v_0^2$. Each orbit keeps its energy, and none reaches the origin.
:::

The proposition needs the output $y = x_1$. If we measure the whole state, $y = x$, then the static law $u = -x_1 - 2 x_2$ of @ex:stbz-double-integrator works.

## One input and one output

Let $m = p = 1$, with a column $b \in \mathbb{R}^n$, a row $c \in \mathbb{R}^{1 \times n}$ and the gain $j \in \mathbb{R}$. Put $p_j(s) = \det(sI - A - jbc)$. Each entry of $sI - A - jbc$ is a polynomial in $s$ and $j$. So
$$ p_j(s) = s^n + a_1(j) s^{n - 1} + \dots + a_n(j) , $$
where each $a_k$ is a real polynomial in $j$. The leading coefficient is $1$ for every $j$, since only the product of the diagonal entries contains $s^n$, and it contains $s^n$ with the coefficient $1$.

::: proposition prop:stbz-intervals (The stabilizing gains of one loop) {lean="none: no Lean tie is planned"}
The set $S = \{ j \in \mathbb{R} : A + jbc \text{ is a Hurwitz matrix} \}$ is the union of finitely many disjoint open intervals. The set $S$ can be empty, and an interval can be unbounded.
:::

::: proof
By @cor:fbck-hurwitz-minors with $a_0 = 1$, a number $j$ lies in $S$ if and only if $\Delta_k(p_j) > 0$ for $k = 1, \dots, n$. Each $\Delta_k(p_j)$ is a determinant with the entries $0$, $1$ and $a_i(j)$, so it is a real polynomial $q_k(j)$.

If some $q_k$ is the zero polynomial, then $S$ is empty. Otherwise let $R$ be the set of the real roots of $q_1, \dots, q_n$. It is finite, since a nonzero polynomial of degree $d$ has at most $d$ roots. The points of $R$ cut $\mathbb{R}$ into finitely many open intervals. If $R$ is empty, the only interval is $\mathbb{R}$. On each interval no $q_k$ has a root, so by the intermediate value theorem each $q_k$ has a constant sign there. Hence each interval lies in $S$ or does not meet $S$. A point $r \in R$ is a root of some $q_k$, so $q_k(r) = 0$ and $r \notin S$. So $S$ is the union of some of these intervals, and they are disjoint.
:::

::: example ex:stbz-intervals
Let $A$ have the rows $(0, 1, 0)$, $(0, 0, 1)$ and $(0, -2, -3)$, let $b = e_3$ and $c = (1, 0, 0)$. Then $A + jbc$ has the last row $(j, -2, -3)$. It is a companion matrix as in @sec:ctrb-single-input, so
$$ p_j(s) = s^3 + 3 s^2 + 2 s - j . $$
Here $a_1 = 3$, $a_2 = 2$ and $a_3 = -j$. The minors are $\Delta_1 = 3$, $\Delta_2 = a_1 a_2 - a_3 = 6 + j$ and $\Delta_3 = a_3 \Delta_2 = -j(6 + j)$. All three are positive exactly for $-6 < j < 0$, so $S$ is the interval $(-6, 0)$. At $j = -6$ we get $p_j = (s + 3)(s^2 + 2)$, with the roots $\pm i \sqrt 2$ on the axis. At $j = 0$ the root $0$ appears.
:::

For the double integrator with $y = x_1$ we have $p_j = s^2 - j$. Here $a_1$ is the zero polynomial, so $\Delta_1 = 0$ for every $j$ and $S$ is empty. This is the case of a minor that vanishes identically.

## Many inputs and outputs

For a matrix $J$ the coefficients of $\det(sI - A - BJC)$ are polynomials in the $mp$ entries of $J$. The test of Section 1.6 still describes the set of stabilizing $J$ by finitely many polynomial inequalities, but now in $mp$ unknowns. Our search of the literature on 31 December 2026 found no efficient test that decides whether such a $J$ exists, and no efficient test is known to us. With a memory the question is easy: by @thm:stbz-output-feedback, a dynamic controller exists if and only if two rank tests hold.

A decision problem is NP-hard if a method for it that runs in polynomial time would give such a method for every problem in the class NP. Most researchers expect that no such method exists. Two kinds of results are known to us. Both use our sign $u = Jy$.

- Blondel and Tsitsiklis [@blondeltsitsiklis1997] proved in 1997 that the following problem is NP-hard. Given $A$, $B$, $C$ and an interval for each entry of $J$, decide whether some $J$ with entries in these intervals makes $A + BJC$ a Hurwitz matrix. Their Corollary 2 states the same for state feedback, $C = I$, with bounds on the entries of $J$. The paper conjectures that the problem without intervals is also hard.
- Four preprints of September 2026 claim hardness without intervals. They were not refereed when this chapter was written. Löfberg [@lofberg2026], posted on 15 September 2026, claims that the problem is NP-hard already for one input and several outputs, by a reduction from the problem Betweenness. Ahmadi, Chaudhry, Narang and Tang [@ahmadi2026] posted their preprint on 17 September and revised it on 20 September 2026. They claim that the problem is strongly NP-hard for integer matrices $A$ and $B$ and one integer output row $C$. Barkai and Shames [@barkaishames2026], posted on 30 September 2026, claim NP-hardness by a reduction from Subset Sum. Liu [@liu2026], posted on 30 September and revised on 3 October 2026, claims that the problem is complete for the existential theory of the reals. Liu claims this also for controllable and observable integer plants with two inputs, and claims strong NP-hardness for a family of plants with one input.

If these claims hold, no test that runs in polynomial time exists for the static problem, unless P = NP. For one input and one output, @prop:stbz-intervals still gives a finite answer, since there the polynomials have one unknown.

::: check chk:stbz-static
1. For the law $u = -x - x^3$ in @prop:stbz-static-fails, write down $E$.
2. Find the set $S$ of @prop:stbz-intervals for $p_j(s) = s^3 + 2 s^2 + s - j$.
3. Why does @prop:stbz-static-fails need $g(0) = 0$?
:::
