---
title: Coefficients that change with time
---

Take the scalar system $x' = t u$ on $[0, 1]$. At $t = 0$ the control has no effect, since its coefficient vanishes. A moment later it acts, and $\int_0^1 s^2 \, ds = 1/3 > 0$ shows, as below, that each move is possible. A test at the single time $0$ must look at derivatives of the coefficient. This section gives the Gramian test for coefficients that change with time, a test with derivatives at one time, and the use of both for nonlinear systems.

## The Gramian on an interval

Let $t_0 < t_1$, and let $A(t)$ and $B(t)$ be real matrices of the sizes $n \times n$ and $n \times m$ whose entries are bounded and measurable on $[t_0, t_1]$. Consider
$$ x' = A(t) x + B(t) u , \qquad U = \mathbb{R}^m . $$ {#eq:ctrb-tv-system}
For each admissible $u$ the data are integrable, so by @prop:fbck-linear there is exactly one solution with $x(t_0) = x^0$, and with the [[principal-matrix-solution|principal matrix]] $\Phi$,
$$ x(t_1) = \Phi(t_1, t_0) x^0 + \int_{t_0}^{t_1} \Phi(t_1, s) B(s) u(s) \, ds . $$
The system is controllable on $[t_0, t_1]$ if for each two states $x^0$ and $x^1$ an admissible control steers $x(t_0) = x^0$ to $x(t_1) = x^1$.

::: proposition prop:ctrb-interval (The Gramian on an interval) {lean="none: no Lean tie is planned"}
The system @eq:ctrb-tv-system is controllable on $[t_0, t_1]$ if and only if the matrix
$$ W(t_0, t_1) = \int_{t_0}^{t_1} \Phi(t_1, s) B(s) B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} \, ds $$ {#eq:ctrb-tv-gramian}
is invertible. Then $u(s) = B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} W(t_0, t_1)^{-1} d$ with $d = x^1 - \Phi(t_1, t_0) x^0$ steers $x^0$ to $x^1$.
:::

::: proof
The function $\Phi$ is continuous, so the integrand is bounded and measurable, and $W = W(t_0, t_1)$ exists. As in @eq:ctrb-gramian-form, $v^{\mathsf T} W v = \int_{t_0}^{t_1} |B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} v|^2 \, ds$. Write $Lu = \int_{t_0}^{t_1} \Phi(t_1, s) B(s) u(s) \, ds$.

If $W$ is invertible, the control of the statement is bounded and measurable, hence admissible, and $Lu = W W^{-1} d = d$. So it steers $x^0$ to $x^1$.

If $W$ is not invertible, take $w \ne 0$ with $Ww = 0$. Then $w^{\mathsf T} W w = 0$, so $w^{\mathsf T} \Phi(t_1, s) B(s) = 0$ for almost every $s$, and $w^{\mathsf T} Lu = 0$ for each $u$. From $x^0 = 0$ each reachable point is orthogonal to $w$, so the point $w$ is not reached.
:::

For constant $A$ and $B$ on $[0, T]$ we have $\Phi(T, s) = e^{A(T - s)}$, and the substitution $r = T - s$ gives $W(0, T) = W_T$. The proposition contains @thm:ctrb-kalman (b), with one $T$.

## A test with derivatives

The Gramian needs $\Phi$, which we rarely know in closed form. For smooth data there is a test at one time. Let $A$ and $B$ be $C^\infty$ on an open interval $J$ that contains $[t_0, t_1]$, and define
$$ B_0 = B , \qquad B_{i+1} = A B_i - B_i' \qquad (i \ge 0) . $$ {#eq:ctrb-silverman-matrices}
For constant $A$ and $B$ this gives $B_i = A^i B$, the blocks of $\mathcal{C}(A, B)$.

Plan of the proof. The derivatives of $s \mapsto \Phi(t_1, s) B(s)$ are, up to sign, $\Phi(t_1, s) B_i(s)$. If the system is not controllable, a row vector $w \ne 0$ kills $\Phi(t_1, s) B(s)$ on the whole interval, so it kills all derivatives at $\bar t$. For the converse, a vector that kills all $B_i(\bar t)$ gives an analytic function whose derivatives all vanish at $\bar t$, and such a function vanishes on $J$.

::: theorem thm:ctrb-silverman (Controllability from derivatives at one time) {lean="none: no Lean tie is planned"}
Let $A$ and $B$ be $C^\infty$ on an open interval $J \supseteq [t_0, t_1]$.

1. If $\operatorname{rank} [B_0(\bar t), B_1(\bar t), \dots, B_k(\bar t)] = n$ for one $\bar t \in [t_0, t_1]$ and one $k$, then @eq:ctrb-tv-system is controllable on $[t_0, t_1]$.
2. Let the entries of $A$ and $B$ be real analytic on $J$, and let the system be controllable on $[t_0, t_1]$. Then for each $\bar t \in J$ there is a $k$ with $\operatorname{rank} [B_0(\bar t), \dots, B_k(\bar t)] = n$.
:::

::: proof
Step 1, the derivatives. By @prop:fbck-linear, $s \mapsto \Phi(t_1, s) = \Phi(s, t_1)^{-1}$ is continuous. Here $\Phi(\cdot, t_1)$ has the continuous derivative $A \Phi$, so it is $C^1$, and so is its inverse. The rule $\partial_s \Phi(t_1, s) = -\Phi(t_1, s) A(s)$ of @prop:fbck-linear then holds for all $s$, as both sides are continuous. By induction $\Phi(t_1, \cdot)$ is $C^\infty$ on $J$, and
$$ \frac{d}{ds} \big[ \Phi(t_1, s) B_i(s) \big] = -\Phi(t_1, s) A(s) B_i(s) + \Phi(t_1, s) B_i'(s) = -\Phi(t_1, s) B_{i+1}(s) . $$
So $g_w(s) = w^{\mathsf T} \Phi(t_1, s) B(s)$ has the derivatives $g_w^{(i)}(s) = (-1)^i w^{\mathsf T} \Phi(t_1, s) B_i(s)$ for each row vector $w^{\mathsf T}$.

Step 2, part 1. Let the system be not controllable. The proof of @prop:ctrb-interval gives $w \ne 0$ with $g_w = 0$ almost everywhere on $[t_0, t_1]$, hence everywhere there, since $g_w$ is continuous. Then all derivatives of $g_w$ vanish on $(t_0, t_1)$, and by continuity on $[t_0, t_1]$. At $\bar t$ this says that $z^{\mathsf T} = w^{\mathsf T} \Phi(t_1, \bar t)$ satisfies $z^{\mathsf T} B_i(\bar t) = 0$ for all $i$. Since $\Phi(t_1, \bar t)$ is invertible, $z \ne 0$, and the rank at $\bar t$ is less than $n$ for each $k$.

Step 3, part 2. Let $\bar t \in J$ have rank less than $n$ for each $k$. The spans of the columns of $B_0(\bar t), \dots, B_k(\bar t)$ grow with $k$, so they stop at a proper subspace, and some $z \ne 0$ is orthogonal to all of them. Put $w^{\mathsf T} = z^{\mathsf T} \Phi(\bar t, t_1)$. Then $w^{\mathsf T} \Phi(t_1, \bar t) = z^{\mathsf T}$, and by Step 1 all derivatives of $g = g_w$ vanish at $\bar t$. The transpose $\Psi(s) = \Phi(t_1, s)^{\mathsf T}$ solves $\Psi' = -A(s)^{\mathsf T} \Psi$. At each $c \in J$ the entries of $A$ are power series in $s - c$ that converge for $|s - c| < R_c$, where we choose $R_c > 0$ so small that $(c - R_c, c + R_c) \subseteq J$. By @thm:frob-analytic, after the shift $t = s - c$, the entries of $\Psi$ are power series that converge on $(c - R_c, c + R_c)$. So $g$, made of sums and products of such series, is an [[analytic-function|analytic function]] on $J$. Let $Z$ be the set of $s \in J$ at which all derivatives of $g$ vanish. It contains $\bar t$, and it is closed in $J$, as each $g^{(i)}$ is continuous. It is open: at $s \in Z$ the power series of $g$ about $s$ has the coefficients $g^{(i)}(s)/i! = 0$ by @cor:ps-smooth, so $g = 0$ near $s$. Since $J$ is an interval, $Z = J$. So $g = 0$ on $[t_0, t_1]$, $w^{\mathsf T} W(t_0, t_1) w = 0$ with $w \ne 0$, and by @prop:ctrb-interval the system is not controllable.
:::

::: example ex:ctrb-t-u (The system x' = t u)
Here $n = m = 1$, $A = 0$ and $B(t) = t$. Then $B_0(t) = t$ and $B_1(t) = -B_0'(t) = -1$. At $\bar t = 0$ the first matrix vanishes, but $[B_0(0), B_1(0)] = [0, -1]$ has rank $1$. So the system is controllable on $[0, 1]$, on $[-1, 1]$, and on each interval that contains $0$. Directly, $\Phi = 1$ and $W(0, 1) = \int_0^1 s^2 \, ds = 1/3$, $W(-1, 1) = 2/3$.
:::

Part 2 needs analytic data. A $C^\infty$ function $b$ that vanishes for $t \le 0$ and is positive for $t > 0$ gives the system $x' = b(t) u$, controllable on $[-1, 1]$, while all $B_i(0)$ vanish. The exercises carry this out.

## Nonlinear systems near a solution

Let $X \subseteq \mathbb{R}^n$ be open and $f : X \times \mathbb{R}^m \to \mathbb{R}^n$ of class $C^1$. Let $\bar u$ be admissible on $[0, T]$ and $\bar x$ the solution of $x' = f(x, \bar u)$ on $[0, T]$. The linearization along $(\bar x, \bar u)$ is @eq:ctrb-tv-system with
$$ A(t) = D_x f(\bar x(t), \bar u(t)) , \qquad B(t) = D_u f(\bar x(t), \bar u(t)) . $$
These entries are bounded and measurable: $D f$ is continuous, and $(\bar x(t), \bar u(t))$ stays in a compact set for almost every $t$.

::: corollary cor:ctrb-local (Local controllability along a solution) {lean="none: no Lean tie is planned"}
Let $U = \mathbb{R}^m$, and let the linearization along $(\bar x, \bar u)$ be controllable on $[0, T]$. Then for each $\varepsilon > 0$ the endpoints $x(T)$ of the solutions from $x(0) = \bar x(0)$ with the controls $u$, $\lVert u - \bar u \rVert_\infty < \varepsilon$, that exist on $[0, T]$ fill a neighbourhood of $\bar x(T)$. The same holds when $U \ne \mathbb{R}^m$ contains the open ball of radius $\rho > 0$ about $\bar u(t)$ for almost every $t$, for each $\varepsilon \le \rho$.
:::

::: proof
Let $M = W(0, T)$ be the Gramian @eq:ctrb-tv-gramian of the linearization. It is invertible by @prop:ctrb-interval. Put $v_i(s) = B(s)^{\mathsf T} \Phi(T, s)^{\mathsf T} M^{-1} e_i$ for $i = 1, \dots, n$. These are bounded measurable functions, so they lie in $L^\infty(0, T; \mathbb{R}^m)$. By @thm:fbck-variational the set $\Omega$ of pairs whose solution exists on $[0, T]$ is open in $\mathbb{R}^n \times L^\infty$, and the endpoint map $E_T$ is $C^1$ on $\Omega$. The map $G(c) = (\bar x(0), \bar u + \sum_i c_i v_i)$ from $\mathbb{R}^n$ to $\mathbb{R}^n \times L^\infty$ is affine and continuous, with $G(0) \in \Omega$. So
$$ O = \Big\{ c \in G^{-1}(\Omega) : \Big\lVert \sum_i c_i v_i \Big\rVert_\infty < \varepsilon \Big\} $$
is open in $\mathbb{R}^n$ and contains $0$. The map $F = E_T \circ G$ is $C^1$ on $O$ by the chain rule. By @eq:fbck-endpoint-derivative,
$$ DF(0) e_i = DE_T(\bar x(0), \bar u)(0, v_i) = \int_0^T \Phi(T, s) B(s) B(s)^{\mathsf T} \Phi(T, s)^{\mathsf T} M^{-1} e_i \, ds = e_i , $$
so $DF(0) = I$. Now @thm:inverse-function applies to $F$ on the open set $O$ at $0$: there are open sets $V \ni 0$ in $O$ and $W \ni F(0) = \bar x(T)$ with $F(V) = W$. Each point of $W$ is the endpoint for a control $\bar u + \sum_i c_i v_i$ with $c \in O$, which is within $\varepsilon$ of $\bar u$.

If $U$ contains the balls of radius $\rho$ and $\varepsilon \le \rho$, these controls take values in $U$ almost everywhere, and the same proof applies.
:::

At an equilibrium, with $f(\bar x, \bar u) = 0$ and constant $\bar x$ and $\bar u$, the matrices $A$ and $B$ are constant, and the hypothesis is the Kalman rank condition. By @thm:ctrb-kalman it then holds on each interval $[0, T]$. So for each $T > 0$, however short, the states that are reached from $\bar x$ at the time $T$ fill a neighbourhood of $\bar x$. Chapter 11 uses the corollary along a curve that is not constant.

::: example ex:ctrb-swinging-pendulum (A swinging pendulum)
The pendulum $x_1' = x_2$, $x_2' = -\sin x_1 + u$ has the linearization along each solution $(\bar x, \bar u)$
$$ A(t) = \begin{bmatrix} 0 & 1 \\ -\cos \bar x_1(t) & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
Here $B_0 = (0, 1)^{\mathsf T}$ and $B_1 = A B_0 - B_0' = (1, 0)^{\mathsf T}$ at each time, whatever $\bar x$ is. For $\bar u = 0$ the solution exists for all $t$, as $|x'| \le |x| + 1$. It is $C^\infty$, since the equation gives each derivative through lower ones, so $A$ is $C^\infty$ and part 1 of @thm:ctrb-silverman applies. So the linearization is controllable on each interval, and @cor:ctrb-local says that small changes of the control move the end of each swing to all points near it. @fig:ctrb-tube shows this for the swing from $(1, 0)$.
:::

::: figure fig:ctrb-tube {fig=c24-ctrb-tube width=0.8}
The pendulum $x_1' = x_2$, $x_2' = -\sin x_1 + u$ from $(1, 0)$ on $[0, 2]$. (a) The swing $\bar x$ with $u = 0$ and four swings with nearby controls $u = \sum_i c_i v_i$, $|c| = 0.1$. (b) Near $\bar x(2)$, the ends of the swings for all $c$ with $|c| = 0.05$ and $|c| = 0.1$. They are closed curves around $\bar x(2)$, so the ends fill a neighbourhood.
:::

::: check chk:ctrb-time-varying
1. Compute $B_0$, $B_1$ and $B_2$ for $A = 0$ and $B(t) = (1, t)^{\mathsf T}$, and decide controllability on $[0, 1]$.
2. Why does @thm:ctrb-silverman give no information for $x' = t^2 u$ at $\bar t = 0$ with $k = 1$? Which $k$ works?
3. In @cor:ctrb-local with $U = [-1, 1]$ and $\bar u = 0$, which $\varepsilon$ are allowed?
:::
