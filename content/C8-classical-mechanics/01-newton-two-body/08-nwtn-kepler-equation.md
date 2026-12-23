---
title: Time on the orbit
---

@thm:nwtn-kepler-orbit gives the shape of the orbit but not the time. The position at a given time needs one more angle and an equation that Newton's method solves [@goldsteinpoolesafko2002, Ch. 3].

## The eccentric anomaly

Take an elliptic orbit with $M > 0$, the semi-major axis $a$, the eccentricity $0 \le e < 1$ and $b = a\sqrt{1 - e^2}$. Turn the axes so that $\mathbf{M}$ points along $\mathbf{e}_3$ and $\mathbf{A}$ along $\mathbf{e}_1$. Let $t_0$ be a time at which the point is nearest to the center. If $e = 0$, then $\mathbf{A} = \mathbf{0}$; take any $t_0$ and turn $\mathbf{e}_1$ along $\mathbf{x}(t_0)$. By @cor:nwtn-orbit-from-a, the nearest point is $(a(1 - e), 0)$ and the farthest is $(-a(1 + e), 0)$, so the orbit is
$$ \frac{(x + ae)^2}{a^2} + \frac{y^2}{b^2} = 1 . $$
Each point of it can be written as $x = a(\cos u - e)$, $y = b\sin u$. Along the motion there is exactly one continuous function $u(t)$ with this property and $u(t_0) = 0$. It is the eccentric anomaly, and $u$ is of class $C^1$, as the next proof shows.

::: proposition prop:nwtn-kepler-equation (Kepler's equation)
Let $n = \sqrt{k/(ma^3)}$. Then along the motion
$$ n(t - t_0) = u - e\sin u , $$ {#eq:nwtn-kepler-equation}
and the distance is $r = a(1 - e\cos u)$. The period is $T = 2\pi/n$.
:::

::: proof
Near each of its values, $u$ is a $C^1$ function of $y = b\sin u$ where $\cos u \ne 0$, and of $x = a(\cos u - e)$ where $\sin u \ne 0$. So $u$ is a $C^1$ function of $t$. The distance is
$$ r^2 = a^2(\cos u - e)^2 + a^2(1 - e^2)\sin^2 u = a^2(1 - 2e\cos u + e^2\cos^2 u) = a^2(1 - e\cos u)^2 . $$
The third entry of $\mathbf{x} \times \mathbf{x}'$ is $xy' - yx'$, and $\mathbf{M} = M\mathbf{e}_3$. With $x' = -a\sin u \, u'$ and $y' = b\cos u \, u'$,
$$ \frac{M}{m} = xy' - yx' = ab\bigl((\cos u - e)\cos u + \sin^2 u\bigr) u' = ab(1 - e\cos u) \, u' . $$
By @thm:nwtn-kepler-orbit, $M^2/(mk) = p = a(1 - e^2) = b^2/a$, so $M/m = b\sqrt{k/(ma)}$, and
$$ (1 - e\cos u) \, u' = \sqrt{\frac{k}{ma^3}} = n . $$
Integrate from $t_0$ to $t$ with $u(t_0) = 0$. This gives @eq:nwtn-kepler-equation. When $u$ grows by $2\pi$, the point runs once round the ellipse, and $t$ grows by $2\pi/n$.
:::

::: lean prop:nwtn-kepler-equation
:::

The formula $T = 2\pi/n = 2\pi\sqrt{ma^3/k}$ is a second proof of Kepler's third law, @prop:nwtn-third-law. The number $n$ is the mean motion. The angle $\ell = n(t - t_0)$, the mean anomaly, grows uniformly in time. **Kepler's equation** $u - e\sin u = \ell$ turns the time into the eccentric anomaly, and $u$ gives the point $(a(\cos u - e), b\sin u)$.

## One solution for each time

::: proposition prop:nwtn-kepler-unique (Kepler's equation has one solution)
Let $0 \le e < 1$. For each $\ell \in \mathbb{R}$ the equation $u - e\sin u = \ell$ has exactly one solution $u(\ell)$. If $0 \le \ell \le \pi$, then $0 \le u(\ell) \le \pi$. Also $u(-\ell) = -u(\ell)$ and $u(\ell + 2\pi) = u(\ell) + 2\pi$.
:::

::: proof
Let $g(u) = u - e\sin u$. Then $g'(u) = 1 - e\cos u \ge 1 - e > 0$, so $g$ is strictly increasing and has at most one point with $g(u) = \ell$. Also $g(u) \ge u - e$ and $g(u) \le u + e$, so $g(u) \to \pm\infty$ as $u \to \pm\infty$, and by the intermediate value theorem $g$ takes the value $\ell$. If $0 \le \ell \le \pi$, then $g(0) = 0 \le \ell$ and $g(\pi) = \pi \ge \ell$, so the solution lies in $[0, \pi]$. Finally $g(-u) = -g(u)$ and $g(u + 2\pi) = g(u) + 2\pi$, and uniqueness gives the last two claims.
:::

::: lean prop:nwtn-kepler-unique
:::

## Newton's method

The function $f(u) = u - e\sin u - \ell$ is increasing and has $f'' = e\sin u \ge 0$ on $[0, \pi]$, so it is convex there. [[newton-method|Newton's method]] for a convex increasing function, started to the right of the root, never overshoots. This gives a safe algorithm.

::: algorithm alg:nwtn-kepler-equation (Kepler's equation by Newton's method)
1. input: $0 \le e < 1$ and $\ell \in \mathbb{R}$
2. set $j$ to the integer nearest to $\ell/(2\pi)$ and $\ell \leftarrow \ell - 2\pi j$, so that $\lvert\ell\rvert \le \pi$
3. set $s = 1$, and if $\ell < 0$, set $s = -1$ and $\ell \leftarrow -\ell$
4. set $u = \pi$
5. repeat at most 50 times:
6. $\quad$ set $\delta = (u - e\sin u - \ell)/(1 - e\cos u)$ and $u \leftarrow u - \delta$
7. $\quad$ if $\lvert\delta\rvert \le 10^{-15}(1 + u)$, stop the loop
8. return $2\pi j + s u$
:::

Steps 2 and 3 use @prop:nwtn-kepler-unique to move $\ell$ into $[0, \pi]$. The iterates of step 6 decrease to the root $u^*$: let $u_i \ge u^*$ in $[0, \pi]$, so that $f(u_i) \ge 0$ and $u_{i+1} = u_i - f(u_i)/f'(u_i) \le u_i$. Convexity on $[u^*, u_i]$ gives $0 = f(u^*) \ge f(u_i) + f'(u_i)(u^* - u_i) = f'(u_i)(u^* - u_{i+1})$, so $u_{i+1} \ge u^*$. A decreasing sequence bounded below converges, and its limit $L$ has $L = L - f(L)/f'(L)$, so $f(L) = 0$ and $L = u^*$. Near the root the convergence is quadratic, since $f' \ge 1 - e > 0$. The function `SolveKepler` of the package `kepler` carries out steps 2 to 8.

```go file=examples/C8/kepler/kepler.go region=kepler
k := math.Round(l / (2 * math.Pi))
l -= 2 * math.Pi * k
sign := 1.0
if l < 0 {
    sign, l = -1, -l
}
u := math.Pi
for i := 0; i < 50; i++ {
    du := (u - e*math.Sin(u) - l) / (1 - e*math.Cos(u))
    u -= du
    if math.Abs(du) <= 1e-15*(1+u) {
        break
    }
}
return 2*math.Pi*k + sign*u
```

::: example ex:nwtn-kepler-quarter (A quarter period on the running orbit)
On the running orbit, $e = 0.44$ and $n = 2\pi/T = 0.419066$. At $t = T/4$ the mean anomaly is $\ell = \pi/2$. Newton's method from $u_0 = \pi$ gives the iterates
$$ 2.050762, \quad 1.976225, \quad 1.975289, \quad 1.975289 , $$
with an error below $2 \times 10^{-7}$ after three steps. The loop stops at its sixth pass, with $\delta = 0$. The point is
$$ x = a(\cos u - e) = -1.488487 , \qquad y = b\sin u = 1.474163 , \qquad r = a(1 - e\cos u) = 2.094934 . $$
In a quarter of the period the angle $\theta = 2.361029$ has passed $3\pi/4$, since the point moves fast near the center.
:::

The fixed-point iteration $u \leftarrow \ell + e\sin u$ is a contraction with the factor $e$ by @exr:nwtn-kepler-contraction, so it converges, but only linearly. On the same example it gives $2.010796$, $1.968887$, $1.976390$, $1.975098$ from $u_0 = \ell$.

::: pitfall pit:nwtn-kepler-start (A bad start for Newton's method)
Newton's method started at $u_0 = \ell$ can fail when $e$ is close to 1. For $e = 0.99$ and $\ell = 0.1$, the derivative $1 - e\cos u_0$ is $0.015$, and the first step jumps to $6.71$, the second to $-55.3$. The start $u_0 = \pi$ of @alg:nwtn-kepler-equation reaches the root $0.8317$ in five steps.
:::

::: check chk:nwtn-kepler-equation
1. Solve Kepler's equation for $\ell = \pi$ and any $e$. Where is the point?
2. For $e = 0.44$, what is $u$ at $\ell = -\pi/2$? At $\ell = 5\pi/2$?
3. Show that at the time $t_0 + T/2$ the point is at the farthest point of the orbit.
:::
