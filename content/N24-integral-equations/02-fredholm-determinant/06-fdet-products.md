---
title: Products and the order of a zero
---

For matrices $\det((I - A)(I - B)) = \det(I - A) \det(I - B)$. For integral operators the product $(I - A)(I - B)$ is again of the form $I - C$, with $C = A + B - AB$. If $A$ and $B$ have the continuous kernels $a$ and $b$, then $C$ has the continuous kernel
$$ c(x, y) = a(x, y) + b(x, y) - \int_a^b a(x, z) \, b(z, y) \, dz . $$ {#eq:fdet-product-kernel}
In this formula the limits $a, b$ of the integral are the ends of the interval. The proof of the product rule goes back to matrices. It uses that @thm:fdet-limit allows the kernel to vary.

::: theorem thm:fdet-product (Product rule) {lean="none: the library has the product rule for matrices but no Fredholm determinants"}
Let $A$ and $B$ be the operators with the continuous kernels $a$ and $b$ on an interval, and let $c$ be the kernel @eq:fdet-product-kernel of $C = A + B - AB$. Then
$$ D_c(1) = D_a(1) \, D_b(1) . $$
:::

::: proof
Let $\ell$ be the length of the interval. Take the $n$ nodes $x_i$ with the step $h = \frac \ell n$, and let $A_n = (h \, a(x_i, x_j))$ and $B_n = (h \, b(x_i, x_j))$. Then $(I - A_n)(I - B_n) = I - (A_n + B_n - A_n B_n)$, and the entry $i, j$ of the last bracket is $h \, c_n(x_i, x_j)$ with
$$ c_n(x, y) = a(x, y) + b(x, y) - h \sum_{l=1}^n a(x, x_l) \, b(x_l, y) . $$
The function $c_n$ is continuous. The function $a(x, z) \, b(z, y)$ of three variables is uniformly continuous, so the sums converge to the integral uniformly in $x$ and $y$. Hence $c_n \to c$ uniformly. In $\det(I - A_n) \det(I - B_n) = \det(I - (h \, c_n(x_i, x_j)))$ let $n \to \infty$ and use part 2 of @thm:fdet-limit with $\lambda = 1$ three times. The third time the kernels $c_n$ vary.
:::

The determinant with a parameter fits in this form, since $D_k(\lambda) = D_{\lambda k}(1)$.

## Multiplicity

A zero of $D$ has an order, and we now find its meaning. It is not always the number of solutions of $u = \lambda_0 K u$. For matrices, the order of the zero $\lambda_0$ of $\det(I - \lambda A)$ is the algebraic multiplicity of the eigenvalue $\frac1{\lambda_0}$. This is the dimension of the space of generalized eigenvectors, the vectors $u$ with $(I - \lambda_0 A)^p u = 0$ for some $p$. The same is true for kernels.

Let $\lambda_0$ be a characteristic value, and consider the compact operator $\lambda_0 K$ on $C[a, b]$. By @prop:fred-chains there is a $p$ with
$$ N = \ker (I - \lambda_0 K)^p = \ker (I - \lambda_0 K)^{p+1} = \cdots , \qquad R = \operatorname{ran} (I - \lambda_0 K)^p = \operatorname{ran} (I - \lambda_0 K)^{p+1} = \cdots . $$
So $N$ is the space of all $u \in C[a, b]$ with $(I - \lambda_0 K)^q u = 0$ for some $q$. It has finite dimension, and $R$ is closed, by @thm:fred-riesz. We call $\dim N$ the *multiplicity* of $\lambda_0$, and also of the eigenvalue $\mu_0 = \frac{1}{\lambda_0}$.

::: theorem thm:fdet-multiplicity (The order of a zero) {lean="none: the library has no Fredholm determinants"}
Let $k$ be continuous on $[a, b]^2$ and let $\lambda_0$ be a characteristic value. The order of the zero $\lambda_0$ of $D$ is the dimension of
$$ N = \{ u \in C[a, b] : (I - \lambda_0 K)^p u = 0 \text{ for some } p \ge 1 \} . $$
:::

The plan of the proof has four steps:

1. Split $C[a, b] = N \oplus R$, with the projection $P$ onto $N$ along $R$.
2. Split $K = PK + (I - P)K$. The first part has a degenerate kernel, and the product of the two parts is 0.
3. So $D$ is a product of two determinants, by the product rule.
4. The first factor is $(1 - \lambda/\lambda_0)^{\dim N}$, and the second one is not 0 at $\lambda_0$.

::: proof
*Step 1.* Write $S = (I - \lambda_0 K)^p$. If $x \in N \cap R$, then $x = Sy$ and $S^2 y = 0$. So $y \in \ker S^2 = \ker S$, and $x = 0$. For any $x$ we have $Sx \in R = \operatorname{ran} S^2$, so $Sx = S^2 y$ for some $y$. Then $x - Sy \in \ker S = N$, and $x = (x - Sy) + Sy$. So $C[a, b] = N \oplus R$. Let $P$ be the projection onto $N$ along $R$. It is bounded: it is the composition of the quotient map $C[a, b] \to C[a, b]/R$, which is bounded since $R$ is closed, and the inverse of the bijection $N \to C[a, b]/R$ of spaces of finite dimension. The operator $K$ commutes with $S$, so it maps $N$ into $N$ and $R$ into $R$. Hence $PK = KP$.

*Step 2.* Let $e_1, \dots, e_m$ be a basis of $N$, so $m = \dim N$, and write $Pu = \sum_i f_i(u) \, e_i$ with bounded linear functionals $f_i$ on $C[a, b]$. The function $y \mapsto k(\cdot, y)$ is a continuous map from $[a, b]$ to the space $C[a, b]$. So the integral $Ku = \int_a^b k(\cdot, y) u(y) \, dy$ is a limit of finite sums in the norm of $C[a, b]$, and $f_i$ may be taken inside:
$$ PKu = \sum_{i=1}^m e_i \int_a^b \beta_i(y) \, u(y) \, dy , \qquad \beta_i(y) = f_i \big( k(\cdot, y) \big) . $$
The functions $\beta_i$ are continuous. So $A = PK$ has the degenerate kernel $a(x, y) = \sum_i e_i(x) \, \beta_i(y)$ with continuous functions, and $B = K - PK = (I - P)K$ has the continuous kernel $b = k - a$. Since $K$ and $P$ commute, $AB = PK(I - P)K = P(I - P)K^2 = 0$. The kernel of $AB$ is continuous and its operator is 0. So the kernel is 0.

*Step 3.* For each $\lambda$ we have $(I - \lambda A)(I - \lambda B) = I - \lambda A - \lambda B + \lambda^2 AB = I - \lambda K$. By @thm:fdet-product
$$ D_k(\lambda) = D_a(\lambda) \, D_b(\lambda) . $$

*Step 4.* By @eq:fdet-degenerate-determinant $D_a(\lambda) = \det(I - \lambda A')$ with the matrix $A'_{ij} = \int \beta_i e_j = f_i(Ke_j)$. This is the matrix of $K$ restricted to $N$ in the basis $e_1, \dots, e_m$. On $N$ we have $(I - \lambda_0 K)^p = 0$, so the only eigenvalue of $A'$ is $\frac1{\lambda_0}$, and $D_a(\lambda) = (1 - \lambda/\lambda_0)^m$.

Suppose that $D_b(\lambda_0) = 0$. By @thm:fdet-zeros there is a $u \ne 0$ with $u = \lambda_0 B u = \lambda_0 (I - P)Ku$. So $u$ is in the range of $I - P$, which is $R$, and $Pu = 0$. Then $PKu = KPu = 0$, and $u = \lambda_0 K u$. So $u \in N \cap R = \{0\}$, a contradiction. Hence $D_b(\lambda_0) \ne 0$, and the zero $\lambda_0$ of $D_k$ has the order $m$.
:::

So the zeros of $D$, each repeated by its order, are the numbers $\frac{1}{\mu_j}$, where the $\mu_j$ are the nonzero eigenvalues of $K$, each repeated by its multiplicity.

The spaces $N$ are the same in $L^2[a, b]$. By the binomial formula $(I - \lambda_0 K)^p = I - \tilde K$, where $\tilde K$ has a continuous kernel. So each $u \in L^2[a, b]$ with $u = \tilde K u$ is continuous. We can speak of the eigenvalues of $K$ and of their multiplicities without a choice of the space.

::: example ex:fdet-double-zero (A double zero with one solution)
On $[0, 1]$ let $\varphi_1(x) = 1$ and $\varphi_2(x) = \sqrt2 \cos \pi x$. They are orthonormal: $\int \varphi_i \varphi_j = \delta_{ij}$. For a real number $\varepsilon$ let
$$ k_\varepsilon(x, y) = \varphi_1(x) \varphi_1(y) + \varphi_2(x) \varphi_2(y) + \varphi_1(x) \varphi_2(y) + \varepsilon \, \varphi_2(x) \varphi_1(y) . $$
In the basis $\varphi_1, \varphi_2$ the operator has the matrix $\begin{bmatrix} 1 & 1 \\ \varepsilon & 1 \end{bmatrix}$, so $D(\lambda) = (1 - \lambda)^2 - \varepsilon \lambda^2$.

For $\varepsilon = 0$ there is a double zero at $\lambda = 1$. The equation $u = Ku$ has only the solutions $u = c\varphi_1$. But $(I - K)^2 \varphi_2 = 0$, so $N$ is spanned by $\varphi_1$ and $\varphi_2$, and its dimension is 2. For $\varepsilon > 0$ the double zero splits into the two zeros $\frac{1}{1 \pm \sqrt\varepsilon}$. A change of size $\varepsilon = 0.01$ in the kernel moves the zeros by about $0.1$. For $\varepsilon < 0$ the two zeros are not real (@fig:fdet-multiplicity).
:::

::: figure fig:fdet-multiplicity {fig=n24-fdet-multiplicity width=0.78}
The determinant $D(\lambda) = (1 - \lambda)^2 - \varepsilon\lambda^2$ of @ex:fdet-double-zero near $\lambda = 1$. Solid: $\varepsilon = 0$, a double zero. Dashed: $\varepsilon = 0.01$, two zeros near $0.909$ and $1.111$. Dotted: $\varepsilon = -0.01$, no real zero.
:::

::: check chk:fdet-products
1. Let $a$ be a continuous kernel with $D_a(1) \ne 0$. Show that $(I - A)^{-1} = I - B$ with a continuous kernel $b$, and that $D_b(1) = \frac{1}{D_a(1)}$.
2. Let $k$ be continuous, real and symmetric. Show that $(I - \lambda_0 K)^2 u = 0$ implies $(I - \lambda_0 K)u = 0$. What is the order of a zero of $D$ in this case?
3. Find $N$ and the order of the zero of $D$ for $k(x, y) = \cos(x - y)$ on $[0, 2\pi]$.
:::
