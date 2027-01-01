---
title: Stabilizable systems
---

Often we do not need every polynomial, only a Hurwitz one. Take
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
This pair is not controllable, and the root $-1$ of @sec:stbz-ackermann stays for every gain. But this root is harmless. The gain $K = (-2, 0)$ gives $A + bK = \operatorname{diag}(-1, -1)$, which is Hurwitz. If the sign of the second diagonal entry were $+1$, the root $1$ would stay instead, and no gain would help.

## The definition and the four tests

::: definition def:stbz-stabilizable (Stabilizable pair) {lean="none: no Lean tie is planned"}
The pair $(A, B)$ with $A \in \mathbb{R}^{n \times n}$ and $B \in \mathbb{R}^{n \times m}$ is **stabilizable** if there is a $K \in \mathbb{R}^{m \times n}$ such that $A + BK$ is a Hurwitz matrix.
:::

The property is called **stabilizability**. A controllable pair is stabilizable by @thm:stbz-pole-placement: take $p(s) = (s + 1)^n$. The next theorem gives three other tests. In its last condition, admissible means @def:fbck-admissible on the interval $[0, \infty)$ with $U = \mathbb{R}^m$.

::: theorem thm:stbz-stabilizable (Tests for stabilizability) {lean="none: no Lean tie is planned"}
Let $A \in \mathbb{R}^{n \times n}$ with $n \ge 1$ and $B \in \mathbb{R}^{n \times m}$. The following are equivalent.

(a) The pair $(A, B)$ is stabilizable.

(b) $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] = n$ for each $\lambda \in \mathbb{C}$ with $\operatorname{Re} \lambda \ge 0$.

(c) In the decomposition @eq:ctrb-decomposition of @thm:ctrb-decomposition, the block $A_{22}$ is a Hurwitz matrix or has the size $0$.

(d) For each $x^0 \in \mathbb{R}^n$ there is an admissible control $u$ on $[0, \infty)$ such that the solution of $x' = Ax + Bu$, $x(0) = x^0$, satisfies $x(t) \to 0$ as $t \to \infty$.
:::

Condition (d) allows a different control for each start, and the control need not come from a law. Condition (a) asks for one gain that serves all starts at once. So the theorem says that the weak demand gives the strong one.

The plan of the proof is a circle of four steps.

1. (a) to (d): the law $u = Kx$ gives, for each start, a continuous control that brings $x$ to $0$.
2. (d) to (b): a left eigenvector $q$ with $qB = 0$ for an eigenvalue with $\operatorname{Re} \lambda \ge 0$ gives $q x(t) = e^{\lambda t} q x^0$ for every control.
3. (b) to (c): by the first sentence of @thm:ctrb-hautus the eigenvalues of $A_{22}$ are the $\lambda$ where the rank drops.
4. (c) to (a): place the roots of the controllable part by @thm:stbz-pole-placement and do not change $A_{22}$.

::: proof
(a) implies (d). Let $A + BK$ be Hurwitz and $x^0 \in \mathbb{R}^n$. Put $x(t) = e^{(A + BK) t} x^0$ and $u(t) = K x(t)$. The control $u$ is continuous, so it is measurable and bounded on each bounded interval, and it is admissible. We have $x' = (A + BK) x = Ax + Bu$ and $x(0) = x^0$, so $x$ is the solution for this control. By @cor:jor-stability, $e^{(A + BK) t} \to 0$, so $x(t) \to 0$.

(d) implies (b). Suppose that (b) fails for some $\lambda$ with $\operatorname{Re} \lambda \ge 0$. By @thm:ctrb-hautus there is a complex row $q \ne 0$ with $qA = \lambda q$ and $qB = 0$. Write $q = a + ib$ with real rows $a$ and $b$. One of them is not $0$, so there is a real $x^0$ with $q x^0 \ne 0$: take $x^0 = a^{\mathsf T}$ if $a \ne 0$, and $x^0 = b^{\mathsf T}$ otherwise. Let $u$ be any admissible control and $x$ the solution from $x^0$. The function $h(t) = q x(t)$ is absolutely continuous, and for almost every $t$
$$ h'(t) = q A x(t) + q B u(t) = \lambda h(t) . $$
So $e^{-\lambda t} h(t)$ is absolutely continuous with the derivative $0$ almost everywhere, and it is constant. Hence $h(t) = e^{\lambda t} q x^0$ and $|q x(t)| = e^{t \operatorname{Re} \lambda} |q x^0| \ge |q x^0| > 0$ for all $t \ge 0$. Then $x(t)$ does not tend to $0$, for any control. This contradicts (d).

(b) implies (c). If $r = n$, the block $A_{22}$ has the size $0$. Otherwise let $\mu$ be an eigenvalue of $A_{22}$. By the first sentence of @thm:ctrb-hautus the rank of $[\mu I - A, B]$ is less than $n$, so (b) gives $\operatorname{Re} \mu < 0$. So $A_{22}$ is Hurwitz.

(c) implies (a). Let $S$ give @eq:ctrb-decomposition, with $(A_{11}, B_1)$ controllable of size $r$. If $r = 0$, then $B = 0$ and $A = A_{22}$ is Hurwitz, so $K = 0$ works. If $r \ge 1$, then @thm:stbz-pole-placement gives a real $K_1$ with $\chi_{A_{11} + B_1 K_1} = (s + 1)^r$. Put $K = [K_1, 0] S^{-1}$. Then $KS = [K_1, 0]$, and
$$ S^{-1} (A + BK) S = \begin{bmatrix} A_{11} + B_1 K_1 & A_{12} \\ 0 & A_{22} \end{bmatrix} . $$
Its eigenvalues are $-1$ and those of $A_{22}$, if any. All have negative real parts, so $A + BK$ is Hurwitz.
:::

The vector $q$ in the proof is complex, but the start $x^0$ and the gain $K$ are real, as they must be.

::: example ex:stbz-stabilizable-test (A test by hand)
Let
$$ A = \begin{bmatrix} 1 & 1 \\ 0 & -2 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
For $\lambda = 1$ the matrix $[\lambda I - A, b]$ has the rows $(0, -1, 1)$ and $(0, 3, 0)$, of rank $2$. For every other $\lambda$ with $\operatorname{Re} \lambda \ge 0$ the first two columns are already independent, since $\det(\lambda I - A) = (\lambda - 1)(\lambda + 2) \ne 0$. So the pair is stabilizable by (b). Here $Ab = b$, so $\mathcal{C}(A, b)$ has rank $1$, and the pair is not controllable. With $K = (k_1, k_2)$ we get $\det(sI - A - bK) = (s - 1 - k_1)(s + 2)$, and $k_1 = -3$ gives the double root $-2$.
:::

## A gain from the Gramian

For a controllable pair there is a gain that needs no polynomial at all. It uses the Gramian of the pair $(-A, B)$, in the notation of @def:ctrb-gramian.

::: proposition prop:stbz-kleinman-bass (A stabilizing gain from the Gramian) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be controllable, let $T > 0$, and let
$$ V_T = \int_0^T e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s} \, ds . $$ {#eq:stbz-vt}
Then $V_T$ is positive definite, and $K = -B^{\mathsf T} V_T^{-1}$ makes $A + BK$ a Hurwitz matrix.
:::

::: proof
The matrix $V_T$ is the Gramian $W_T$ of the pair $(-A, B)$. The columns of $(-A)^k B$ are those of $A^k B$ up to a sign, so $\mathcal{C}(-A, B)$ has the same rank as $\mathcal{C}(A, B)$, namely $n$. By @thm:ctrb-kalman, $V_T$ is invertible. By @eq:ctrb-gramian-form, $v^{\mathsf T} V_T v \ge 0$ for each real $v$, and $v^{\mathsf T} V_T v = 0$ would give $V_T v = 0$, since $V_T$ is symmetric and positive semidefinite, and then $v = 0$, since $V_T$ is invertible. So $V_T$ is positive definite.

Put $G(s) = e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s}$ and $E = G(T)$. Then $G'(s) = -A G(s) - G(s) A^{\mathsf T}$, and integration over $[0, T]$ gives $E - B B^{\mathsf T} = -A V_T - V_T A^{\mathsf T}$, or
$$ A V_T + V_T A^{\mathsf T} = B B^{\mathsf T} - E . $$
Since $BK V_T = -B B^{\mathsf T}$ and $V_T K^{\mathsf T} B^{\mathsf T} = -B B^{\mathsf T}$, with $F = A + BK$ this becomes
$$ F V_T + V_T F^{\mathsf T} = -B B^{\mathsf T} - E . $$ {#eq:stbz-kb}
The right side is negative semidefinite but need not be negative definite, so @thm:lyap-equation does not apply directly. We argue with an eigenvector instead. Let $\lambda$ be an eigenvalue of $F$, and let $w \ne 0$ be a complex row with $wF = \lambda w$. Since $F$ is real, $F^{\mathsf T} w^* = \bar\lambda w^*$, where $w^*$ is the conjugate transpose. Multiply @eq:stbz-kb by $w$ on the left and by $w^*$ on the right:
$$ 2 \operatorname{Re} \lambda \cdot w V_T w^* = -|wB|^2 - |w e^{-AT} B|^2 \le 0 . $$
Write $w^* = a + ib$ with real $a$ and $b$. Then $w V_T w^* = a^{\mathsf T} V_T a + b^{\mathsf T} V_T b > 0$, so $\operatorname{Re} \lambda \le 0$. If $\operatorname{Re} \lambda = 0$, then $wB = 0$, so $wA = wF - wBK = \lambda w$. So $\lambda$ is an eigenvalue of $A$ and $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] < n$, against @thm:ctrb-hautus. Hence $\operatorname{Re} \lambda < 0$ for each eigenvalue of $F$.
:::

::: example ex:stbz-kleinman-double (The double integrator again)
For $x_1' = x_2$, $x_2' = u$ we have $e^{-As} b = (-s, 1)$, so
$$ V_T = \begin{bmatrix} T^3/3 & -T^2/2 \\ -T^2/2 & T \end{bmatrix} , \qquad \det V_T = \frac{T^4}{12} . $$
Then $K = -b^{\mathsf T} V_T^{-1} = -(6/T^2, 4/T)$, and $\det(sI - A - bK) = s^2 + (4/T) s + 6/T^2$, with the roots $(-2 \pm i\sqrt{2})/T$. For $T = 1$ the law is $u = -6 x_1 - 4 x_2$. A shorter $T$ gives faster roots and larger gains. For the scalar system $x' = ax + u$ with $a \ne 0$ we get $V_T = (1 - e^{-2aT}) / (2a)$ and $a + K = -a \coth(aT)$, which is negative for each sign of $a$.
:::

```go file=examples/C24/stabilize/stabilize.go region=kleinman
// KleinmanBass returns K = -B^T V_T^{-1} of prop:stbz-kleinman-bass, where
// V_T is the Gramian of the pair (-A, B) on [0, T].
func KleinmanBass(a, b linsys.Matrix, T float64) linsys.Matrix {
    v := linsys.GramianBlock(linsys.Scale(-1, a), b, T)
    n, m := len(a), len(b[0])
    k := linsys.New(m, n)
    for j := 0; j < m; j++ {
        col := make([]float64, n)
        for i := range col {
            col[i] = b[i][j]
        }
        w := linsys.Solve(v, col) // V_T is symmetric, so row j of K is -w^T
        for i := range w {
            k[j][i] = -w[i]
        }
    }
    return k
}
```

## When a hypothesis is missing

The proposition needs controllability, not only stabilizability. For $A = \operatorname{diag}(1, -1)$ and $b = e_1$ the pair is stabilizable, but $e^{-As} b = (e^{-s}, 0)$, so $V_T$ has the second row $0$ and no inverse. The theorem needs $\operatorname{Re} \lambda \ge 0$ in (b) and not all $\lambda$: the pair at the start of this section fails the rank test at $\lambda = -1$ and is still stabilizable. For $A = \operatorname{diag}(1, 1)$ and $b = e_1$ the test fails at $\lambda = 1$, and no gain and no control at all bring $x_2(t) = e^t x_2(0)$ to $0$.

::: check chk:stbz-stabilizable
1. Is the pair $A = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$, $b = e_1$ stabilizable? Use test (b).
2. Find the gain of @prop:stbz-kleinman-bass for the double integrator with $T = 2$ and the polynomial of its closed loop.
3. For $A = \operatorname{diag}(1, -1)$ and $b = e_1$, find a number $c$ such that the control $u(t) = c e^{-t}$ brings the solution from $x^0$ to $0$ as $t \to \infty$. Which law $u = Kx$ gives the same control for every start?
:::
