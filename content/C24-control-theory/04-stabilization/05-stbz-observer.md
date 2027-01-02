---
title: Control with an observer
---

The law $u = -x_1 - 2 x_2$ of @ex:stbz-double-integrator needs the speed $x_2$. Suppose that we measure only the place, $y = x_1$. Chapter 3 showed that the place determines the speed, but a derivative of a measured signal amplifies its noise. A better way is to run a copy of the model next to the system and to correct the copy by the output. In this section the output has no direct term: $D = 0$ in @eq:obsv-system, so the system is
$$ x' = Ax + Bu , \qquad y = Cx , $$ {#eq:stbz-plant}
with $C \in \mathbb{R}^{p \times n}$.

## The observer

Let $L \in \mathbb{R}^{n \times p}$. The **Luenberger observer** of @eq:stbz-plant with the gain $L$ is the system
$$ \hat x' = A \hat x + Bu + L (y - C \hat x) , $$ {#eq:stbz-observer}
driven by the known control $u$ and the measured output $y$. Its state $\hat x$ is the estimate. The error $e = x - \hat x$ satisfies
$$ e' = Ax + Bu - A \hat x - Bu - L (Cx - C \hat x) = (A - LC) e , $$
for every control. The control drops out, so the error obeys a linear equation of its own.

::: proposition prop:stbz-observer (Observers exist for detectable pairs) {lean="none: no Lean tie is planned"}
There is an $L \in \mathbb{R}^{n \times p}$ such that $A - LC$ is a Hurwitz matrix if and only if the pair $(C, A)$ is detectable. For such an $L$, each admissible control $u$ and all starts $x(0)$ and $\hat x(0)$, the error $x(t) - \hat x(t)$ tends to $0$.
:::

::: proof
A matrix and its transpose have the same eigenvalues, so $A - LC$ is Hurwitz if and only if $A^{\mathsf T} + C^{\mathsf T} (-L^{\mathsf T})$ is Hurwitz. So an $L$ exists if and only if the pair $(A^{\mathsf T}, C^{\mathsf T})$ is stabilizable, with the gain $-L^{\mathsf T}$. By @thm:stbz-stabilizable this holds if and only if $[\lambda I - A^{\mathsf T}, C^{\mathsf T}]$ has the rank $n$ for each $\lambda$ with $\operatorname{Re} \lambda \ge 0$. This matrix is the transpose of the matrix with the blocks $\lambda I - A$ above $C$, so the ranks are equal. By @thm:obsv-detectable the rank condition holds if and only if $(C, A)$ is detectable.

For the second claim, the error is absolutely continuous and satisfies $e' = (A - LC) e$ almost everywhere, so $e(t) = e^{(A - LC) t} e(0)$, and @cor:jor-stability gives $e(t) \to 0$.
:::

## The separation principle

Now feed the estimate back: $u = K \hat x$. The closed loop has the state $(x, \hat x)$ in $\mathbb{R}^{2n}$, and it is the linear system $(x, \hat x)' = M (x, \hat x)$ with
$$ M = \begin{bmatrix} A & BK \\ LC & A + BK - LC \end{bmatrix} . $$ {#eq:stbz-observer-loop}

::: theorem thm:stbz-separation (Separation principle) {lean="none: no Lean tie is planned"}
For all $K \in \mathbb{R}^{m \times n}$ and $L \in \mathbb{R}^{n \times p}$ the matrix $M$ of @eq:stbz-observer-loop satisfies
$$ \det(sI - M) = \det(sI - A - BK) \cdot \det(sI - A + LC) . $$
So the $2n$ eigenvalues of $M$ are those of $A + BK$ together with those of $A - LC$, each with its multiplicity. In particular, $M$ is Hurwitz if and only if $A + BK$ and $A - LC$ are both Hurwitz.
:::

The statement is the **separation principle**. We may choose the gain $K$ as if the whole state were measured, and the gain $L$ as if there were no control. The two choices do not disturb each other.

::: proof
Change the coordinates to $(x, e)$ with $e = x - \hat x$. The matrix
$$ S = \begin{bmatrix} I & 0 \\ I & -I \end{bmatrix} $$
satisfies $S^2 = I$, and $(x, e) = S (x, \hat x)$. From $u = K \hat x = Kx - Ke$ we get $x' = (A + BK) x - BKe$, and above we found $e' = (A - LC) e$. So
$$ S M S^{-1} = \begin{bmatrix} A + BK & -BK \\ 0 & A - LC \end{bmatrix} . $$
Similar matrices have the same characteristic polynomial, and the determinant of a block triangular matrix is the product of the determinants of its diagonal blocks. This gives the formula for $\det(sI - M)$, and the claims about the eigenvalues follow from it.
:::

::: example ex:stbz-separation-double (The double integrator with a measured place)
Let $A$ and $b$ be as in @ex:stbz-double-integrator, with $y = x_1$, so $C = (1, 0)$. Keep $K = (-1, -2)$. For $L = (l_1, l_2)$ the matrix $A - LC$ has the rows $(-l_1, 1)$ and $(-l_2, 0)$, and $\det(sI - A + LC) = s^2 + l_1 s + l_2$. The double root $-2$ needs $L = (4, 4)$. By @thm:stbz-separation the closed loop has
$$ \det(sI - M) = (s + 1)^2 (s + 2)^2 = s^4 + 6 s^3 + 13 s^2 + 12 s + 4 . $$
The program of this chapter expands the $4 \times 4$ determinant in rational numbers and finds the same polynomial. @fig:stbz-observer shows the estimate of the speed and the control.
:::

::: figure fig:stbz-observer {fig=c24-stbz-observer width=0.95}
The double integrator from $x(0) = (1, 0)$, with the observer started at $\hat x(0) = (0, 0)$, $K = (-1, -2)$ and $L = (4, 4)$. (a) The speed $x_2$ and its estimate $\hat x_2$. (b) The control $u = K \hat x$ of the observer, and the control $u = Kx$ that the whole state would give.
:::

```go file=examples/C24/stabilize/stabilize.go region=observer
// ObserverLoop returns the matrix of the plant x' = Ax + Bu, y = Cx with the
// observer x^' = A x^ + Bu + L(y - C x^) and the law u = K x^, in the
// state (x, x^): [[A, BK], [LC, A + BK - LC]].
func ObserverLoop(a, b, c, k, l linsys.Rat) linsys.Rat {
    n := len(a)
    bk, lc := linsys.MulRat(b, k), linsys.MulRat(l, c)
    low := Add(Add(a, bk), Neg(lc))
    m := linsys.NewRat(2*n, 2*n)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            m[i][j].Set(a[i][j])
            m[i][n+j].Set(bk[i][j])
            m[n+i][j].Set(lc[i][j])
            m[n+i][n+j].Set(low[i][j])
        }
    }
    return m
}
```

## Controllers with a memory

The observer is a special case of a linear controller with a state of its own. A **dynamic output feedback** is a controller
$$ z' = Fz + Gy , \qquad u = Hz + Jy , $$ {#eq:stbz-controller}
with a state $z \in \mathbb{R}^q$ and real matrices $F$, $G$, $H$ and $J$ of matching sizes. The dimension $q = 0$ is allowed, and then the controller is $u = Jy$. With @eq:stbz-plant the closed loop has the state $(x, z)$ and the matrix
$$ N = \begin{bmatrix} A + BJC & BH \\ GC & F \end{bmatrix} . $$ {#eq:stbz-closed-controller}

::: theorem thm:stbz-output-feedback (Stabilization by output feedback) {lean="none: no Lean tie is planned"}
There is a controller @eq:stbz-controller of some dimension $q \ge 0$ that makes $N$ a Hurwitz matrix if and only if $(A, B)$ is stabilizable and $(C, A)$ is detectable.
:::

::: proof
Sufficiency. Choose $K$ with $A + BK$ Hurwitz and, by @prop:stbz-observer, $L$ with $A - LC$ Hurwitz. Take $q = n$, $F = A + BK - LC$, $G = L$, $H = K$ and $J = 0$. Then $N$ is the matrix $M$ of @eq:stbz-observer-loop, and it is Hurwitz by @thm:stbz-separation.

The pair is stabilizable. Let $N$ be Hurwitz and $x^0 \in \mathbb{R}^n$. Let $(x(t), z(t))$ be the solution of the closed loop from $(x^0, 0)$, and put $u(t) = H z(t) + J C x(t)$. This control is continuous, so it is admissible, and $x' = Ax + Bu$ with $x(0) = x^0$. Since $N$ is Hurwitz, $(x(t), z(t)) \to 0$ by @cor:jor-stability. So condition (d) of @thm:stbz-stabilizable holds, and $(A, B)$ is stabilizable.

The pair is detectable. Let $x$ solve $x' = Ax$ with $C x(t) = 0$ for all $t \ge 0$, and put $z(t) = 0$. Then $x' = Ax = (A + BJC) x + BH z$, since $Cx = 0$, and $z' = 0 = GCx + Fz$. So $(x, z)$ solves the closed loop, and it tends to $0$ because $N$ is Hurwitz. So $x(t) \to 0$, and $(C, A)$ is detectable by @def:obsv-detectable.
:::

For the double integrator with $y = x_1$, the controller of the proof has $F = A + bK - LC$ with the rows $(-4, 1)$ and $(-5, -2)$, $G = (4, 4)$, $H = (-1, -2)$ and $J = 0$.

## When a hypothesis is missing

Let the camera see only the speed, $y = x_2$, as in @ex:obsv-speed-only. The pair $(A, b)$ of the double integrator is controllable, but $(C, A)$ with $C = (0, 1)$ is not detectable: the solution $x(t) = (1, 0)$ of $x' = Ax$ has $y = 0$ and does not tend to $0$. So no controller works. We can see this directly. For any controller @eq:stbz-controller and any number $c$, the constant $(x, z) = ((c, 0), 0)$ solves the closed loop, since $y = 0$, $u = 0$ and $z' = 0$. So $N$ has the eigenvalue $0$. No measurement of the speed tells where the cart stands.

::: check chk:stbz-observer
1. For the double integrator with $y = x_1$, find $L$ such that $A - LC$ has the double root $-3$.
2. In @ex:stbz-separation-double, take $\hat x(0) = x(0)$. Show that $\hat x(t) = x(t)$ for all $t$, and that $u = Kx$ then.
3. Why does the proof of the necessity of detectability use the start $z(0) = 0$ of the controller?
:::
