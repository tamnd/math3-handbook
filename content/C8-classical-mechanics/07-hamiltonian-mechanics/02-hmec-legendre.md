---
title: The Legendre transform of a convex function
---

We fix a point $q$ and look at $L$ as a function of $v$ only. To go back from $p$ to $v$ we must solve $\partial L/\partial v = p$. If $L$ is convex in $v$, this equation is the condition for a maximum, and it always has one solution when $L$ grows fast enough.

## The transform

Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$. In this section we assume two more properties:

- $f$ is strictly [[convex-function-rn|convex]]: $f((1 - s)v + sw) < (1 - s)f(v) + sf(w)$ for $v \ne w$ and $0 < s < 1$;
- $f$ grows faster than every linear function: $f(v)/\lvert v\rvert \to \infty$ as $\lvert v\rvert \to \infty$.

::: definition def:hmec-legendre-transform (Transform of a convex function)
The Legendre transform of $f$ is the function
$$ g(p) = \sup_{v \in \mathbb{R}^n} \bigl( p \cdot v - f(v) \bigr) , \qquad p \in \mathbb{R}^n . $$ {#eq:hmec-transform}
:::

::: lean def:hmec-legendre-transform
:::

For $n = 1$, @fig:hmec-legendre gives the picture. The number $p \cdot v - f(v)$ is the height of the line of slope $p$ through $0$ over the graph of $f$. We look for the place where the gap is largest. There the tangent of the graph has the slope $p$.

::: figure fig:hmec-legendre {fig=c8-hmec-legendre width=0.72}
The transform of $f(v) = \frac14v^4$ at $p = 1.5$. The line $pv$ lies above the graph between $0$ and $(4p)^{1/3}$. The gap is largest at the point $v_*$ where the tangent of the graph is parallel to the line. Its height is $g(p)$, and the tangent meets the vertical axis at $-g(p)$.
:::

::: proposition prop:hmec-legendre-involution (The transform of the transform)
Let $f$ be of class $C^1$, strictly convex, and grow faster than every linear function. Let $g$ be its Legendre transform.

1. For each $p$ the supremum is attained at exactly one point $v$, and this is the only solution of $\nabla f(v) = p$. So $\nabla f \colon \mathbb{R}^n \to \mathbb{R}^n$ is a bijection, and $g(p) = p \cdot v - f(v)$ for $p = \nabla f(v)$.
2. The function $g$ is of class $C^1$, and $\nabla g$ is the inverse map of $\nabla f$. Both maps are continuous.
3. The function $g$ is strictly convex and grows faster than every linear function, and its Legendre transform is $f$.
4. If $f$ is smooth and its [[hessian-matrix|Hessian]] is positive definite at every point, then $g$ is smooth. The Hessians of $f$ at $v$ and of $g$ at $p = \nabla f(v)$ are inverse matrices.
:::

::: proof
1. Fix $p$. The function $h(v) = f(v) - p \cdot v$ is continuous, and $h(v) \ge \lvert v\rvert\bigl( f(v)/\lvert v\rvert - \lvert p\rvert \bigr) \to \infty$. By @prop:ext-coercive-min it has a minimum, at a point with $\nabla f(v) = p$. If $h$ had its minimum at two points, its value halfway between them would be smaller, since $h$ is strictly convex. Finally, $h$ is convex, so each $v$ with $\nabla h(v) = 0$ is a minimum by @thm:convex-critical-global. So this $v$ is unique.

2. Write $v(p)$ for the solution of $\nabla f(v) = p$. First we show that $v(p)$ is continuous. Let $p_j \to p$ and $v_j = v(p_j)$. As $v_j$ is a minimum, $f(v_j) - p_j \cdot v_j \le f(0)$. Hence $f(v_j)/\lvert v_j\rvert \le \lvert p_j\rvert + f(0)/\lvert v_j\rvert$ where $v_j \ne 0$. If the $v_j$ were not bounded, the left side would tend to $\infty$ along a subsequence and the right side would stay bounded. So they are bounded. By @thm:bolzano-weierstrass-rn each subsequence has a subsequence with a limit $w$. Then $\nabla f(w) = p$ since $\nabla f$ is continuous, so $w = v(p)$. Hence $v_j \to v(p)$.

    Now take $v(p)$ as a candidate for the momentum $p'$, and $v(p')$ as one for $p$. This gives
    $$ (p' - p) \cdot v(p) \;\le\; g(p') - g(p) \;\le\; (p' - p) \cdot v(p') . $$ {#eq:hmec-squeeze}
    So $g(p') - g(p) - (p' - p) \cdot v(p)$ lies between $0$ and $\lvert p' - p\rvert\,\lvert v(p') - v(p)\rvert$. As $v(p') \to v(p)$, the function $g$ is differentiable with $\nabla g(p) = v(p)$, and this is continuous.

3. Let $p = (1 - s)p_0 + sp_1$ with $p_0 \ne p_1$ and $0 < s < 1$, and let $v = v(p)$. Then
    $$ g(p) = (1 - s)\bigl( p_0 \cdot v - f(v) \bigr) + s\bigl( p_1 \cdot v - f(v) \bigr) < (1 - s)g(p_0) + sg(p_1) , $$
    since $\nabla f(v)$ cannot be both $p_0$ and $p_1$. For growth, let $R > 0$ and take $v = Rp/\lvert p\rvert$. Then $g(p) \ge R\lvert p\rvert - \max_{\lvert v\rvert \le R}f(v)$, so $g(p)/\lvert p\rvert > R - 1$ for all large $\lvert p\rvert$. So parts 1 and 2 hold for $g$. The supremum of $p \cdot v - g(p)$ over $p$ is attained where $\nabla g(p) = v$, that is, at $p = \nabla f(v)$. Its value is $p \cdot v - \bigl( p \cdot v - f(v) \bigr) = f(v)$.

4. The derivative of $\nabla f$ is the Hessian, which is invertible. By @thm:inverse-function the inverse map $\nabla g$ is smooth, and its derivative at $p$ is the inverse matrix.
:::

::: lean prop:hmec-legendre-involution
:::

::: corollary cor:hmec-young (Young's inequality)
For all $v$ and $p$ in $\mathbb{R}^n$,
$$ p \cdot v \le f(v) + g(p) , $$ {#eq:hmec-young}
with equality exactly when $p = \nabla f(v)$.
:::

::: proof
This is the definition of $g(p)$ as a supremum, with part 1 of @prop:hmec-legendre-involution for the equality.
:::

::: lean cor:hmec-young
:::

::: example ex:hmec-quadratic (A quadratic form)
For $f(v) = \frac12v \cdot Wv$ with a positive definite matrix $W$, $p = Wv$ and
$$ g(p) = p \cdot W^{-1}p - \tfrac12p \cdot W^{-1}p = \tfrac12p \cdot W^{-1}p . $$
In particular $\frac12\lvert v\rvert^2$ is its own transform, $\frac12m\lvert v\rvert^2$ has the transform $\lvert p\rvert^2/(2m)$, and @eq:hmec-young says $p \cdot v \le \frac12\lvert v\rvert^2 + \frac12\lvert p\rvert^2$.
:::

::: example ex:hmec-quartic (The transform of $\frac14\lvert v\rvert^4$)
Here $\nabla f(v) = \lvert v\rvert^2v$. If this is $p$, then $\lvert p\rvert = \lvert v\rvert^3$ and $p \cdot v = \lvert v\rvert^4$. So
$$ g(p) = \lvert v\rvert^4 - \tfrac14\lvert v\rvert^4 = \tfrac34\lvert p\rvert^{4/3} . $$ {#eq:hmec-quartic}
For $n = 1$ and $p = 8$ we get $v = 2$ and $g(8) = 16 - 4 = 12$. The Hessian of $f$ is $0$ at $v = 0$, so part 4 does not apply. Indeed $g$ is of class $C^1$, but $g''(p) = \frac13p^{-2/3}$ is not bounded near $0$ for $n = 1$.
:::

If $L$ is smooth, and at each $q$ its Hessian $W$ is positive definite and $L$ grows faster than every linear function of $v$, then $L$ is hyperregular. Indeed $\mathbb{F}L$ is a local diffeomorphism by @eq:hmec-fl-derivative, and it is a bijection by part 1. The potential energy only shifts $L$ by a constant for each $q$.

## Newton's method for the transform

For $n = 1$ we must solve $f'(v) = p$ with an increasing function $f'$. Newton's method is fast near the solution. But for $f = \frac14v^4$ the start $v = 0$ has $f''(0) = 0$, and Newton's step is not defined. So the algorithm keeps an interval that contains the solution, and it cuts the interval in half when a Newton step is not good.

::: algorithm alg:hmec-legendre (The Legendre transform)
1. input: $f$ with the properties of this section, $f'$ and $f''$ for $n = 1$, and a number $p$
2. set $a = -1$ and $b = 1$; double $a$ while $f'(a) > p$, and double $b$ while $f'(b) < p$
3. set $v = 0$
4. repeat:
5. $\quad$ set $r = f'(v) - p$; if $r = 0$, go to step 9
6. $\quad$ if $r < 0$, set $a = v$; otherwise set $b = v$
7. $\quad$ set $w = \frac12(a + b)$; if $f''(v) > 0$ and $\lvert r\rvert$ is at most half of its last value, set $w$ to the point of $[a, b]$ nearest to $v - r/f''(v)$ instead
8. $\quad$ if $w = v$ in the arithmetic of the computer, go to step 9; otherwise set $v = w$
9. return $v$ and $g(p) = pv - f(v)$
:::

In the first round there is no last value of $\lvert r\rvert$, and a Newton step is allowed. Step 2 ends because $f'$ takes all real values and is increasing. In exact arithmetic $v$ converges to the solution. Suppose that step 7 halves the interval infinitely often. Then $b - a \to 0$, and the solution stays between $a$ and $b$. Otherwise $\lvert r\rvert$ is halved in every round from some round on, so $f'(v) \to p$, and $v \to (f')^{-1}(p)$ by part 2 of @prop:hmec-legendre-involution. Steps 5 to 8 are this code:

```go file=examples/C8/phaseflow/phaseflow.go region=legendre
v, last := 0.0, math.Inf(1)
for i := 0; i < 300; i++ {
    r := df(v) - p
    if r == 0 {
        break
    } else if r < 0 {
        a = v
    } else {
        b = v
    }
    w := a + (b-a)/2
    if h := d2(v); h > 0 && math.Abs(r) <= last/2 {
        w = math.Min(math.Max(v-r/h, a), b)
    }
    if w == v {
        break
    }
    v, last = w, math.Abs(r)
}
return v, p*v - f(v)
```

For $f = \frac14v^4$ and $p = 10$ the interval is $[-1, 4]$ at first. The values of $v$ are $0$, $2$, $2.166667$, $2.154504$ and $2.154434692$, and then $\sqrt[3]{10} = 2.154434690$ to all printed digits. The first step is a halving, since $f''(0) = 0$. The value is $g(10) = 16.158260$. An error $\delta$ in $v$ changes $pv - f(v)$ little, since the derivative of this function is $0$ at the solution.

For two variables the function `Legendre2` lowers $f(v) - p \cdot v$ by Newton steps with the Hessian. It shortens a step that does not lower the function enough. Where the Hessian is not positive definite, it moves along $p - \nabla f(v)$.

::: check chk:hmec-legendre
1. Find the transform of $f(v) = \cosh v$ on $\mathbb{R}$.
2. Use @cor:hmec-young with $f = \frac14v^4$ to show $pv \le \frac14v^4 + \frac34\lvert p\rvert^{4/3}$. When does equality hold for $v = 2$?
3. The function $f(v) = e^v$ is strictly convex. What is $\sup_v(pv - f(v))$ for $p > 0$, $p = 0$ and $p < 0$? Which hypothesis fails?
:::
