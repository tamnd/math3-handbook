---
title: Exercises
---

$U \subset \mathbb{R}^n$ is open, $n \ge 2$, and the coefficients are real, bounded and measurable, if nothing else is said. The letters $\omega = \frac{x}{|x|}$ and $r = |x|$ are as in @sec:esy-counterexample.

::: exercise exr:esy-count {level=1}
Let $n = N = 3$, and let $A$ be a linear map of the $3 \times 3$ matrices.

1. How many coefficients $A_{ij}^{\alpha\beta}$ are there?
2. How many of them can we choose freely if $A \xi : \eta = \xi : A \eta$ for all $\xi$ and $\eta$?
3. In an elastic body $A \xi$ is a symmetric matrix that depends only on $\operatorname{sym} \xi$, and the form is symmetric. How many free numbers does the material have? How many are left in @eq:esy-lame-coefficients?
:::

::: exercise exr:esy-rotation-part {level=1}
1. Let $w \in \mathbb{R}^3$ and $u(x) = w \times x$. Find $\nabla u$, $e(u)$ and $\sigma(u)$.
2. Let $u(x) = R x - x$ in the plane, where $R$ is the rotation by the angle $\theta$. Find $e(u)$. How large is it for $\theta = 0.01$ and for $\theta = \frac\pi2$? What does the second value say about @eq:esy-strain?
:::

::: exercise exr:esy-rank-one {level=1}
1. Show that $\det(p \otimes q) = 0$ for $p, q \in \mathbb{R}^2$.
2. Show that each $2 \times 2$ matrix with the determinant $0$ has the form $p \otimes q$.
3. What do the two facts say about the form $|\xi|^2 + t \det \xi$ of @prop:esy-separate? For which matrices does it not depend on $t$?
:::

::: exercise exr:esy-hedgehog-power {level=1}
Let $u = \frac{x}{|x|}$ in $\mathbb{R}^n$, $n \ge 3$. Compute $\int_{B_r} |\nabla u|^2 \, dx$ and $E(0, r)$ of @eq:esy-scaled-energy. Check the result with @eq:esy-hedgehog-energy, and compute it for $n = 4$, where $\omega_4 = \frac{\pi^2}{2}$.
:::

::: exercise exr:esy-separate-proof {level=2}
Prove @prop:esy-separate.

1. Show $|\det \xi| \le \frac12 |\xi|^2$, and find the matrices with equality.
2. Prove the three parts. For part 3 begin with $u \in C_c^\infty(U; \mathbb{R}^2)$.
:::

::: exercise exr:esy-rigid {level=2}
A *rigid motion* is a field $u(x) = b + Wx$ with $b \in \mathbb{R}^n$ and an antisymmetric matrix $W$.

1. Show $e(u) = 0$ for each rigid motion.
2. Show for smooth $u$ and all $i, j, k$ that $\partial_i \partial_j u^k = \partial_i e_{jk} + \partial_j e_{ik} - \partial_k e_{ij}$, where $e = e(u)$.
3. Let $U$ be connected, and let $u \in H^1(U; \mathbb{R}^n)$ with $e(u) = 0$. Show that $u$ is a rigid motion.
4. What is the dimension of the space of all rigid motions?
:::

::: exercise exr:esy-korn-sharp {level=2}
Let $U \ne \emptyset$.

1. Find $u \in C_c^\infty(U; \mathbb{R}^n)$, $u \ne 0$, with equality in @eq:esy-korn.
2. Show that $\int |\nabla u|^2 \, dx \, / \int |e(u)|^2 \, dx$ takes each value in $[1, 2]$ for some $u \in C_c^\infty(U; \mathbb{R}^n)$, and no other values.
:::

::: exercise exr:esy-triangular {level=2}
Let $U$ be bounded, let $a$ and $b$ be matrices that satisfy @eq:ewk-elliptic, and let $c$ be any bounded $n \times n$ matrix. Consider for $u = (u^1, u^2)$ the system
$$ -\operatorname{div}(a \nabla u^1) = f^1 , \qquad -\operatorname{div}(c \nabla u^1 + b \nabla u^2) = f^2 . $$

1. Show that there is exactly one weak solution $u \in H_0^1(U; \mathbb{R}^2)$ for each $f \in L^2(U; \mathbb{R}^2)$, however large $c$ is.
2. For large $c$ the Legendre condition can fail. Find a number $K > 0$ such that the system for $(u^1, \frac1K u^2)$ satisfies it.
3. Let $f = 0$. Show that $u^1$ is Hölder continuous on compact subsets of $U$. Show the same for $u^2$ if the entries of $a$ are Hölder continuous.
:::

::: exercise exr:esy-density-curve {level=2}
Let $S$ be the set of @lem:esy-density-set.

1. Let $g(x) = |x|^{-a}$ on $B_1 \subset \mathbb{R}^n$ with $0 < a < n$. For which $s$ is $S = \{0\}$?
2. Let $g(x) = |x_2|^{-a}$ on $B_1 \subset \mathbb{R}^2$ with $0 < a < 1$. For which $s \in [0, 2)$ is $S$ the segment $\{ x_2 = 0 \}$? Compare with the lemma.
3. Let $\Gamma \subset U$ be a curve of positive length. Show that no $g \in L^1(U)$, $g \ge 0$, has $\limsup_{r \to 0} \frac1r \int_{B_r(x)} g \, dy > 0$ at every point $x$ of $\Gamma$.
:::

::: exercise exr:esy-giusti-miranda-proof {level=3}
Let $n = N \ge 3$, $u(x) = \omega$ and $B = p I + q \, \omega \otimes \omega$ with real numbers $p$ and $q$.

1. Compute the flux $\nabla u + (B : \nabla u) B$ and its divergence for $x \ne 0$. Derive @eq:esy-gm-condition.
2. Prove @prop:esy-giusti-miranda.
3. Among all $p$ and $q$ with @eq:esy-gm-condition, find the least value of $|B|^2$ for $n = 3$. Which bound $a_1$ does the system then have along this solution?
:::

::: exercise exr:esy-plancherel {level=3}
Let $A$ be constant.

1. Let $U$ be nonempty, and let @eq:esy-garding-constant hold for all $u \in C_c^\infty(U; \mathbb{R}^N)$. Show that $A$ satisfies the Legendre-Hadamard condition with $a_0$. Test with $u(x) = \zeta(x) \, p \cos(k q \cdot x)$ and $k \to \infty$.
2. Let $A$ be the map @eq:esy-lame-coefficients of elasticity. Compute $\int A \nabla u : \nabla u \, dx$ for $u \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ with Plancherel's theorem. Show without @thm:esy-garding that it is at least $\min(\mu, \lambda + 2\mu) \int |\nabla u|^2 \, dx$.
3. Let $A$ satisfy the Legendre-Hadamard condition with $a_0$. Show that $a_0 \lVert D^2 u \rVert \le \lVert \operatorname{div}(A \nabla u) \rVert$ for all $u \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^N)$.
:::

::: exercise exr:esy-no-maximum {level=3}
Let $\mu > 0$, $\lambda + 2\mu > 0$ and $\lambda + \mu \ne 0$. For a number $k$ let
$$ u(x) = (1 - |x|^2) \, e_1 + k \, x_1 \, (0, x_2, \dots, x_n) . $$

1. For which $k$ does $u$ satisfy @eq:esy-elasticity with $f = 0$?
2. Show that $u^1$ has no maximum principle in $B_1$.
3. Let $n \ge 3$ and $(n - 2) \lambda > 2\mu$. Show that $|u(0)|$ is larger than the maximum of $|u|$ on $\partial B_1$.
4. What happens for $\lambda + \mu = 0$?
:::

::: exercise exr:esy-diagonal {level=3}
Let $a$ be a matrix that satisfies @eq:ewk-elliptic in $U$, and let $u \in H^1(U; \mathbb{R}^N)$ satisfy $\operatorname{div}(a \nabla u^\alpha) = 0$ in $U$ for $\alpha = 1, \dots, N$.

1. For $\varepsilon > 0$ let $v = \sqrt{\varepsilon^2 + |u|^2}$. Show that $v \in H^1(U)$ if $U$ is bounded, and that $-\operatorname{div}(a \nabla v) \le 0$ in the weak sense. Test the equation $\alpha$ with $\varphi \, \frac{u^\alpha}{v}$.
2. Show that $|u|$ is a subsolution too, and conclude $\sup_{B_{R/2}} |u| \le C \, m_2(|u|, B_R)$ with a constant that does not depend on $N$.
3. Let $U$ be bounded, and let $|u| \le K$ on $\partial U$. Show $|u| \le K$ in $U$.
4. Where does this proof use that all equations have the same matrix $a$?
:::

::: exercise exr:esy-harmonic-map {level=3}
1. Let $u \in H^1(U; \mathbb{R}^N)$ with $|u| = 1$ and $\varphi \in C_c^\infty(U; \mathbb{R}^N)$. Show that $u_t = \frac{u + t\varphi}{|u + t\varphi|}$ has $\frac{d}{dt} \int |\nabla u_t|^2 \, dx = 2 \int \nabla u : \nabla \psi \, dx$ at $t = 0$ with $\psi = \varphi - (u \cdot \varphi) u$, where the integrals are over the support of $\varphi$. Derive @eq:esy-harmonic-map.
2. Show that $u = \frac{x}{|x|}$ satisfies $-\Delta u = |\nabla u|^2 \, u$ for $x \ne 0$.
3. Let $n = 3$. Show that $\frac{x}{|x|}$ is a weakly harmonic map in $B_1$.
:::

::: exercise exr:esy-degiorgi {level=4 source=degiorgi1968}
Let $n = N \ge 3$ and $B = pI + q \, \omega \otimes \omega$ with real numbers $p$ and $q$.

1. For which $p$, $q$ and $\gamma < \frac n2$ is $x \, |x|^{-\gamma}$ a weak solution of $\operatorname{div} \big( \nabla u + (B : \nabla u) B \big) = 0$ in $B_1$?
2. Let $p = K (n - 2)$ and $q = Kn$ with $K > 0$. Show that every exponent $\gamma \in (0, \frac n2)$ belongs to exactly one $K$. For which $K$ is the solution unbounded?
3. How small can $\frac{a_1}{a_0}$ be for an unbounded solution of this family? Compare with @rem:esy-close.
4. Read De Giorgi's paper. Which variational integral does he write, and which regularity theorem does he compare it with?
:::

::: exercise exr:esy-giusti-miranda-paper {level=4 source=giustimiranda1968b}
Let $A(x, z)$ be as in @thm:esy-partial. This exercise proves one step of @lem:esy-small-energy without @lem:esy-meyers. Let $0 < \tau < \frac14$, and suppose that there are balls $B_{R_k}(x_k) \subset U$ and solutions $u_k$ with $R_k \to 0$, $\varepsilon_k^2 = E(x_k, R_k) \to 0$, $\varepsilon_k > 0$, but $E(x_k, \tau R_k) > K \tau^2 \varepsilon_k^2$, where $E$ belongs to $u_k$.

1. Let $m_k$ be the mean of $u_k$ over $B_{R_k}(x_k)$, and $v_k(y) = \frac{1}{\varepsilon_k} \big( u_k(x_k + R_k y) - m_k \big)$. Which system does $v_k$ solve in $B_1$? Compute $\int_{B_1} |\nabla v_k|^2 \, dy$.
2. Show that a subsequence of $v_k$ converges to a function $v$ in $L^2(B_1)$ and that $v$ solves a system with constant coefficients.
3. Derive a contradiction if $K$ is large, depending only on $n$, $N$, $a_0$ and $a_1$.
4. Read the paper of Giusti and Miranda. Which quantity do they assume to be small, and which measure of the singular set do they get?
:::

::: exercise exr:esy-residual-compute {level=2 compute=true}
1. Compute the residual of $x \, |x|^{-p}$ in De Giorgi's system with @alg:esy-residual, for $n = 3$, $4$, $5$ and for several $p$ between $1$ and $\frac n2$. Multiply it by $|x|^{1+p}$. On which side of $\gamma$ does it point away from $0$?
2. Find $\gamma$ by bisection, without the formula @eq:esy-dg-exponent.
3. Replace $B$ by $\frac12 B$ and by $2B$, and find the exponents again. Which of the solutions are unbounded?
:::

::: exercise exr:esy-lean-exponent {level=2 lean=true}
Prove in Lean that the number $\gamma = \frac n2 \big( 1 - \frac1s \big)$ with $s > 0$ and $s^2 = (2n - 2)^2 + 1$ satisfies $\gamma (n - \gamma) \big( (2n-2)^2 + 1 \big) = n^2 (n-1)^2$. Here $n$ can be any real number.
:::

## Talk about it

1. The equations of elasticity do not satisfy the Legendre condition, and they describe real bodies. Which condition is the right definition of "elliptic" for you, and for which purpose?
2. A theorem says that a solution is smooth outside a set of measure zero. Is this enough for an engineer who computes the stress in a machine part? What else would you want to know about the set?
3. De Giorgi first proved a theorem and then found the example that shows its limit. Which theorem of this book would you test in this way next?

Project: use the program for the elastic plate with one free side. Leave the nodes of the right side free, put a constant force on them, and draw the deformed plate as in @fig:esy-opening. Compare the thickness in the middle with Poisson's ratio of the plane problem.
