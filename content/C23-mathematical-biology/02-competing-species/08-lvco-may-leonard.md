---
title: Three competitors in a circle
---

In rock, paper and scissors each sign beats one sign and loses to the other. Can three competitors live in such a circle? In the plane a bounded solution of a [[competitive-system|competitive system]] has a limit, by @cor:lvco-planar-convergence. In three dimensions this fails, and the circle of competitors shows how.

## The model

::: definition def:lvco-may-leonard (May-Leonard system) {lean="none: a definition of a model, with no statement to check"}
Let $\alpha, \beta > 0$. The **May-Leonard system** is
$$ x_i' = x_i \big( 1 - x_i - \alpha x_{i+1} - \beta x_{i+2} \big) , \qquad i = 1, 2, 3 , $$ {#eq:lvco-may-leonard}
with the indices taken modulo $3$, on the closed orthant $\mathbf{x} \ge \mathbf{0}$ of $\mathbb{R}^3$.
:::

Each species has the growth rate $1$ and the carrying capacity $1$. Species $i + 1$ acts on species $i$ with the number $\alpha$, and species $i + 2$ with $\beta$. The off-diagonal derivatives $-\alpha x_i$ and $-\beta x_i$ are $\le 0$, so the system is competitive. It is a case of @eq:lvco-general, and the shift $(x_1, x_2, x_3) \mapsto (x_2, x_3, x_1)$ maps solutions to solutions.

We need the equilibria $\mathbf{0}$, the points $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ of the standard basis, and the inner equilibrium $\mathbf{x}^* = (1, 1, 1)/(1 + \alpha + \beta)$. The diagonal $\{ x_1 = x_2 = x_3 \}$ is invariant. On it $u = x_1$ solves $u' = u(1 - (1 + \alpha + \beta) u)$, so a diagonal start tends to $\mathbf{x}^*$.

On the face $x_3 = 0$ the system is @eq:lvco-competition with $x = x_1$, $y = x_2$, $a = \alpha$, $b = \beta$ and $\rho = 1$. Let $\beta < 1 < \alpha$. Then the second species wins on this face by @thm:lvco-two-competitors. By the shift, $x_3$ wins on the face $x_1 = 0$, and $x_1$ wins on the face $x_2 = 0$.

## An identity

Put $S = x_1 + x_2 + x_3$, $Q = x_1 x_2 + x_2 x_3 + x_3 x_1$ and $P = x_1 x_2 x_3$.

::: lemma lem:lvco-cyclic-identity (The ratio P/S³) {lean="none: the polynomial identity at the end is @exr:lvco-lean-identity; the derivatives along solutions are not in Mathlib"}
Along each solution of @eq:lvco-may-leonard in $\mathbb{R}^3_{>0}$,
$$ S' = S - S^2 + (2 - \alpha - \beta) Q , \qquad \frac{P'}{P} = 3 - (1 + \alpha + \beta) S , $$
$$ \Big( \frac{P}{S^3} \Big)' = \frac{P}{S^4} \Big( 1 - \frac{\alpha + \beta}{2} \Big) \sum_{i < j} (x_i - x_j)^2 . $$ {#eq:lvco-cyclic-identity}
:::

::: proof
Sum the equations. Each product $x_i x_j$ with $i \ne j$ occurs once with $\alpha$ and once with $\beta$, so $S' = S - \sum_i x_i^2 - (\alpha + \beta) Q$. With $\sum_i x_i^2 = S^2 - 2Q$ this is the first formula. Next, $P'/P = \sum_i x_i'/x_i = \sum_i (1 - x_i - \alpha x_{i+1} - \beta x_{i+2}) = 3 - (1 + \alpha + \beta) S$. So
$$ \frac{(P/S^3)'}{P/S^3} = \frac{P'}{P} - 3 \frac{S'}{S} = (2 - \alpha - \beta) S - 3 (2 - \alpha - \beta) \frac{Q}{S} = (2 - \alpha - \beta) \frac{S^2 - 3Q}{S} . $$
Last, $S^2 - 3Q = \sum_i x_i^2 - Q = \frac12 \sum_{i < j} (x_i - x_j)^2$, and $(2 - \alpha - \beta)/2 = 1 - (\alpha + \beta)/2$.
:::

The ratio $V = P/S^3$ does not change when you multiply $\mathbf{x}$ by a number. By the inequality of the means, $V \le 1/27$ on $\mathbb{R}^3_{>0}$, with equality only on the diagonal. So the sign of $2 - \alpha - \beta$ says whether solutions move toward the diagonal or away from it.

## The connections between the saddles

Let $\beta < 1 < \alpha$. At $\mathbf{e}_1$ the Jacobian matrix of the face system in $(x_1, x_2)$ is $\begin{pmatrix} -1 & -\alpha \\ 0 & 1 - \beta \end{pmatrix}$. So $\mathbf{e}_1$ is a saddle of the face, and $\mathbf{e}_2$ is a sink of the face, with the eigenvalues $-1$ and $1 - \alpha$.

::: lemma lem:lvco-face-connection (One orbit leaves the saddle) {lean="none: Mathlib has no stable manifold theorem"}
Let $\beta < 1 < \alpha$, and let $F$ be the open face $\{ x_1 > 0, \ x_2 > 0, \ x_3 = 0 \}$. The points of $F$ whose solution exists for all $t \le 0$ and tends to $\mathbf{e}_1$ as $t \to -\infty$ form one orbit $\gamma_{12}$. Its solutions tend to $\mathbf{e}_2$ as $t \to \infty$.
:::

::: proof
The last claim holds for all of $F$, by part 2 of @thm:lvco-two-competitors. Apply @thm:lzn-stable-manifold, in the form for unstable sets, to the face system at $(1, 0)$. Here $E^s$ is the $x_1$-axis, and $E^u$ is spanned by $\mathbf{v} = (-\alpha, 2 - \beta)$. So the local unstable set is $\{ (1, 0) + s \mathbf{v} + \boldsymbol{\psi}(s \mathbf{v}) \}$ with $\boldsymbol{\psi}$ in the $x_1$-direction. The point with the parameter $s$ has $x_2 = (2 - \beta) s$, so the local unstable set has at most one point at each height $x_2$. It has points with $x_2 > 0$, so $\gamma_{12}$ is not empty.

Let $\boldsymbol{\xi}$ and $\boldsymbol{\zeta}$ lie in $F$, with solutions that tend to $\mathbf{e}_1$ as $t \to -\infty$. Their backward orbits enter the neighbourhood $U$ of the theorem and stay in it, so we can move $\boldsymbol{\xi}$ and $\boldsymbol{\zeta}$ along their orbits into the local unstable set. If $\zeta_2 = \xi_2$, the two points are equal. Let $\zeta_2 < \xi_2$. A backward solution from a point of the local unstable set stays in that set, and its $x_2$ tends to $0$. So it passes the height $\zeta_2$, at a point of the local unstable set. That point is $\boldsymbol{\zeta}$. So the two orbits are the same.
:::

By the shift, the orbit $\gamma_{23}$ in the face $x_1 = 0$ goes from $\mathbf{e}_2$ to $\mathbf{e}_3$, and $\gamma_{31}$ in the face $x_2 = 0$ goes from $\mathbf{e}_3$ to $\mathbf{e}_1$. An orbit that goes from one equilibrium to another is *heteroclinic*. A closed chain of equilibria and heteroclinic orbits between them, each orbit leaving the equilibrium where the one before it arrives, is a **heteroclinic cycle**. Here the cycle is
$$ \Gamma = \{ \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3 \} \cup \gamma_{12} \cup \gamma_{23} \cup \gamma_{31} . $$

## The theorem

::: theorem thm:lvco-may-leonard (Three competitors in a circle) {lean="none: Mathlib has no LaSalle principle and no stable manifold theorem"}
Let $\mathbf{x}$ solve @eq:lvco-may-leonard with $\mathbf{x}(0) \in \mathbb{R}^3_{>0}$, and let $c = V(\mathbf{x}(0))$ with $V = P/S^3$. Then the solution exists for all $t \ge 0$, stays in $\mathbb{R}^3_{>0}$ and is bounded, and:

1. if $\alpha + \beta < 2$, then $\mathbf{x}(t) \to \mathbf{x}^*$;
2. if $\alpha + \beta = 2$, $\alpha \ne \beta$ and $\mathbf{x}(0)$ is not on the diagonal, then $\omega(\mathbf{x}(0))$ is the closed curve $\Gamma_c = \{ \mathbf{x} \in \mathbb{R}^3_{>0} : S = 1, \ P = c \}$, and $\Gamma_c$ is a periodic orbit;
3. if $\alpha + \beta > 2$ and $\mathbf{x}(0)$ is not on the diagonal, then $P(\mathbf{x}(t)) \to 0$;
4. if $\alpha + \beta > 2$, $\beta < 1 < \alpha$ and $\mathbf{x}(0)$ is not on the diagonal, then $\omega(\mathbf{x}(0)) = \Gamma$.
:::

The plan of the proof has four steps.

1. Bound $S$ above and below. This gives the global existence and a compact set for the limit sets.
2. For $\alpha + \beta < 2$, use $V$ in LaSalle's principle.
3. For $\alpha + \beta = 2$, the plane $S = 1$ attracts, and $V$ is constant. A level curve of $P$ in the plane is a closed curve without equilibria.
4. For $\alpha + \beta > 2$, $V$ falls to $0$. Then a box near each saddle lets the solution out only toward the next saddle.

::: proof
Step 1. Bounds. As in @sec:lvco-averages, the solution stays in $\mathbb{R}^3_{>0}$ while it exists. Since $0 \le Q \le S^2/3$, the lemma gives $S - c_2 S^2 \le S' \le S - c_1 S^2$ with $c_1 = \min(1, (1 + \alpha + \beta)/3)$ and $c_2 = \max(1, (1 + \alpha + \beta)/3)$. So $S' < 0$ where $S > 1/c_1$, and $S' > 0$ where $S < 1/c_2$. Let $s_1 = \min(S(0), 1/c_2)$ and $s_2 = \max(S(0), 1/c_1)$. Then $s_1 \le S(t) \le s_2$ while the solution exists. The compact set $K = \{ \mathbf{x} \ge \mathbf{0} : s_1 \le S \le s_2 \}$ holds the solution, so it exists for all $t \ge 0$ by @thm:exu-blowup. By @thm:pbt-limit-set, $\omega(\mathbf{x}(0))$ is a nonempty, compact, invariant subset of $K$, and it misses the origin.

Step 2. Let $\alpha + \beta < 2$. Then $V$ does not decrease along solutions. The set $\Omega = \{ \mathbf{x} \in K : V(\mathbf{x}) \ge c \}$ is compact, it lies in $\mathbb{R}^3_{>0}$ since $P \ge c s_1^3 > 0$ on it, and it is positively invariant. Apply @thm:lyap-lasalle to $-V$ on $\mathbb{R}^3_{>0}$ and $\Omega$. The derivative of $V$ vanishes only on the diagonal. On the diagonal, a solution other than $\mathbf{x}^*$ tends to $0$ or grows without bound as $t$ decreases, so it leaves $\Omega$. So the largest invariant subset is $\{ \mathbf{x}^* \}$, and $\mathbf{x}(t) \to \mathbf{x}^*$.

Step 3. Let $\alpha + \beta = 2$ and $\alpha \ne \beta$. Then $S' = S - S^2$, so $S(t) \to 1$, and $V$ is constant. Let $\mathbf{x}(0)$ be off the diagonal, so $c < 1/27$. By continuity, $\omega(\mathbf{x}(0)) \subseteq \Gamma_c$. The plane $S = 1$ is invariant, and so is $\Gamma_c$. In the open triangle $\Delta = \{ S = 1, \ \mathbf{x} > \mathbf{0} \}$ the function $g = \ln x_1 + \ln x_2 + \ln x_3$ is strictly concave. It has its maximum $\ln(1/27)$ at the centre $\mathbf{m} = \mathbf{x}^* = (1, 1, 1)/3$, and it tends to $-\infty$ at the edges. On each ray from $\mathbf{m}$ in $\Delta$, $g$ decreases strictly from $\ln(1/27)$ to $-\infty$. So each ray meets $\Gamma_c = \{ g = \ln c \}$ in one point, and $\Gamma_c$ is a closed curve around $\mathbf{m}$.

An equilibrium in $\mathbb{R}^3_{>0}$ solves $(I + \alpha C + \beta C^2) \mathbf{x} = (1, 1, 1)$, where $C$ is the matrix of the shift. The eigenvalues of $C$ are $1$, $\omega = e^{2\pi i/3}$ and $\bar\omega$. So the matrix has the eigenvalues $3$, $1 + \alpha \omega + \beta \bar\omega$ and its conjugate, with the imaginary part $\pm \sqrt3 (\alpha - \beta)/2 \ne 0$. So $\mathbf{x}^*$ is the only equilibrium in $\mathbb{R}^3_{>0}$, and it is not on $\Gamma_c$. (For $\alpha = \beta = 1$ each point with $S = 1$ is an equilibrium.) Let $\mathbf{z} \in \Gamma_c$. The field $\mathbf{f}(\mathbf{z}) \ne \mathbf{0}$ is tangent to $\Gamma_c$, so $\nabla g(\mathbf{z}) \cdot \mathbf{f}(\mathbf{z}) = 0$. By concavity, $\nabla g(\mathbf{z}) \cdot (\mathbf{m} - \mathbf{z}) \ge g(\mathbf{m}) - g(\mathbf{z}) > 0$. So $\mathbf{f}(\mathbf{z})$ is never parallel to $\mathbf{z} - \mathbf{m}$. Let $\theta$ be the angle of $\mathbf{z} - \mathbf{m}$ in the plane. Along solutions on $\Gamma_c$, $\theta'$ is a continuous function on the compact connected curve, and it is never $0$. So it has one sign, and $\lvert \theta' \rvert \ge \mu > 0$. A solution on $\Gamma_c$ turns once around $\mathbf{m}$ within the time $2\pi/\mu$ and comes back to its ray, that is, to its start. On the way it meets every ray, so $\Gamma_c$ is one periodic orbit. The invariant set $\omega(\mathbf{x}(0))$ contains an orbit in $\Gamma_c$, so it equals $\Gamma_c$.

Step 4. Let $\alpha + \beta > 2$, and let $\mathbf{x}(0)$ be off the diagonal. The diagonal is invariant, so the solution never meets it, and $V$ decreases strictly. Let $v$ be the limit of $V(\mathbf{x}(t))$. Then $V = v$ on $\omega(\mathbf{x}(0))$, since $S \ge s_1 > 0$ there. If $v > 0$, then $\omega(\mathbf{x}(0))$ is an invariant subset of $\mathbb{R}^3_{>0}$ on which $V$ is constant, so it lies on the diagonal, where $V = 1/27 > V(\mathbf{x}(0)) > v$. This is false, so $v = 0$, and $P \le s_2^3 V \to 0$. This proves part 3.

For part 4, let also $\beta < 1 < \alpha$, and write $\omega = \omega(\mathbf{x}(0))$. First, $\omega \subseteq \Gamma$. Let $\mathbf{z} \in \omega$. Since $P = 0$ on $\omega$, $\mathbf{z}$ lies on a face. If $\mathbf{z} = s \mathbf{e}_i$ with $s > 0$, then the backward solution of $\mathbf{z}$ runs on the axis with $s' = s(1 - s)$. For $s \ne 1$ it tends to $0$ or grows without bound, so it leaves the compact set $\omega$, which contains it. So $s = 1$. Let $\mathbf{z} \in F$. The backward solution stays in $\omega \cap F$. In reversed time the face system is cooperative, so this solution has a limit $\mathbf{p}$ by @cor:lvco-planar-convergence, an equilibrium of the face in $\omega$. The face has no inner equilibrium, and $\mathbf{p} \ne \mathbf{0}$. Since $\mathbf{e}_2$ is a stable sink of the face by @thm:lzn-attracting, no orbit in $F$ comes from it, as in Step 4 of the proof of @thm:lvco-rosenzweig. So $\mathbf{p} = \mathbf{e}_1$, and $\mathbf{z} \in \gamma_{12}$ by @lem:lvco-face-connection. The other faces follow by the shift.

Next, $\omega$ contains some $\mathbf{e}_i$: a point of $\omega$ is either some $\mathbf{e}_i$, or it lies on an orbit $\gamma_{i, i+1}$ whose closure lies in $\omega$ and contains $\mathbf{e}_{i+1}$. By the shift we can take $\mathbf{e}_1 \in \omega$.

Last, $\mathbf{e}_1 \in \omega$ gives $\gamma_{12} \subseteq \omega$. Choose $0 < \delta < \min(1 - 1/\alpha, 1/\beta - 1)$, and then $0 < \eta < 1$ with $(\alpha + \beta) \eta < \delta$ and $\kappa = 1 - (1 + \alpha) \eta - \beta (1 + \delta) > 0$. Let $N = \{ \mathbf{x} \ge \mathbf{0} : \lvert x_1 - 1 \rvert \le \delta, \ x_2 \le \eta, \ x_3 \le \eta \}$. In $N$ we have $x_2' \ge \kappa x_2$ and $x_3' \le x_3 (1 - \alpha(1 - \delta)) < 0$. At $x_1 = 1 + \delta$ we have $x_1' < 0$, and at $x_1 = 1 - \delta$ we have $x_1' \ge x_1 (\delta - (\alpha + \beta) \eta) > 0$. So a solution in $N$ can leave $N$ only through the side $x_2 = \eta$, and it must leave, since $x_2$ grows at least like $e^{\kappa t}$.

There are times $t_k \to \infty$ with $\lvert x_1(t_k) - 1 \rvert < \delta$, $x_2(t_k) < \eta$ and $x_3(t_k) < \eta$. Let $\tau_k$ be the supremum of the times $t \ge t_k$ with $\mathbf{x}(s) \in N$ for all $s \in [t_k, t]$. It is finite, and $x_2(\tau_k) = \eta$. A subsequence of $\mathbf{x}(\tau_k)$ tends to a point $\mathbf{z} \in \omega \subseteq \Gamma$ with $z_2 = \eta$ and $z_1 \ge 1 - \delta > 0$. The points $\mathbf{e}_i$, $\gamma_{23}$ and $\gamma_{31}$ have $x_2 \in \{0, 1\}$ or $x_1 = 0$, so $\mathbf{z} \in \gamma_{12}$. So $\omega$ contains $\gamma_{12}$ and $\mathbf{e}_2$. By the shift it contains $\gamma_{23}$, $\mathbf{e}_3$ and $\gamma_{31}$. So $\omega = \Gamma$.
:::

Part 2 gives periodic orbits of a competitive system in $\mathbb{R}^3$, which @cor:lvco-planar-convergence forbids in the plane. In part 4 the solution has no limit.

::: example ex:lvco-cyclic-three (Three pairs of numbers)
We start at $(0.3, 0.2, 0.1)$, where $V = 0.006/0.216 = 0.0277778$, and solve with the step $h = 0.01$ up to $t = 200$. The numbers $\alpha$ and $\beta$ are invented.

1. $\alpha = 0.8$, $\beta = 0.6$, with $\alpha + \beta = 1.4$. At $t = 200$ each coordinate is $0.41667 = 1/2.4$, the value of $\mathbf{x}^*$, and $V = 0.037037 = 1/27$.
2. $\alpha = 1.3$, $\beta = 0.7$, with $\alpha + \beta = 2$. At $t = 200$ the solution is at $(0.29636, 0.52516, 0.17848)$, with $S = 1.000000$ and $V = 0.0277778$, the value at the start.
3. $\alpha = 1.4$, $\beta = 0.8$, with $\alpha + \beta = 2.2$. At $t = 200$ the solution is at $(0.91397, 0.074405, 1.0539 \times 10^{-12})$, near $\mathbf{e}_1$, with $V = 7.42 \times 10^{-14}$. @fig:lvco-cyclic shows the solutions of parts 1 and 3.

The program computes the derivative of $V$ by @eq:lvco-cyclic-identity and by the quotient rule. At $1000$ random points with $\alpha, \beta < 3$ and coordinates below $2$, the two values differ by at most $3.57 \times 10^{-16}$.
:::

```go file=examples/C23/competition/cyclic.go region=identity
// Ratio returns P/S^3 with P = x1 x2 x3 and S = x1 + x2 + x3, and its derivative
// along the cyclic system by the identity of the section on three competitors,
// (P/S^4)(1 - (alpha + beta)/2) times the sum of (x_i - x_j)^2 over i < j.
func Ratio(alpha, beta float64, x []float64) (r, dr float64) {
    s := x[0] + x[1] + x[2]
    p := x[0] * x[1] * x[2]
    q := sq(x[0]-x[1]) + sq(x[1]-x[2]) + sq(x[2]-x[0])
    return p / (s * s * s), p / (s * s * s * s) * (1 - (alpha+beta)/2) * q
}
```

::: figure fig:lvco-cyclic {fig=c23-lvco-cyclic width=0.6}
Two solutions from $(0.3, 0.2, 0.1)$, drawn in the triangle of the points $\mathbf{x}/S$. For $\alpha = 0.8$ and $\beta = 0.6$ the solution moves in to the centre. For $\alpha = 1.4$ and $\beta = 0.8$ it winds out toward the edges; the picture shows it up to $t = 45$.
:::

## Longer and longer waits

For $\alpha = 1.4$ and $\beta = 0.8$, a solution near $\Gamma$ stays a long time near each saddle and then moves fast to the next one. @fig:lvco-times shows the logarithms of the three sizes up to $t = 400$. Call a visit to $\mathbf{e}_i$ a time interval during which $x_i > 1/2$. From $(0.3, 0.2, 0.1)$ with the step $h = 0.001$, the program `Visits` finds seven visits up to $t = 400$, in the order $\mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1, \mathbf{e}_2$ and so on. A run in the variables $u_i = \ln x_i$, which keeps the tiny sizes accurate, with the same step up to $t = 1230$, gives the same seven lengths and two more.

| visit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| length | 9.701 | 14.001 | 19.066 | 28.009 | 45.640 | 80.867 | 151.320 | 292.225 | 574.035 |
| smallest $\ln x_j$ at the end | $-2.42$ | $-3.43$ | $-5.24$ | $-8.77$ | $-15.8$ | $-29.9$ | $-58.1$ | $-114$ | $-227$ |

The second row gives the smallest of $\ln x_1, \ln x_2, \ln x_3$ at the end of each visit. It belongs to the species that the solution left one visit before. The ratios of the lengths are $1.44, 1.36, 1.47, 1.63, 1.77, 1.87, 1.93, 1.96$. They tend to $2 = (\alpha - 1)/(1 - \beta)$. Here is a reason, which is not a proof. Near $\mathbf{e}_1$, $x_2$ grows at the rate $1 - \beta$ and $x_3$ falls at the rate $\alpha - 1$. If $x_2$ arrives at the level $e^{-L}$, it needs the time $L/(1 - \beta)$ to grow. In that time $\ln x_3$ falls by $L (\alpha - 1)/(1 - \beta)$. So the depth, and with it the next wait, grows by the factor $(\alpha - 1)/(1 - \beta)$. @exr:lvco-waiting-times asks for the details. The ninth visit ends at $t = 1229.740$.

::: figure fig:lvco-times {fig=c23-lvco-times width=0.9}
The logarithms $\ln x_1, \ln x_2, \ln x_3$ for $\alpha = 1.4$ and $\beta = 0.8$ from $(0.3, 0.2, 0.1)$, against $t$. Each species in turn stays near $0$, while the others fall to deeper and deeper minima, and the waits about double.
:::

For a real population a size of $e^{-58}$ means extinction: the model leaves out that numbers are whole. @prop:lvco-averages does not apply, since the solution has no positive lower bound, and @exr:lvco-cyclic-averages suggests, by a simple model of the visits, that its time averages do not converge. We do not prove this for the system itself.

::: pitfall pit:lvco-diagonal (A start on the diagonal)
Part 3 of @thm:lvco-may-leonard needs the start off the diagonal. Take $\alpha = 1.4$ and $\beta = 0.8$ and the start $(0.2, 0.2, 0.2)$. The solution stays on the diagonal and tends to $\mathbf{x}^* = (0.3125, 0.3125, 0.3125)$, so $P \to 0.3125^3 = 0.0305$, not $0$. Here $\alpha + \beta > 2$ and the start is positive, so only that hypothesis fails. By part 3, no start off the diagonal tends to $\mathbf{x}^*$.
:::

::: check chk:lvco-may-leonard
1. For $\alpha = 0.5$ and $\beta = 1$, which part of @thm:lvco-may-leonard applies, and what is the limit?
2. For $\alpha = 1.3$ and $\beta = 0.7$, find the closed curve that is the limit set of the solution from $(0.5, 0.25, 0.25)$.
3. For $\alpha = 1.9$ and $\beta = 0.4$, check that part 4 applies, and compute the factor $(\alpha - 1)/(1 - \beta)$.
:::
