---
title: When c is negative
---

## A positive supersolution is enough

Let $c$ have any sign. The function $\sin x$ in @ex:emx-sine shows that the principle can fail. It also shows how to save it. On a shorter interval $(\delta, \pi - \delta)$ the same function is positive up to the ends, and it is a solution. We can divide by it.

::: proposition prop:emx-supersolution (A positive supersolution)
Let $U$ be bounded, and let $L$ be uniformly elliptic in nondivergence form with bounded coefficients, $c$ of any sign. Suppose that there is a function $w$ of class $C^2$ on $U$ and continuous on $\bar U$ with
$$ w > 0 \ \text{ on } \bar U , \qquad Lw \ge 0 \ \text{ in } U . $$
Let $u$ be of class $C^2$ on $U$ and continuous on $\bar U$. If $Lu \le 0$ in $U$ and $u \le 0$ on $\partial U$, then $u \le 0$ in $U$.
:::

::: proof
Let $v = u / w$, so $u = vw$. By the product rule and the symmetry of $A$
$$ \frac{L(vw)}{w} = -\sum_{i,j} a_{ij} \, \partial_{ij} v + \Big( b - \frac2w A \nabla w \Big) \cdot \nabla v + \frac{Lw}{w} \, v . $$ {#eq:emx-quotient}
The right side is an operator $\tilde L$ applied to $v$. Its last coefficient $Lw / w$ is not negative, and $\tilde L v \le 0$. Its drift is bounded on each compact subset of $U$, but perhaps not near $\partial U$.

Suppose that $v$ has a maximum $M > 0$ on $\bar U$. Since $v \le 0$ on $\partial U$, the open set $V = \{ x \in U : v(x) > \frac M2 \}$ has its closure in $U$. There the drift is bounded. By @thm:emx-weak, part 2, $M = \max_{\bar V} v \le \max_{\partial V} v_+ = \frac M2$. This is a contradiction.
:::

There is a picture for this proof. Raise a multiple $Mw$ of the supersolution until it lies above $u$, and lower it until it touches the graph of $u$ (@fig:emx-contact). The quotient $v = u/w$ has its maximum at the point of contact. The difference $Mw - u$ is $0$ there, so the sign of $c$ plays no part.

::: figure fig:emx-contact {fig=n11-emx-contact width=0.95}
(a) A function $u$, solid, below the multiple $Mw$ of a positive function $w$, dashed, with the smallest possible $M$. They touch at one point. (b) The quotient $u / w$, with its maximum $M$ at the same point. Here $w = \cos(2.6 (x - \frac12))$ and $u = 4 x (1 - x) (\frac12 + x)$ on $(0, 1)$, so $M = 1.179$ at $x = 0.763$.
:::

::: example ex:emx-threshold (The exact limit on an interval)
On $U = (0, 1)$ let $Lu = -u'' - \mu u$. We ask for which $\mu$ this is true: if $Lu \le 0$ in $U$ and $u \le 0$ at the ends, then $u \le 0$.

Let $0 < \mu < \pi^2$. The function $w = \cos \big( \sqrt\mu \, (x - \frac12) \big)$ satisfies $Lw = 0$. It is positive on $[0, 1]$, because $\sqrt\mu \, |x - \frac12| \le \frac12 \sqrt\mu < \frac\pi2$. So the principle holds, and for $\mu \le 0$ it holds by @thm:emx-weak. For $\mu \ge \pi^2$ the function $u = \sin \pi x$ is $0$ at the ends and positive inside, and $Lu = (\pi^2 - \mu) \sin \pi x \le 0$. So the principle fails. The limit is $\mu = \pi^2 = 9.8696$, the first eigenvalue of $-u''$. Chapter 8 finds such a number for every operator $L$.
:::

## Thin domains

Where does a positive supersolution exist? In a thin domain, whatever the bound of $c$ is.

::: proposition prop:emx-narrow (Maximum principle in a thin domain)
Let $U$ be bounded and lie between two parallel planes at the distance $d$. Let $L$ be uniformly elliptic in nondivergence form with bounded coefficients and $c \ge -\gamma$ with a number $\gamma \ge 0$. If
$$ \gamma \, \big( e^{kd} - 1 \big) < a_0 , \qquad k = 1 + \frac{\lVert b \rVert_\infty}{a_0} , $$ {#eq:emx-narrow}
then the conclusion of @prop:emx-supersolution holds: $Lu \le 0$ in $U$ and $u \le 0$ on $\partial U$ give $u \le 0$ in $U$.
:::

::: proof
Let $0 < x_1 < d$ in $U$. The function $z$ in @eq:emx-barrier satisfies $L_0 z \ge 1$ and $0 \le z \le C$ with $C = (e^{kd} - 1) / a_0$. By assumption $\gamma C < 1$. Let $w = 1 + sz$ with $s = \gamma / (1 - \gamma C) \ge 0$. Then $w \ge 1$ on $\bar U$ and
$$ Lw \ge s - \gamma w \ge s - \gamma (1 + sC) = s (1 - \gamma C) - \gamma = 0 . $$
Now use @prop:emx-supersolution.
:::

For $b = 0$ a cosine gives a better condition, $d < \pi \sqrt{a_0 / \gamma}$, and for $-\Delta - \gamma$ this one is sharp (@exr:emx-narrow, @fig:emx-narrow).

::: figure fig:emx-narrow {fig=n11-emx-narrow width=0.95}
(a) A set $U$ between the planes $x_1 = 0$ and $x_1 = d$. (b) The function $w = \cos \big( \sqrt\gamma \, (x_1 - \frac d2) \big)$ for $\gamma = 4$, so $\pi / \sqrt\gamma = 1.571$. For $d = 1.2$, solid, it is positive in the strip. For $d = 2$, dashed, it is negative near both sides.
:::

## Small domains

A set can have a small volume although it is not thin in any direction: a bubble, a shell, or a net of thin tubes. For the operator $-\Delta + c$ smallness of the volume is enough. Here the comparison function is replaced by the energy.

::: lemma lem:emx-volume (Poincaré's inequality with the volume)
Let $U$ be bounded and $v \in H_0^1(U)$. Then
$$ \lVert v \rVert \le C_n \, |\{ v \ne 0 \}|^{1/n} \, \lVert \nabla v \rVert , \qquad C_1 = 1 , \quad C_n = \frac{n - 1}{n \sqrt n} \ \ (n \ge 2) . $$ {#eq:emx-volume}
:::

::: proof
Extend $v$ by $0$. Let $E = \{ v \ne 0 \}$. By @lem:esb-truncation $\nabla v = 0$ almost everywhere outside $E$.

Let $n \ge 2$ and $p = \frac{2n}{n + 2}$. Then $1 \le p < 2$, $p < n$ and $p^* = 2$. The function $v$ is in $W^{1,p}(\mathbb{R}^n)$, because $|E|$ is finite. @thm:esm-sobolev and Hölder's inequality on $E$ give
$$ \lVert v \rVert \le K_{n,p} \, \lVert \nabla v \rVert_{L^p(E)} \le K_{n,p} \, |E|^{\frac1p - \frac12} \, \lVert \nabla v \rVert = K_{n,p} \, |E|^{1/n} \, \lVert \nabla v \rVert . $$ {#eq:emx-volume-step}
Here $n - p = \frac{n^2}{n + 2}$, so $K_{n,p} = \frac{1}{2 \sqrt n} \cdot \frac{p (n - 1)}{n - p} = \frac{n - 1}{n \sqrt n}$.

For $n = 1$ we have $|v(x)| \le \int_E |v'| \, dy \le |E|^{1/2} \lVert v' \rVert$ for almost all $x$. So $\int v^2 \, dx \le |E| \cdot |E| \, \lVert v' \rVert^2$.
:::

::: proposition prop:emx-small-volume (Maximum principle in a small domain)
Let $U$ be bounded, and let $c$ be measurable and bounded with $c \ge -\gamma$, $\gamma \ge 0$. Let $u \in H^1(U)$ with $u_- \in H_0^1(U)$ and
$$ \int_U ( \nabla u \cdot \nabla v + c u v ) \, dx \ge 0 \qquad \text{for all } v \in H_0^1(U) \text{ with } v \ge 0 . $$ {#eq:emx-weak-super}
If $\gamma \, C_n^2 \, |U|^{2/n} < 1$ with $C_n$ from @lem:emx-volume, then $u \ge 0$ almost everywhere in $U$.
:::

::: proof
Use the test function $v = u_-$. By @lem:esb-truncation $\nabla u \cdot \nabla u_- = -|\nabla u_-|^2$ and $u u_- = -u_-^2$ almost everywhere. So
$$ \lVert \nabla u_- \rVert^2 \le -\int_U c \, u_-^2 \, dx \le \gamma \, \lVert u_- \rVert^2 \le \gamma \, C_n^2 \, |U|^{2/n} \, \lVert \nabla u_- \rVert^2 . $$
The factor on the right is smaller than $1$. So $\nabla u_- = 0$, and $u_- = 0$ by @lem:emx-volume.
:::

For a function $u$ of class $C^2$ on $U$ with bounded derivatives of the first order, continuous on $\bar U$, and with $-\Delta u + cu \ge 0$ in $U$ and $u \ge 0$ on $\partial U$, the hypotheses hold if $\Delta u$ is bounded and continuous. Indeed $u_- \in H_0^1(U)$ by @prop:esb-zero-boundary, and @prop:ewk-classical gives @eq:emx-weak-super. This is the case that we need in @sec:emx-moving-planes. For general operators in nondivergence form the principle is true too, with a constant that depends on $n$, $a_0$, $a_1$, $\lVert b \rVert_\infty$ and the diameter of $U$. Its proof needs an estimate of Chapter 10.

::: check chk:emx-negative
1. In @prop:emx-supersolution we ask for $w > 0$ on $\bar U$. Show with $\mu = \pi^2$ in @ex:emx-threshold that $w > 0$ in $U$ is not enough.
2. How large may a disc be if @prop:emx-small-volume is to work for $-\Delta u - u \ge 0$? Compare with the true limit: for the disc of radius $r$ the first eigenvalue is $5.783 / r^2$.
3. Let $\gamma = 100$, $a_0 = 1$ and $b = 0$. Which $d$ does @eq:emx-narrow allow, and which does the cosine allow?
:::
