---
title: Reachable sets and the Gramian
---

Take the cart $x_1' = x_2$, $x_2' = u$ of Chapter 1, the double integrator, at rest at $x = (1, 0)$. A push back and then an equal push forward brings it to rest at $0$ in each time $T > 0$. Many controls do this, and one of them uses the least energy $\int_0^T u^2 \, dt$. This section finds all states that a linear system reaches in the time $T$, and the control of least energy for each of them.

Throughout this chapter $A$ is a real $n \times n$ matrix and $B$ a real $n \times m$ matrix, with $n, m \ge 1$, and the system is
$$ x' = Ax + Bu , \qquad U = \mathbb{R}^m . $$ {#eq:ctrb-system}
It is a control system in the sense of @def:fbck-control-system. Its admissible controls on $[0, T]$ are the measurable functions $u : [0, T] \to \mathbb{R}^m$ that are bounded outside a set of measure zero (@def:fbck-admissible). We write $|\cdot|$ for the Euclidean norm, and we call $(A, B)$ a pair.

## The solution formula

Let $u$ be integrable on $[0, T]$. Then $b(t) = Bu(t)$ is integrable, and by @prop:fbck-linear the equation @eq:ctrb-system has exactly one solution with $x(0) = x^0$. Its principal matrix is $\Phi(t, s) = e^{A(t - s)}$: by @prop:lsys-exp-derivative the function $t \mapsto e^{A(t - s)}$ solves $\partial_t \Phi = A \Phi$ with the value $I$ at $t = s$, and part 1 of @prop:fbck-linear, applied to each column, says that there is only one such solution. So @eq:fbck-variation reads
$$ x(t) = e^{At} x^0 + \int_0^t e^{A(t - s)} B u(s) \, ds . $$ {#eq:ctrb-solution}
A control $u$ steers $x^0$ to $x^1$ in the time $T$ if this solution has $x(T) = x^1$.

::: definition def:ctrb-reachable (Reachable set) {lean="none: no Lean tie is planned"}
Let $T > 0$ and $x^0 \in \mathbb{R}^n$. The **reachable set** $R_T(x^0)$ is the set of the points $x(T)$, where $x$ is the solution of @eq:ctrb-system with $x(0) = x^0$ and $u$ runs over the admissible controls on $[0, T]$.
:::

::: definition def:ctrb-controllable (Controllable pair) {lean="none: no Lean tie is planned"}
The pair $(A, B)$ is controllable if for each two states $x^0$ and $x^1$ there are a time $T > 0$ and an admissible control on $[0, T]$ that steers $x^0$ to $x^1$ in the time $T$. This property is the **controllability** of the pair.
:::

::: definition def:ctrb-gramian (Controllability Gramian) {lean="none: no Lean tie is planned"}
For $T > 0$ the **controllability Gramian** of $(A, B)$ is the $n \times n$ matrix
$$ W_T = \int_0^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds . $$ {#eq:ctrb-gramian}
The controllability matrix of the pair is the $n \times nm$ matrix $\mathcal{C}(A, B) = [B, AB, \dots, A^{n-1} B]$.
:::

The integrand of @eq:ctrb-gramian is continuous, so $W_T$ exists. It is symmetric, and since $(e^{As})^{\mathsf T} = e^{A^{\mathsf T} s}$,
$$ v^{\mathsf T} W_T v = \int_0^T \big| B^{\mathsf T} e^{A^{\mathsf T} s} v \big|^2 \, ds \ge 0 \qquad \text{for all } v \in \mathbb{R}^n . $$ {#eq:ctrb-gramian-form}
So $W_T$ is [[positive-semidefinite|positive semidefinite]].

## The reachable set

::: theorem thm:ctrb-image (The reachable set is a subspace) {lean="none: no Lean tie is planned"}
Let $T > 0$. Then
$$ R_T(0) = \operatorname{im} W_T = \operatorname{im} \mathcal{C}(A, B) , \qquad R_T(x^0) = e^{AT} x^0 + R_T(0) . $$
The controls $u$ in $L^2(0, T; \mathbb{R}^m)$ also give solutions, by @eq:ctrb-solution, and they reach from $0$ the same set $R_T(0)$.
:::

::: proof
For $u \in L^2(0, T; \mathbb{R}^m)$ Hölder's inequality (@thm:lsp-holder) gives $\int_0^T |u| \le \sqrt{T} \lVert u \rVert_2$. So $u$ is integrable, and @eq:ctrb-solution holds. Put
$$ Lu = \int_0^T e^{A(T - s)} B u(s) \, ds , \qquad \text{so that} \qquad x(T) = e^{AT} x^0 + Lu . $$
This gives the formula for $R_T(x^0)$. Let $R^2$ be the set of the $Lu$ with $u \in L^2(0, T; \mathbb{R}^m)$. An admissible control on $[0, T]$ is bounded, so it is in $L^2$, and $R_T(0) \subseteq R^2$. We show $R^2 \subseteq \operatorname{im} \mathcal{C}(A, B) \subseteq \operatorname{im} W_T \subseteq R_T(0)$.

Step 1. Let $w^{\mathsf T} A^k B = 0$ for $k = 0, \dots, n - 1$. By @thm:minp-cayley-hamilton, $A^n$ is a combination of $I, A, \dots, A^{n-1}$, and by induction so is each $A^k$ with $k \ge n$. So $w^{\mathsf T} A^k B = 0$ for all $k \ge 0$, and $w^{\mathsf T} e^{Ar} B = \sum_k r^k w^{\mathsf T} A^k B / k! = 0$ for all $r$. Hence $w^{\mathsf T} Lu = 0$ for each $u$. Each $w$ orthogonal to $\operatorname{im} \mathcal{C}(A, B)$ is orthogonal to $R^2$, so $R^2 \subseteq \operatorname{im} \mathcal{C}(A, B)$.

Step 2. Since $W_T$ is symmetric, $\operatorname{im} W_T$ is the orthogonal complement of $\ker W_T$. Let $W_T w = 0$. Then $w^{\mathsf T} W_T w = 0$, and by @eq:ctrb-gramian-form the continuous function $g(s) = w^{\mathsf T} e^{As} B$ is $0$ on $[0, T]$. The entries of $g(s) = \sum_k s^k w^{\mathsf T} A^k B / k!$ are power series with an infinite radius. So $g$ is an [[analytic-function|analytic function]], and by @cor:ps-smooth its derivatives are continuous with $g^{(k)}(0) = w^{\mathsf T} A^k B$. All derivatives of $g$ vanish on $(0, T)$, so by continuity $w^{\mathsf T} A^k B = 0$ for all $k$. So $\ker W_T$ is orthogonal to $\operatorname{im} \mathcal{C}(A, B)$, and $\operatorname{im} \mathcal{C}(A, B) \subseteq (\ker W_T)^\perp = \operatorname{im} W_T$.

Step 3. Let $x = W_T v$. The control $u(s) = B^{\mathsf T} e^{A^{\mathsf T}(T - s)} v$ is continuous on $[0, T]$, so it is admissible. With $r = T - s$,
$$ Lu = \int_0^T e^{A(T - s)} B B^{\mathsf T} e^{A^{\mathsf T}(T - s)} v \, ds = \int_0^T e^{Ar} B B^{\mathsf T} e^{A^{\mathsf T} r} v \, dr = W_T v = x . $$
So $x \in R_T(0)$. The chain of inclusions closes, and all the sets are equal.
:::

So $R_T(0)$ is a linear subspace, the reachable space of the pair, and it is the same for each $T > 0$. A short time is enough to reach each point that a long time reaches. The price of a short time is the size of the control, as @sec:ctrb-cost shows.

## The control of least energy

::: theorem thm:ctrb-energy (The control of least energy) {lean="none: no Lean tie is planned"}
Let $T > 0$ with $W_T$ invertible. Let $x^0, x^1 \in \mathbb{R}^n$, and put $d = x^1 - e^{AT} x^0$. The control
$$ u^*(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} W_T^{-1} d $$ {#eq:ctrb-least-control}
steers $x^0$ to $x^1$ in the time $T$. Each $u \in L^2(0, T; \mathbb{R}^m)$ that does this satisfies
$$ \int_0^T |u|^2 \, dt = d^{\mathsf T} W_T^{-1} d + \int_0^T |u - u^*|^2 \, dt . $$ {#eq:ctrb-energy}
So $u^*$ has the least energy $d^{\mathsf T} W_T^{-1} d$, and each other control with this energy is equal to $u^*$ almost everywhere. For $d = 0$ the least energy is $0$, and only the controls that are $0$ almost everywhere reach it.
:::

::: proof
We use $L$ from the proof of @thm:ctrb-image and the inner product $\langle u, v \rangle = \int_0^T u^{\mathsf T} v \, dt$ of $L^2(0, T; \mathbb{R}^m)$. A control $u$ steers $x^0$ to $x^1$ exactly when $Lu = d$. Step 3 of that proof with $v = W_T^{-1} d$ gives $Lu^* = d$. For each $u \in L^2$, since $W_T^{-1}$ is symmetric,
$$ \langle u^*, u \rangle = \int_0^T d^{\mathsf T} W_T^{-1} e^{A(T - t)} B u(t) \, dt = d^{\mathsf T} W_T^{-1} L u . $$
If $Lu = d$, then $\langle u^*, u \rangle = d^{\mathsf T} W_T^{-1} d$. This holds also for $u = u^*$, so $\langle u^*, u - u^* \rangle = 0$, and
$$ \lVert u \rVert_2^2 = \lVert u^* + (u - u^*) \rVert_2^2 = \lVert u^* \rVert_2^2 + \lVert u - u^* \rVert_2^2 , \qquad \lVert u^* \rVert_2^2 = d^{\mathsf T} W_T^{-1} d . $$
This is @eq:ctrb-energy. Equality $\lVert u \rVert_2^2 = d^{\mathsf T} W_T^{-1} d$ holds exactly when $\int_0^T |u - u^*|^2 = 0$, that is, when $u = u^*$ almost everywhere. For $d = 0$ we get $u^* = 0$, so the least energy is $0$, and it is reached exactly by the controls that vanish almost everywhere.
:::

In the language of @thm:lsp-projection, $u^*$ is the point of the closed affine set $\{u : Lu = d\}$ nearest to $0$, and $u - u^*$ runs over the kernel of $L$. From $0$ the states of energy at most $1$ form the ellipsoid $x^{\mathsf T} W_T^{-1} x \le 1$. It grows with $T$, as @fig:ctrb-ellipses shows.

::: figure fig:ctrb-ellipses {fig=c24-ctrb-ellipses width=0.6}
The double integrator: the states $x$ that the controls with $\int_0^T u^2 \le 1$ reach from $0$, for $T = 0.5$, $1$, $1.5$ and $2$, from the inside out. Each set is the ellipse $x^{\mathsf T} W_T^{-1} x \le 1$. It is thin in the direction of the position $x_1$ when $T$ is small.
:::

::: example ex:ctrb-double-integrator (The double integrator from rest to rest)
For $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ the series of $e^{As}$ stops after two terms, so $e^{As} B = (s, 1)^{\mathsf T}$, and
$$ W_T = \int_0^T \begin{bmatrix} s^2 & s \\ s & 1 \end{bmatrix} ds = \begin{bmatrix} T^3/3 & T^2/2 \\ T^2/2 & T \end{bmatrix} , \qquad \det W_T = \frac{T^4}{12} . $$
To steer $x^0 = (1, 0)$ to $x^1 = 0$ we have $d = -e^{AT} x^0 = (-1, 0)$ and $W_T^{-1} d = (-12/T^3, 6/T^2)$. With $B^{\mathsf T} e^{A^{\mathsf T}(T - t)} = (T - t, 1)$,
$$ u^*(t) = -\frac{12 (T - t)}{T^3} + \frac{6}{T^2} = \frac{6 (2t - T)}{T^3} . $$
The cart is pushed back at first and forward at the end. Check by @eq:ctrb-solution: $x_2(T) = \int_0^T u^* = 0$ and $x_1(T) = 1 + \int_0^T (T - s) u^*(s) \, ds = 1 - 1 = 0$. The least energy is $d^{\mathsf T} W_T^{-1} d = 12 / T^3$.
:::

Without an invertible $W_T$ the formula has no meaning. For a $d$ in the image of $W_T$ the proof still works with any $v$ that has $W_T v = d$. Then $u(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} v$ is the only control of least energy, up to a null set, and this energy is $d^{\mathsf T} v$. For a $d$ outside the image, no control works. Take $A = 0$ and $B = e_1$ in $\mathbb{R}^2$. Then $W_T = \operatorname{diag}(T, 0)$, and $R_T(0)$ is the axis of $x_1$. The second coordinate never moves, and no control steers $0$ to $e_2$.

::: check chk:ctrb-gramian
1. For $x' = u$ in $\mathbb{R}^1$, compute $W_T$, the control $u^*$ that steers $0$ to $1$, and its energy.
2. Why is $R_T(0)$ a linear subspace, before any theorem? Use @eq:ctrb-solution.
3. In @ex:ctrb-double-integrator, at which time does $u^*$ change its sign, and what is $x_1$ at that time?
:::
