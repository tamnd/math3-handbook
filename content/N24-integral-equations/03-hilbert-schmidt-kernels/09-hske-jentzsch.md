---
title: Positive kernels
---

For a matrix with positive entries, Perron's theorem gives a positive eigenvalue that is larger than the modulus of all other eigenvalues, with a positive eigenvector (@thm:man-perron-frobenius). Robert Jentzsch showed in 1912 that this holds for kernels.

In this section $X$ is a nonempty compact metric space with a finite Borel measure $\sigma$ that is positive on each nonempty open set. We write $\int f$ for $\int_X f \, d\sigma$. The standard case is $X = [a, b]$ with the length. The kernel $k \colon X \times X \to \mathbb{R}$ is continuous, and $(K f)(x) = \int_X k(x, y) f(y) \, d\sigma(y)$ acts on the space $C(X)$ of complex continuous functions with the maximum norm. This operator is compact by the theorem of Arzelà and Ascoli, since $|(Kf)(x) - (Kf)(x')| \le \sigma(X) \lVert f \rVert \max_y |k(x, y) - k(x', y)|$. The operator $K^{\mathsf T}$ has the transposed kernel $k(y, x)$. @sec:fdet-alternative treats the equation of the second kind in almost the same setting, also for kernels with a weak singularity. We need only one fact: by Fubini's theorem
$$ \int (K f) \, h = \int f \, (K^{\mathsf T} h) \qquad (f, h \in C(X)) . $$ {#eq:hske-transposed}
There is no complex conjugate in this formula.

::: theorem thm:hske-jentzsch (Jentzsch's theorem) {lean="none: the library has no integral operators on C(X) with positive kernels"}
Let $X$ and $\sigma$ be as above, and let $k(x, y) > 0$ for all $x, y \in X$. There are a number $\rho > 0$ and functions $u, v \in C(X)$ with $u > 0$, $v > 0$, $K u = \rho u$ and $K^{\mathsf T} v = \rho v$. Moreover:

1. The eigenvalue $\rho$ of $K$ is simple in the algebraic sense: $\ker (\rho - K)^m$ is spanned by $u$ for each $m \ge 1$.
2. Every other eigenvalue $\mu \in \mathbb{C}$ of $K$ has $|\mu| < \rho$.
3. If $K w = \mu w$ with $w \in C(X)$, $w \ge 0$ and $w \ne 0$, then $\mu = \rho$ and $w$ is a multiple of $u$.
:::

::: proof
The plan: Schauder's fixed point theorem gives $u$ and $v$. The function $v$ then serves as a weight: we integrate inequalities against $v$ and use @eq:hske-transposed.

Since $k$ is continuous on a compact space, there are numbers $0 < m \le M$ with $m \le k \le M$. Also $0 < \sigma(X) < \infty$.

*Step 1: existence.* Let $R = \frac{M}{m \, \sigma(X)}$, and let
$$ D = \Big\{ u \in C(X) : u \text{ is real}, \ 0 \le u \le R , \ \int u = 1 \Big\} . $$
This is a closed, bounded and convex subset of $C(X)$. It contains the constant $\frac{1}{\sigma(X)} \le R$. For $u \in D$ and each $x$ we have $m \le (K u)(x) \le M$, since $\int u = 1$. So $\int K u \ge m \, \sigma(X) > 0$, and
$$ \Phi(u) = \frac{K u}{\int K u} $$
is continuous on $D$, with $0 \le \Phi(u) \le \frac{M}{m \, \sigma(X)} = R$ and $\int \Phi(u) = 1$. So $\Phi$ maps $D$ into $D$. For $x, x' \in X$
$$ |\Phi(u)(x) - \Phi(u)(x')| \le \frac{1}{m \, \sigma(X)} \max_y |k(x, y) - k(x', y)| . $$
The right side does not depend on $u$, and it tends to 0 for $d(x, x') \to 0$, because $k$ is uniformly continuous. So $\Phi(D)$ is bounded and equicontinuous, and by @thm:asc-arzela-ascoli it is relatively compact. By part 2 of @thm:fred-schauder-fixed-point there is a $u \in D$ with $\Phi(u) = u$. This means $K u = \rho u$ with $\rho = \int K u > 0$, and $u = \frac1\rho K u \ge \frac{m}{\rho} > 0$.

The kernel $k(y, x)$ satisfies the same hypotheses. So there are $v > 0$ and $\rho' > 0$ with $K^{\mathsf T} v = \rho' v$. By @eq:hske-transposed $\rho \int u v = \int (K u) v = \int u (K^{\mathsf T} v) = \rho' \int u v$, and $\int uv > 0$. So $\rho' = \rho$.

*Step 2: $\rho$ is simple.* Let $K w = \rho w$. The kernel is real, so the real and the imaginary part of $w$ are also solutions, and we can suppose that $w$ is real. Let $t = \min_X \frac{w}{u}$ and $z = w - t u$. Then $z \ge 0$, $K z = \rho z$, and $z(x_0) = 0$ at some point $x_0$. If $z$ is not 0, then $z > 0$ on a nonempty open set. This set has positive measure, so $\rho z(x_0) = \int k(x_0, y) z(y) \, d\sigma(y) > 0$, a contradiction. So $w = t u$.

Now let $(\rho - K)^2 w = 0$. Then $(\rho - K) w = c u$ for some $c \in \mathbb{C}$. We multiply by $v$ and integrate:
$$ c \int u v = \rho \int w v - \int (K w) v = \rho \int w v - \int w (K^{\mathsf T} v) = 0 . $$
So $c = 0$, and $\ker (\rho - K)^2 = \ker (\rho - K)$. Then all $\ker (\rho - K)^m$ are equal to this space.

*Step 3: other eigenvalues.* Let $K w = \mu w$ with $w \in C(X)$, $w \ne 0$ and $\mu \in \mathbb{C}$. Then
$$ |\mu| \, |w(x)| = \Big| \int k(x, y) w(y) \, d\sigma(y) \Big| \le \int k(x, y) |w(y)| \, d\sigma(y) = (K |w|)(x) . $$ {#eq:hske-modulus}
We multiply by $v(x)$ and integrate. This gives $|\mu| \int |w| v \le \int |w| (K^{\mathsf T} v) = \rho \int |w| v$, so $|\mu| \le \rho$.

Suppose that $|\mu| = \rho$. Then the continuous function $(K |w| - \rho |w|) v \ge 0$ has the integral 0. Since $\sigma$ is positive on open sets, $K |w| = \rho |w|$. By step 2 $|w| = c u$ with $c > 0$. Now fix one point $x$. In @eq:hske-modulus we have equality at $x$: the modulus of the integral of $k(x, \cdot) w$ is the integral of its modulus. So there is a number $\zeta$ with $|\zeta| = 1$ and $k(x, y) w(y) = \zeta k(x, y) |w(y)|$ for almost every $y$. Hence $w = \zeta |w| = \zeta c u$ almost everywhere. Both sides are continuous and $\sigma$ is positive on open sets, so this holds everywhere. Then $K w = \rho w$, and $\mu = \rho$.

*Step 4: positive eigenfunctions.* Let $K w = \mu w$ with $w \ge 0$ and $w \ne 0$. Then $\mu \int w v = \int w (K^{\mathsf T} v) = \rho \int w v$ and $\int w v > 0$. So $\mu = \rho$, and step 2 gives $w = tu$.
:::

This is **Jentzsch's theorem**. If $X$ is a finite set and $\sigma$ counts its points, then $K$ is a matrix with positive entries, and the theorem is Perron's. The theorem holds also for $K$ as an operator on $L^2(X)$. If $w \in L^2(X)$ and $K w = \mu w$ with $\mu \ne 0$, then $w = \frac1\mu K w$ is equal almost everywhere to a continuous function. The same argument, used $m$ times, covers $\ker(\mu - K)^m$. So the nonzero eigenvalues and their multiplicities are the same in both spaces. For $X = [a, b]$ with the length we can say this with the Fredholm determinant $D$. By @thm:fdet-multiplicity part 1 means that $\lambda = \frac1\rho$ is a simple zero of $D$. By @thm:fdet-zeros part 2 means that all other zeros have a larger modulus.

::: pitfall pit:hske-nonnegative (Kernels with zeros)
The hypothesis $k > 0$ cannot be replaced by $k \ge 0$. The kernel $(x - y)_+$ on $[0, 1]^2$ is continuous and not negative, but its operator $V^2$ has no eigenvalue at all. If some power of $K$ has a positive kernel, the theorem still holds (@exr:hske-power).
:::

## Iteration

The theorem says that $\rho$ exists. The next result finds it, with an upper and a lower bound in each step.

::: proposition prop:hske-iteration (Bounds and iteration) {lean="none: the library has no integral operators on C(X) with positive kernels"}
Let $k > 0$, and let $\rho$, $u$ and $v$ be as in @thm:hske-jentzsch. Let $f \in C(X)$ with $f > 0$, and let $f_n = K^n f$.

1. The numbers $m_n = \min_X \frac{K f_n}{f_n}$ and $M_n = \max_X \frac{K f_n}{f_n}$ satisfy $m_n \le m_{n+1} \le \rho \le M_{n+1} \le M_n$ for all $n \ge 0$.
2. There are numbers $C$ and $q < 1$ with
$$ \Big\lVert \frac{f_n}{\rho^n} - \frac{\int f v}{\int u v} \, u \Big\rVert \le C q^n \qquad (n \ge 0) . $$
So $m_n \to \rho$ and $M_n \to \rho$.
:::

::: proof
*Part 1.* We have $m_n f_n \le K f_n \le M_n f_n$. Multiply by $v$ and integrate. Since $\int (K f_n) v = \rho \int f_n v$ and $\int f_n v > 0$, this gives $m_n \le \rho \le M_n$. The operator $K$ keeps inequalities, since $k > 0$. So $m_n f_{n+1} \le K f_{n+1} \le M_n f_{n+1}$, and hence $m_n \le m_{n+1}$ and $M_{n+1} \le M_n$.

*Part 2.* Let $c = \int f v / \int u v$ and $z = f - c u$. Then $z$ is in the closed subspace $Z = \{ h \in C(X) : \int h v = 0 \}$. If $Z = \{0\}$, then $f_n = c \rho^n u$, and there is nothing more to show. Now let $Z \ne \{0\}$. For $h \in Z$ we have $\int (K h) v = \rho \int h v = 0$, so $K$ maps $Z$ into $Z$. The restriction $K|_Z$ is compact. It does not have the eigenvalue $\rho$, since $u \notin Z$. So by @thm:hske-jentzsch all its eigenvalues have a modulus less than $\rho$. By @thm:fred-spectrum its spectrum consists of these eigenvalues and possibly 0, and the eigenvalues can only accumulate at 0. So the spectral radius $r$ of $K|_Z$ is less than $\rho$. Take $q$ with $\frac{r}{\rho} < q < 1$. By @thm:sptr-gelfand $\lVert (K|_Z)^n \rVert \le (q \rho)^n$ for all large $n$, and so $\lVert K^n z \rVert \le C (q \rho)^n$ for all $n$ with some $C$. Finally $f_n = c \rho^n u + K^n z$. Since $c u$ has a positive minimum, $\frac{K f_n}{f_n} = \rho \cdot \frac{f_{n+1} / \rho^{n+1}}{f_n / \rho^n}$ converges uniformly to $\rho$.
:::

::: algorithm alg:hske-iteration (The largest eigenvalue of a positive kernel)
**Input:** a continuous kernel $k > 0$, a quadrature rule with nodes $x_i$ and weights $w_i > 0$, and the number of steps.

**Output:** a lower and an upper bound for the largest eigenvalue of the matrix $(k(x_i, x_j) w_j)$, and an approximate positive eigenfunction with the maximum 1.

1. Put $u = 1$.
2. In each step compute $v_i = \sum_j w_j k(x_i, x_j) u_j$. The bounds are the least and the greatest of the quotients $\frac{v_i}{u_i}$. Then replace $u$ by $\frac{v}{\max v}$.
:::

```go file=examples/N24/schmidt/schmidt.go region=positive
for range steps {
    v := make([]float64, len(u))
    lo, hi = math.Inf(1), 0
    top := 0.0
    for i, x := range r.X {
        for j, y := range r.X {
            v[i] += r.W[j] * k(x, y) * u[j]
        }
        lo, hi = min(lo, v[i]/u[i]), max(hi, v[i]/u[i])
        top = max(top, v[i])
    }
    for i := range v {
        u[i] = v[i] / top
    }
}
```

The bounds are exact for the matrix, apart from rounding. The error of the quadrature rule is not in them.

::: example ex:hske-iteration (The kernel $e^{xy}$)
For $k = e^{xy}$ on $[0, 1]$ and $f = 1$ we have $(K 1)(x) = \int_0^1 e^{xy} \, dy = \frac{e^x - 1}{x}$. This function rises from 1 to $e - 1$. So the first step gives $1 \le \rho \le 1.7183$ without a program. A Gauss rule with 30 nodes gives

| step | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| lower bound | 1.000777 | 1.317994 | 1.350219 | 1.352810 | 1.353013 | 1.3530288 |
| upper bound | 1.716729 | 1.376849 | 1.354867 | 1.353174 | 1.353041 | 1.3530310 |

In the first step the bounds are a little narrower than 1 and $1.7183$, since the nodes do not reach the ends of the interval. The limit is $1.3530302$, the first singular value in @ex:hske-exp-rank. The distance of the bounds falls by a factor of about 13 in each step, since $\frac{s_2}{s_1} = 0.0783$. @fig:hske-jentzsch shows the first step from this start and from a second one, and the limit $u$.
:::

::: figure fig:hske-jentzsch {fig=n24-hske-jentzsch width=0.72}
The iteration for the kernel $e^{xy}$ from the two functions $1$ and $e^{-4x}$. The dashed curves show the functions after one step. The thick curve is the positive eigenfunction $u$. All functions are divided by their maximum.
:::

Jentzsch's theorem also answers a question about the equation of the second kind. By part 2 the spectral radius of $K$ is $\rho$. So for $0 \le \lambda < \frac1\rho$ the solution of $u - \lambda K u = g$ is the Neumann series $\sum \lambda^n K^n g$. If $g \ge 0$, then all its terms are nonnegative, and $u \ge g$.

::: check chk:hske-jentzsch
1. A kernel satisfies $1 \le k(x, y) \le 2$ on $[0, 1]^2$. Give a lower and an upper bound for $\rho$.
2. Let $k > 0$ on $[0, 1]^2$ be symmetric. Show that every eigenfunction for an eigenvalue $\mu \ne \rho$ changes its sign.
3. In step 3 of the proof of @thm:hske-jentzsch, where is it used that $\sigma$ is positive on open sets?
:::
