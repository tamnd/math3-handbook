---
title: The unitary group
---

For $U(n)$ the characters are symmetric polynomials, and each weight space splits further until only lines are left.

## The characters

For $\lambda = (\lambda_1, \dots, \lambda_n)$ we write $|\lambda| = \lambda_1 + \dots + \lambda_n$. This sum can be negative.

::: proposition prop:wint-schur (The characters of $U(n)$) {lean="none: the proof needs the Weyl character formula, which this library has not stated yet"}
Let $\lambda_1 \ge \dots \ge \lambda_n$ be integers.

1. If $z_1, \dots, z_n \in U(1)$ are different, then
$$ \chi_\lambda(\operatorname{diag}(z_1, \dots, z_n)) = \frac{\det\big( z_j^{\lambda_k + n - k} \big)}{\det\big( z_j^{n - k} \big)} . $$ {#eq:wint-schur}
2. For $c \in U(1)$ we have $\chi_\lambda(cg) = c^{|\lambda|}\chi_\lambda(g)$. For $k \in \mathbb{Z}$ the representation with the highest weight $(\lambda_1 + k, \dots, \lambda_n + k)$ is $V(\lambda) \otimes \det^k$.
3. If $\lambda_n \ge 0$, then $\chi_\lambda$ is a symmetric homogeneous polynomial in $z_1, \dots, z_n$ of the degree $|\lambda|$, and its coefficients are integers $\ge 0$.
:::

::: proof
*Part 1.* The weight $\rho$ has the entries $\frac{n + 1}2 - k$. Let $\delta = (n - 1, \dots, 1, 0)$. Then $\delta - \rho = \frac{n - 1}2(1, \dots, 1)$, and $W$ fixes this vector. So $A_{\lambda + \delta}$ and $A_\delta$ are $A_{\lambda + \rho}$ and $A_\rho$ times the same function without zeros, and the quotient does not change. Here $W$ is the group of all permutations of the entries, and a transposition is a reflection. So $\det(w)$ is the sign of the permutation, and the alternating sum $A_{\lambda + \delta}$ is the sum that defines $\det(z_j^{\lambda_k + n - k})$.

*Part 2.* Replace $z_j$ by $cz_j$. The numerator gets the factor $c^{|\lambda| + |\delta|}$ and the denominator the factor $c^{|\delta|}$. If we add $k$ to all $\lambda_j$, then the numerator gets the factor $(z_1 \cdots z_n)^k$.

*Part 3.* Let $\mu$ be a dominant weight of $V(\lambda)$. Then $\mu \le \lambda$, so $|\mu| = |\lambda|$ and $\mu_1 + \dots + \mu_{n-1} \le \lambda_1 + \dots + \lambda_{n-1}$. Hence $\mu_n \ge \lambda_n \ge 0$. So all entries of $\mu$ are $\ge 0$, and this holds for the whole orbit of $\mu$. The rest is @eq:wint-character-sum.
:::

For $\lambda_n \ge 0$ these polynomials are called Schur polynomials. For example, for $n = 3$
$$ \chi_{(2,1,0)} = z_1^2z_2 + z_1^2z_3 + z_2^2z_1 + z_2^2z_3 + z_3^2z_1 + z_3^2z_2 + 2z_1z_2z_3 . $$

## From $U(n)$ to $U(n-1)$

Let $n \ge 2$, and let $U(n - 1)$ be the subgroup of the matrices $\operatorname{diag}(h, 1)$ in $U(n)$.

::: theorem thm:wint-branching (Branching rule) {lean="none: the proof needs the Weyl character formula, which this library has not stated yet"}
Under $U(n - 1)$ the representation $V(\lambda)$ of $U(n)$ is the direct sum of the $V(\mu)$ with
$$ \lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \mu_{n-1} \ge \lambda_n , $$ {#eq:wint-interlace}
each of them once.
:::

::: proof
Put $z_n = 1$ in @eq:wint-schur, and let $z_1, \dots, z_{n-1}$ be different and not $1$. Let $l_k = \lambda_k + n - k$, so $l_1 > \dots > l_n$. The last row of the matrix $(z_j^{l_k})$ is $(1, \dots, 1)$. For $k = 1, \dots, n - 1$ subtract the column $k + 1$ from the column $k$. This does not change the determinant, and now the last row is $(0, \dots, 0, 1)$. The other entries in the column $k < n$ are
$$ z_j^{l_k} - z_j^{l_{k+1}} = (z_j - 1)\sum_{p = l_{k+1}}^{l_k - 1} z_j^p . $$
Take the factor $z_j - 1$ out of each row and use that the determinant is linear in each column:
$$ \det\big( z_j^{l_k} \big)_{j, k \le n} = \prod_{j < n} (z_j - 1) \cdot \sum_{p_1, \dots, p_{n-1}} \det\big( z_j^{p_k} \big)_{j, k < n} , \qquad l_{k+1} \le p_k < l_k . $$
Write $p_k = \mu_k + (n - 1) - k$. Then the condition on $p_k$ says $\lambda_{k+1} \le \mu_k \le \lambda_k$, which is @eq:wint-interlace. For $\lambda = 0$ the only term is $\mu = 0$. So the denominator of @eq:wint-schur is the same product times $\det(z_j^{n - 1 - k})_{j, k < n}$. The quotient is
$$ \chi_\lambda(\operatorname{diag}(z_1, \dots, z_{n-1}, 1)) = \sum_\mu \chi_\mu(\operatorname{diag}(z_1, \dots, z_{n-1})) . $$ {#eq:wint-branch}
Both sides are continuous, so this holds on the whole torus of $U(n - 1)$. A character determines the representation (@cor:pewe-characters).
:::

For all $z \in U(1)^n$ the second part of @prop:wint-schur, with $c = z_n$, then gives
$$ \chi_\lambda(z_1, \dots, z_n) = \sum_\mu z_n^{|\lambda| - |\mu|}\,\chi_\mu(z_1, \dots, z_{n-1}) . $$ {#eq:wint-branch-weight}

We restrict again, to $U(n - 2)$ and so on down to $U(1)$, where all irreducible representations are lines.

::: definition def:wint-gelfand-tsetlin (Pattern)
A **Gelfand-Tsetlin pattern** with the top row $\lambda = (\lambda_1, \dots, \lambda_n)$ is a triangle of integers with rows of the lengths $n, n - 1, \dots, 1$ and with $\lambda$ as the first row, in which any two neighboring rows satisfy @eq:wint-interlace.
:::

::: lean def:wint-gelfand-tsetlin
:::

So the dimension of $V(\lambda)$ is the number of the patterns with the top row $\lambda$. By @eq:wint-branch-weight the pattern with the rows $r_n = \lambda, r_{n-1}, \dots, r_1$ belongs to a vector of the weight $\mu$ with
$$ \mu_k = |r_k| - |r_{k-1}| , \qquad |r_0| = 0 . $$ {#eq:wint-pattern-weight}
So the multiplicity of $\mu$ is the number of the patterns with this weight. The $V(\mu)$ in @thm:wint-branching are pairwise different. So the chain $U(1) \subset \dots \subset U(n)$ determines the lines, and $V(\lambda)$ has an orthogonal basis with one vector for each pattern, unique up to factors.

::: example ex:wint-patterns (The representation of dimension 8)
For $\lambda = (2, 1, 0)$ the second row $(p, q)$ satisfies $2 \ge p \ge 1 \ge q \ge 0$. This gives $V(2, 1)$, $V(2, 0)$, $V(1, 1)$ and $V(1, 0)$, and $8 = 2 + 3 + 1 + 2$ (@fig:wint-pattern). On $SU(3)$ the weight $(1, 1, 1)$ is $0$, so this is the representation of dimension $8$ of @ex:wint-characters.
:::

::: figure fig:wint-pattern {fig=g12-wint-pattern width=1.0}
The eight patterns with the top row $(2, 1, 0)$, in four groups by the second row. The groups are the parts of $V(2, 1, 0)$ under $U(2)$, and they have the dimensions $2$, $3$, $1$ and $2$. Below each pattern stands its weight. The weight $(1, 1, 1)$ occurs twice.
:::

## The parts of the tensor powers

The group $W$ permutes $\theta_1, \dots, \theta_n$, so
$$ (e^{\theta_1} + \dots + e^{\theta_n})\,A_{\lambda + \rho} = \sum_{w, j} \det(w)\,e^{w(\lambda + \rho) + w\theta_j} = \sum_{j=1}^n A_{\lambda + \theta_j + \rho} . $$ {#eq:wint-add-box}
If $\lambda + \theta_j$ is not dominant, then $\lambda_{j-1} = \lambda_j$. In this case a transposition fixes $\lambda + \theta_j + \rho$, and the term is $0$. So
$$ V(\lambda) \otimes \mathbb{C}^n \cong \bigoplus_j V(\lambda + \theta_j) , \qquad \text{for all } j \text{ with } \lambda + \theta_j \text{ dominant} . $$ {#eq:wint-pieri}
Start with $\lambda = 0$ and repeat this $k$ times. The multiplicity of $V(\lambda)$ in $(\mathbb{C}^n)^{\otimes k}$ is the number $f^\lambda$ of the ways from $0$ to $\lambda$ that add $1$ to one entry in each step and pass only through dominant weights. By @eq:wint-squares
$$ M_k(n) = \sum_{|\lambda| = k, \, \lambda_n \ge 0} (f^\lambda)^2 . $$ {#eq:wint-paths}
For $n = 3$ and $k = 4$ the numbers $f^\lambda$ are $1$, $3$, $2$ and $3$ for $\lambda = (4, 0, 0)$, $(3, 1, 0)$, $(2, 2, 0)$ and $(2, 1, 1)$. So $M_4(3) = 1 + 9 + 4 + 9 = 23$. This is what the averages count.

::: check chk:wint-unitary
1. Restrict the representation $V(1, 0, -1)$ of $U(3)$ to $U(2)$. Compare with @fig:wint-pattern.
2. How many patterns have the top row $(1, 1, 0, 0)$? Which representation of $U(4)$ is this?
3. Find $M_3(2)$ from @eq:wint-paths.
:::
