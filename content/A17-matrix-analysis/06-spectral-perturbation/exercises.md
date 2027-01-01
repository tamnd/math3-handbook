---
title: Exercises
---

::: exercise exr:pert-matching-four {level=1}
Let $N_4$ be the $4 \times 4$ matrix of Section 6.1 and $E = e_4e_1^{\mathsf T}$. Put $A = N_4 + E$ and $B = N_4 - E$. Find the eigenvalues of $A$ and of $B$, and prove that $d(\Lambda(A), \Lambda(B)) = \sqrt{2 - \sqrt 2}$. Compare this number with $\lVert A - B \rVert$.
:::

::: exercise exr:pert-bf-kappa {level=1}
Let
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix} , \qquad X = \begin{pmatrix} 1 & 1/\sqrt 2 \\ 0 & 1/\sqrt 2 \end{pmatrix} . $$
Show that the columns of $X$ are unit eigenvectors of $A$, and prove that $\kappa(X) = 1 + \sqrt 2$. In which set does @thm:pert-bauer-fike put the eigenvalues of $A + E$ when $\lVert E \rVert = 0.01$?
:::

::: exercise exr:pert-triangular-derivative {level=1}
Let $A_0 = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ and $E = e_2e_1^{\mathsf T}$. Find a right eigenvector and a left eigenvector of $A_0$ for the eigenvalue $1$. Use @eq:pert-simple to find the derivative at $t = 0$ of the eigenvalue of $A_0 + tE$ near $1$. Check the result with the exact eigenvalues of $A_0 + tE$.
:::

::: exercise exr:pert-hw-not-normal {level=1}
Let $t > 0$, $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix}$. Prove that $\lVert A - B \rVert_F^2 = t^2$ and that $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 = 2t$ for both permutations $\pi$. For which $t$ does @eq:pert-hoffman-wielandt fail? Which condition of @thm:pert-hoffman-wielandt is not satisfied?
:::

::: exercise exr:pert-residual {level=1}
Let $A \in M_n$ be normal with the eigenvalues $\lambda_1, \dots, \lambda_n$. Let $\mu \in \mathbb{C}$, and let $x$ be a unit vector. Prove that
$$ \min_j |\lambda_j - \mu| \le \lVert Ax - \mu x \rVert . $$
So a small residual $Ax - \mu x$ shows that $\mu$ is near an eigenvalue. Show with $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $x = (1, 1)^{\mathsf T}/\sqrt 2$ and $\mu = 1$ that the bound can fail when $A$ is not normal.
:::

::: exercise exr:pert-rank-one {level=1}
Let $u, v \in \mathbb{C}^n$ be unit vectors with $|u^*v| = \cos\theta$ and $0 \le \theta \le \pi/2$, and let $n \ge 2$. Prove that the eigenvalues of $uu^* - vv^*$ are $\sin\theta$, $-\sin\theta$ and $n - 2$ zeros. Use the rank, the trace of $uu^* - vv^*$ and the trace of its square. Compare the result with @eq:pert-angles.
:::

::: exercise exr:pert-exponent {level=2}
Let $N$ be the $n \times n$ matrix of Section 6.1, with $n \ge 2$, and let $0 < \varepsilon \le 1$.

1. Prove that $\lVert N \rVert = \lVert N + \varepsilon E \rVert = 1$ and $d(\Lambda(N), \Lambda(N + \varepsilon E)) = \varepsilon^{1/n}$.
2. Let $p > 1/n$ and $C > 0$. Prove that the bound $d(\Lambda(A), \Lambda(B)) \le C\lVert A - B \rVert^p$ fails for some $A, B \in M_n$ with $\lVert A \rVert, \lVert B \rVert \le 1$.
3. Show that for $A = N$ and $B = N + \varepsilon E$, the bound of @thm:pert-elsner is less than $2$ times the true distance of each eigenvalue of $B$ from the eigenvalues of $A$.
:::

::: exercise exr:pert-no-continuous-choice {level=2}
Prove that there is no continuous function $\mu$ on the disc $\{z \in \mathbb{C} : |z| \le 1\}$ with $\mu(z)^2 = z$ for all $z$. Suppose that $\mu$ exists, and put $s(\theta) = \mu(e^{i\theta})e^{-i\theta/2}$ for $0 \le \theta \le 2\pi$. Show that $s$ is continuous and takes only the values $1$ and $-1$, and compare $s(0)$ with $s(2\pi)$. Deduce that no eigenvalue of $\begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ is a continuous function of $z$ on the disc.
:::

::: exercise exr:pert-hw-lidskii {level=2}
Let $A, B \in H_n$. Prove that
$$ \sum_{i = 1}^n \big(\lambda_i(A) - \lambda_i(B)\big)^2 \le \lVert A - B \rVert_F^2 . $$
Use Lidskii's theorem (@thm:shor-lidskii) and @cor:majz-convex-interval with $\varphi(x) = x^2$. So for Hermitian matrices the pairing in decreasing order satisfies @eq:pert-hoffman-wielandt.
:::

::: exercise exr:pert-lean-simple-root {level=2 lean=true}
Prove in Lean, with Mathlib, that a root $a$ of a polynomial $p \ne 0$ in $\mathbb{C}[X]$ has the multiplicity $1$ if and only if $p'(a) \ne 0$. Then explain in words, without Lean, why this shows that $\frac{d}{dz}\det(zI - A) \ne 0$ at a simple eigenvalue $z = \lambda_0$ of $A$.
:::

::: exercise exr:pert-sylvester-alternate {level=2}
Let $A = \operatorname{diag}(0, 2)$, $B = \operatorname{diag}(1, 3)$ and
$$ Y = \begin{pmatrix} c & -s \\ s & c \end{pmatrix} , \qquad c^2 + s^2 = 1 . $$
Find the solution $X$ of $AX - XB = Y$ and the matrix $X^{\mathsf T}X$. For $s^2 = 3/8$ and $c^2 = 5/8$, prove that $\lVert X \rVert = \sqrt{3/2}$, while $\lVert Y \rVert = 1$ and the separation of the spectra is $1$.
:::

::: exercise exr:pert-projection-derivative {level=2}
Let $t \mapsto A(t)$, $t_0$, $\lambda_k$, $u_k$ and $x(t)$ be as in @prop:pert-hermitian-derivative. Put $P(t) = x(t)x(t)^*/(x(t)^*x(t))$. Here $P'(t_0)$ is the derivative of $P$ at $t_0$, not the projection $I - P$ of Section 6.7.

1. Prove that $P(t)$ is the projection of $A(t)$ for the eigenvalue $\lambda_k(A(t))$, and that $t \mapsto P(t)$ is $C^1$ near $t_0$.
2. Prove that $P'(t_0) = x'(t_0)u_k^* + u_kx'(t_0)^*$ and $\lVert P'(t_0) \rVert = \lVert x'(t_0) \rVert$.
3. Let $\delta$ be the distance from $\lambda_k$ to the other eigenvalues of $A(t_0)$. Prove that $\lVert P'(t_0) \rVert \le \lVert A'(t_0) \rVert/\delta$.
:::

::: exercise exr:pert-second-derivative {level=2}
Let $A, H \in H_n$, and let $\lambda_k$ be a simple eigenvalue of $A$ with the orthonormal eigenvectors $u_1, \dots, u_n$ as in @prop:pert-hermitian-derivative, applied to $A(t) = A + tH$ and $t_0 = 0$. Let $\lambda(t) = \lambda_k(A + tH)$. Prove that $\lambda(t) = \lambda_k + t\,u_k^*Hx(t)$ near $0$, and deduce that $\lambda$ has a second derivative at $0$ with
$$ \lambda''(0) = 2\sum_{j \ne k} \frac{|u_j^*Hu_k|^2}{\lambda_k - \lambda_j} . $$
What is the sign of $\lambda''(0)$ for $k = 1$ and for $k = n$?
:::

::: exercise exr:pert-different-ranks {level=2}
Let $P$ and $Q$ be orthogonal projections on $\mathbb{C}^n$ with $\operatorname{rank} P \ne \operatorname{rank} Q$. Prove that $\lVert P - Q \rVert = 1$. So in @thm:pert-davis-kahan a bound $\lVert P - Q \rVert < 1$ can hold only when $P$ and $Q$ have the same rank.
:::

::: exercise exr:pert-residual-square {level=3}
Let $A \in H_n$ have at least two different eigenvalues, let $x$ be a unit vector, $\mu = x^*Ax$ and $r = Ax - \mu x$. Let $\lambda$ be an eigenvalue of $A$ nearest to $\mu$, and let $\delta > 0$ be the distance from $\mu$ to the other eigenvalues of $A$. Prove that
$$ |\lambda - \mu| \le \frac{\lVert r \rVert^2}{\delta} . $$
Show that equality holds for $A = \operatorname{diag}(1, -1)$ and $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ with $0 < \varphi < \pi/4$.
:::

::: exercise exr:pert-tan-theta {level=3}
Let $A \in H_n$ with $\lambda_1 > \lambda_2$, and let $u_1$ be a unit eigenvector for $\lambda_1$. Let $x$ be a unit vector with $\mu = x^*Ax > \lambda_2$, and put $r = Ax - \mu x$. Let $\theta \in [0, \pi/2]$ be the angle with $\cos\theta = |u_1^*x|$. Prove that $\cos\theta > 0$ and
$$ \tan\theta \le \frac{\lVert r \rVert}{\mu - \lambda_2} . $$
Show that equality holds for $A = \operatorname{diag}(1, 0)$ and $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ with $0 \le \varphi < \pi/2$.
:::

::: exercise exr:pert-matching-ordered {level=3}
Let $a_1 \ge \dots \ge a_n$ and $b_1 \ge \dots \ge b_n$ be real numbers. Prove that
$$ d(a, b) = \max_i |a_i - b_i| . $$
Take a best pairing $\pi$, and exchange two values of $\pi$ when $i < j$ and $\pi(i) > \pi(j)$. Show that the longer one of the two new pairs is at most the longer one of the two old pairs. Deduce that the first inequality of @eq:pert-hermitian-matching is an equality.
:::

::: exercise exr:pert-kernel {level=4}
Let $A \in H_m$ and $B \in H_n$, and let $|\alpha - \beta| \ge \delta > 0$ for each eigenvalue $\alpha$ of $A$ and each eigenvalue $\beta$ of $B$. Prove that the solution of $AX - XB = Y$ satisfies
$$ \delta \, \lVert X \rVert_\Phi \le \frac{12 \log 2}{\pi} \, \lVert Y \rVert_\Phi $$
for each symmetric gauge function $\Phi$. The constant is about $2.648$. Follow these steps.

1. Show that it is enough to prove the case $\delta = 1$.
2. Let $D = \int_0^\infty \frac{\sin v}{v} \, dv$, which converges by @exr:tech-sin-over-x. Prove that $\frac12 + \sum_{k=1}^n \cos kx = \frac{\sin((n + 1/2)x)}{2\sin(x/2)}$ for $0 < x \le \pi$. Put $h(x) = \frac{1}{2\sin(x/2)} - \frac1x$ and $h(0) = 0$. Use $y - y^3/6 \le \sin y \le y$ and $\sin y \ge 2y/\pi$ for $0 \le y \le \pi/2$ to prove $0 \le h(x) \le \pi x/48$. Prove that $\int_0^\pi g(x)\sin(\lambda x) \, dx \to 0$ as $\lambda \to \infty$ for each continuous $g$ on $[0, \pi]$. Deduce that $D = \pi/2$ and that $\int_0^\infty \frac{\sin(av)}{v} \, dv = \frac\pi2\operatorname{sign}(a)$ for real $a$.
3. Let $G(u) = \sum_{a \in F} c_a\cos(au)$ for a finite set $F \subset \mathbb{R}$ and real $c_a$, with $|G(u)| \le Cu^4$, $|G'(u)| \le Cu^3$ and $|G''(u)| \le Cu^2$ for $0 < u \le 1$. Prove with three integrations by parts that $\int_0^\infty \frac{G(u)}{u^4} \, du = \frac{\pi}{12}\sum_{a \in F} c_a|a|^3$. Use $\sin^4 u = (3 - 4\cos 2u + \cos 4u)/8$ to deduce that $\int_0^\infty \frac{\sin^4 u}{u^4} \, du = \frac\pi3$ and that $\int_0^\infty \frac{\sin^4 u \, \cos(wu)}{u^4} \, du = 0$ for $|w| \ge 4$. Prove also that $\int_0^\infty \frac{\sin^4 u}{u^3} \, du = \log 2$.
4. Let $c = 3/(8\pi)$, $k(t) = c\big(\frac{\sin(t/4)}{t/4}\big)^4$ for $t \ne 0$ and $k(0) = c$. Prove that $\int_{-\infty}^\infty k(t) \, dt = 1$ and $\int_{-\infty}^\infty k(t)\cos(st) \, dt = 0$ for $|s| \ge 1$.
5. For $t \ge 0$ let $T(t) = \int_t^\infty k(u) \, du$. Let $f(t) = iT(t)$ for $t > 0$, $f(t) = -iT(-t)$ for $t < 0$ and $f(0) = 0$. Prove that $\int_{-\infty}^\infty |f(t)| \, dt = \frac{12\log 2}{\pi}$ and that $\int_{-\infty}^\infty f(t)e^{-ist} \, dt = \frac1s$ for $|s| \ge 1$.
6. Let $A = \sum_i \alpha_ip_ip_i^*$ and $B = \sum_j \beta_jq_jq_j^*$ with orthonormal bases $p_1, \dots, p_m$ and $q_1, \dots, q_n$. Put $U(t) = \sum_i e^{-it\alpha_i}p_ip_i^*$, $V(t) = \sum_j e^{it\beta_j}q_jq_j^*$, and let $X_R = \int_{-R}^R f(t)U(t)YV(t) \, dt$, entry by entry. Prove that $X_R \to X$ as $R \to \infty$. Then prove $\lVert X_R \rVert_\Phi \le \lVert Y \rVert_\Phi\int_{-R}^R |f(t)| \, dt$ with Riemann sums, and finish the proof.
:::

## Talk about it

- Explain to a friend, with @fig:pert-opening, why a computer can return large errors for the eigenvalues of $N$ but not for those of $S$. Which of the theorems of this chapter applies to each matrix?
- Along each line through the tip of the cone in @fig:pert-cone the eigenvalues are smooth, but on the plane no eigenvalue is differentiable at the tip. How can both facts be true? Use @thm:pert-rellich and @ex:pert-cone.
- Small project: with `examples/A17/perturb`, take random matrices $A$ and small random changes $E$. Compare the true moves of the eigenvalues with the bounds of Bauer and Fike, of Hoffman and Wielandt and of Elsner. Find which bound is the nearest to the truth for normal and for triangular matrices.
