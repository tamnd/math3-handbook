---
title: Semisimple operators
---

## The module of an operator

Let $V$ be a vector space of finite dimension over a field $k$, and $A$ an operator on $V$. The module $V_A$ over $k[x]$ has $x \cdot v = Av$ (@def:canf-module-of-operator). Its submodules are the $A$-invariant subspaces (@prop:canf-submodules-invariant). So $V_A$ is semisimple exactly when each invariant subspace has an invariant complement, by @thm:ssm-equivalent. A2 called such an operator semisimple, and defined it by the minimal polynomial (@def:minp-semisimple). The two definitions agree.

::: theorem thm:ssm-operator (Semisimple operators)
Let $A$ be an operator on a space $V \neq 0$ of finite dimension over a field $k$, with minimal polynomial $m_A$. Then $V_A$ is a semisimple $k[x]$-module exactly when $m_A$ is a product of distinct monic irreducible polynomials.
:::

::: proof
By @thm:snf-elementary, $V_A \cong \bigoplus_{j} k[x]/(p_j^{e_j})$, with each $p_j$ monic irreducible and $e_j \geq 1$. The polynomial $m_A$ generates the annihilator of $V_A$ (@prop:canf-annihilator-minpoly), so it is the last invariant factor. By part 2 of @thm:snf-elementary, the exponent of $p$ in it is the largest $e_j$ with $p_j = p$. So $m_A$ is a product of distinct irreducible polynomials exactly when each $e_j = 1$.

If each $e_j = 1$, then $V_A$ is a direct sum of the simple modules $k[x]/(p_j)$, so it is semisimple. Let some $e = e_j \geq 2$, with $p = p_j$. The summand $U = k[x]/(p^e)$ is a submodule of $V_A$. Its submodules are the $(p^i)/(p^e)$ with $0 \leq i \leq e$, a chain, by the correspondence of @thm:modh-isomorphism-theorems. The only simple one is $(p^{e-1})/(p^e)$, which is not all of $U$. So $U$ is not semisimple, and neither is $V_A$, by @prop:ssm-sub-quotient.
:::

::: lean thm:ssm-operator
:::

Over $\mathbb{C}$ each irreducible polynomial has degree $1$. So $V_A$ is semisimple exactly when $A$ is diagonalizable (@prop:canf-diagonalizable). Over $\mathbb{R}$ the rotation by a right angle has $m_A = x^2 + 1$, so it is semisimple, while it has no eigenvector.

::: example ex:ssm-jordan (A diagonal matrix and a Jordan block)
Let $D = \operatorname{diag}(2, 3)$ and $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ over $\mathbb{Q}$. The invariant subspaces of $D$ are $0$, the two axes and $\mathbb{Q}^2$, and the two axes are complements of each other. So $V_D \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$ is semisimple. For $J$, a line $\mathbb{Q}v$ is invariant exactly when $v$ is an eigenvector, and the eigenvectors of $J$ lie on the first axis. So the invariant subspaces of $J$ are $0$, $\mathbb{Q}e_1$ and $\mathbb{Q}^2$, and $\mathbb{Q}e_1$ has no invariant complement. Here $V_J \cong \mathbb{Q}[x]/((x - 2)^2)$ and $m_J = (x - 2)^2$ (@fig:ssm-operators).
:::

::: figure fig:ssm-operators {fig=a6-ssm-operators width=0.95}
Left: $D = \operatorname{diag}(2, 3)$ moves each point of the unit square to a point of a rectangle, and the two invariant lines, the axes, are in the accent colour. Each is a complement of the other. Right: the Jordan block $J$ shears the square. Its only invariant line is the first axis, and the other lines through $0$ move, so the first axis has no invariant complement.
:::

## A test with exact arithmetic

The proof gives a test that needs no factorization. We work over $\mathbb{Q}$. A nonconstant polynomial $p$ has a derivative $p' \neq 0$ of smaller degree, so an irreducible $p$ has $\gcd(p, p') = 1$. Write $m = p_1^{e_1} \cdots p_r^{e_r}$ with distinct monic irreducible $p_i$. The product rule gives
$$ m' = \sum_{i=1}^r e_i p_i' \, p_i^{e_i - 1} \prod_{j \neq i} p_j^{e_j} . $$ {#eq:ssm-derivative}
Here $p_i^{e_i - 1}$ divides each term. The $i$th term is not divisible by $p_i^{e_i}$, since $e_i \neq 0$ in $\mathbb{Q}$ and $p_i \nmid p_i'$, while all other terms are. So $\gcd(m, m') = p_1^{e_1 - 1} \cdots p_r^{e_r - 1}$, and $m / \gcd(m, m') = p_1 \cdots p_r$ is the squarefree part of $m$. This is @prop:minp-squarefree of A2, with the squarefree part as a bonus.

::: algorithm alg:ssm-test (Testing an operator for semisimplicity)
Input: an $n \times n$ matrix $A$ over $\mathbb{Q}$, $n \geq 1$. Output: $m_A$, its squarefree part $r$, and whether $V_A$ is semisimple.

1. $m \gets$ the last invariant factor of $A$, which is $m_A$
2. $g \gets \gcd(m, m')$, made monic, by Euclid's algorithm
3. $r \gets m / g$
4. return $m$, $r$, and whether $g = 1$
:::

::: lean alg:ssm-test
:::

The invariant factors come from the Smith form of $xI - A$ over $\mathbb{Q}[x]$, which presents $V_A$ (@thm:canf-presentation). The function `Test` in `examples/A6/semisimple` follows the algorithm, with the invariant factors of the package `canonical` of A4:

```go file=examples/A6/semisimple/semisimple.go region=test
m = Monic(ds[len(ds)-1]) // the minimal polynomial is the last invariant factor
g := GCD(m, Deriv(m))
r, _ = qx.DivMod(m, g)
return m, r, g.Deg() == 0
```

For $J$ of @ex:ssm-jordan it gives $m = (x - 2)^2$, $g = x - 2$ and $r = x - 2$, so $V_J$ is not semisimple. For $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ it gives $m = x^2 + 1$ and $g = 1$. For the block matrix $\operatorname{diag}(J, 5)$ it gives $m = (x - 2)^2 (x - 5)$ and $r = (x - 2)(x - 5)$. The tests of the package check these cases.

::: pitfall pit:ssm-derivative-char-p (The test needs characteristic $0$ or a finite field)
The argument after @eq:ssm-derivative uses $e_i \neq 0$ and $p_i' \neq 0$. Both can fail in characteristic $p$. Let $K = \mathbb{F}_p(t)$ and $m = x^p - t$. This polynomial is irreducible over $K$, so the companion matrix $A$ of $m$ gives a simple module $V_A \cong K[x]/(m)$. But $m' = p x^{p-1} = 0$, so $\gcd(m, m') = m$, and the test of @alg:ssm-test, run over $K$, would say that $V_A$ is not semisimple. Over a finite field each irreducible $p_i$ has $p_i' \neq 0$. Then $g = 1$ exactly when $m$ has no square factor, so the answer of the test is right. The part $r$ can be wrong when $\operatorname{char} k$ divides some $e_i$.
:::

Over $\mathbb{R}$ the irreducible polynomials have degree $1$ or $2$. A real polynomial of degree $2$ with roots $a \pm bi$, $b \neq 0$, gives the simple module $\mathbb{R}[x]/((x - a)^2 + b^2)$. In the basis $1, (x - a)/b$, the operator $x$ has the matrix $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, a rotation followed by a scaling. So a real operator is semisimple exactly when it is similar to a block diagonal matrix with blocks $(c)$ and blocks of this form.

::: check chk:ssm-operators
1. Is $V_A$ semisimple for $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ over $\mathbb{Q}$?
2. Let $N \neq 0$ be nilpotent. Show that $V_N$ is not semisimple.
3. Let $A$ be a real matrix with $A^2 = -I$. Is $V_A$ semisimple over $\mathbb{R}$?
:::
