---
title: Rebuilding a curve by computer
---

For most functions $\kappa$ and $\tau$ the Frenet equations have no solution in closed form. The proof of @thm:scv-fundamental is constructive, however, and a computer can follow it: solve the linear system for the frame and integrate the tangent at the same time. This section gives the method and measures its two errors, the error in the position and the loss of orthonormality.

## The method

Put the point and the frame into one state $\mathbf{x} = (\mathbf{P}, \mathbf{T}, \mathbf{N}, \mathbf{B}) \in \mathbb{R}^{12}$. The curve and its frame solve
$$ \mathbf{P}' = \mathbf{T} , \quad \mathbf{T}' = \kappa\mathbf{N} , \quad \mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B} , \quad \mathbf{B}' = -\tau\mathbf{N} , $$ {#eq:scv-state}
a linear system $\mathbf{x}' = A(s)\mathbf{x}$ to which @thm:scv-linear-ode applies. We solve it with the classical Runge-Kutta method (@alg:foe-rk4 of N4), which makes an error of order $h^4$ with the step $h$. A numerical step does not keep the frame orthonormal exactly. So after each step we repair the frame by Gram-Schmidt (@alg:gram-schmidt) and set $\mathbf{B} = \mathbf{T} \times \mathbf{N}$.

::: algorithm alg:scv-rebuild (Rebuilding a curve from its curvature and torsion)
Input: continuous functions $\kappa > 0$ and $\tau$ on $[0, L]$, a point $\mathbf{P}_0$, a proper orthonormal frame $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ and the number $n$ of steps.

1. Set $h = L/n$ and $\mathbf{x}_0 = (\mathbf{P}_0, \mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0)$. Let $\mathbf{f}(s, \mathbf{x})$ be the right side of @eq:scv-state.
2. For $i = 0, 1, \dots, n - 1$, with $s = ih$, compute $\mathbf{k}_1 = \mathbf{f}(s, \mathbf{x}_i)$, $\mathbf{k}_2 = \mathbf{f}(s + h/2, \mathbf{x}_i + h\mathbf{k}_1/2)$, $\mathbf{k}_3 = \mathbf{f}(s + h/2, \mathbf{x}_i + h\mathbf{k}_2/2)$ and $\mathbf{k}_4 = \mathbf{f}(s + h, \mathbf{x}_i + h\mathbf{k}_3)$. Set $\mathbf{y} = \mathbf{x}_i + h(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)/6$.
3. Repair the frame of $\mathbf{y}$: replace $\mathbf{T}$ by $\mathbf{T}/\lVert\mathbf{T}\rVert$, then $\mathbf{N}$ by its part orthogonal to $\mathbf{T}$, normalized, then $\mathbf{B}$ by $\mathbf{T} \times \mathbf{N}$. Call the result $\mathbf{x}_{i+1}$.
4. Return the points $\mathbf{P}$ of $\mathbf{x}_0, \dots, \mathbf{x}_n$.
:::

```go file=examples/G3/frenet/frenet.go region=rk4
// Rebuild solves the Frenet system with the curvature kappa and the torsion tau on [0, L] by n steps of the
// classical Runge-Kutta method, from the state x0 at s = 0. If repair is true, it repairs the frame after each
// step. It returns the n + 1 states at s = 0, h, ..., L.
func Rebuild(kappa, tau func(float64) float64, x0 State, L float64, n int, repair bool) []State {
    h := L / float64(n)
    out := make([]State, n+1)
    out[0] = x0
    x := x0
    for i := 0; i < n; i++ {
        s := float64(i) * h
        k1 := rate(x, kappa(s), tau(s))
        k2 := rate(x.step(k1, h/2), kappa(s+h/2), tau(s+h/2))
        k3 := rate(x.step(k2, h/2), kappa(s+h/2), tau(s+h/2))
        k4 := rate(x.step(k3, h), kappa(s+h), tau(s+h))
        x = State{
            P: x.P.Add(k1.P.Add(k2.P.Scale(2)).Add(k3.P.Scale(2)).Add(k4.P).Scale(h / 6)),
            T: x.T.Add(k1.T.Add(k2.T.Scale(2)).Add(k3.T.Scale(2)).Add(k4.T).Scale(h / 6)),
            N: x.N.Add(k1.N.Add(k2.N.Scale(2)).Add(k3.N.Scale(2)).Add(k4.N).Scale(h / 6)),
            B: x.B.Add(k1.B.Add(k2.B.Scale(2)).Add(k3.B.Scale(2)).Add(k4.B).Scale(h / 6)),
        }
        if repair {
            x = Repair(x)
        }
        out[i+1] = x
    }
    return out
}
```

The test of the program uses a curve whose answer we know. For $\kappa = 1/2$ and $\tau = 1/2$, @cor:scv-helix-unique gives a helix of radius $1$ and pitch $2\pi$. The program rebuilds it over $s \in [0, 20]$ with $200$ and with $400$ steps. The error at the end falls by a factor between $14$ and $18$, close to $2^4 = 16$, as the order $h^4$ predicts.

## Drift of the frame

Without step 3, the frame slowly stops being orthonormal. Let $D(s) = \max_{i,j} \lvert (FF^{\mathsf T} - I)_{ij} \rvert$ measure the [drift]{.idx} of the frame. For constant $\kappa$ and $\tau$ we can predict it. The matrix $K$ of @eq:scv-frenet-matrix has the eigenvalues $0$ and $\pm i\omega$ with $\omega = \sqrt{\kappa^2 + \tau^2}$. One Runge-Kutta step multiplies an eigenvector with the eigenvalue $i\omega$ by
$$ R(iy) = 1 + iy - \frac{y^2}{2} - \frac{iy^3}{6} + \frac{y^4}{24} , \qquad \lvert R(iy) \rvert^2 = 1 - \frac{y^6}{72} + \frac{y^8}{576} , $$ {#eq:scv-rk4-damping}
with $y = h\omega$. So each step shrinks the frame by a factor of about $1 - (h\omega)^6/144$, and after $L/h$ steps the drift is about $L h^5 \omega^6/72$. The drift grows in proportion to the length, and halving $h$ divides it by about $32$.

@fig:scv-rebuild tests this on the curve with $\kappa = 2 + \cos s$ and $\tau = \sin s$. Here $\omega$ is between $1$ and $3$. Over $s \in [0, 200]$ the drift at the end is $0.98$ for $h = 0.4$, $0.14$ for $h = 0.2$, $4.7 \times 10^{-3}$ for $h = 0.1$, and $1.5 \times 10^{-4}$ for $h = 0.05$. The last two ratios are about $30$, as predicted. With the repair the drift stays at the level of rounding, about $2 \times 10^{-16}$.

::: figure fig:scv-rebuild {fig=g3-scv-rebuild width=1.0}
Left: the curve with $\kappa = 2 + \cos s$ and $\tau = \sin s$ for $0 \le s \le 8\pi$, rebuilt with $4000$ steps and the repair. The dots mark $s = 2\pi k$. Right: the drift of the frame without the repair for the steps $h = 0.4$, $0.2$ and $0.1$, on a logarithmic scale.
:::

The functions $\kappa$ and $\tau$ of the figure have the period $2\pi$. By @cor:scv-periodic, the piece of the curve over each period is the image of the piece before it under one proper rigid motion $M$. The curve does not close: after one period it is at $(1.41, 0.90, 0.91)$, not at the origin. The marked points are the orbit $\mathbf{0}, M(\mathbf{0}), M^2(\mathbf{0}), \dots$ of one screw motion, so they lie on a circular helix.

A repaired frame stays orthonormal, but the error in the position still grows like $h^4$. The repair removes one kind of error. It does not make the method more accurate. Other methods keep the frame orthonormal by their construction. For example, they step the frame by rotation matrices $\exp(hK)$ (@def:matrix-exponential), which are orthogonal with determinant $1$ because $K$ is skew-symmetric (@exr:scv-exp-skew).

::: check chk:scv-numeric
1. Why does the repair in step 3 compute $\mathbf{B}$ as $\mathbf{T} \times \mathbf{N}$ instead of normalizing the computed $\mathbf{B}$?
2. By @eq:scv-rk4-damping, about how large is the drift after $10^6$ steps of size $h = 0.01$ for $\kappa = 1$ and $\tau = 0$?
:::
