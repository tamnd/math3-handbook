---
title: Smooth solutions
---

## When every solution is smooth

Weyl's lemma (@thm:plp-weyl) says that a locally integrable function that solves $\Delta u = 0$ in the weak sense is smooth. For the wave equation $u_{tt} = u_{xx}$ the function $F(x - t)$ is a weak solution for each locally integrable $F$, with all its jumps. The fundamental solution shows the difference in advance.

::: definition def:pfs-hypoelliptic (Hypoelliptic operator)
The operator $P(\partial)$ on $\mathbb{R}^n$ is a **hypoelliptic operator** if the following holds for each open set $U \subseteq \mathbb{R}^n$ and each $u \in \mathcal{D}'(U)$: if $P(\partial)u$ is a smooth function on $U$, then $u$ is a smooth function on $U$.
:::

::: theorem thm:pfs-hypoelliptic (A smooth fundamental solution makes all solutions smooth)
Suppose that $P(\partial)$ has a fundamental solution $E$ that is a smooth function on $\mathbb{R}^n \setminus \{ 0 \}$. Then $P(\partial)$ is hypoelliptic.

Conversely, if $P(\partial)$ is hypoelliptic, then each of its fundamental solutions is smooth on $\mathbb{R}^n \setminus \{ 0 \}$.
:::

::: proof
The converse is the definition with $U = \mathbb{R}^n \setminus \{ 0 \}$, where $P(\partial)E = 0$.

For the first claim let $u \in \mathcal{D}'(U)$ and $P(\partial)u = f$ with $f \in C^\infty(U)$. Fix $x_0 \in U$. The plan: we cut $E$ off to a distribution $Q$ near $0$, which solves the equation up to a smooth error. Then we write $u$ near $x_0$ with $Q * f$ and this error.

*Step 1: cut off $E$.* Choose $\rho > 0$ such that the closed ball of radius $3\rho$ around $x_0$ lies in $U$. Let $\theta \in C_c^\infty(\mathbb{R}^n)$ be $1$ for $|x| \le \frac\rho2$ and $0$ for $|x| \ge \rho$, and let $Q = \theta E$. By the product rule $P(\partial)Q - \theta P(\partial)E$ is a sum of terms with a derivative of $\theta$ of order at least $1$. These derivatives are $0$ for $|x| < \frac\rho2$ and for $|x| > \rho$, and $E$ is smooth in between. Since $\theta\delta = \delta$,
$$ P(\partial)Q = \delta - R , \qquad R \in C_c^\infty(\mathbb{R}^n) , \quad R(x) = 0 \text{ for } |x| \ge \rho . $$ {#eq:pfs-parametrix}

*Step 2: test $u$.* Let $\varphi$ be a test function with support in the open ball $B(x_0, \rho)$. Put $\psi(y) = \langle Q, \varphi(y + \cdot) \rangle$ and $\varphi_R(y) = \int R(z) \varphi(y + z) \, dz$. By @lem:pfs-testing $\psi$ is smooth and $P(-\partial)\psi = \varphi - \varphi_R$. The supports of $\psi$ and $\varphi_R$ lie in the closed ball $B$ of radius $2\rho$ around $x_0$. So both are test functions on $U$, and
$$ \langle u, \varphi \rangle = \langle u, P(-\partial)\psi \rangle + \langle u, \varphi_R \rangle = \langle f, \psi \rangle + \langle u, \varphi_R \rangle . $$

*Step 3: move the operations away from $\varphi$.* Let $\chi \in C_c^\infty(U)$ be $1$ on a neighborhood of $B$. Then $f_1 = \chi f \in C_c^\infty(\mathbb{R}^n)$, and $u_1 = \chi u$ is a distribution on $\mathbb{R}^n$ with compact support. In Step 2 we may replace $f$ by $f_1$ and $u$ by $u_1$. The distributions $Q$ and $u_1$ have compact support, so they are tempered. For tempered $T$ and $g, \varphi \in C_c^\infty(\mathbb{R}^n)$, @prop:tdis-convolution-smooth says that $T * g$ is a smooth function with
$$ \int (T * g) \, \varphi \, dx = \langle T, \tilde g * \varphi \rangle , \qquad (\tilde g * \varphi)(y) = \int g(z) \varphi(y + z) \, dz , $$
where $\tilde g(z) = g(-z)$. With $T = u_1$ and $g = R$ this is $\langle u, \varphi_R \rangle = \int (u_1 * R) \varphi \, dx$. With $T = Q$ and $g = f_1$ it gives
$$ \langle f, \psi \rangle = \int f_1(y) \langle Q, \varphi(y + \cdot) \rangle \, dy = \Big\langle Q, \int f_1(y) \varphi(y + \cdot) \, dy \Big\rangle = \int (Q * f_1) \, \varphi \, dx . $$
The exchange in the middle is the same proposition for the reflected distribution of $Q$.

*Step 4: the end.* On the ball $B(x_0, \rho)$ we have found that $u = Q * f_1 + u_1 * R$. Both terms are smooth functions. Since $x_0 \in U$ was arbitrary, $u$ is locally a smooth function. Two such functions agree where their balls meet, so $u$ is a smooth function on $U$.
:::

A distribution $Q$ with @eq:pfs-parametrix is called a *parametrix*. It inverts the operator up to a smooth error, and this is enough for questions of smoothness.

## Three operators

*The Laplacian.* For $n \ge 2$ the function $\Phi$ is smooth away from $0$. So $\Delta$ is hypoelliptic. In particular a distribution $u$ on $U$ with $\Delta u = 0$ is a harmonic function. This is Weyl's lemma again, now for all distributions and not only for locally integrable functions. The proof of Chapter 3 used the mean value property, which belongs to the Laplacian. The new one uses only the smoothness of $\Phi$.

*The heat operator.* The function $E$ of @eq:pfs-heat is smooth for $t \ne 0$. Near a point $(x_0, 0)$ with $x_0 \ne 0$, each derivative of $K_t(x)$ is at most $Ct^{-N} e^{-|x|^2/(4t)}$ for small $t > 0$, with some $C$ and $N$. This tends to $0$ as $t \to 0$, uniformly for $|x| \ge \frac{|x_0|}{2}$. So all derivatives of $E$ join continuously with $0$, and $E$ is smooth away from the origin. Each distribution that solves the heat equation on an open set of $\mathbb{R}^n \times \mathbb{R}$ is a smooth function there. @prop:pht-interior needed $u_t$, $u_{x_i}$ and $u_{x_i x_j}$ to be continuous.

*The wave operator.* The support of $W$ contains the surface $|x| = t$, and $W$ is not smooth there. By the converse in @thm:pfs-hypoelliptic $\Box$ is not hypoelliptic. A push at the origin is felt as a jump far away.

::: example ex:pfs-cauchy-riemann (The Cauchy-Riemann operator)
Let $L = \partial_x + i\partial_y$ on $\mathbb{R}^2$. A function $u$ of class $C^1$ satisfies $Lu = 0$ exactly if it is holomorphic in $z = x + iy$. We have $L(\partial_x - i\partial_y) = \Delta$, and $\Delta\big( \frac{1}{2\pi} \log|z| \big) = \delta$ by @thm:lcvx-fundamental-laplace. So
$$ E = (\partial_x - i\partial_y) \, \frac{1}{2\pi} \log|z| = \frac{1}{2\pi} \, \frac{x - iy}{x^2 + y^2} = \frac{1}{2\pi(x + iy)} $$
satisfies $LE = \delta$. The derivatives are those of the function, as in Chapter 4, because $\log|z|$ and its first derivatives are locally integrable. $E$ is smooth away from $0$. So $L$ is hypoelliptic, and each distribution that satisfies the Cauchy-Riemann equations is a holomorphic function. The operator has order $1$, like the transport operator $\partial_x + \partial_y$, but that one is not hypoelliptic: it lets each function of $x - y$ pass.
:::

::: check chk:pfs-regularity
1. Is $\frac{d^2}{dx^2} + 1$ hypoelliptic on $\mathbb{R}$? Look at $H(x) \sin x$.
2. Let $n = 3$ and $k > 0$. Is every distribution with $\Delta u + k^2 u = 0$ on an open set a smooth function?
3. The function $u = 1$ for $t > 0$ and $u = 0$ for $t < 0$ satisfies $u_t = \Delta u$ for $t \ne 0$. Does this contradict the theorem?
:::
