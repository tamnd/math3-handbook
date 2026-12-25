---
title: The irreducible modules
---

## The modules V(m)

::: definition def:sltw-irreducible-module (The module $V(m)$) {lean="none: Mathlib has no explicit module V(m) of sl2 with its standard basis"}
For an integer $m \ge 0$, $V(m)$ is the module of homogeneous polynomials of degree $m$ in $x$ and $y$ over $\mathbb{C}$, with the operators @eq:sltw-operators. Its standard basis is
$$ v_i = \frac{1}{i!} f^i x^m = \binom{m}{i} x^{m-i} y^i, \qquad i = 0, 1, \dots, m . $$ {#eq:sltw-standard-basis}
:::

The second equality holds since $f^i x^m = m(m - 1) \cdots (m - i + 1)\, x^{m-i}y^i$. The binomial coefficients are not $0$, so the $v_i$ form a basis, and $\dim V(m) = m + 1$. @fig:sltw-ladder shows the action on this basis for $m = 4$.

::: figure fig:sltw-ladder {fig=a9-sltw-ladder width=0.95}
The module $V(4)$ on its standard basis, with the weights $4, 2, 0, -2, -4$ below. The coefficients of $f$, on the arrows to the right, are $1, 2, 3, 4$. The coefficients of $e$, on the arrows to the left, are $4, 3, 2, 1$.
:::

## The classification

::: theorem thm:sltw-classification (The irreducible modules of $\mathfrak{sl}_2$ over the complex numbers) {lean="none: this library has only that the weight is a natural number, not the classification of the irreducible modules"}
1. Let $V$ be a module over $\mathfrak{sl}_2(\mathbb{C})$ with a primitive vector $v_0$ of weight $\lambda$. Put $v_{-1} = 0$ and $v_i = f^iv_0/i!$ for $i \ge 0$. Then for all $i \ge 0$
$$ h v_i = (\lambda - 2i) v_i, \qquad f v_i = (i + 1) v_{i+1}, \qquad e v_i = (\lambda - i + 1) v_{i-1} . $$ {#eq:sltw-action}
2. If in addition $\dim V$ is finite, then $\lambda$ is an integer $m \ge 0$. The vectors $v_0, \dots, v_m$ are linearly independent, $v_i = 0$ for $i > m$, and the span of $v_0, \dots, v_m$ is an irreducible submodule of $V$.
3. For each $m \ge 0$ the module $V(m)$ is irreducible, and every irreducible module of dimension $m + 1$ over $\mathfrak{sl}_2$ is isomorphic to $V(m)$.
:::

::: proof
For part 1, the first rule of @lem:sltw-commutation gives $hf^iv_0 = f^i(h - 2i)v_0 = (\lambda - 2i)f^iv_0$. The formula for $f$ is the definition: $fv_i = f^{i+1}v_0/i! = (i + 1)v_{i+1}$. For $i \ge 1$, @eq:sltw-ef-primitive gives $ev_i = i(\lambda - i + 1)f^{i-1}v_0/i! = (\lambda - i + 1)v_{i-1}$, and $ev_0 = 0$.

For part 2, the vectors $v_i$ that are not $0$ have the different weights $\lambda - 2i$, so they are linearly independent. So only finitely many are not $0$. If $v_i = 0$, then $v_{i+1} = 0$ by the formula for $f$. So there is an $m \ge 0$ with $v_0, \dots, v_m$ all nonzero and $v_i = 0$ for $i > m$. The formula for $e$ with $i = m + 1$ reads $0 = ev_{m+1} = (\lambda - m)v_m$, and $v_m \ne 0$, so $\lambda = m$. By @eq:sltw-action the span $U$ of $v_0, \dots, v_m$ is a submodule.

Let $W \ne 0$ be a submodule of $U$, and take $w = a_0v_0 + \dots + a_Nv_N$ in $W$ with $a_N \ne 0$ and $N \le m$. Apply $e$ to it $N$ times. The terms with $i < N$ go to $0$, and
$$ e^Nw = a_N\, m(m - 1) \cdots (m - N + 1)\, v_0 . $$ {#eq:sltw-climb}
The coefficient is not $0$, since $N \le m$. So $v_0 \in W$. Then $v_i = f^iv_0/i! \in W$ for all $i$, and $W = U$. So $U$ is irreducible.

For part 3, $x^m$ is a primitive vector of weight $m$ in $V(m)$, and the vectors that part 1 builds from it are the standard basis @eq:sltw-standard-basis. They span $V(m)$, so $V(m)$ is irreducible by part 2. Let $V$ be any irreducible module of dimension $m + 1$. By @prop:sltw-primitive-exists it has a primitive vector $v_0$, and by part 2 its weight is an integer $n \ge 0$ and $v_0, \dots, v_n$ span an irreducible submodule. Since $V$ is irreducible, this submodule is $V$. So $n = m$. The linear map $V \to V(m)$ that takes $v_i$ to the $i$-th standard basis vector is bijective, and it commutes with $e$, $h$ and $f$, since both sides follow @eq:sltw-action with $\lambda = m$. So it is an isomorphism.
:::

So any primitive vector of weight $m$ in any module of finite dimension generates a copy of $V(m)$. The weights of that copy are $m, m - 2, \dots, -m$, each with a weight space of dimension $1$. The submodule that $v_0$ generates is called the [string]{.idx} of $v_0$.

::: example ex:sltw-v2-v4 (Matrices for V(2) and V(4))
In $V(2)$ the standard basis is $v_0 = x^2$, $v_1 = 2xy$, $v_2 = y^2$. By @eq:sltw-action the operators have the matrices
$$ e = \begin{bmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$
Here $ef = \operatorname{diag}(2, 2, 0)$ and $fe = \operatorname{diag}(0, 2, 2)$, so $ef - fe = h$.

In $V(4)$, @eq:sltw-action makes $ef$ the scalar $(i + 1)(4 - i)$ on $v_i$, and $fe$ the scalar $i(5 - i)$. The values are $4, 6, 6, 4, 0$ and $0, 4, 6, 6, 4$. Their differences $4, 2, 0, -2, -4$ are the weights.
:::

::: algorithm alg:sltw-matrices (The matrices of e, h and f on V(m))
Input: an integer $m \ge 0$. Output: the matrices of $e$, $h$, $f$ on $V(m)$ in the standard basis $v_0, \dots, v_m$, with integer entries.

1. Start with three zero matrices of size $m + 1$, with rows and columns numbered from $0$ to $m$.
2. For $i = 0, \dots, m$, put $m - 2i$ in place $(i, i)$ of $h$.
3. For $i = 1, \dots, m$, put $m - i + 1$ in place $(i - 1, i)$ of $e$, and $i$ in place $(i, i - 1)$ of $f$.
:::

```go file=examples/A9/sl2/sl2.go region=matrices
for i := 0; i <= m; i++ {
    h[i][i].SetInt64(int64(m - 2*i))
    if i > 0 {
        e[i-1][i].SetInt64(int64(m - i + 1)) // e v_i = (m-i+1) v_(i-1)
        f[i][i-1].SetInt64(int64(i))         // f v_(i-1) = i v_i
    }
}
```

The tests of the package check $[e, f] = h$, $[h, e] = 2e$ and $[h, f] = -2f$ on $V(m)$ for $m \le 10$.

So the eigenvalues of $h$ on an irreducible module are integers, although nothing in the definition of a module asks for this. Also, the dimension fixes an irreducible module. The adjoint module of $\mathfrak{sl}_2$ is irreducible, since $\mathfrak{sl}_2$ is simple (@thm:lalg-sl2-simple), and it has dimension $3$, so it is $V(2)$. @exr:sltw-adjoint finds the standard basis in it.

::: check chk:sltw-irreducible
1. Write the matrices of $e$ and $f$ on $V(1)$, and compare them with @eq:lalg-efh.
2. Can an irreducible module of finite dimension have the weights $3$ and $2$ at the same time?
3. A module of finite dimension has a primitive vector of weight $6$. What can you say about its dimension?
:::
