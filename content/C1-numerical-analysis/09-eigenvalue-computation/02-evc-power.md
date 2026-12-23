---
title: The power method
---

The simplest way to find an eigenvector is to multiply by $A$ again and again. A1 introduced this **power method** (@alg:power-method) and proved that it converges when one eigenvalue is strictly larger in size than the others (@prop:power-method). In this section we measure the speed in angles, and we show that for symmetric matrices the Rayleigh quotient converges twice as fast as the vector.

## The method and its rate

Order the eigenvalues so that $\lvert \lambda_1 \rvert \ge \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$, and call $\lambda_1$ dominant if $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$. Each step multiplies by $A$ and scales to length 1. The Rayleigh quotient $R(x) = x^{*} A x / x^{*} x$ of A1 (@def:eig-rayleigh) gives the estimate of $\lambda_1$:

```go file=examples/C1/eigen/eigen.go region=power
mulVec(A, x, y)            // y = A x_k
rq = append(rq, dot(x, y)) // the Rayleigh quotient of the unit vector x_k
s := norm(y)
for i := range x {
    x[i] = y[i] / s // x_{k+1} = A x_k / ||A x_k||
}
```

The work per step is one product with $A$, so the method suits large sparse matrices. For an angle between lines we write $\angle(x, v) \in [0, \pi/2]$, with $\cos \angle(x, v) = \lvert x^{*} v \rvert / (\lVert x \rVert \lVert v \rVert)$.

::: theorem thm:evc-power-rate (Rate of the power method) {lean="none: the proof needs the expansion of the iterates in a basis of eigenvectors and bounds of the angles, and it is long"}
Let $A$ be diagonalizable with a dominant eigenvalue $\lambda_1$ and eigenvector $v_1$, and let $x_0$ have a nonzero component $c_1$ along $v_1$ in the eigenvector basis. Then the iterates $x_k$ of the power method satisfy $\sin \angle(x_k, v_1) \le C \lvert \lambda_2 / \lambda_1 \rvert^{k}$ for a constant $C$ that depends on $A$ and $x_0$. If $A$ is real symmetric, then
$$ \tan \angle(x_k, v_1) \le \Bigl\lvert \frac{\lambda_2}{\lambda_1} \Bigr\rvert^{k} \tan \angle(x_0, v_1) . $$ {#eq:evc-power-tan}
:::

::: proof
The vector $x_k$ is a multiple of $A^{k} x_0$. By @prop:power-method, $A^{k} x_0 = c_1 \lambda_1^{k} (v_1 + e_k)$ with $\lVert e_k \rVert \le K \lvert \lambda_2 / \lambda_1 \rvert^{k}$. The sine of the angle between $v_1 + e_k$ and $v_1$ is the distance of $v_1 + e_k$ from the line of $v_1$ divided by $\lVert v_1 + e_k \rVert$. This is at most $2 \lVert e_k \rVert / \lVert v_1 \rVert$ once $\lVert e_k \rVert \le \lVert v_1 \rVert / 2$. For the finitely many earlier $k$ the sine is at most 1, and a larger $C$ covers them. If $A$ is symmetric, take an orthonormal basis of eigenvectors and $x_0 = \sum_i c_i v_i$. Then $A^{k} x_0 = \sum_i c_i \lambda_i^{k} v_i$, and
$$ \tan \angle(A^{k} x_0, v_1) = \frac{\bigl( \sum_{i \ge 2} \lvert c_i \rvert^{2} \lvert \lambda_i \rvert^{2k} \bigr)^{1/2}}{\lvert c_1 \rvert \, \lvert \lambda_1 \rvert^{k}} \le \Bigl\lvert \frac{\lambda_2}{\lambda_1} \Bigr\rvert^{k} \frac{\bigl( \sum_{i \ge 2} \lvert c_i \rvert^{2} \bigr)^{1/2}}{\lvert c_1 \rvert} , $$
and the last fraction is $\tan \angle(x_0, v_1)$.
:::

@fig:evc-power-vectors shows the symmetric case in the plane, with the ratio $\frac{1}{2}$. Each step halves the tangent of the angle to $v_1$.

::: figure fig:evc-power-vectors {fig=c1-evc-power-vectors width=0.45}
The power method for the symmetric $2 \times 2$ matrix with eigenvalues 2 and 1 and eigenvectors at $30^\circ$ and $120^\circ$. From $x_0 = (0, 1)$ the unit iterates $x_1, \dots, x_6$ turn toward $v_1$.
:::

## The Rayleigh quotient of a symmetric matrix

For a symmetric matrix the quotient is more accurate than the vector. A1 showed this for a vector near $v_1$; here is the global form.

::: theorem thm:evc-rayleigh-symmetric (Quadratic accuracy of the Rayleigh quotient)
Let $A$ be real symmetric with eigenvalues $\lambda_1, \dots, \lambda_n$ and orthonormal eigenvectors $v_1, \dots, v_n$, and let $\theta = \angle(x, v_j)$ for some $j$. Then
$$ \lvert R(x) - \lambda_j \rvert \le (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta . $$ {#eq:evc-rayleigh-error}
So in the power method $\lvert R(x_k) - \lambda_1 \rvert \le (\lambda_{\max} - \lambda_{\min}) \tan^{2} \angle(x_0, v_1) \, \lvert \lambda_2 / \lambda_1 \rvert^{2k}$.
:::

::: proof
Write $x = \sum_i c_i v_i$ with $\lVert x \rVert = 1$, so $\lvert c_j \rvert = \cos\theta$ and $\sum_{i \ne j} c_i^{2} = \sin^{2}\theta$. Then
$$ R(x) - \lambda_j = \sum_i c_i^{2} \lambda_i - \lambda_j \sum_i c_i^{2} = \sum_{i \ne j} c_i^{2} (\lambda_i - \lambda_j) , $$
and each $\lvert \lambda_i - \lambda_j \rvert \le \lambda_{\max} - \lambda_{\min}$. For the power method use $\sin \le \tan$ and @eq:evc-power-tan.
:::

::: lean thm:evc-rayleigh-symmetric
:::

@fig:evc-power runs the method on a symmetric $6 \times 6$ matrix with eigenvalues $10, 8, 5, 3, 2, 1$. The angle falls by $0.8$ per step and the quotient error by $0.64$, as the two theorems predict. Ten steps give one digit of the vector and two of the eigenvalue.

::: figure fig:evc-power {fig=c1-evc-power width=0.8}
The power method for $A = Q \operatorname{diag}(10, 8, 5, 3, 2, 1) Q^{\mathsf T}$ from $x_0 = (1, \dots, 1)$. Black: the angle between $x_k$ and $v_1$. Accent: the error of the Rayleigh quotient. The dashed lines have the slopes $0.8$ and $0.64$ per step.
:::

For a nonsymmetric matrix the error terms of first order in $\sin\theta$ do not cancel. The quotient then converges only at the rate $\lvert \lambda_2/\lambda_1 \rvert$ of the vector.

## When the method fails

The hypothesis $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$ is essential. A1 showed two failures (@ex:eig-power-fail). If $\lambda_2 = -\lambda_1$, the even and the odd iterates converge to two different vectors, and neither is an eigenvector in general (@exr:evc-power-opposite). If a real matrix has a dominant pair of complex eigenvalues $r e^{\pm i\phi}$, real iterates turn in the plane of the two eigenvectors and never settle. Both cases need a method that works on two vectors at once, which leads to Section 4.

If $c_1 = 0$ exactly, the iterates stay in the span of $v_2, \dots, v_n$ in exact arithmetic. In floating point, rounding errors bring a component along $v_1$ back, and it then grows. A random start makes $c_1 = 0$ an event of probability zero.

::: pitfall pit:evc-power-stop
Do not stop when two successive Rayleigh quotients agree. If $\lvert \lambda_2/\lambda_1 \rvert = 0.999$, they agree to six digits long before the vector is right. Stop on the residual $\lVert A x_k - R(x_k) x_k \rVert$, and remember from @pit:evc-small-residual what it does and does not bound.
:::

::: check chk:evc-power
1. The eigenvalues are $4, 3.9, 1$. About how many steps of the power method gain one digit of the vector?
2. With $\tan\angle(x_0, v_1) = 1$ and $\lvert \lambda_2/\lambda_1 \rvert = \frac{1}{2}$, bound the angle after 10 steps for a symmetric matrix.
3. Why does the power method fail for a rotation of the plane by $90^\circ$?
:::
