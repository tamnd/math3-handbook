---
title: The Picard-Lindelöf theorem
---

N1 proved the theorem of Picard and Lindelöf for one equation, on an interval that can be much shorter than the interval where $f$ is given (@thm:picard-lindelof). This section proves it for systems, on the whole interval, as the fixed point of a contraction.

On $\mathbb{R}^n$ we use the max norm $|y| = \max_i |y_i|$. All norms on $\mathbb{R}^n$ are equivalent (@prop:nsp-norms-equivalent), so a Lipschitz condition for one norm gives one for each other norm, with another constant. Let $f \colon [a, b] \times \mathbb{R}^n \to \mathbb{R}^n$ be continuous, and let $f$ satisfy a [Lipschitz condition]{.idx} in $y$ with the constant $L$:
$$ |f(t, y) - f(t, z)| \le L \, |y - z| \qquad \text{for all } t \in [a, b] \text{ and } y, z \in \mathbb{R}^n . $$ {#eq:cmap-lipschitz}
The initial value problem asks for a differentiable map $y \colon [a, b] \to \mathbb{R}^n$ with
$$ y'(t) = f(t, y(t)) \quad (a \le t \le b) , \qquad y(a) = y_0 . $$ {#eq:cmap-ivp}

## The integral equation

The space $C([a, b], \mathbb{R}^n)$ of continuous maps $[a, b] \to \mathbb{R}^n$, with the norm $\lVert y \rVert_\infty = \max_t |y(t)|$, is a Banach space. A sequence in it converges uniformly exactly when each coordinate does, and $C[a, b]$ is complete by @thm:nsp-ck-banach. The integral of a map $v \colon [a, b] \to \mathbb{R}^n$ is the vector of the integrals of its coordinates. For the max norm, $\big| \int_a^t v \big| \le \int_a^t |v|$, coordinate by coordinate.

A continuous map $y$ solves @eq:cmap-ivp exactly when
$$ y(t) = y_0 + \int_a^t f(s, y(s)) \, ds \qquad (a \le t \le b) . $$ {#eq:cmap-ivp-integral}
This is @lem:ode-integral-equation of N1, applied to each coordinate. So the solutions are the fixed points of the Picard operator $\Phi$, which sends $y \in C([a, b], \mathbb{R}^n)$ to the map
$$ \Phi y(t) = y_0 + \int_a^t f(s, y(s)) \, ds . $$
The map $s \mapsto f(s, y(s))$ is continuous, so $\Phi y$ is continuous by @thm:ftc-first. The iterates $\Phi^k y_0$ of the constant map $y_0$ are the Picard iterates of N1.

For two maps $y$ and $z$, @eq:cmap-lipschitz gives
$$ |\Phi y(t) - \Phi z(t)| \le \int_a^t L \, |y(s) - z(s)| \, ds \le L (t - a) \lVert y - z \rVert_\infty . $$ {#eq:cmap-picard-difference}
So $\Phi$ is a contraction for the max norm when $L(b - a) < 1$. On a longer interval this argument fails, and the bound @eq:cmap-picard-difference shows why: the difference of the images grows with $t - a$. A norm that counts the values near $b$ less than those near $a$ absorbs this growth.

## A weighted norm

::: definition def:cmap-weighted-norm (Weighted norm)
Let $K \ge 0$. The **weighted sup norm** on $C([a, b], \mathbb{R}^n)$ with the exponent $K$ is
$$ \lVert y \rVert_K = \max_{a \le t \le b} e^{-K(t - a)} \, |y(t)| . $$
:::

The weight is positive and continuous, so $\lVert \cdot \rVert_K$ is a norm. The weight lies between $e^{-K(b - a)}$ and $1$, so
$$ e^{-K(b - a)} \lVert y \rVert_\infty \le \lVert y \rVert_K \le \lVert y \rVert_\infty . $$ {#eq:cmap-weighted-equivalent}
The two norms are equivalent (@def:nsp-equivalent-norms). They have the same Cauchy sequences and the same limits, so $C([a, b], \mathbb{R}^n)$ is a Banach space for $\lVert \cdot \rVert_K$ too. @fig:cmap-weighted-norm shows how the weight acts on a function that grows like an exponential.

::: figure fig:cmap-weighted-norm {fig=n3-cmap-weighted-norm width=0.65}
The function $u(t) = e^t - 1 - t$ on $[0, 2]$, the weight $e^{-2t}$ and the product $e^{-2t} u(t)$. The max norm of $u$ is $e^2 - 3 \approx 4.39$, at the end $t = 2$. The weighted norm with $K = 2$ is the maximum $0.10$ of the product, near $t = 1.26$. The weight counts the values near $t = 2$ much less than those near $t = 0$.
:::

::: theorem thm:cmap-picard-lindelof (Picard-Lindelöf theorem)
Let $f \colon [a, b] \times \mathbb{R}^n \to \mathbb{R}^n$ be continuous and satisfy the Lipschitz condition @eq:cmap-lipschitz. Then for each $y_0 \in \mathbb{R}^n$ the initial value problem @eq:cmap-ivp has exactly one solution on $[a, b]$. The Picard iterates converge to it uniformly on $[a, b]$.
:::

::: proof
If $L = 0$, then $f$ does not depend on $y$, and $\Phi y$ is the same map for each $y$. This map is the solution. Let $L > 0$ and $K = 2L$. For $y, z \in C([a, b], \mathbb{R}^n)$ and $a \le s \le b$, the definition of the weighted norm gives $|y(s) - z(s)| \le e^{K(s - a)} \lVert y - z \rVert_K$. So for $a \le t \le b$,
$$ |\Phi y(t) - \Phi z(t)| \le L \lVert y - z \rVert_K \int_a^t e^{K(s - a)} \, ds \le \frac{L}{K} \, e^{K(t - a)} \lVert y - z \rVert_K . $$
Multiply by $e^{-K(t - a)}$ and take the maximum over $t$: $\lVert \Phi y - \Phi z \rVert_K \le \tfrac12 \lVert y - z \rVert_K$. So $\Phi$ is a contraction of a complete space, and @thm:cmap-banach gives exactly one fixed point $y$. The iterates $\Phi^k y_0$ converge to $y$ for $\lVert \cdot \rVert_K$, and so uniformly, by @eq:cmap-weighted-equivalent. The fixed points of $\Phi$ are the solutions of @eq:cmap-ivp.
:::

The proof gives the bound $\lVert \Phi^k y_0 - y \rVert_K \le 2^{1-k} \lVert \Phi y_0 - y_0 \rVert_K$ from @eq:cmap-apriori. By @eq:cmap-weighted-equivalent, the uniform error is at most $e^{2L(b - a)}$ times this bound. The factor is large on a long interval, but it does not depend on $k$.

A linear system $y' = A(t) y + g(t)$, with continuous matrix entries and a continuous $g$, satisfies @eq:cmap-lipschitz on $[a, b]$ with $L = \max_t \lVert A(t) \rVert$. So a linear system has a solution on each interval where its coefficients are continuous. The same holds for each $f$ with a bounded partial derivative in $y$, such as the right side $(y_2, -\sin y_1)$ of the pendulum.

::: example ex:cmap-picard-gauss (Picard iterates of $y' = -2ty$)
Take $y' = -2ty$, $y(0) = 1$ on $[0, \tfrac32]$, with $L = 3$. The iterates from $\varphi_0 = 1$ are
$$ \varphi_1(t) = 1 - t^2 , \qquad \varphi_2(t) = 1 - t^2 + \frac{t^4}{2} , \qquad \varphi_k(t) = \sum_{j=0}^{k} \frac{(-t^2)^j}{j!} , $$
by induction. They converge to $e^{-t^2}$, the solution. @fig:cmap-picard-iterates shows that they are good near $0$ first. At $t = \tfrac32$ the values $\varphi_1, \dots, \varphi_6$ are about $-1.25$, $1.28$, $-0.62$, $0.45$, $-0.03$ and $0.15$, while $e^{-9/4} \approx 0.105$.
:::

::: figure fig:cmap-picard-iterates {fig=n3-cmap-picard-iterates width=0.65}
The Picard iterates $\varphi_1, \dots, \varphi_5$ of $y' = -2ty$, $y(0) = 1$ on $[0, \tfrac32]$, and the solution $e^{-t^2}$. Near $t = 0$ the iterates agree with the solution at once. Near $t = \tfrac32$ they swing to both sides of it, and the swings shrink like the terms of the series of $e^{-t^2}$.
:::

## The local theorem

The Lipschitz condition @eq:cmap-lipschitz for all $y \in \mathbb{R}^n$ is a strong demand. The function $f(t, y) = y^2$ does not satisfy it, and the solution $1/(1 - t)$ of $y' = y^2$, $y(0) = 1$ does not exist on $[0, 1]$. N1 found the right statement: a Lipschitz condition near the initial value gives a solution on a short interval. The weighted norm proves it in a few lines.

::: theorem thm:cmap-picard-local (Local existence and uniqueness)
Let $\alpha, r > 0$, let $B = \{ y \in \mathbb{R}^n : |y - y_0| \le r \}$, and let $f \colon [a, a + \alpha] \times B \to \mathbb{R}^n$ be continuous. Let $|f| \le M$ on this set for a number $M > 0$, and let $f$ satisfy @eq:cmap-lipschitz for $y, z \in B$. Let $h = \min(\alpha, r/M)$. Then the problem @eq:cmap-ivp has exactly one solution $y$ on $[a, a + h]$ with values in $B$.
:::

::: proof
Let $F$ be the set of the continuous maps $y \colon [a, a + h] \to B$. A uniform limit of maps into the closed set $B$ has its values in $B$, so $F$ is a closed set of $C([a, a + h], \mathbb{R}^n)$. By @thm:cmpl-closed-subspace it is complete, for $\lVert \cdot \rVert_K$ as well. For $y \in F$, $|\Phi y(t) - y_0| \le M(t - a) \le Mh \le r$, so $\Phi$ maps $F$ into $F$. The estimate in the proof of @thm:cmap-picard-lindelof, with $K = 2L$, shows that $\Phi$ is a contraction of $F$.
:::

With the substitution $t \mapsto 2a - t$ the theorem gives a solution on $[a - h, a]$ as well. The bound $h \le r/M$ keeps the iterates in $B$, where $f$ is defined: a map with the speed at most $M$ needs the time $r/M$ to leave $B$. For $y' = y^2$, $y(0) = 1$, the choice $\alpha = r = 1$ gives $M = 4$, $L = 4$ and $h = \tfrac14$.

## Picard iteration on a grid

A computer cannot store a function, but it can store its values on a grid, and the trapezoidal rule of N1 integrates them (@thm:trapezoidal-error). The following algorithm runs the Picard iteration on a grid. It stops by the a posteriori bound of @prop:cmap-a-posteriori in the weighted norm.

::: algorithm alg:cmap-picard (Picard iteration on a grid)
1. given $f$ with a Lipschitz constant $L > 0$ in $y$, an interval $[a, b]$, a value $y_0$, a number $m$ of cells and a tolerance $\tau$
2. set $h = (b - a)/m$, $t_i = a + ih$, $K = 2L$ and $q = \tfrac12 L h \coth(Lh)$, and stop if $q \ge 1$
3. set $y_i = y_0$ for $i = 0, \dots, m$
4. repeat
5. | set $z_0 = y_0$ and $z_i = z_{i-1} + \tfrac{h}{2} \big( f(t_{i-1}, y_{i-1}) + f(t_i, y_i) \big)$ for $i = 1, \dots, m$
6. | set $\delta = \max_i e^{-K(t_i - a)} |z_i - y_i|$, and then $y_i = z_i$ for all $i$
7. until $q \delta / (1 - q) \le \tau$
8. return $y_0, \dots, y_m$
:::

Step 5 is a contraction of the vectors $(y_0, \dots, y_m)$ for the weighted max norm, with the constant $q$. The sum of $e^{K(t_j - a)}$ by the trapezoidal rule exceeds its integral by the factor $Lh \coth(Lh)$, and this factor gives $q$ in place of $\tfrac12$ (@exr:cmap-grid-constant). For $Lh \le \tfrac12$ it gives $q < 0.55$. On return, the weighted distance from $y$ to the fixed point of step 5 is at most $\tau$. That fixed point is the trapezoidal method for the differential equation, and its error is of the order $h^2$.

```go file=examples/N3/picard/picard.go region=step
z := make([][]float64, m+1)
z[0] = append([]float64(nil), y0...)
prev := f(t[0], y[0])
delta := 0.0
for i := 1; i <= m; i++ {
    cur := f(t[i], y[i])
    z[i] = make([]float64, len(y0))
    for c := range y0 {
        z[i][c] = z[i-1][c] + h/2*(prev[c]+cur[c])
        w := math.Exp(-k * (t[i] - a))
        delta = math.Max(delta, w*math.Abs(z[i][c]-y[i][c]))
    }
    prev = cur
}
y = z
```

For $y' = y$ on $[0, 1]$ with $m = 1000$ cells and $\tau = 10^{-10}$, the program stops after 13 steps, and its value at $1$ differs from $e$ by $2.3 \times 10^{-7}$. For the system $y_1' = y_2$, $y_2' = -y_1$ and for $y' = -2ty$ the tests compare the result with the exact solutions.

::: check chk:cmap-picard
1. Find a Lipschitz constant in $y$ for $f(t, y) = t \sin y + \cos t$ on $[0, 2] \times \mathbb{R}$. Does $y' = f(t, y)$, $y(0) = 0$ have a solution on $[0, 2]$?
2. For $f(t, y) = y$ on $[0, 3]$, is $\Phi$ a contraction for the max norm? For $\lVert \cdot \rVert_2$?
3. Find $\lVert y \rVert_1$ for $y(t) = e^t$ on $[0, 1]$, and for $y(t) = t$ on $[0, 2]$.
:::
