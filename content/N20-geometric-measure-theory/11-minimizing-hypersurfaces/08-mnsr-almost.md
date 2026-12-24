---
title: Almost minimizers and obstacles
---

A soap bubble does not have least area among all surfaces. It has least area for its volume. A string around a disc has least length among the curves that do not enter the disc. In both cases not all competitors are admitted. But in a small ball the constraint costs little.

::: definition def:mnsr-almost (Almost minimizer) {lean="none: Mathlib has no sets of finite perimeter"}
Let $\Lambda \ge 0$ and $0 < r_0 \le \infty$. A set $E$ with locally finite perimeter in $U$ is an **almost minimizer** in $U$ with the constants $\Lambda$ and $r_0$ if
$$ P(E; B(x, r)) \le P(F; B(x, r)) + \Lambda |E \Delta F| $$ {#eq:mnsr-almost}
for each ball $B(x, r) \Subset U$ with $r < r_0$ and each measurable $F$ for which $\overline{E \Delta F}$ is a compact subset of $B(x, r)$.
:::

A minimizer has $\Lambda = 0$. The term $\Lambda |E \Delta F|$ is at most $\Lambda \omega_n r^n$, and the perimeters have the size $r^{n-1}$. If $E$ has the constants $\Lambda$ and $r_0$, then $E_{x,\rho}$ has the constants $\rho \Lambda$ and $\frac{r_0}{\rho}$. For $\rho \to 0$ the blow-ups come closer and closer to minimizers. The bound $r_0$ is part of the definition because we often can repair a constraint only for changes in small balls.

::: proposition prop:mnsr-volume (A volume constraint) {lean="none: Mathlib has no sets of finite perimeter"}
Let $A \subset \mathbb{R}^n$ be bounded, open and connected, and let $E \subset A$ have $0 < |E| < |A|$ and $P(E; A) < \infty$. Suppose that $P(E; A) \le P(F; A)$ for all measurable $F \subset A$ with $|F| = |E|$. Then $E$ is an almost minimizer in $A$ for some $\Lambda$ and some $r_0 > 0$.
:::

::: proof
*Two places for a repair.* If $P(E; A) = 0$, then by @thm:fper-relative $|E \cap B|$ is $0$ or $|B|$ for each ball $B \subset A$. This is not possible, since $A$ is connected. The measure $|D1_E|$ has no atoms, because $\mathcal{H}^{n-1}$ of a point is $0$. So its support contains two different points. Around them we choose closed balls $B_1, B_2 \subset A$ with a distance $2 r_0 > 0$, and fields $T_i \in C_c^\infty(A; \mathbb{R}^n)$ with support in the interior of $B_i$ and $\int_E \operatorname{div} T_i \, dy = 1$.

*The repair.* For small $|t|$ the map $\varphi_t(y) = y + t T_i(y)$ is a diffeomorphism of $B_i$, and the change of the volume
$$ g_i(t) = |\varphi_t(E \cap B_i)| - |E \cap B_i| = \int_{E \cap B_i} \big( \det(I + t \, DT_i) - 1 \big) \, dy $$ {#eq:mnsr-repair}
is a polynomial with $g_i(0) = 0$ and $g_i'(0) = 1$. So there is a $t_0 > 0$ such that for $i = 1, 2$ each number $a$ with $|a| \le \frac{t_0}{2}$ has the form $a = g_i(t)$ with $|t| \le 2|a|$. The formula for the change of variables and @thm:fper-approximation give a constant $C$ with $P(\varphi_t(E); B_i) \le (1 + C|t|) \, P(E; B_i)$ for $|t| \le t_0$.

*The comparison.* Let $B = B(x, r) \Subset A$ with $r < r_0$, and let $F$ be as in @def:mnsr-almost. The ball $B$ has a diameter less than $2r_0$, so it does not meet both $B_1$ and $B_2$. Let $B_i$ be a ball that it does not meet. If $|E \Delta F| \le \frac{t_0}{2}$, take $t$ with $g_i(t) = |E| - |F|$, and replace $F \cap B_i = E \cap B_i$ by $\varphi_t(E \cap B_i)$. The new set has the volume $|E|$. So
$$ P(E; A) \le P(F; A) + C |t| \, P(E; A) , \qquad |t| \le 2 |E \Delta F| . $$
If $|E \Delta F| > \frac{t_0}{2}$, then $P(E; A) \le \frac{2}{t_0} P(E; A) \, |E \Delta F|$. In both cases @eq:mnsr-almost holds with $\Lambda = \big( 2C + \frac{2}{t_0} \big) P(E; A)$, since $E$ and $F$ agree outside a compact subset of $B$.
:::

::: proposition prop:mnsr-obstacle (An obstacle) {lean="none: Mathlib has no sets of finite perimeter"}
Let $O$ be an almost minimizer in $U$ with the constants $\Lambda$ and $r_0$. Let $E \supset O$ have locally finite perimeter in $U$, and suppose that @eq:mnsr-minimizer holds for all competitors $F$ with $F \supset O$. Then $E$ is an almost minimizer in $U$ with the same constants.
:::

::: proof
Let $B$ and $F$ be as in @def:mnsr-almost, with $P(F; B) < \infty$. Since $O \subset E$, we have $(F \cup O) \Delta E \subset F \Delta E$, so $F \cup O$ is an admitted competitor. Also $O \setminus (F \cap O) \subset E \setminus F$, so $F \cap O$ is a competitor for $O$. With @prop:fper-union
$$ P(E; B) \le P(F \cup O; B) \le P(F; B) + P(O; B) - P(F \cap O; B) \le P(F; B) + \Lambda |E \setminus F| . $$
:::

::: example ex:mnsr-string (A string over a disc)
A disc of radius $\rho$ is an almost minimizer in the plane with $\Lambda = \frac2\rho$ (@exr:mnsr-ball-almost). Let the unit disc be the obstacle, and pull a string over it from $(-2, 0)$ to $(2, 0)$. The string consists of two segments of length $\sqrt3$ and an arc with the angle $60°$. It has the length $2\sqrt3 + \frac\pi3 = 4.51130$. At the points $(\pm\frac12, \frac{\sqrt3}{2})$ its curvature jumps from $0$ to $1$. So the boundary is of class $C^1$ with a Lipschitz normal, but it is not of class $C^2$. *An almost minimizer is less smooth than a minimizer.*
:::

## Two theorems without proof

We state the regularity theorem for almost minimizers in the form of Cicalese and Leonardi [@cicaleseleonardi2012], who refer to Tamanini [@tamanini1982]. Let $0 < \gamma < 1$ and let $E \subset \mathbb{R}^n$ satisfy
$$ P(E; B(x, r)) \le P(F; B(x, r)) + \Lambda' r^{n-1+2\gamma} $$ {#eq:mnsr-tamanini}
for all $x \in \mathbb{R}^n$, $0 < r < r_0$ and all $F$ as in @def:mnsr-almost. *Then $\partial^*E$ is a hypersurface of class $C^{1,\gamma}$, and the dimension of $\partial E \setminus \partial^*E$ is at most $n - 8$.* For $n < 8$ there are no singular points. An almost minimizer in $\mathbb{R}^n$ satisfies @eq:mnsr-tamanini with $\gamma = \frac12$ and $\Lambda' = \Lambda \omega_n$. The number $8$ is the one that Chapter 12 finds for minimizers. The proof has the plan of this chapter, but the boundary is not stationary, so a decay of the excess takes the place of @thm:vrfd-allard. For the volume constraint see also [@gonzalezmassaritamanini1983].

All our results are results in the interior. What happens at the prescribed boundary? Let $\Gamma$ be a smooth compact oriented submanifold of dimension $n - 2$ in $\mathbb{R}^n$ without boundary, and let $T$ be an integral current of least mass with $\partial T = \Gamma$, as in Chapter 8. *Hardt and Simon proved that $T$ has no singular point on $\Gamma$* [@hardtsimon1979]. Regular points on $\Gamma$ are of two kinds. At a *one-sided* point $T$ is near the point a smooth hypersurface with the boundary $\Gamma$. At a *two-sided* point $\Gamma$ lies inside a smooth hypersurface, which has different multiplicities on its two sides. For two concentric circles in a plane with the same orientation $T$ is the sum of the two discs, and the density on the inner circle is $\frac32$. Surveys and results for higher codimension are in [@delellisdephilippishirschmassaccesi2023].

::: check chk:mnsr-almost
1. Let $E$ be an almost minimizer. Is its complement one?
2. Why does the proof of @prop:mnsr-volume need two balls $B_1$ and $B_2$?
3. Can the boundary of an almost minimizer in the plane have a corner?
:::
