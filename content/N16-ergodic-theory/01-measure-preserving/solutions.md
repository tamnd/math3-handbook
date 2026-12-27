---
title: Solutions
---

## Check yourself

::: answer chk:mps-opening
1. The orbit of $\frac17$ is $\frac17, \frac27, \frac47, \frac17, \dots$ with the period $3$. The orbit of $\frac{1}{12}$ is $\frac{1}{12}, \frac16, \frac13, \frac23, \frac13, \dots$, so it has the period $2$ from the third point on.
2. After exactly $k$ steps. After $n < k$ steps the point is $(2^n a \bmod 2^k)/2^k$, and $2^n a$ is not divisible by $2^k$.
3. $T^{-1}J = [\frac18, \frac14) \cup [\frac58, \frac34)$ has the length $\frac14$, the length of $J$. The image $TJ = [\frac12, 1)$ has the length $\frac12$.
:::

::: answer chk:mps-systems
1. The permutations. If $T$ keeps the measure, each point $j$ has $\mu(T^{-1}\{j\}) = \frac1n$, so it has exactly one preimage.
2. The family $\{\emptyset\}$ is a π-system and generates $\{\emptyset, Y\}$. Let $\mu(X) = 1$ and $\nu(Y) = 2$. For each map $T$ the condition holds on the family, since $\mu(\emptyset) = \nu(\emptyset)$, but $\mu(T^{-1}Y) \ne \nu(Y)$.
3. The set of the points that visit $A$ is $\bigcup_{n \ge 0} T^{-n}A$. Each $T^{-n}A$ has the measure $\mu(A) = 0$, so the union is a null set.
:::

::: answer chk:mps-torus
1. A point of the torus is a class of vectors $x + k$ with $k \in \mathbb{Z}^d$. The class of $A(x + k) = Ax + Ak$ does not depend on $k$ exactly if $Ak$ is an integer vector for each integer vector $k$. The columns of $A$ are such vectors $Ak$.
2. The map is the identity if $Ax - x$ is an integer vector for all $x$. This function of $x$ is continuous, so it is constant and equal to its value $0$ at $x = 0$. So $A$ is the unit matrix. In the same way the map is constant only for $A = 0$.
3. The cat map keeps $m$, so the integral is $\int \cos(2 \pi (3x + 5y)) \, dm = 0$.
:::

::: answer chk:mps-shifts
1. This is the probability that $x_1 = 0$, so it is $(pP)_0 = 0.9$. But $\mu_{p,P}[0] = 1$, and the shift does not keep the measure.
2. The unit matrix: each probability vector is stationary.
3. Almost surely $x = 000\dots$, so $h_*\mu$ is the point mass at $0$. The doubling map keeps it, since $T0 = 0$. This also follows from $h \circ \sigma = T \circ h$.
:::

::: answer chk:mps-density
1. For the doubling map $\mathcal{L}1(y) = \frac12 + \frac12 = 1$. For $x \mapsto x^2$ the only preimage is $\sqrt y$, so $\mathcal{L}1(y) = \frac{1}{2 \sqrt y}$.
2. In the sum for $\mathcal{L}((f \circ T) g)(y)$ each preimage $x$ of $y$ has $f(Tx) = f(y)$, and this factor goes outside the sum.
3. It says that each map keeps the zero measure. A solution is useful only if its integral is positive. If the integral is also finite, we divide by it and get a system.
:::

::: answer chk:mps-constructions
1. Let $\varphi : X' \to Y$ and $\psi : Y' \to Z$ be factor maps, and let $X'' = \{ x \in X' : \varphi(x) \in Y' \}$. Then $\mu(X'') = \nu(Y') = 1$. If $x \in X''$, then $Tx \in X'$ and $\varphi(Tx) = S\varphi(x) \in SY' \subseteq Y'$, so $Tx \in X''$. On $X''$ the map $\psi \circ \varphi$ commutes with the maps of the two systems, and it sends $\mu$ to the measure of $Z$.
2. It is the system itself, up to null sets. Let $T$ be a bijection of $X'$ with $\mu(X') = 1$. Almost every history has all coordinates in $X'$, and then $x_i = T^{-i}x_0$. So $\varphi$ is one-to-one on a set of full measure, and its inverse is $x \mapsto (x, T^{-1}x, T^{-2}x, \dots)$.
3. The two-sided Bernoulli shift of $p$. A history is a sequence $x^{(0)}, x^{(1)}, \dots$ of points of $\Sigma_k$ with $\sigma x^{(i+1)} = x^{(i)}$. Each step adds one symbol on the left. So the histories are the two-sided sequences, and $x^{(i)}$ is the part that starts at the place $-i$. Under the two-sided measure $x^{(i)}$ has the law $\mu_p$, so part 1 of @thm:mps-natural-extension shows that the measures agree.
:::

::: answer chk:mps-koopman
1. $\mathcal{L}e_n(y) = \frac12 \left( e^{\pi i n y} + e^{\pi i n (y + 1)} \right) = \frac{1 + (-1)^n}{2} e^{\pi i n y}$. This is $e_{n/2}$ for even $n$, and $0$ for odd $n$.
2. $(fg)(Tx) = f(Tx) g(Tx)$. The operator $-U_T$ sends the constant $1$ to $-1$, but each Koopman operator keeps the constant $1$. So it is not a Koopman operator.
3. The two-sided shift is invertible, so $U_\sigma$ is unitary. The one-sided shift lives on a standard space, and it is not invertible if two of the numbers $p_j$ are positive. Then $U_\sigma$ is not unitary, by @prop:mps-koopman.
:::

::: answer chk:mps-ergodic
1. The permutations that consist of a single cycle. Each cycle of a permutation is an invariant set.
2. Yes. Let $f \in L^2(0, 1)$ be invariant. Its even extension to $[-1, 1]$ has a Fourier series, so $f(x) = \sum_{n \ge 0} a_n \cos(\pi n x)$ in $L^2$. For the tent map $T$ we have $\cos(\pi n T x) = \cos(2 \pi n x)$ on both halves, since $\cos(\pi n (2 - 2x)) = \cos(2 \pi n x)$. So $f \circ T = \sum_n a_n \cos(2 \pi n x)$, and $a_{2n} = a_n$. As in @prop:mps-doubling, $a_n = 0$ for $n \ge 1$, and $f$ is constant.
3. The set $A$ of the sequences that are $0$ from some place on is invariant. Almost every sequence is $000\dots$ or $111\dots$, each with the probability $\frac12$. So $A$ has the measure $\frac12$.
:::

::: answer chk:mps-computing
1. The numerators are $1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12$, and then $1$ again. The period is $11$.
2. The cells $I_1$ and $I_3$ go onto $[0, \frac12)$, and $I_2$ and $I_4$ onto $[\frac12, 1)$. So the first and the third row are $(\frac12, \frac12, 0, 0)$, and the second and the fourth are $(0, 0, \frac12, \frac12)$. Each column adds to $1$, so $(\frac14, \frac14, \frac14, \frac14)$ is stationary.
3. The program computes $2a$ with $a < q$ in $64$ bits. This number must be less than $2^{64}$.
:::

## Solutions

::: solution exr:mps-square
No: $T^{-1}[0, \frac14] = [0, \frac12]$ has the measure $\frac12$, but $m[0, \frac14] = \frac14$. The points $0$ and $1$ are fixed. So $T$ keeps the point masses $\delta_0$ and $\delta_1$, since $\delta_0(T^{-1}A) = 1$ exactly if $T0 = 0 \in A$, and the same for $1$.
:::

::: solution exr:mps-tent
Let $0 \le a < b \le 1$. On $[0, \frac12]$ the map is $2x$, and on $[\frac12, 1]$ it is $2 - 2x$. So $T^{-1}[a, b)$ is the union of $[\frac a2, \frac b2)$ and $(1 - \frac b2, 1 - \frac a2]$, and these intervals have no common point. The measure of the union is $2 \cdot \frac{b - a}{2} = b - a$. The intervals $[a, b)$ and $\emptyset$ form a π-system that generates the Borel sets of $[0, 1]$, and @prop:mps-pi-system applies.
:::

::: solution exr:mps-words
$\mu[00] = \frac56 \cdot \frac{9}{10} = \frac34$, $\mu[01] = \frac56 \cdot \frac1{10} = \frac1{12}$, $\mu[10] = \frac16 \cdot \frac12 = \frac1{12}$ and $\mu[11] = \frac1{12}$. The sum is $1$. We have $\mu[00] + \mu[01] = \mu[0]$ and $\mu[00] + \mu[10] = \mu(\sigma^{-1}[0]) = \mu[0]$, so $\mu[01] = \mu[10]$. This holds for each Markov shift with two states.
:::

::: solution exr:mps-kernel
We need integers $3x + y$ and $x + y$ with $x, y \in [0, 1)$. The difference $2x$ is an integer, so $x = 0$ or $x = \frac12$. Since $x + y$ is an integer, $y = 0$ or $y = \frac12$ in these cases. The two points are $(0, 0)$ and $(\frac12, \frac12)$, and both go to $0$. The number $2$ is the determinant $3 \cdot 1 - 1 \cdot 1$.
:::

::: solution exr:mps-increase
The function $g = \arctan f$ is bounded, and $g \circ T \ge g$ almost everywhere, since $\arctan$ is increasing. By @prop:mps-integral, $\int (g \circ T - g) \, d\mu = 0$. A function that is $\ge 0$ with the integral $0$ is $0$ almost everywhere. So $\arctan f(Tx) = \arctan f(x)$ for almost every $x$, and $\arctan$ is one-to-one.
:::

::: solution exr:mps-factor-ergodic
Let $\varphi : X' \to Y$ be a factor map and $S^{-1}A = A$ in $Y$. Put $C = \varphi^{-1}(A) \subseteq X'$, so $\mu(C) = \nu(A)$. For $x \in X'$ we have $Tx \in X'$, and $Tx \in C$ holds exactly if $S\varphi(x) = \varphi(Tx) \in A$, that is, if $\varphi(x) \in A$, that is, if $x \in C$. So $C \mathbin{\triangle} T^{-1}C$ is contained in the null set $X \setminus X'$. By form 2 of @thm:mps-ergodic-forms, $\nu(A) = \mu(C)$ is $0$ or $1$.

An extension of an ergodic system need not be ergodic. The system with one point is ergodic, and it is a factor of each system.
:::

::: solution exr:mps-square-not-ergodic
Let $X = \{0, 1\}$ with the measure $\frac12$ for each point, and let $T$ exchange the points. The only invariant sets of $T$ are $\emptyset$ and $X$, so $T$ is ergodic. But $T^2$ is the identity, and $\{0\}$ is invariant under it with the measure $\frac12$.
:::

::: solution exr:mps-boole
For $x \ne 0$ the equation $x - \frac1x = y$ says $x^2 - yx - 1 = 0$. The discriminant $y^2 + 4$ is positive, so there are two real roots $x, x'$ with $x + x' = y$ and $xx' = -1$. One is positive and one is negative, and $T$ is increasing on $(-\infty, 0)$ and on $(0, \infty)$ with $T'(x) = 1 + x^{-2} > 0$. So the roots are $C^1$ functions $x(y)$, $x'(y)$ with the derivatives $\frac{1}{T'(x)}$ and $\frac{1}{T'(x')}$. The derivative of $x(y) + x'(y) = y$ is
$$ \frac{1}{T'(x)} + \frac{1}{T'(x')} = 1 . $$
This says $\mathcal{L}1 = 1$. By @prop:mps-transfer with $\rho = 1$, $T$ keeps $m$.
:::

::: solution exr:mps-translation
Let $T$ be the translation and $k = (k_1, k_2) \in \mathbb{Z}^2$. Then $e_k \circ T = e^{2 \pi i (k_1 \alpha_1 + k_2 \alpha_2)} e_k$.

Suppose that $1, \alpha_1, \alpha_2$ are independent over $\mathbb{Q}$. For $k \ne 0$ the number $k_1 \alpha_1 + k_2 \alpha_2$ is not an integer, so the factor of $e_k$ is not $1$. Let $f = \sum_k c_k e_k \in L^2$ with $f \circ T = f$. By @lem:mps-fourier the waves are an orthonormal basis, so we may compare coefficients and get $c_k = 0$ for $k \ne 0$. So $f$ is constant. For the indicator function $f$ of an invariant set this shows that $T$ is ergodic.

Suppose that they are dependent. After multiplication with a common denominator there are integers $k_0, k_1, k_2$, not all $0$, with $k_0 + k_1 \alpha_1 + k_2 \alpha_2 = 0$. If $k_1 = k_2 = 0$, then $k_0 = 0$ too, so $k \ne 0$. The function $e_k$ is invariant and not constant, and $T$ is not ergodic by form 4 of @thm:mps-ergodic-forms.
:::

::: solution exr:mps-det-preimages
Let $N(y)$ be the number of the $x \in \mathbb{T}^d$ with $Tx = y$. The map $T$ is a homomorphism of groups. It is onto, since $A$ maps $\mathbb{R}^d$ onto $\mathbb{R}^d$. So the set of the preimages of $y$ is a translate of the kernel, and $N(y) = N$ does not depend on $y$.

Take the points of the torus in the cube $Q = [0, 1)^d$. For $y \in Q$ the solutions $x \in Q$ of $Tx = y$ are the points with $Ax = y + k$ for some $k \in \mathbb{Z}^d$. Since $A$ is one-to-one, $N(y)$ is the number of the $k$ with $y + k \in AQ$. Hence
$$ N = \int_Q N(y) \, dy = \sum_{k \in \mathbb{Z}^d} m \big( (AQ - k) \cap Q \big) = \sum_{k \in \mathbb{Z}^d} m \big( AQ \cap (Q + k) \big) = m(AQ) = \lvert \det A \rvert . $$
The last step is @thm:cvar-change-of-variables, used for the interior of $Q$.
:::

::: solution exr:mps-interval-exchange
Let $J_1, J_2, J_3$ be the intervals, and let $T$ be a translation on each. The images $TJ_i$ are disjoint and fill $[0, 1)$. For a Borel set $E$,
$$ m(T^{-1}E) = \sum_i m(J_i \cap T^{-1}E) = \sum_i m(TJ_i \cap E) = m(E) , $$
since a translation maps $J_i \cap T^{-1}E$ onto $TJ_i \cap E$.

Put the pieces back in the order $J_2, J_1, J_3$. The first two exchange their places, and $J_3$ stays where it is. So $J_3$ is invariant with the measure $c$, and $0 < c < 1$. The map is not ergodic for any lengths. The same holds for the order $J_1, J_3, J_2$.
:::

::: solution exr:mps-extension-ergodic
The system is a factor of its natural extension. So it is ergodic if the extension is, by @exr:mps-factor-ergodic.

Conversely, let the system be ergodic and let $E \subseteq \widehat{X}$ with $\widehat{T}^{-1}E = E$. The σ-algebras $\mathcal{F}_n$ of the sets $\{ x_n \in B \}$ increase with $n$, since $x_n = T x_{n+1}$, and together they generate the Borel sets of $\widehat{X}$. Let $j \ge 1$. By @lem:indep-approximation there are $n$ and $B_j \in \mathcal{B}$ such that $E$ and $\{ x_n \in B_j \} = \widehat{T}^n \varphi^{-1}(B_j)$ differ by a set of measure less than $2^{-j}$. Apply $\widehat{T}^{-n}$, which keeps $\widehat{\mu}$ and $E$. So
$$ \widehat{\mu} \big( E \mathbin{\triangle} \varphi^{-1}(B_j) \big) < 2^{-j} . $$
By @prop:mct-borel-cantelli almost every point lies in only finitely many of these differences. So for $B = \bigcap_i \bigcup_{j \ge i} B_j$ the sets $E$ and $\varphi^{-1}(B)$ differ by a null set. From $\varphi \circ \widehat{T} = T \circ \varphi$ we get
$$ \mu(B \mathbin{\triangle} T^{-1}B) = \widehat{\mu} \big( \varphi^{-1}(B) \mathbin{\triangle} \widehat{T}^{-1} \varphi^{-1}(B) \big) = \widehat{\mu}(E \mathbin{\triangle} \widehat{T}^{-1}E) = 0 . $$
By form 2 of @thm:mps-ergodic-forms, $\widehat{\mu}(E) = \mu(B)$ is $0$ or $1$.
:::

::: solution exr:mps-baker
Let $T$ be the doubling map.

*A bijection that keeps $m$.* The inverse is $(u, v) \mapsto \left( \frac{u + \lfloor 2v \rfloor}{2}, 2v \bmod 1 \right)$. Indeed, let $(u, v) = B(x, y)$ and $e = \lfloor 2x \rfloor \in \{0, 1\}$. Then $2v = y + e$, so $\lfloor 2v \rfloor = e$ and $2v \bmod 1 = y$, and $u = 2x - e$ gives $x = \frac{u + e}{2}$. The other composition is computed in the same way. On each of the halves $x < \frac12$ and $x \ge \frac12$ the map $B$ is affine with the determinant $2 \cdot \frac12 = 1$. So $m(BE) = m(E)$ for each Borel set $E$, and with $E = B^{-1}C$ we get $m(B^{-1}C) = m(C)$.

*A factor map.* The first coordinate of $Bw$ is $T$ of the first coordinate of $w$. With $w = B^{-n-1}z$ this gives $T \Phi(z)_{n+1} = \Phi(z)_n$. So $\Phi(z)$ is a history, and $\Phi(Bz) = \widehat{T}\Phi(z)$. The map $\Phi$ is measurable. The first coordinate of a point with the law $m$ on the square has the law $m$ on $[0, 1)$, and $B^{-n}$ keeps $m$. So $\Phi_* m$ gives the set $\{ x_n \in C \}$ the measure $m(C)$, and by part 1 of @thm:mps-natural-extension it is $\widehat{\mu}$.

*One-to-one.* Let $z = (x, y)$, and let $\varepsilon_1, \varepsilon_2, \dots$ be the binary digits of $y$, with $\varepsilon_1 = \lfloor 2y \rfloor$ and so on. The formula for $B^{-1}$ deletes the first digit of the second coordinate and puts it in front of the first coordinate. So the coordinates $x_n = \Phi(z)_n$ satisfy $x_0 = x$ and $x_n = \frac{x_{n-1} + \varepsilon_n}{2}$, and $\varepsilon_n = \lfloor 2 x_n \rfloor$. Hence $\Phi(z)$ determines $x$ and all digits of $y$.

*The image.* The digits $\lfloor 2y \rfloor, \dots$ of a number $y \in [0, 1)$ are not all $1$ from some place on, and each other sequence of digits belongs to exactly one $y$. So the image of $\Phi$ is the Borel set of the histories for which the digits $\lfloor 2 x_n \rfloor$ are not all $1$ from some place on. It has the measure $\widehat{\mu}(\Phi[0,1)^2) = m([0, 1)^2) = 1$. The inverse, which maps a history to $(x_0, y)$ with $y = \sum_{n \ge 1} \lfloor 2 x_n \rfloor 2^{-n}$, is measurable.
:::

::: solution exr:mps-piecewise-linear
Let $P_{ij} = \frac{m(I_i \cap T^{-1}I_j)}{m(I_i)}$. If $I_j \subseteq T(I_i)$, up to finitely many points, then $P_{ij} = \frac{\lvert I_j \rvert}{\lvert s_i \rvert \, \lvert I_i \rvert}$, and otherwise $P_{ij} = 0$. The matrix $P$ is stochastic.

It has a stationary law. Let $q$ be any probability vector and $q_N = \frac1N \sum_{n=0}^{N-1} q P^n$. Then each entry of $q_N P - q_N = \frac1N (q P^N - q)$ is at most $\frac1N$ in absolute value. The probability vectors form a compact set, so a subsequence of $(q_N)$ tends to a probability vector $p$, and $pP = p$.

Let $\rho = \frac{p_j}{\lvert I_j \rvert}$ on $I_j$. This is a density. A point $y \in I_j$, outside a finite set, has one preimage in each $I_i$ with $I_j \subseteq T(I_i)$, and none in the others. So
$$ \mathcal{L}\rho(y) = \sum_{i \, : \, I_j \subseteq T(I_i)} \frac{p_i}{\lvert I_i \rvert \, \lvert s_i \rvert} = \sum_i \frac{p_i P_{ij}}{\lvert I_j \rvert} = \frac{p_j}{\lvert I_j \rvert} = \rho(y) , $$
and $T$ keeps $\rho \, dm$ by @prop:mps-transfer. For the golden map this is the computation of @ex:mps-golden.
:::

::: solution exr:mps-boole-ergodic
*The laws $\omega_z$.* Let $H$ be the set of the $z = x + iy$ with $y > 0$. The density of $\omega_z$ is $P_z(t) = - \frac1\pi \operatorname{Im} \frac{1}{z - t}$, and its integral over $\mathbb{R}$ is $1$. For $z \in H$ the number $Tz = z - \frac1z$ has the imaginary part $y + \frac{y}{\lvert z \rvert^2} > 0$, so $T$ maps $H$ into $H$.

*The law of $T$ under $\omega_z$ is $\omega_{Tz}$.* Fix $s \in \mathbb{R}$ and let $t_1, t_2$ be the real roots of $t - \frac1t = s$, so $t_1 t_2 = -1$. For $w \in H$,
$$ \begin{gathered} \frac{1}{Tw - s} = \frac{w}{w^2 - sw - 1} = \frac{w}{(w - t_1)(w - t_2)} = \frac{r_1}{w - t_1} + \frac{r_2}{w - t_2} , \\ r_1 = \frac{t_1}{t_1 - t_2} = \frac{t_1}{t_1 + t_1^{-1}} = \frac{1}{1 + t_1^{-2}} . \end{gathered} $$
So $r_1 = \frac{1}{T'(t_1)}$, and in the same way $r_2 = \frac{1}{T'(t_2)}$. Take $- \frac1\pi$ times the imaginary part at $w = z$. This gives $P_{Tz}(s) = \sum_{Tt = s} \frac{P_z(t)}{T'(t)}$. By @prop:mps-transfer the right side is the density of $T_*\omega_z$.

*The function $u$.* Let $T^{-1}A = A$ and $u(z) = \omega_z(A)$ for $z \in H$. Then $u(Tz) = \omega_z(T^{-1}A) = u(z)$. We show that $u$ is constant.

Let $z_n = T^n z = x_n + i y_n$. Then
$$ x_{n+1} = x_n \Big( 1 - \frac{1}{\lvert z_n \rvert^2} \Big) , \qquad y_{n+1} = y_n \Big( 1 + \frac{1}{\lvert z_n \rvert^2} \Big) . $$
The numbers $y_n$ increase. Suppose that they are bounded. Then $\sum_n \frac{y_n}{\lvert z_n \rvert^2}$ is finite, so $\lvert z_n \rvert \to \infty$ and $\lvert x_n \rvert \to \infty$. But $\lvert x_{n+1} \rvert \le \lvert x_n \rvert$ as soon as $\lvert z_n \rvert \ge 1$, a contradiction. So $y_n \to \infty$, and then $\lvert x_n \rvert$ is decreasing for large $n$, so it is bounded. Hence
$$ y_{n+1}^2 - y_n^2 = \frac{2 y_n^2}{\lvert z_n \rvert^2} + \frac{y_n^2}{\lvert z_n \rvert^4} \to 2 , \qquad \text{so} \qquad \frac{y_n^2}{2n} \to 1 . $$

Let $z'_n = x'_n + i y'_n$ be the orbit of a second point $z' \in H$. The substitution $t = x'_n + y'_n s$ turns $\omega_{z'_n}$ into $\omega_i$ and $\omega_{z_n}$ into $\omega_{\zeta_n}$ with $\zeta_n = \frac{x_n - x'_n}{y'_n} + i \frac{y_n}{y'_n}$. By the two limits, $\zeta_n \to i$. So the densities $P_{\zeta_n}(s)$ tend to $P_i(s)$ for each $s$, and for large $n$ they are at most $\frac{C}{1 + s^2}$ with a constant $C$. By @thm:mct-dominated,
$$ \lvert u(z) - u(z') \rvert = \lvert u(z_n) - u(z'_n) \rvert \le \lVert P_{z_n} - P_{z'_n} \rVert_1 = \lVert P_{\zeta_n} - P_i \rVert_1 \to 0 . $$
So $u$ is a constant $c$.

*Back to $A$.* Let $R > 0$ and $f = 1_{A \cap [-R, R]}$. For $y > 0$ put $f_y(x) = \int f(t) P_{x + iy}(t) \, dt = \int f(x + ys) P_i(s) \, ds$. Then
$$ \lVert f_y - f \rVert_1 \le \int \lVert f(\cdot + ys) - f \rVert_1 \, P_i(s) \, ds . $$
By @prop:lsp-translation the norm in the integral tends to $0$ as $y \to 0$, and it is at most $2 \lVert f \rVert_1$. So $f_y \to f$ in $L^1$ by dominated convergence. For $\lvert x \rvert \le \frac R2$,
$$ \lvert f_y(x) - u(x + iy) \rvert \le \omega_{x + iy} \{ \lvert t \rvert > R \} \le \omega_i \{ \lvert s \rvert > \tfrac{R}{2y} \} \to 0 \qquad (y \to 0) . $$
But $u(x + iy) = c$. So $1_A = c$ almost everywhere on $[-\frac R2, \frac R2]$, for each $R$. Hence $c = 0$ and $m(A) = 0$, or $c = 1$ and $m(\mathbb{R} \setminus A) = 0$.
:::

::: solution exr:mps-ulam-converges
Let $I_i = (t_{i-1}, t_i)$ and $g = \frac{1}{\lvert T' \rvert}$, so $g \le \frac1\lambda < \frac12$. On each $\overline{I_i}$ the function $g$ is $C^1$. Let $K$ be the maximum of $\lvert g' \rvert$ over all pieces. For a function $f$ on $(0, 1)$ that is defined outside a finite set, let $V(f)$ be the supremum of the sums $\sum_k \lvert f(u_k) - f(u_{k-1}) \rvert$ over finite sequences $u_0 < u_1 < \dots$ of points where $f$ is defined. Let $V_i(f)$ be the same number for $I_i$.

*Step 1. There is a $\beta$ with $V(\mathcal{L}f) \le \alpha V(f) + \beta \lVert f \rVert_1$ for $\alpha = \frac2\lambda < 1$ and each $f$ with $V(f) < \infty$.* We have $\mathcal{L}f = \sum_i h_i$, where $h_i$ is the function $fg$, carried from $I_i$ to the interval $T(I_i)$ by $T$, and $0$ outside $T(I_i)$. The map $T$ is monotone on $I_i$, so
$$ V(h_i) \le V_i(fg) + \frac1\lambda \big( \lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \big) , $$
where the last two terms are for the jumps at the ends of $T(I_i)$. The one-sided limits exist, since $f$ has bounded variation. From $f(u)g(u) - f(v)g(v) = g(u)(f(u) - f(v)) + f(v)(g(u) - g(v))$ we get
$$ V_i(fg) \le \frac1\lambda V_i(f) + K \int_{I_i} \lvert f \rvert \, dm , $$
because the sums $\sum_k \lvert f(u_{k-1}) \rvert (u_k - u_{k-1})$ tend to the integral as the partition becomes finer. For each $w \in I_i$ we have $\lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \le V_i(f) + 2 \lvert f(w) \rvert$. The mean over $w$ gives
$$ \lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \le V_i(f) + \frac{2}{\lvert I_i \rvert} \int_{I_i} \lvert f \rvert \, dm . $$
Add over $i$. The claim holds with $\beta = K + \frac{2}{\lambda \min_i \lvert I_i \rvert}$.

*Step 2. The mean over cells.* Let $E_n f$ be the function that has on each cell the mean of $f$ over this cell. Then $\lVert E_n f \rVert_1 \le \lVert f \rVert_1$. On a cell, $\lvert f - E_n f \rvert$ is at most the variation of $f$ in the cell, so
$$ \lVert E_n f - f \rVert_1 \le \frac1n V(f) . $$
Also $V(E_n f) \le V(f)$. Let $a_1, \dots, a_n$ be the means. In the sum $\sum_j \lvert a_j - a_{j-1} \rvert$ we may keep only the places $j_1 < j_2 < \dots$ where the sequence changes between increase and decrease, and the two ends. At a place with a local maximum choose a point $u$ of the cell with $f(u) \ge a_j$, and at a local minimum a point with $f(u) \le a_j$. Then the sum for $E_n f$ is at most the sum of the $\lvert f(u_{j_k}) - f(u_{j_{k-1}}) \rvert$, and this is at most $V(f)$.

*Step 3. The densities $\rho_n$.* One step of Ulam's method is $f \mapsto E_n \mathcal{L} f$ on the functions that are constant on the cells. It is given by the stochastic matrix @eq:mps-ulam. This matrix has a stationary law by the averages in the solution of @exr:mps-piecewise-linear. So $\rho_n$ exists. It has finite variation, and by the first two steps
$$ V(\rho_n) = V(E_n \mathcal{L} \rho_n) \le V(\mathcal{L}\rho_n) \le \alpha V(\rho_n) + \beta , \qquad \text{so} \qquad V(\rho_n) \le M = \frac{\beta}{1 - \alpha} . $$
Then also $V(\mathcal{L}\rho_n) \le \alpha M + \beta = M$. Since $\int \rho_n \, dm = 1$, we have $0 \le \rho_n \le 1 + M$.

*Step 4. The limit.* Take the cells half open and the last one closed. Then $\rho_n$ has a value at each point of $[0, 1]$, and its variation is the same. By Helly's selection theorem (@exr:bv-helly), each subsequence of $(\rho_n)$ has a further subsequence that converges at each point to a function $h$. By @thm:mct-dominated it converges in $L^1$, so $h \ge 0$ and $\int h \, dm = 1$. Along this subsequence, with $\lVert \mathcal{L} f \rVert_1 \le \lVert f \rVert_1$ from @prop:mps-transfer,
$$ \lVert \mathcal{L}h - h \rVert_1 \le \lVert \mathcal{L}(h - \rho_n) \rVert_1 + \lVert \mathcal{L}\rho_n - E_n \mathcal{L}\rho_n \rVert_1 + \lVert \rho_n - h \rVert_1 \le 2 \lVert h - \rho_n \rVert_1 + \frac Mn \to 0 . $$
So $h$ is an invariant density, and $h = \rho$ almost everywhere, since there is only one. Each subsequence of $(\rho_n)$ has a further subsequence that tends to $\rho$ in $L^1$. So the whole sequence tends to $\rho$.
:::

::: solution exr:mps-beta
The functions `Ulam` and `Share` of the package `systems` give this table. The orbit starts at $0.1234$, and it is computed in floating point. Multiplication by $\beta$ makes rounding errors here, and the orbit does not end at $0$.

| $\beta$ | density near $0$ | density near $1$ | measure of $[0, \frac12)$ | share of the orbit in $[0, \frac12)$ |
| --- | --- | --- | --- | --- |
| $1.5$ | 1.5510 | 0.5170 | 0.6657 | 0.6659 |
| $1.8$ | 1.2317 | 0.5474 | 0.5979 | 0.5982 |
| $\pi$ | 1.3231 | 0.9019 | 0.5482 | 0.5486 |

The density decreases in steps from $0$ to $1$. Parry's formula explains the steps: $\rho(x)$ is proportional to the sum of the $\beta^{-n}$ over the $n \ge 0$ with $x < T^n 1$, where $T^0 1 = 1$, $T1 = \beta - \lfloor \beta \rfloor$ and so on [@parry1960]. So it jumps at the points of the orbit of $1$. The $L^1$ distance between this formula and Ulam's method with $1024$ cells is less than $0.002$ for all three numbers. That one orbit follows the density is a computation here and no proof.
:::

::: solution exr:mps-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

theorem measure_iterate_preimage {X : Type*} [MeasurableSpace X]
    {μ : Measure X} {T : X → X} (hT : MeasurePreserving T μ μ)
    {A : Set X} (hA : MeasurableSet A) (n : ℕ) :
    μ (T^[n] ⁻¹' A) = μ A := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ, Set.preimage_comp,
      hT.measure_preimage (hT.measurable.iterate n hA).nullMeasurableSet, ih]
```

The proof is by induction. The set $T^{-(n+1)}A$ is the preimage under $T$ of the measurable set $T^{-n}A$, and $T$ keeps its measure. The measure $\mu$ need not be finite. The code was checked with Lean 4.36.0 and Mathlib.
:::
