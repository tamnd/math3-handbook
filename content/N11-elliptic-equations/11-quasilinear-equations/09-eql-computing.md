---
title: Computing a film
---

## Two iterations

Let $U$ be a polygon with a triangulation, and let $V_g$ be the set of the continuous functions that are linear on each triangle and have given values at the boundary vertices. $V_0$ is the same for the values $0$. On $V_g$ the area $\mathcal{A}(v)$ is a function of finitely many real numbers, the values at the inner vertices. It is strictly convex, because $G$ is, and a function in $V_g$ is determined by its gradient. So it has at most one minimum $u_*$, and $u_*$ is characterized by
$$ \int_U \frac{\nabla u_* \cdot \nabla \varphi}{\sqrt{1 + |\nabla u_*|^2}} \, dx = 0 \qquad \text{for all } \varphi \in V_0 . $$ {#eq:eql-discrete}

The map $T$ of @eq:eql-frozen-problem suggests an iteration: freeze the factor $\frac1W$, solve a linear problem, and repeat.

::: algorithm alg:eql-frozen (Frozen coefficients)
Input: a triangulation, the boundary values, a tolerance $\tau$. Output: an approximation of $u_*$.

1. Let $u_0 \in V_g$ be the discrete harmonic function, and $k = 0$.
2. Let $W_k = \sqrt{1 + |\nabla u_k|^2}$ on each triangle.
3. Find $u_{k+1} \in V_g$ with $\int_U \frac{1}{W_k} \nabla u_{k+1} \cdot \nabla \varphi \, dx = 0$ for all $\varphi \in V_0$.
4. Stop if $\max |u_{k+1} - u_k| < \tau$. Otherwise increase $k$ by $1$ and go to step 2.
:::

::: proposition prop:eql-frozen (The area falls, and the iteration converges)
For the sequence of @alg:eql-frozen without step 4
$$ \mathcal{A}(u_{k+1}) + \frac12 \int_U \frac{|\nabla (u_{k+1} - u_k)|^2}{W_k} \, dx \le \mathcal{A}(u_k) . $$ {#eq:eql-area-falls}
The minimum $u_*$ exists, and $u_k \to u_*$ for each start $u_0 \in V_g$.
:::

::: proof
The function $s \mapsto \sqrt{1 + s}$ is concave, so its graph lies below each tangent: $\sqrt{1 + |q|^2} \le W + \frac{|q|^2 - |p|^2}{2W}$ with $W = \sqrt{1 + |p|^2}$. We take $p = \nabla u_k$ and $q = \nabla u_{k+1}$ and integrate. Let $e = u_{k+1} - u_k \in V_0$. From $|q|^2 - |p|^2 = 2 q \cdot (q - p) - |q - p|^2$ and step 3 with $\varphi = e$ we get
$$ \mathcal{A}(u_{k+1}) - \mathcal{A}(u_k) \le \int_U \frac{|\nabla u_{k+1}|^2 - |\nabla u_k|^2}{2 W_k} \, dx = - \int_U \frac{|\nabla e|^2}{2 W_k} \, dx . $$

So $\int_U |\nabla u_k| \, dx \le \mathcal{A}(u_0)$ for all $k$. The mesh is finite, so there is a number $M_0$ with $|\nabla u_k| \le M_0$ on all triangles, and the sequence is bounded in $V_g$. The sum of the integrals in @eq:eql-area-falls is at most $\mathcal{A}(u_0)$, and $\frac{1}{W_k} \ge (1 + M_0^2)^{-1/2}$. Hence $u_{k+1} - u_k \to 0$. Let a subsequence converge to $u \in V_g$. Then $u_{k+1}$ converges to $u$ along the same subsequence. The limit in step 3 says that $u$ satisfies @eq:eql-discrete. So $u = u_*$, and in particular the minimum exists. Each subsequence has a further one with this limit, and therefore $u_k \to u_*$.
:::

How fast is it? Near $u_*$ let $u_k = u_* + e$ and $u_{k+1} = u_* + e'$ with small $e$ and $e'$. The terms of first order in step 3 are
$$ \int_U \frac{\nabla e' \cdot \nabla \varphi}{W} \, dx = \int_U \frac{(\nabla u_* \cdot \nabla e)(\nabla u_* \cdot \nabla \varphi)}{W^3} \, dx , \qquad W = \sqrt{1 + |\nabla u_*|^2} . $$
So $e' = Be$, where $B$ is symmetric and not negative for the inner product $\int \frac1W \nabla e \cdot \nabla \varphi \, dx$. Its norm is at most the largest value of $\frac{|\nabla u_*|^2}{W^2}$. If $M$ is the largest slope of $u_*$, then each step makes the error smaller by the factor
$$ \frac{M^2}{1 + M^2} $$ {#eq:eql-frozen-rate}
or better. For a flat film this is fast. For a steep one it is slow.

::: algorithm alg:eql-newton (Newton's method for the area)
Input and output as in @alg:eql-frozen.

1. Let $u_0 \in V_g$ be the discrete harmonic function, and $k = 0$.
2. Find $d \in V_0$ with $\int_U D^2 G(\nabla u_k) \nabla d \cdot \nabla \varphi \, dx = \int_U \frac{1}{W_k} \nabla u_k \cdot \nabla \varphi \, dx$ for all $\varphi \in V_0$.
3. Let $s = 1$. While $\mathcal{A}(u_k - s d) > \mathcal{A}(u_k)$, replace $s$ by $\frac s2$.
4. Let $u_{k+1} = u_k - sd$. Stop if $\max |sd| < \tau$. Otherwise increase $k$ by $1$ and go to step 2.
:::

The matrix of the linear problem is positive definite, since $D^2 G$ is. So step 2 always has a solution, and $-d$ is a direction in which the area falls. Close to $u_*$ the step $s = 1$ is taken, and the error is squared in each step, up to a constant factor.

The two methods differ in one place only, the matrix. @alg:eql-frozen has $\frac1W I$, and @alg:eql-newton has
$$ D^2 G(p) = \frac{1}{W^3} \begin{pmatrix} 1 + p_2^2 & -p_1 p_2 \\ -p_1 p_2 & 1 + p_1^2 \end{pmatrix} . $$
In the code both write the new function as $u - d$.

```go file=examples/N11/quasilinear/quasilinear.go region=linearize
// A Method gives the matrix of the linear problem for the slope s. The three
// numbers are the entries 11, 12 and 22.
type Method func(s [2]float64) [3]float64

// Frozen keeps the factor 1/W of the last step.
func Frozen(s [2]float64) [3]float64 {
    w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
    return [3]float64{1 / w, 0, 1 / w}
}

// Newton is the second derivative of the area.
func Newton(s [2]float64) [3]float64 {
    w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
    c := w * w * w
    return [3]float64{(1 + s[1]*s[1]) / c, -s[0] * s[1] / c, (1 + s[0]*s[0]) / c}
}

// Step replaces u by u - d, where d solves the linear problem with the matrix
// of the method at u, and the right side is the derivative of the area. If the
// area does not fall, it halves d. It returns the largest change.
func (m Mesh) Step(u []float64, method Method) float64 {
    k := newMatrix(m)
    b := m.Derivative(u)
    for n, t := range m.T {
        area, g := m.element(t)
        a := method(slope(u, t, g))
        for i := range t {
            for j := range t {
                k.e[n][i][j] = area * (a[0]*g[i][0]*g[j][0] + a[2]*g[i][1]*g[j][1] +
                    a[1]*(g[i][0]*g[j][1]+g[i][1]*g[j][0]))
            }
        }
    }
    d := k.solve(b)
    old, v := m.Area(u), make([]float64, len(u))
    for part := 1.0; ; part /= 2 {
        most := 0.0
        for i := range u {
            v[i] = u[i] - part*d[i]
            most = max(most, math.Abs(part*d[i]))
        }
        if m.Area(v) <= old*(1+1e-13) || part < 1e-6 {
            copy(u, v)
            return most
        }
    }
}
```

The method `Derivative` returns the right side of step 2 of @alg:eql-newton. The linear problem is solved with conjugate gradients.

## Scherk's surface

::: example ex:eql-rates (Two iterations for one film)
We take the unit disc, the boundary values of @ex:eql-scherk, and $32$ steps along the radius. The largest changes in the steps are:

| Step | Newton | Frozen |
|--:|--:|--:|
| 1 | $3.2 \cdot 10^{-2}$ | $2.2 \cdot 10^{-2}$ |
| 2 | $1.8 \cdot 10^{-3}$ | $7.0 \cdot 10^{-3}$ |
| 3 | $1.9 \cdot 10^{-5}$ | $2.7 \cdot 10^{-3}$ |
| 4 | $4.9 \cdot 10^{-9}$ | $1.2 \cdot 10^{-3}$ |
| 5 | $4.5 \cdot 10^{-16}$ | $5.5 \cdot 10^{-4}$ |

Newton's method doubles the number of correct digits in each step. The frozen iteration needs $48$ steps to come to $10^{-12}$. In the end the factor is $0.650$. By @eq:eql-frozen-rate with $M = \tan 1$ it is at most $\sin^2 1 = 0.708$. Both methods end at the same function. Its distance to @eq:eql-scherk is $1.7 \cdot 10^{-4}$, and this is the error of the mesh.
:::

::: figure fig:eql-iteration {fig=n11-eql-iteration width=0.9}
The distance to the discrete film after $k$ steps, for Scherk's boundary values on a mesh of the disc with $12$ steps along the radius. Newton's method reaches the accuracy of the machine after five steps. The frozen iteration follows a straight line. The dashed line has the slope that @eq:eql-frozen-rate allows.
:::

@fig:eql-iteration shows the same comparison on a coarser mesh, for the errors in place of the changes.

## A computer looks for a film that does not exist

::: example ex:eql-no-film (The rings, below and above the critical height)
Now $U$ is the ring $1 < |x| < 2$, with the height $h$ on the inner circle. We use Newton's method on a mesh with $64$ steps along the radius and $32$ around the center. The *pull* is the vertical force of the computed film on the inner ring, divided by $2\pi$. For a film it is the number $c$ in @eq:eql-first-integral. The *drop* is the difference of the heights at the inner ring and at the next vertices.

| $h$ | Steps | Drop | Pull | $c$ |
|--:|--:|--:|--:|--:|
| $0.5$ | $4$ | $0.013$ | $0.636$ | $0.635$ |
| $1.0$ | $6$ | $0.045$ | $0.950$ | $0.950$ |
| $1.2$ | $7$ | $0.095$ | $0.993$ | $0.993$ |
| $1.3$ | $7$ | $0.152$ | $1.001$ | $1.000$ |
| $1.4$ | $8$ | $0.233$ | $1.004$ | none |
| $1.6$ | $9$ | $0.422$ | $1.006$ | none |

The critical height is $1.317$. But the program does not fail above it. The minimum of the area over $V_g$ always exists, by @prop:eql-frozen. The numbers must be read. For $h = 1$ the slope in the innermost triangles is $2.41$, $2.68$ and $2.85$ for $16$, $32$ and $64$ steps along the radius, and it settles. For $h = 1.6$ it is $9.1$, $15.4$ and $27.0$. It grows nearly like the number of steps, so the drop does not become small. On finer meshes we expect that the drop comes near to $h - \operatorname{arcosh} 2 = 0.283$, slowly. Then the function looks like the critical film with a vertical piece of soap film at the inner ring. A vertical piece pulls with the force $1$, and the last column of numbers shows it: the pull stays at $1$, however large $h$ is.
:::

This is a general rule. A discrete problem in finitely many dimensions can have a solution although the equation has none. Only a sequence of meshes, or an a priori estimate, can tell. For the ring the estimate is @prop:eql-annulus. Over a uniformly convex domain @thm:eql-minimal-surface says that the slopes of the true film stay below $K$, and the numbers must settle.

::: check chk:eql-computing
1. Let the boundary values be those of an affine function. What do the two algorithms do?
2. The largest slope of a film is $10$. How many steps of @alg:eql-frozen may be necessary for one more decimal digit?
3. Why is $\mathcal{A}(u_k)$ in @alg:eql-frozen a good test for a program?
4. For which $h$ does the drop in @ex:eql-no-film tend to $0$ on finer meshes?
:::
