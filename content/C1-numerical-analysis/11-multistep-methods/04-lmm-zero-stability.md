---
title: Difference equations and zero-stability
---

Apply a method to $y' = 0$. Then $f = 0$, and @eq:lmm-method becomes $\sum_j \alpha_j y_{n + j} = 0$, a recursion for the $y_n$ with constant coefficients. The exact solution is constant, and the method should keep its values bounded for any small change of the starting values. This section finds all solutions of such recursions.

## Linear difference equations

A **linear difference equation** of order $k$ with constant coefficients is
$$ \sum_{j = 0}^{k} \alpha_j x_{n + j} = 0 \qquad (n = 0, 1, 2, \dots) , $$ {#eq:lmm-difference}
with $\alpha_k = 1$, for a sequence $x_0, x_1, \dots$ of complex numbers. Its characteristic polynomial is $\rho(\zeta) = \sum_j \alpha_j \zeta^{j}$. If $\rho(\zeta) = 0$, then $x_n = \zeta^{n}$ is a solution, since the left side of @eq:lmm-difference is $\zeta^{n} \rho(\zeta)$. A double root gives a second solution: from $\rho(\zeta) = \rho'(\zeta) = 0$,
$$ \sum_{j} \alpha_j (n + j) \zeta^{n + j} = \zeta^{n} \big( n \rho(\zeta) + \zeta \rho'(\zeta) \big) = 0 , $$
so $x_n = n \zeta^{n}$ is a solution too. The theorem says that these are all.

::: theorem thm:lmm-difference-equation (Solutions of a linear difference equation) {lean="none: Mathlib has the geometric solutions of a linear recurrence, but not the general solution when the characteristic polynomial has repeated roots"}
Let $\alpha_0 \ne 0$, and let $\rho$ have the distinct roots $\zeta_1, \dots, \zeta_r$ with the multiplicities $m_1, \dots, m_r$. A sequence solves @eq:lmm-difference if and only if
$$ x_n = \sum_{i = 1}^{r} p_i(n) \, \zeta_i^{n} \qquad (n \ge 0) $$ {#eq:lmm-general-solution}
with polynomials $p_i$ of degree less than $m_i$. The $k$ sequences $n^{l} \zeta_i^{n}$ with $0 \le l < m_i$ are a basis of the space of solutions.
:::

::: proof
A solution is fixed by $x_0, \dots, x_{k - 1}$, since @eq:lmm-difference gives $x_{n + k}$ from the $k$ values before it, and any start values are allowed. So the solutions form a vector space $V$ of dimension $k$. Let $X_n = (x_n, \dots, x_{n + k - 1})^{T}$. Then $X_{n + 1} = A X_n$ with
$$ A = \begin{bmatrix} 0 & 1 & & \\ & \ddots & \ddots & \\ & & 0 & 1 \\ -\alpha_0 & -\alpha_1 & \cdots & -\alpha_{k - 1} \end{bmatrix} , $$ {#eq:lmm-companion}
which is the transpose of the [[companion-matrix|companion matrix]] $C(\rho)$ of @def:rcf-companion. So the characteristic polynomial of $A$ is $\rho$ (A2, Chapter 7), and each $\zeta_i$ is an [[eigenvalue]] of algebraic multiplicity $m_i$. Its eigenspace has dimension 1: if $A v = \zeta v$, the first $k - 1$ rows give $v_{j + 1} = \zeta v_j$, so $v$ is a multiple of $(1, \zeta, \dots, \zeta^{k - 1})$. By @thm:jor-existence, $A = S J S^{-1}$, where $J$ has exactly one [[jordan-block|Jordan block]] $J_{m_i}(\zeta_i)$ for each root, of the size $m_i$.

Now $x_n$ is the first entry of $X_n = A^{n} X_0 = S J^{n} S^{-1} X_0$, so it is a combination of the entries of $J^{n}$. The entry $(a, a + l)$ of $J_m(\zeta)^{n}$ is $\binom{n}{l} \zeta^{n - l}$, by the binomial theorem for $(\zeta I + N)^{n}$ with $N^{l}$ the matrix of ones on the $l$-th diagonal above the main diagonal. Since $\rho(0) = \alpha_0 \ne 0$, each $\zeta_i \ne 0$, and $\binom{n}{l} \zeta^{n - l} = \zeta^{-l} \binom{n}{l} \zeta^{n}$, where $\binom{n}{l} = n (n - 1) \cdots (n - l + 1)/l!$ is a polynomial of degree $l$ in $n$, zero for $n < l$. Here $l < m_i$. So every solution lies in the span $W$ of the $k$ sequences $n^{l} \zeta_i^{n}$. Then $V \subseteq W$, $\dim W \le k = \dim V$, so $V = W$, and the $k$ sequences are linearly independent.
:::

If $\alpha_0 = 0$, the root 0 adds solutions that are zero from some $n$ on; for the Adams methods, $\rho(\zeta) = \zeta^{k - 1} (\zeta - 1)$, and only $y_{n + k - 1}$ and $y_{n + k}$ appear on the left. The theorem shows how each root acts. A root with $\lvert \zeta \rvert < 1$ gives solutions that decay, even with a polynomial factor. A simple root on the unit circle gives a bounded solution. A multiple root on the circle gives a polynomial growth, and a root outside gives an exponential growth. @fig:lmm-difference shows three cases.

::: figure fig:lmm-difference {fig=c1-lmm-difference width=0.95}
Solutions $x_0, \dots, x_{30}$ of three difference equations of order 2: (a) $x_{n + 2} - 1.8 \cos(0.5) x_{n + 1} + 0.81 x_n = 0$, roots $0.9 e^{\pm 0.5 i}$, a decaying oscillation; (b) $x_{n + 2} - 2 x_{n + 1} + x_n = 0$, the double root 1, the straight line $x_n = 1 + 0.1 n$; (c) $x_{n + 2} - 1.6 x_{n + 1} + 0.55 x_n = 0$, roots $1.1$ and $0.5$, growth like $1.1^{n}$.
:::

## The root condition

::: definition def:lmm-root-condition (Root condition)
A polynomial $\rho$ satisfies the **root condition** if all its roots lie in the closed unit disc $\lvert \zeta \rvert \le 1$, and the roots on the circle $\lvert \zeta \rvert = 1$ are simple.
:::

::: lean def:lmm-root-condition
:::

::: definition def:lmm-zero-stable (Zero-stable method)
A linear multistep method is **zero-stable** if its first characteristic polynomial satisfies the root condition.
:::

::: lean def:lmm-zero-stable
:::

By @thm:lmm-difference-equation, zero-stability means that all solutions of $\sum_j \alpha_j y_{n + j} = 0$ are bounded. The name refers to $h = 0$: as $h \to 0$ the right side of @eq:lmm-method vanishes, and the method tends to this recursion. The Adams methods are zero-stable, since the roots of $\zeta^{k - 1} (\zeta - 1)$ are 0 and 1. BDF2 has the roots 1 and $\frac{1}{3}$, and the Milne-Simpson method has the simple roots 1 and $-1$, so both are zero-stable. A consistent method always has the root 1, and zero-stability makes it simple, so $\rho'(1) \ne 0$. The program finds the roots numerically and tests the condition with a tolerance. For the methods in this chapter the roots are far enough from the circle, or exactly on it, for this to be safe.

```go file=examples/C1/multistep/multistep.go region=root-condition
z := Roots(m)
for i, zi := range z {
    r := cmplx.Abs(zi)
    if r > 1+1e-6 {
        return false // a root outside the unit circle
    }
    if r < 1-1e-6 {
        continue
    }
    for j, zj := range z {
        if j != i && cmplx.Abs(zi-zj) < 1e-6 {
            return false // a multiple root on the circle
        }
    }
}
return true
```

::: proposition prop:lmm-unstable-example (An unstable method of order 3)
The method $y_{n + 2} + 4 y_{n + 1} - 5 y_n = h (4 f_{n + 1} + 2 f_n)$ has order 3 and the error constant $\frac{1}{36}$, and it is not zero-stable. On $y' = 0$ with $y_0 = 0$ and $y_1 = \varepsilon$ it gives
$$ y_n = \frac{\varepsilon}{6} \big( 1 - (-5)^{n} \big) . $$
:::

::: proof
The order and the constant $C_4 = \frac{1}{6}$ were computed in @sec:lmm-general, and $\sigma(1) = 6$. The roots of $\rho(\zeta) = (\zeta - 1)(\zeta + 5)$ are 1 and $-5$. By @thm:lmm-difference-equation, $y_n = c_1 + c_2 (-5)^{n}$, and $c_1 + c_2 = 0$, $c_1 - 5 c_2 = \varepsilon$ give $c_2 = -\varepsilon/6$ and $c_1 = \varepsilon/6$.
:::

::: lean prop:lmm-unstable-example
:::

An error of $10^{-16}$ in $y_1$ grows by the factor $5^{40}/6 \approx 1.5 \cdot 10^{27}$ in 40 steps. On $y' = y$ the same happens: each local error of size $h^{4}$ starts a solution that grows by a factor close to 5 in each step. A smaller step means more steps to $t = 1$ and so more growth, which is @fig:lmm-opening. Order and accuracy of one step do not help when the recursion amplifies.

## Bounded powers of the companion matrix

The proof of convergence needs zero-stability in a form that works for systems and for perturbed recursions. It is a statement about the matrix @eq:lmm-companion.

::: lemma lem:lmm-companion-norm (The companion matrix and the root condition) {lean="none: the proof needs the Jordan form of the companion matrix, and it is long"}
Let $A$ be the matrix @eq:lmm-companion of $\rho$. The following are equivalent:

1. $\rho$ satisfies the root condition;
2. the powers $A^{n}$, $n \ge 0$, are bounded;
3. there is an invertible complex matrix $S$ with $\lVert S^{-1} A S \rVert_\infty \le 1$.

In case 3, the norm $\lVert x \rVert_* = \lVert S^{-1} x \rVert_\infty$ on $\mathbb{C}^{k}$ has $\lVert A x \rVert_* \le \lVert x \rVert_*$.
:::

::: proof
From 1 to 3. Let $A = S_0 J S_0^{-1}$ be the Jordan form from the proof of @thm:lmm-difference-equation, with one block per root. A block of size 1 is the number $\zeta$, with $\lvert \zeta \rvert \le 1$. A block of size $m \ge 2$ belongs to a multiple root, so by the root condition $\lvert \zeta \rvert < 1$. Let $\varepsilon = 1 - \lvert \zeta \rvert > 0$ and $D = \operatorname{diag}(1, \varepsilon, \dots, \varepsilon^{m - 1})$. Then $D^{-1} J_m(\zeta) D$ has $\zeta$ on the diagonal and $\varepsilon$ above it, so each row has the sum of sizes at most $\lvert \zeta \rvert + \varepsilon = 1$. Let $D$ be the block diagonal matrix of these scalings, with 1 for the blocks of size 1, and $S = S_0 D$. Then $S^{-1} A S = D^{-1} J D$ has the row sums of sizes at most 1, and this is the [[operator-norm|operator norm]] $\lVert \cdot \rVert_\infty$.

From 3 to 2. In the norm $\lVert \cdot \rVert_*$, $\lVert A^{n} x \rVert_* \le \lVert x \rVert_*$ for all $n$, and all norms on $\mathbb{C}^{k}$ are equivalent.

From 2 to 1. If $A v = \zeta v$ with $v \ne 0$ and $\lvert \zeta \rvert > 1$, then $A^{n} v = \zeta^{n} v$ is unbounded. If $\lvert \zeta \rvert = 1$ is a multiple root, the Jordan form has a block $J_m(\zeta)$ with $m \ge 2$, and the entry $n \zeta^{n - 1}$ of its $n$-th power is unbounded. Then $J^{n} = S_0^{-1} A^{n} S_0$ and so $A^{n}$ are unbounded.
:::

@fig:lmm-companion-powers shows $\lVert A^{n} \rVert_\infty$ for four methods. The bound in case 2 can be large even for a zero-stable method. For BDF6 the powers stay bounded, but their norms reach 17.4, so an error in the start values can be amplified by this factor.

::: figure fig:lmm-companion-powers {fig=c1-lmm-companion-powers width=0.8}
The norm $\lVert A^{n} \rVert_\infty$ for $n = 0, \dots, 40$, on a logarithmic scale, for the companion matrices of four methods. Milne-Simpson has the roots $\pm 1$ and the norm 1 for all $n$. BDF6 stays bounded, up to 17.4. For $\rho(\zeta) = (\zeta - 1)^{2}$, a double root on the circle, the norm is $2n + 1$. The last line is the method of @prop:lmm-unstable-example with the root $-5$; its norm grows like $5^{n}$, to about $10^{28}$ at $n = 40$.
:::

::: check chk:lmm-zero-stability
1. Solve $x_{n + 2} - x_{n + 1} - x_n = 0$ with $x_0 = 0$, $x_1 = 1$.
2. Is the method with $\rho(\zeta) = \zeta^{3} - \zeta$ zero-stable? And with $\rho(\zeta) = \zeta^{3} - \zeta^{2} - \zeta + 1$?
3. Write the matrix @eq:lmm-companion for BDF2 and give its eigenvalues.
:::
