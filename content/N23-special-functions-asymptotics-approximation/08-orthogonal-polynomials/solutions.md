---
title: Solutions
---

## Check yourself

::: answer chk:opol-opening
1. For $x^4$ Simpson's rule gives $\frac13(1 + 0 + 1) = \frac23$. The other rule gives $2 \cdot \frac59 \cdot \frac{9}{25} = \frac25$, the right value. For $x^6$ it gives $2 \cdot \frac59 \cdot \frac{27}{125} = \frac{6}{25} = 0.24$, and the integral is $\frac27 = 0.2857\ldots$
2. We move the interval by 1. The nodes are $1$ and $1 \pm \sqrt{3/5}$, and the weights stay $\frac89$, $\frac59$ and $\frac59$.
3. For $f(x) = (x - x_1)^2 (x - x_2)^2 (x - x_3)^2$ the rule gives 0, and the integral is positive.
:::

::: answer chk:opol-recurrence
1. $p_0 = s_0^{-1/2}$ and $b_0 = \int x \, p_0^2 \, d\mu = \frac{s_1}{s_0}$. So $b_0$ is the center of mass.
2. The new polynomials are $p_n \big( \frac{x - t}{s} \big)$. The new numbers are $s \, a_n$ and $s \, b_n + t$.
3. The polynomials $p_0, \dots, p_{N-1}$ exist. The next polynomial $\pi_N$ is the product of $x - x_i$ over the $N$ points of the support. Its norm is 0, so we cannot divide by it.
:::

::: answer chk:opol-zeros
1. The zero of $p_1$ is $b_0$. For $b_0 = b_1 = 0$ the zeros of $p_2$ are the eigenvalues $\pm a_1$ of $J_2$.
2. No. At a common zero the left side of @eq:opol-wronskian would be 0.
3. All zeros lie in $(0, 1)$. The interval $(\frac13, \frac12)$ has the measure 0, so it contains at most one zero, by @ex:opol-gap.
:::

::: answer chk:opol-quadrature
1. The degree of $p_j \, p_k$ is at most $2n - 2$, and the rule is exact up to the degree $2n - 1$.
2. No. For $f(x) = 5x^4 - 3x^2$ and the Legendre weight the integral is 0. The rule with one node gives $2f(0) = 0$. The rule with the two nodes $\pm\frac{1}{\sqrt3}$ gives $2 \big( \frac59 - 1 \big) = -\frac89$.
3. Too small, because the right side of @eq:opol-gauss-error is positive.
:::

::: answer chk:opol-favard
1. The measure $\frac{dx}{\pi \sqrt{1 - x^2}}$ on $(-1, 1)$ of @ex:opol-chebyshev. The sequences are bounded, so it is the only one.
2. Mass could move to infinity, and a function with bounded support does not see it. Then the limit measure could have a smaller mass or smaller moments. The bound $s_{2m+2}/R$ says that the part of the moment of order $m$ outside $(-R, R]$ is small for all $N$ at the same time.
3. No. The two rules are the same for each $n$, and the integrals are 0 and $\int_0^\infty w_0(x) \sin^2(2\pi \ln x) \, dx > 0$. So at least one of the two limits is wrong.
:::

::: answer chk:opol-completeness
1. Yes. The support is $\{1, \frac12, \frac13, \dots\} \cup \{0\}$, and this is a compact set.
2. The number $x^{-\ln x} = e^{-(\ln x)^2}$ decreases more slowly than $e^{-cx}$. So $\int e^{cx} \, w_0 \, dx = \infty$ for each $c > 0$, and we have no strip in which $\Phi$ is holomorphic.
3. By the theorem of Parseval the sum is $\int_{-1}^1 f^2 \, dx = 2$, because $\int P_n^2 \, dx = \frac{2}{2n+1}$.
:::

::: answer chk:opol-classical
1. The measure $\sqrt{1 - x^2} \, dx$. The second row of the table with $\lambda = 1$ gives $a_n = \frac12$.
2. $P_1^{(\alpha,\beta)}(x) = \alpha + 1 - (\alpha + \beta + 2) \frac{1 - x}{2}$. Its zero is $\frac{\beta - \alpha}{\alpha + \beta + 2}$, and this is $b_0$.
3. For $\alpha = -1$ the weight $(1 - x)^{-1} (1 + x)^\beta$ is not integrable. Also $w \varphi$ does not tend to 0 at $x = 1$, so the boundary terms remain.
:::

::: answer chk:opol-generating
1. With $C_0 = 1$ and $C_1 = 2\lambda x$ the case $n = 1$ gives $2 C_2 = 2(1 + \lambda) x \cdot 2\lambda x - 2\lambda$. So $C_2^{(\lambda)}(x) = 2\lambda(\lambda + 1) x^2 - \lambda$.
2. We replace $x$ and $r$ by $-x$ and $-r$ in @eq:opol-gen-hermite. So $H_n(-x) = (-1)^n H_n(x)$. For $x = 0$ the right side of @eq:opol-gen-laguerre is $(1 - r)^{-\alpha-1}$, so $L_n^{(\alpha)}(0) = \frac{(\alpha+1)_n}{n!}$.
3. The value is $(1 - r^2)^{-1/2} \exp \big( \frac{2x^2 r}{1 + r} \big)$. It tends to $\infty$ as $r \to 1$.
:::

::: answer chk:opol-asymptotics
1. $\theta = \frac{(m + \frac34) \pi}{n + \frac12}$ with integers $m$. Their distance is $\frac{\pi}{n + 1/2}$. This is the bound of @prop:opol-legendre-spacing, so the bound is reached in the limit.
2. Here $P_n^{(-1/2,-1/2)} = \frac{(1/2)_n}{n!} \, T_n$ and $T_n(\cos\frac zn) = \cos z$. The factor $n^{1/2} \frac{(1/2)_n}{n!}$ tends to $\frac{1}{\Gamma(1/2)} = \frac{1}{\sqrt\pi}$. So $(z/2)^{1/2} J_{-1/2}(z) = \frac{\cos z}{\sqrt\pi}$, and for $z > 0$ we get $J_{-1/2}(z) = \sqrt{\frac{2}{\pi z}} \cos z$.
3. The measures $\mu$ and $c\mu$ with $c > 0$ have the same matrix. The weights have the sum $\mu(\mathbb{R})$, so they need this number.
:::

::: answer chk:opol-link-numerical-integration
1. $\alpha_k = b_k = 0$ and $\beta_k = a_k^2 = \frac{k^2}{4k^2 - 1}$.
2. The derivatives of even order are positive, so the Gauss rule is too small. The derivatives of odd order are negative. For the node 1 the factor $x - 1$ is negative too, so the error is positive and the Radau rule is too small. For the node $-1$ the factor $x + 1$ is positive, and the rule is too large.
:::

## Solutions

::: solution exr:opol-first-three
The moments are $s_n = \frac{1}{n+1}$. So $p_0 = 1$ and $\pi_1 = x - \frac12$. Next,
$$ \int_0^1 (x - \tfrac12)^2 \, dx = \tfrac{1}{12} , \qquad \text{so} \quad p_1 = \sqrt{12} \, (x - \tfrac12) = \sqrt3 \, (2x - 1) . $$
For $\pi_2 = x^2 + bx + c$ the two conditions are $\frac13 + \frac b2 + c = 0$ and $\frac14 + \frac b3 + \frac c2 = 0$. They give $b = -1$ and $c = \frac16$. Finally $\int_0^1 (x^2 - x + \frac16)^2 \, dx = \frac{1}{180}$, and
$$ p_2 = \sqrt{180} \, \big( x^2 - x + \tfrac16 \big) = \sqrt5 \, (6x^2 - 6x + 1) . $$
In general $p_n(x) = \sqrt{2n + 1} \; P_n(2x - 1)$, by @ex:opol-legendre-recurrence and an affine change of $x$.
:::

::: solution exr:opol-two-nodes
The nodes are the zeros $\pm\frac{1}{\sqrt3}$ of $P_2(x) = \frac12 (3x^2 - 1)$. By symmetry the weights are equal, and their sum is 2. So the rule is $f(-\frac{1}{\sqrt3}) + f(\frac{1}{\sqrt3})$. The first coefficient of $p_2 = \sqrt{5/2} \, P_2$ is $\kappa_2 = \sqrt{5/2} \cdot \frac32$, so $\kappa_2^2 = \frac{45}{8}$. By @thm:opol-gauss-error the integral minus the rule is
$$ \frac{f^{(4)}(\xi)}{4! \cdot 45/8} = \frac{f^{(4)}(\xi)}{135} . $$
Test: for $x^4$ this is $\frac{24}{135} = \frac{8}{45}$, and $\frac25 - \frac29 = \frac{8}{45}$.
:::

::: solution exr:opol-symmetric
The polynomials $(-1)^n p_n(-x)$ have the first coefficients $\kappa_n > 0$. By the symmetry of $\mu$
$$ \int p_m(-x) \, p_n(-x) \, d\mu(x) = \int p_m \, p_n \, d\mu , $$
so they are orthonormal. By uniqueness in @thm:opol-recurrence they are the $p_n$. Then $p_n^2$ is even, $x \, p_n(x)^2$ is odd, and its integral $b_n$ is 0.

Now let all $b_n$ be 0. The claim is true for $p_{-1} = 0$ and for $p_0$. If it is true for $n - 1$ and $n$, then $a_{n+1} \, p_{n+1}(-x) = -x \, p_n(-x) - a_n \, p_{n-1}(-x) = (-1)^{n+1} \big( x \, p_n(x) - a_n \, p_{n-1}(x) \big)$. This is $(-1)^{n+1} a_{n+1} \, p_{n+1}(x)$.
:::

::: solution exr:opol-semicircle
Let $U_n(\cos\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$. The addition formula of the sine function gives $2\cos\theta \sin((n+1)\theta) = \sin((n+2)\theta) + \sin(n\theta)$, so $2x \, U_n = U_{n+1} + U_{n-1}$ with $U_0 = 1$ and $U_{-1} = 0$. So $U_n$ is a polynomial of degree $n$ with the first coefficient $2^n > 0$. With $x = \cos\theta$ we have $\sqrt{1 - x^2} \, dx = \sin^2\theta \, d\theta$ up to the direction, and
$$ \frac2\pi \int_{-1}^1 U_m \, U_n \sqrt{1 - x^2} \, dx = \frac2\pi \int_0^\pi \sin((m+1)\theta) \sin((n+1)\theta) \, d\theta . $$
This is 1 for $m = n$ and 0 for $m \ne n$. So $p_n = U_n$. The recurrence is $x \, p_n = \frac12 p_{n+1} + \frac12 p_{n-1}$, so $a_n = \frac12$ for all $n \ge 1$ and $b_n = 0$.
:::

::: solution exr:opol-least-norm
1. A polynomial $q$ of degree $n$ with the first coefficient 1 has the form $q = \frac{1}{\kappa_n} p_n + \sum_{j<n} c_j \, p_j$. So $\int |q|^2 \, d\mu = \frac{1}{\kappa_n^2} + \sum_{j<n} |c_j|^2$. This is least if all $c_j$ are 0. The norm is then $\frac{1}{\kappa_n}$.
2. For the Legendre weight $\kappa_3 = \sqrt{7/2} \cdot \frac52$, so $\kappa_3^2 = \frac{175}{8}$. The least value is $\frac{8}{175}$, for the polynomial $x^3 - \frac35 x$.
:::

::: solution exr:opol-quasi
For $c = 0$ this is @thm:opol-zeros. Let $c \ne 0$, let $r = p_{n+1} + c \, p_n$, and let $y_1 < \dots < y_{n+1}$ be the zeros of $p_{n+1}$. Then $r(y_j) = c \, p_n(y_j)$. By @eq:opol-wronskian $p_{n+1}'(y_j) \, p_n(y_j) > 0$, so the signs of $p_n(y_j)$ alternate. So $r$ has a zero in each of the $n$ intervals $(y_j, y_{j+1})$, and these lie inside the smallest interval that contains the support.

One more zero lies outside $[y_1, y_{n+1}]$. At $y_{n+1}$ we have $p_{n+1}' > 0$, so $p_n(y_{n+1}) > 0$. If $c < 0$, then $r(y_{n+1}) < 0$, and $r(x) \to \infty$ as $x \to \infty$, so there is a zero to the right. At $y_1$ the sign of $p_n$ is $(-1)^n$. If $c > 0$, then $r(y_1)$ has the sign $(-1)^n$, and for $x \to -\infty$ the sign of $r$ is $(-1)^{n+1}$, so there is a zero to the left. We have $n + 1$ different real zeros, and the degree is $n + 1$.
:::

::: solution exr:opol-determinant
For $n \ge 1$ the matrix $(s_{i+j})$ is real and symmetric, and by @eq:opol-moment-condition its quadratic form is positive for all vectors except 0. So all its eigenvalues are positive (@thm:spectral-real), and $D_n > 0$.

Let $\Delta(x)$ be the large determinant. We expand it along the last row. It is a polynomial, and the coefficient of $x^n$ is $D_n$. We multiply the last row by $x^k$ and integrate. So $\int x^k \, \Delta \, d\mu$ is the determinant with the last row $s_k, s_{k+1}, \dots, s_{k+n}$. For $k < n$ two rows are equal, and the value is 0. For $k = n$ it is $D_{n+1}$. So $\Delta$ is orthogonal to all polynomials of a lower degree, and
$$ \int \Delta^2 \, d\mu = D_n \int x^n \, \Delta \, d\mu = D_n \, D_{n+1} . $$
So $p_n = \Delta / \sqrt{D_n D_{n+1}}$. The first coefficient is $\kappa_n = \sqrt{D_n/D_{n+1}}$, and
$$ a_n^2 = \frac{\kappa_{n-1}^2}{\kappa_n^2} = \frac{D_{n-1} \, D_{n+1}}{D_n^2} \qquad (n \ge 1) . $$
:::

::: solution exr:opol-chebyshev-weights
Let $\theta_k = \frac{(2k-1)\pi}{2n}$. The polynomials $T_0, \dots, T_{2n-1}$ span the polynomials of degree at most $2n - 1$, so we test the rule for them. For $T_0 = 1$ both sides are $\pi$. For $1 \le j \le 2n - 1$ the integral is $\int_0^\pi \cos j\theta \, d\theta = 0$. The sum is the real part of a geometric series:
$$ \sum_{k=1}^n e^{ij\theta_k} = e^{ij\pi/(2n)} \, \frac{1 - e^{ij\pi}}{1 - e^{ij\pi/n}} = \frac{1 - (-1)^j}{e^{-ij\pi/(2n)} - e^{ij\pi/(2n)}} = \frac{i \, (1 - (-1)^j)}{2 \sin \frac{j\pi}{2n}} . $$
The denominator is not 0 because $0 < j < 2n$, and the number is purely imaginary. So the sum of the cosines is 0. The rule is exact up to the degree $2n - 1$, and by part 3 of @thm:opol-gauss it is the Gauss rule.
:::

::: solution exr:opol-laguerre-derivative
We take the derivative of @eq:opol-laguerre-sum and put $k = j + 1$:
$$ \frac{d}{dx} L_n^{(\alpha)}(x) = -\sum_{k=1}^n \frac{(-x)^{k-1}}{(k-1)!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n-k)!} = -\sum_{j=0}^{n-1} \frac{(-x)^j}{j!} \cdot \frac{(\alpha + 1 + j + 1)_{n-1-j}}{(n-1-j)!} . $$
The last sum is $L_{n-1}^{(\alpha+1)}(x)$. A second way: the derivative of @eq:opol-gen-laguerre with respect to $x$ multiplies the right side by $\frac{-r}{1 - r}$.
:::

::: solution exr:opol-hermite-laguerre
Let $q$ be a polynomial of a degree less than $2n$. We show that $\int_{-\infty}^\infty L_n^{(-1/2)}(x^2) \, q(x) \, e^{-x^2} \, dx = 0$. The odd part of $q$ gives 0. The even part is $r(x^2)$ with a polynomial $r$ of a degree less than $n$. With $t = x^2$
$$ \int_{-\infty}^\infty L_n^{(-1/2)}(x^2) \, r(x^2) \, e^{-x^2} \, dx = \int_0^\infty L_n^{(-1/2)}(t) \, r(t) \, t^{-1/2} e^{-t} \, dt = 0 . $$
So $L_n^{(-1/2)}(x^2)$ is a multiple of $H_{2n}$. Its first coefficient is $\frac{(-1)^n}{n!}$, and that of $H_{2n}$ is $2^{2n}$. This gives the factor.

In the same way $x \, L_n^{(1/2)}(x^2)$ is orthogonal to all polynomials of a degree less than $2n + 1$. For an odd $q = x \, r(x^2)$ the integral is $\int_0^\infty L_n^{(1/2)}(t) \, r(t) \, t^{1/2} e^{-t} \, dt = 0$. So $H_{2n+1}(x) = (-1)^n \, 2^{2n+1} \, n! \; x \, L_n^{(1/2)}(x^2)$.
:::

::: solution exr:opol-radau
1. Let $y_1, \dots, y_n$ and $v_1, \dots, v_n$ be the nodes and weights of the Gauss rule for the measure $(1 + x) \, dx$ on $[-1, 1]$. The nodes are the zeros of $P_n^{(0,1)}$, and they lie in $(-1, 1)$. Let $f$ be a polynomial of degree at most $2n$. Then $f(x) = f(-1) + (1 + x) \, g(x)$ with a polynomial $g$ of degree at most $2n - 1$, and
$$ \int_{-1}^1 f \, dx = 2f(-1) + \int_{-1}^1 g(x) \, (1 + x) \, dx = 2f(-1) + \sum_{k=1}^n v_k \, \frac{f(y_k) - f(-1)}{1 + y_k} . $$
So the rule with the weights $w_k = \frac{v_k}{1 + y_k} > 0$ at $y_k$ and $w_0 = 2 - \sum w_k$ at $-1$ is exact. For $f(x) = \prod (x - y_k)^2$ it says $w_0 \, f(-1) = \int f \, dx > 0$, so $w_0 > 0$.
2. For $n = 1$ the polynomial $x + b$ with $\int_{-1}^1 (x + b)(1 + x) \, dx = \frac23 + 2b = 0$ has the zero $y_1 = \frac13$. Then $v_1 = \int (1 + x) \, dx = 2$ and $w_1 = \frac{2}{4/3} = \frac32$. So the rule is $\frac12 f(-1) + \frac32 f(\frac13)$. For $1$, $x$ and $x^2$ it gives $2$, $0$ and $\frac23$.
:::

::: solution exr:opol-lambda-end
1. Here $p_j(1)^2 = (j + \frac12) \, P_j(1)^2 = j + \frac12$. So $K_n(1, 1) = \sum_{j=0}^{n-1} (j + \frac12) = \frac{n(n-1)}{2} + \frac n2 = \frac{n^2}{2}$.
2. For $p(1) = 0$ this is clear. If $p(1) \ne 0$, we apply @prop:opol-christoffel-function to $p/p(1)$. Equality holds exactly for the multiples of
$$ K_n(1, x) = \sum_{j=0}^{n-1} \big( j + \tfrac12 \big) P_j(x) = \frac n2 \cdot \frac{P_{n-1}(x) - P_n(x)}{1 - x} . $$
The last step is the formula of Christoffel and Darboux with @eq:opol-legendre-ab.
:::

::: solution exr:opol-quarter
We put $x = t^4$ and use $\int_0^\infty t^{m} e^{-(1-i)t} \, dt = \frac{m!}{(1 - i)^{m+1}}$:
$$ \int_0^\infty x^n e^{-x^{1/4}} \sin x^{1/4} \, dx = 4 \int_0^\infty t^{4n+3} e^{-t} \sin t \, dt = 4 \operatorname{Im} \frac{(4n + 3)!}{(1 - i)^{4n+4}} . $$
Since $(1 - i)^2 = -2i$, we have $(1 - i)^4 = -4$, so $(1 - i)^{4n+4} = (-4)^{n+1}$ is real. The integral is 0, and both weights have the moments $4 \, (4n + 3)!$. Both weights are $\ge 0$.

The function $\sin x^{1/4}$ is bounded and not 0, so it is an element of $L^2$ that is orthogonal to all polynomials. The polynomials are not dense. The weight is not covered by @thm:opol-complete, because $x^{1/4}$ grows more slowly than $cx$.
:::

::: solution exr:opol-turan
*Two formulas for the derivative.* Let $G(x, r)$ be the left side of @eq:opol-gen-legendre and $\varrho = 1 - 2xr + r^2$. Then $\varrho \, \partial_x G = r \, G$ and $\varrho \, \partial_r G = (x - r) \, G$. So $(x - r) \, \partial_x G = r \, \partial_r G$ and $\partial_x G - 2xr \, \partial_x G + r^2 \, \partial_x G = r \, G$. The coefficients of $r^n$ and of $r^{n+1}$ are
$$ x P_n' - P_{n-1}' = n P_n , \qquad P_{n+1}' - 2x P_n' + P_{n-1}' = P_n . $$
Their sum is $P_{n+1}' - x P_n' = (n + 1) P_n$. With $n - 1$ in place of $n$ this is $P_n' = x P_{n-1}' + n P_{n-1}$. Here we put $P_{n-1}' = x P_n' - n P_n$ and get $(1 - x^2) P_n' = n (P_{n-1} - x P_n)$. The recurrence $(n + 1) P_{n+1} + n P_{n-1} = (2n + 1) x P_n$ is the case $\lambda = \frac12$ of @eq:opol-gegenbauer-recurrence. So with $P = P_n$
$$ P_{n-1} = x P + \frac{1 - x^2}{n} \, P' , \qquad P_{n+1} = x P - \frac{1 - x^2}{n + 1} \, P' . $$

*The quotient.* Let $N = n(n + 1)$. Since $\frac1n - \frac{1}{n+1} = \frac1N$, we get
$$ P_n^2 - P_{n-1} P_{n+1} = (1 - x^2) \, E(x) , \qquad E = P^2 + \frac{(1 - x^2) P'^2 - x P P'}{N} . $$
In $E'$ we use $(1 - x^2) P'' = 2x P' - N P$ (@eq:frob-legendre-selfadjoint). The terms with $P P'$ and the factor $N$ cancel, and
$$ N E' = x P'^2 - P P' - x P P'' . $$

*The sign.* Let $x_1, \dots, x_n$ be the zeros of $P$. Then $\frac{P'}{P} = \sum \frac{1}{x - x_k}$ and $\frac{P'^2 - P P''}{P^2} = \sum \frac{1}{(x - x_k)^2}$. So outside the zeros
$$ N E' = P^2 \sum_{k=1}^n \Big( \frac{x}{(x - x_k)^2} - \frac{1}{x - x_k} \Big) = P^2 \sum_{k=1}^n \frac{x_k}{(x - x_k)^2} . $$
The zeros are symmetric. The zeros $x_k > 0$ and $-x_k$ together give
$$ \frac{x_k}{(x - x_k)^2} - \frac{x_k}{(x + x_k)^2} = \frac{4x \, x_k^2}{(x^2 - x_k^2)^2} \ge 0 \qquad (x \ge 0) . $$
So $E' \ge 0$ on $[0, 1]$. At $x = 0$ we have $E(0) = P(0)^2 + P'(0)^2/N > 0$, because all zeros of $P$ are simple. So $E > 0$ on $[0, 1]$, and on $[-1, 0]$ too, because $E$ is even. The claim follows. At $x = \pm 1$ the factor $1 - x^2$ is 0, and there equality holds.
:::

::: solution exr:opol-bochner
*The coefficients.* The case $n = 0$ gives $C = \nu_0$. So $C$ is constant, and we may subtract it: let $C = 0$. The case $n = 1$ gives $B = \nu_1 p_1/\kappa_1$, a polynomial of degree at most 1. The case $n = 2$ gives $A p_2'' = \nu_2 p_2 - B p_2'$, so $A$ is a polynomial of degree at most 2. We write $A = A_2 x^2 + A_1 x + A_0$ and $B = B_1 x + B_0$. The coefficients of $x^n$ in $D p_n = \nu_n p_n$ give $\nu_n = n \big( (n-1) A_2 + B_1 \big)$.

*Two identities.* The $p_n$ are an orthonormal basis of the polynomials, and $D$ multiplies them by real numbers. So $\int (Dp) \, q \, d\mu = \int p \, (Dq) \, d\mu$ for all real polynomials. With $q = 1$ we get $\int Dp \, d\mu = 0$. Each polynomial $f$ is a derivative $p'$, so
$$ \int (A f' + B f) \, d\mu = 0 \qquad \text{for all polynomials } f . $$
We call this identity (1). Next, $D(pq) = p \, Dq + q \, Dp + 2A p'q'$. We integrate. The left side gives 0 and the first two terms are equal, so $\int p \, Dq \, d\mu = -\int A p' q' \, d\mu$. We call this identity (2).

*The moments are determined.* We show that $\nu_n \ne 0$ for $n \ge 1$. Suppose that $\nu_n = 0$, and let $g = p_n' \ne 0$. Then $D p_n = 0$, and (2) with $q = p_n$ gives $\int A \, p' g \, d\mu = 0$ for all $p$. We choose $p$ with $p' = A g$. So $\int A^2 g^2 \, d\mu = 0$, and $A g = 0$, which is false. Now (1) with $f = x^{n-1}$, $n \ge 1$, is
$$ \frac{\nu_n}{n} \, s_n + \big( (n-1) A_1 + B_0 \big) \, s_{n-1} + (n - 1) \, A_0 \, s_{n-2} = 0 . $$
We call this identity (3). So $A$, $B$ and $s_0$ determine all moments, and so they determine all $p_n$. We take $s_0 = 1$. By @prop:opol-classical-ode and its proof a classical family satisfies (1) with its own $A$ and $B$. So it is enough to show that an affine change of $x$ and a constant factor bring $A$ and $B$ to the form of a classical family.

*Case 1: $A$ is constant.* We divide $D$ by $A$, so $A = 1$. Then $B_1 = \nu_1 \ne 0$. With $f = B$ (1) says $B_1 + \int B^2 \, d\mu = 0$, so $B_1 < 0$. We move the zero of $B$ to 0 and change the scale, and we get $B = -2x$. This is the family of Hermite.

*Case 2: $A$ has the degree 1.* We move its zero to 0. With $x = ct$ and a factor the operator becomes $t \, \partial_t^2 + (B_1 c \, t + a) \, \partial_t$ with a real number $a$. Here $B_1 = \nu_1 \ne 0$, and we choose $c = -\frac{1}{B_1}$. So $A = x$ and $B = a - x$. Then (3) gives $s_1 = a$ and $s_2 = a(a + 1)$. The support has more than one point, so $0 < \int (x - s_1)^2 \, d\mu = s_2 - s_1^2 = a$. This is the family of Laguerre with $\alpha = a - 1 > -1$.

*Case 3: $A$ has two different real zeros.* We move them to $\pm 1$ and choose the factor such that $A = 1 - x^2$. We write $B = b(1 - x) - a(1 + x)$ with real $a$ and $b$, and $s = a + b$. Then $\nu_n = -n(n - 1 + s)$, so $s + i \ne 0$ for all integers $i \ge 0$. Let $M_{j,k} = \int (1 - x)^j (1 + x)^k \, d\mu$. For $f = (1 - x)^j (1 + x)^k$ the identity (1) says $(b + k) \, M_{j+1,k} = (a + j) \, M_{j,k+1}$. Also $M_{j+1,k} + M_{j,k+1} = 2 M_{j,k}$. Together
$$ M_{j+1,k} = \frac{2(a + j)}{s + j + k} \, M_{j,k} , \qquad M_{j,k+1} = \frac{2(b + k)}{s + j + k} \, M_{j,k} . $$
As $j \to \infty$, $M_{2j+2,0}/M_{2j,0} \to 4$. Suppose that $\mu(\{ |1 - x| \ge \varrho \}) = m > 0$ for some $\varrho > 2$. Then $M_{2j,0} \ge m \, \varrho^{2j}$ for all $j$, and this is a contradiction because $\varrho^2 > 4$. So the support lies in $[-1, 3]$. In the same way $M_{0,2k}$ shows that it lies in $[-3, 1]$. So it lies in $[-1, 1]$, and all $M_{j,k}$ are positive. Then $\frac{a}{s + k} > 0$ for all $k$, and for large $k$ this says $a > 0$. In the same way $b > 0$. This is the family of Jacobi with $\alpha = a - 1$ and $\beta = b - 1$.

*Case 4: $A$ has a double zero.* We may take $A = x^2$. Then (3) says $(n - 1 + B_1) \, s_n = -B_0 \, s_{n-1}$. So $s_{2n+2}/s_{2n} \to 0$. Suppose that $\mu(\{ |x| \ge \varrho \}) = m > 0$ with some $\varrho > 0$. Then $s_{2n} \ge m \varrho^{2n}$, which is a contradiction. So the support is $\{0\}$, but it is infinite. This case does not occur.

*Case 5: $A$ has no real zero.* We may take $A = x^2 + 1$. For $n = 2m$ (3) says
$$ (2m - 1 + B_1) \, s_{2m} + (2m - 1) \, s_{2m-2} = -B_0 \, s_{2m-1} . $$
From $2|x|^{2m-1} \le x^{2m-2} + x^{2m}$ the right side is at most $\frac{|B_0|}{2} (s_{2m-2} + s_{2m})$. For large $m$ both factors on the left are larger than $\frac{|B_0|}{2}$, and $s_{2m-2}, s_{2m} > 0$. This is a contradiction, so this case does not occur.
:::

::: solution exr:opol-zeros-decrease
Let $w_\alpha(x) = (1 - x)^\alpha (1 + x)^\beta$, and let $\pi(x, \alpha)$ be $P_n^{(\alpha,\beta)}$ divided by its first coefficient. By @eq:opol-hypergeometric and @eq:opol-jacobi-leading its coefficients are continuously differentiable functions of $\alpha$. The zeros are simple, so by the implicit function theorem (@thm:implicit-function) the zeros $x_k(\alpha)$ are continuously differentiable, and
$$ \partial_x \pi(x_k, \alpha) \, x_k'(\alpha) + \partial_\alpha \pi(x_k, \alpha) = 0 . $$

Fix $\alpha_0$ and $k$. Let $P(x) = \pi(x, \alpha_0)$, let $x_j = x_j(\alpha_0)$ and $q(x) = \frac{P(x)}{x - x_k}$. The degree of $q$ is $n - 1$, so $\int_{-1}^1 \pi(x, \alpha) \, q(x) \, w_\alpha(x) \, dx = 0$ for all $\alpha > -1$. We take the derivative at $\alpha_0$. For $\alpha$ in $[\alpha_1, \alpha_2] \subset (-1, \infty)$ the absolute value of the derivative of the integrand is at most a constant times $(1 - x)^{\alpha_1} \big( 1 + |\ln(1 - x)| \big) (1 + x)^\beta$, which is integrable. So we may differentiate under the integral (@thm:mct-parameter-derivative):
$$ \int_{-1}^1 \partial_\alpha \pi(x, \alpha_0) \, q(x) \, w_{\alpha_0}(x) \, dx + \int_{-1}^1 P(x) \, q(x) \, \ln(1 - x) \, w_{\alpha_0}(x) \, dx = 0 . $$

*The first integral.* The first coefficient of $\pi$ is 1, so $\partial_\alpha \pi$ has a degree of at most $n - 1$. The product with $q$ has a degree of at most $2n - 2$, and the Gauss rule for $w_{\alpha_0}$ is exact. We have $q(x_j) = 0$ for $j \ne k$ and $q(x_k) = P'(x_k)$. So with the weight $\omega_k > 0$ the integral is
$$ \omega_k \, \partial_\alpha \pi(x_k, \alpha_0) \, P'(x_k) = -\omega_k \, P'(x_k)^2 \, x_k'(\alpha_0) . $$

*The second integral.* Since $\int P \, q \, w_{\alpha_0} \, dx = 0$, we may subtract the constant $\ln(1 - x_k)$ from the logarithm. So
$$ \omega_k \, P'(x_k)^2 \, x_k'(\alpha_0) = \int_{-1}^1 P(x)^2 \, \frac{\ln(1 - x) - \ln(1 - x_k)}{x - x_k} \, w_{\alpha_0}(x) \, dx . $$
The function $\ln(1 - x)$ is strictly decreasing, so the quotient is negative for all $x \ne x_k$. So $x_k'(\alpha_0) < 0$.
:::

::: solution exr:opol-carleman
Let $\mu$ and $\nu$ be two measures as in @thm:opol-favard, with the same $p_n$. Both have the total mass 1.

*The coefficients of $\frac{1}{x - z}$.* Let $z \notin \mathbb{R}$. The function $\frac{1}{x - z}$ is bounded on $\mathbb{R}$ by $\frac{1}{|\operatorname{Im} z|}$. Let $c_j(\mu) = \int \frac{p_j(x)}{x - z} \, d\mu(x)$. For the partial sum $S = \sum_{j \le n} c_j(\mu) \, p_j$ we have $0 \le \int \big| \frac{1}{x - z} - S \big|^2 \, d\mu = \int \frac{d\mu}{|x - z|^2} - \sum_{j \le n} |c_j(\mu)|^2$. So
$$ \sum_{j=0}^\infty |c_j(\mu)|^2 \le \frac{1}{|\operatorname{Im} z|^2} . $$
On the other hand
$$ c_j(\mu) = \int \frac{p_j(x) - p_j(z)}{x - z} \, d\mu(x) + p_j(z) \, m_\mu(z) . $$
The first integrand is a polynomial in $x$, so $\mu$ and $\nu$ give the same integral. So $c_j(\mu) - c_j(\nu) = p_j(z) \, \big( m_\mu(z) - m_\nu(z) \big)$.

*The case $m_\mu(z) \ne m_\nu(z)$.* Then $\sum |p_j(z)|^2 < \infty$, because the differences of two square summable sequences are square summable. The $p_j$ have real coefficients, so $p_j(\overline z) = \overline{p_j(z)}$. The formula @eq:opol-cd with $x = z$ and $y = \overline z$ gives
$$ \sum_{j=0}^n |p_j(z)|^2 = a_{n+1} \, \frac{\operatorname{Im} \big( p_{n+1}(z) \, \overline{p_n(z)} \big)}{\operatorname{Im} z} . $$
The left side is at least $p_0^2 = 1$. So
$$ \frac{|\operatorname{Im} z|}{a_{n+1}} \le |p_{n+1}(z)| \, |p_n(z)| \le \tfrac12 \big( |p_{n+1}(z)|^2 + |p_n(z)|^2 \big) . $$
The sum over $n$ of the right side is finite, but $\sum \frac{1}{a_{n+1}} = \infty$. This is a contradiction. So $m_\mu = m_\nu$ on $\mathbb{C} \setminus \mathbb{R}$.

*Back to the measure.* For $y > 0$ we have $\operatorname{Im} m_\mu(x + iy) = \int \frac{y}{(t - x)^2 + y^2} \, d\mu(t)$. Let $c < d$. By @thm:fub-tonelli
$$ \frac1\pi \int_c^d \operatorname{Im} m_\mu(x + iy) \, dx = \int \frac1\pi \Big( \arctan \frac{d - t}{y} - \arctan \frac{c - t}{y} \Big) \, d\mu(t) . $$
As $y \to 0+$, the integrand tends to 1 for $c < t < d$, to $\frac12$ for $t = c$ and $t = d$, and to 0 for the other $t$. It lies between 0 and 1. By @thm:mct-dominated the integral tends to $\mu((c, d)) + \frac12 \mu(\{c\}) + \frac12 \mu(\{d\})$. So for all $c$ and $d$ that are not point masses of $\mu$ or $\nu$ we get $\mu((c, d]) = \nu((c, d])$. Only countably many points are excluded. For arbitrary $c < d$ we choose allowed points $c_i$ and $d_i$ that decrease to $c$ and to $d$. So $\mu((c, d]) = \nu((c, d])$ for all $c < d$, and $\mu = \nu$ by @thm:omeas-stieltjes.

For the Laguerre weight $a_n = \sqrt{n(n + \alpha)}$ and for the Hermite weight $a_n = \sqrt{n/2}$, so the moments determine these weights among all measures.
:::

::: solution exr:opol-freud
1. Let $w(x) = e^{-x^4}$. We integrate the derivative of $p_n \, p_{n-1} \, w$ over $\mathbb{R}$. The result is 0, so
$$ \int p_n' \, p_{n-1} \, w \, dx + \int p_n \, p_{n-1}' \, w \, dx = 4 \int x^3 \, p_n \, p_{n-1} \, w \, dx . $$
The second integral is 0. In the first one $p_n'$ has the first coefficient $n \, \kappa_n$, so its value is $n \frac{\kappa_n}{\kappa_{n-1}} = \frac{n}{a_n}$. For the right side we use the recurrence three times. All $b_n$ are 0 (@exr:opol-symmetric). To go from the index $n - 1$ to $n$ in three steps we go down once and up twice. The three orders give $a_{n-1}^2 a_n$, $a_n^3$ and $a_n a_{n+1}^2$. So $\frac{n}{a_n} = 4 a_n (a_{n-1}^2 + a_n^2 + a_{n+1}^2)$.
2. With $t = x^4$ we get $s_0 = \frac12 \Gamma(\frac14)$ and $s_2 = \frac12 \Gamma(\frac34)$. So $a_1^2 = \frac{s_2}{s_0} = \frac{\Gamma(3/4)}{\Gamma(1/4)} = 0.337989120$. The formula gives $a_2^2 = 0.401679660$, $a_3^2 = 0.505104232$ and $a_4^2 = 0.578058150$. From @eq:opol-monic
$$ \pi_5(x) = x \big( x^4 - S x^2 + T \big) , \quad S = a_1^2 + a_2^2 + a_3^2 + a_4^2 , \quad T = a_1^2 a_3^2 + a_1^2 a_4^2 + a_2^2 a_4^2 . $$
Here $S = 1.822831162$ and $T = 0.598291302$. The nodes are 0 and $\pm\sqrt{(S \pm \sqrt{S^2 - 4T})/2}$. The weights are $1/K_5(x_k, x_k)$:

   | $x_k$ | $w_k$ |
   |---|---|
   | $0$ | $0.703541564$ |
   | $\pm 0.655248175$ | $0.483870590$ |
   | $\pm 1.180457958$ | $0.070761105$ |

   The sum of the weights is $1.812804954 = \frac12 \Gamma(\frac14)$. The function `Gauss` of @sec:opol-asymptotics gives the same numbers.

3. The first values are good. But the computed $a_{25}^2$ is $1.4451$ in place of $1.4435$, and $a_{30}^2$ is about $0.51$ in place of $1.581$. The next value is $12.2$. The formula multiplies a small error by a factor near $3$ to $4$ in each step. The true sequence grows slowly like $\sqrt{n/12}$. For a large $n$ one solves the equations for $a_1^2, \dots, a_N^2$ together, with $\sqrt{(N+1)/12}$ in place of the unknown $a_{N+1}^2$.
:::

::: solution exr:opol-lean
The proof is an induction with two steps. The product $(x - b_{n+1}) \, p_{n+1}$ has the first coefficient 1 and the degree $n + 2$. The other term has a degree of at most $n$, so it does not change this.

```lean
import Mathlib.Algebra.Polynomial.Monic
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Basic.Real.Basic

open Polynomial

theorem monic_of_recurrence (p : ℕ → ℝ[X]) (b c : ℕ → ℝ)
    (h0 : p 0 = 1) (h1 : p 1 = X - C (b 0))
    (h : ∀ n, p (n + 2) = (X - C (b (n + 1))) * p (n + 1) - C (c (n + 1)) * p n)
    (n : ℕ) : (p n).Monic ∧ (p n).natDegree = n := by
  induction n using Nat.twoStepInduction with
  | zero => simp [h0]
  | one => exact h1 ▸ ⟨monic_X_sub_C _, natDegree_X_sub_C _⟩
  | more n ih ih' =>
    have hm : ((X - C (b (n + 1))) * p (n + 1)).Monic :=
      (monic_X_sub_C _).mul ih'.1
    have hd : ((X - C (b (n + 1))) * p (n + 1)).natDegree = n + 2 := by
      rw [(monic_X_sub_C _).natDegree_mul ih'.1, natDegree_X_sub_C, ih'.2]
      omega
    have hl : (C (c (n + 1)) * p n).natDegree
        < ((X - C (b (n + 1))) * p (n + 1)).natDegree := by
      have := natDegree_C_mul_le (c (n + 1)) (p n)
      omega
    rw [h n]
    exact ⟨hm.sub_of_left (degree_lt_degree hl),
      (natDegree_sub_eq_left_of_natDegree_lt hl).trans hd⟩
```
:::
