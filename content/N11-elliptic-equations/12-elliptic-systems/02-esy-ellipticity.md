---
title: Two kinds of ellipticity
---

## All matrices, or matrices of rank 1

For one equation, $A \xi \cdot \xi \ge a_0 |\xi|^2$ has two roles. It makes the energy coercive, and it says that the second order part does not vanish in any direction $\xi$. For systems the two roles separate.

::: definition def:esy-legendre (The conditions of Legendre and of Legendre and Hadamard)
Let $a_0 > 0$, and let $A$ be as in @eq:esy-coefficients.
1. The **Legendre condition** with the constant $a_0$ is
$$ A(x) \xi : \xi \ge a_0 |\xi|^2 \qquad \text{for all matrices } \xi \in \mathbb{R}^{N \times n} \text{ and almost all } x \in U . $$ {#eq:esy-legendre}
2. The **Legendre-Hadamard condition** with the constant $a_0$ is
$$ A(x) (p \otimes q) : (p \otimes q) \ge a_0 |p|^2 |q|^2 \qquad \text{for all } p \in \mathbb{R}^N , \ q \in \mathbb{R}^n \text{ and almost all } x \in U . $$ {#eq:esy-hadamard}
:::

The second condition tests only the matrices of rank $1$. So the first condition implies the second, and for $N = 1$ or $n = 1$ they are the same. Why are matrices of rank $1$ special? They are the gradients of the waves $u(x) = p \, g(q \cdot x)$, which go in one direction. Such waves are the parts of every function in a Fourier integral, as we will see.

::: proposition prop:esy-separate (An example that separates them)
Let $n = N = 2$ and $t \in \mathbb{R}$, and let $A_t$ be the constant symmetric map with the form $A_t \xi : \xi = |\xi|^2 + t \det \xi$.
1. $A_t$ satisfies the Legendre condition if and only if $|t| < 2$. The best constant is $1 - \frac{|t|}{2}$.
2. $A_t$ satisfies the Legendre-Hadamard condition with $a_0 = 1$ for all $t$.
3. For all $u \in H_0^1(U; \mathbb{R}^2)$ we have $\int_U \det \nabla u \, dx = 0$, and so $\int_U A_t \nabla u : \nabla u \, dx = \int_U |\nabla u|^2 \, dx$.
:::

@exr:esy-separate-proof asks for the proof. Part 2 holds because a matrix of rank $1$ has the determinant $0$. @fig:esy-ellipticity shows the form on the diagonal matrices.

::: figure fig:esy-ellipticity {fig=n11-esy-ellipticity width=0.9}
The form $|\xi|^2 + t \det \xi = x^2 + y^2 + t \, xy$ on the matrices with the diagonal entries $x$ and $y$ and zeros elsewhere. The two thick lines are the matrices of rank $1$. (a) For $t = 1$ all level sets are ellipses. (b) For $t = 3$ the form is negative in the shaded region. The lines of rank $1$ lie outside of it.
:::

Part 3 says that the energy does not see the determinant if the boundary values are zero. For $t = 3$ the integrand is negative for some matrices, and the integral is still at least $\int |\nabla u|^2$. For systems a good integral does not need a good integrand.

::: example ex:esy-determinant (Three systems that are one)
Write $A_t$ out. The entries of $A_t \xi$ are
$$ (A_t \xi)_1^1 = \xi_1^1 + \tfrac t2 \xi_2^2 , \quad (A_t \xi)_2^1 = \xi_2^1 - \tfrac t2 \xi_1^2 , \quad (A_t \xi)_1^2 = \xi_1^2 - \tfrac t2 \xi_2^1 , \quad (A_t \xi)_2^2 = \xi_2^2 + \tfrac t2 \xi_1^1 . $$
For smooth $u$ the first equation is $-\Delta u^1 - \frac t2 (\partial_1 \partial_2 u^2 - \partial_2 \partial_1 u^2) = -\Delta u^1$. So the system is $-\Delta u = f$ for all $t$. The coefficients of a system are not determined by the differential equations.

For $t = 1$ the least value of the form on unit matrices is $\frac12$. For $t = 3$ it is $-\frac12$, at $\xi = \frac{1}{\sqrt2} \operatorname{diag}(1, -1)$. For $p \otimes q$ with $|p| = |q| = 1$ the value is $1$ in both cases. With the Legendre condition we would not see that $t = 3$ is as good as $t = 0$.
:::

## Gårding's inequality

If the form is coercive on $H_0^1(U; \mathbb{R}^N)$, then the theorem of Lax and Milgram gives solutions. Under the Legendre condition there is nothing to prove. Under the Legendre-Hadamard condition it is a theorem, and the coefficients must be continuous.

::: theorem thm:esy-garding (Gårding's inequality)
Let $U \subset \mathbb{R}^n$ be bounded and open. Let the coefficients of $A$ be continuous on $\bar U$ with $|A \xi| \le a_1 |\xi|$, and let the Legendre-Hadamard condition hold with $a_0$. Then there is a constant $C$ with
$$ \int_U A \nabla u : \nabla u \, dx \ge \frac{a_0}{2} \int_U |\nabla u|^2 \, dx - C \int_U |u|^2 \, dx \qquad \text{for all } u \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-garding}
It depends only on $n$, $N$, $a_0$, $a_1$ and the modulus of continuity of $A$. If $A$ is constant, then on every open set $U$
$$ \int_U A \nabla u : \nabla u \, dx \ge a_0 \int_U |\nabla u|^2 \, dx \qquad \text{for all } u \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-garding-constant}
:::

This is **Gårding's inequality**. The modulus of continuity of $A$ is the function $\delta \mapsto \sup \{ |A(x) - A(y)| : x, y \in \bar U, \ |x - y| \le \delta \}$, where $|A(x) - A(y)|$ is the norm of the linear map.

*Plan.* For constant coefficients the Fourier transform turns $\nabla u$ into $2\pi i \, \hat u(\xi) \otimes \xi$. This matrix has rank $1$, so @eq:esy-hadamard is enough. On a small ball a continuous $A$ is nearly constant. We cut $u$ into pieces on small balls, and each cut costs only a multiple of $\int |u|^2$.

::: proof
Both sides are continuous in $u \in H_0^1(U; \mathbb{R}^N)$. So let $u \in C_c^\infty(U; \mathbb{R}^N)$, and extend $u$ by $0$ to $\mathbb{R}^n$.

*Step 1: constant coefficients.* We have $\widehat{\partial_j u^\beta}(\xi) = 2\pi i \, \xi_j \hat u^\beta(\xi)$. For $\xi \in \mathbb{R}^n$ let $M(\xi)$ be the real $N \times N$ matrix with the entries $\sum_{i,j} A_{ij}^{\alpha\beta} \xi_i \xi_j$. Then $M(\xi) p \cdot p = A(p \otimes \xi) : (p \otimes \xi) \ge a_0 |\xi|^2 |p|^2$ for $p \in \mathbb{R}^N$. By @thm:plch-plancherel
$$ \int A \nabla u : \nabla u \, dx = 4\pi^2 \int \sum_{\alpha, \beta} M(\xi)^{\alpha\beta} \, \hat u^\beta(\xi) \, \overline{\hat u^\alpha(\xi)} \, d\xi . $$
The left side is real, so we can take the real part under the integral. With $\hat u(\xi) = p + iq$, $p, q \in \mathbb{R}^N$, this real part is $M p \cdot p + M q \cdot q \ge a_0 |\xi|^2 |\hat u|^2$. Again by Plancherel's theorem $4\pi^2 \int |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2 \, dx$. This is @eq:esy-garding-constant.

*Step 2: small supports.* Because $A$ is uniformly continuous, there is $\delta > 0$ with $|A(x) - A(y)| \le \frac{a_0}{4}$ for $x, y \in \bar U$ with $|x - y| \le 2\delta$. Let $v \in H_0^1(U; \mathbb{R}^N)$ vanish outside a ball $B$ of the radius $\delta$ that contains a point $x_0$ of $U$. By Step 1 for the constant map $A(x_0)$
$$ \int A \nabla v : \nabla v \, dx \ge \int A(x_0) \nabla v : \nabla v \, dx - \frac{a_0}{4} \int |\nabla v|^2 \, dx \ge \frac{3a_0}{4} \int |\nabla v|^2 \, dx . $$

*Step 3: a partition.* Take the points $x_k$ of the grid $\frac{\delta}{\sqrt n} \mathbb{Z}^n$. Every point of $\mathbb{R}^n$ has a distance of at most $\frac\delta2$ from one of them. Let $\eta \in C_c^\infty(B_\delta(0))$ be nonnegative with $\eta > 0$ on $\bar B_{\delta/2}(0)$, and put
$$ \zeta_k(x) = \eta(x - x_k) \Big( \sum_l \eta(x - x_l)^2 \Big)^{-1/2} , \qquad \text{so} \quad \sum_k \zeta_k^2 = 1 , \quad \sum_k |\nabla \zeta_k|^2 \le C . $$
At each point only a bounded number of terms is not $0$, and $C$ depends only on $n$ and $\delta$. The derivative of $\sum_k \zeta_k^2 = 1$ is $2 \sum_k \zeta_k \nabla \zeta_k = 0$. So in $\nabla(\zeta_k u) = \zeta_k \nabla u + u \otimes \nabla \zeta_k$ the mixed terms cancel in the sum:
$$ \sum_k |\nabla (\zeta_k u)|^2 = |\nabla u|^2 + |u|^2 \sum_k |\nabla \zeta_k|^2 \ge |\nabla u|^2 . $$ {#eq:esy-partition}
*Step 4: the sum.* Write $G_k = \nabla (\zeta_k u)$ and $Q_k = u \otimes \nabla \zeta_k$. Then $\zeta_k \nabla u = G_k - Q_k$, and
$$ \int A \nabla u : \nabla u \, dx = \sum_k \int A (G_k - Q_k) : (G_k - Q_k) \, dx \ge \sum_k \int \Big( A G_k : G_k - 2 a_1 |G_k| |Q_k| - a_1 |Q_k|^2 \Big) dx . $$
By Step 2 for $v = \zeta_k u$, and since $2 a_1 |G_k| |Q_k| \le \frac{a_0}{4} |G_k|^2 + \frac{4 a_1^2}{a_0} |Q_k|^2$, the right side is at least $\frac{a_0}{2} \sum_k \int |G_k|^2 \, dx - C \sum_k \int |Q_k|^2 \, dx$. By @eq:esy-partition and $\sum_k |Q_k|^2 \le C |u|^2$ this is at least the right side of @eq:esy-garding.
:::

The proof uses the Fourier transform at one place only, for a constant matrix. The last term cannot be omitted for variable coefficients. In the plane take $A_{t(x)}$ from @prop:esy-separate with $t(x) = k \, \tau(x)$. If $\tau$ is not constant, then $\int \tau \det \nabla u \, dx \ne 0$ for some $u \in C_c^\infty(U; \mathbb{R}^2)$, and with $k$ of the right sign and large the energy of this $u$ is negative. The condition @eq:esy-hadamard is also necessary: @exr:esy-plancherel derives it from @eq:esy-garding-constant.

::: corollary cor:esy-existence (Existence for zero boundary values)
Let $U$ be bounded with the diameter $d$, let $f \in L^2(U; \mathbb{R}^N)$ and $F \in L^2(U; \mathbb{R}^{N \times n})$. Let $A$ satisfy the Legendre condition, or be constant and satisfy the Legendre-Hadamard condition, with $a_0$. Then $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ has exactly one weak solution $u \in H_0^1(U; \mathbb{R}^N)$, and
$$ \lVert \nabla u \rVert \le \frac{1}{a_0} \Big( \lVert F \rVert + \frac d\pi \lVert f \rVert \Big) . $$ {#eq:esy-existence}
:::

::: proof
In both cases the form $a(u, v) = \int A \nabla u : \nabla v \, dx$ satisfies $a(u, u) \ge a_0 \lVert \nabla u \rVert^2$, by @eq:esy-legendre or by @eq:esy-garding-constant. By @prop:psv-poincare $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$, so the form is coercive on $H_0^1(U; \mathbb{R}^N)$, and @thm:hilb-lax-milgram applies. Test with $u$: $a_0 \lVert \nabla u \rVert^2 \le \lVert F \rVert \lVert \nabla u \rVert + \lVert f \rVert \frac d\pi \lVert \nabla u \rVert$.
:::

For continuous $A$ and the Legendre-Hadamard condition Gårding's inequality gives the same for $-\operatorname{div}(A \nabla u) + mu$ if $m > C$. For $m = 0$ the proof of @thm:ewk-fredholm goes through: it needs only @eq:esy-garding and the compactness of $H_0^1(U; \mathbb{R}^N) \to L^2(U; \mathbb{R}^N)$. So either the problem has exactly one solution for all data, or the problem without data has a solution $u \ne 0$.

::: check chk:esy-ellipticity
1. For which $t$ does $|\xi|^2 + t \, \xi_1^1 \xi_2^2$ satisfy the condition of Legendre and Hadamard in the plane? Compare with $|\xi|^2 + t \det \xi$.
2. In Step 3, why is $\sum_k \zeta_k^2 = 1$ a better choice than $\sum_k \zeta_k = 1$?
3. Which step in the proof of @thm:esy-garding fails if $A$ has a jump?
4. Does @eq:esy-garding-constant hold for all $u \in H^1(U; \mathbb{R}^N)$? Test $A_3$ of @prop:esy-separate with a linear function.
:::
