---
title: Consequences
---

Let $A$ and $A'$ be self-adjoint and bounded below in $\mathcal{H}$, with the forms $q$ and $q'$. We write $A \le A'$ in the sense of forms if $Q(A') \subset Q(A)$ and $q(u) \le q'(u)$ for all $u \in Q(A')$. A larger form domain means fewer constraints, and the min-max principle turns this into inequalities between eigenvalues.

::: corollary cor:mmax-monotone (Monotonicity)
1. If $A \le A'$ in the sense of forms, then $\mu_k(A) \le \mu_k(A')$ for every $k$. It is enough that $q \le q'$ on a form core of $q'$ that lies in $Q(A)$.
2. If $U \subset V$ are open sets in $\mathbb{R}^n$, then $\mu_k(-\Delta_V) \le \mu_k(-\Delta_U)$ for every $k$.
:::

The proof is @exr:mmax-monotone; for part 2, extension by $0$ maps $Q_U$ into $Q_V$ with $q_V = q_U$ (@prop:qfrm-domain-inclusion). So a larger region vibrates lower, in every mode. For the rectangle $(0, a) \times (0, 1)$, @ex:qfrm-box gives the eigenvalues $\pi^2 (j^2 / a^2 + k^2)$, and they decrease as $a$ grows (@fig:mmax-monotone).

::: figure fig:mmax-monotone {fig=n12-mmax-monotone width=0.95}
(a) The rectangles $(0, a) \times (0, 1)$ for $a = 1, 1.5, 2, 3$, each inside the next. (b) The first three Dirichlet eigenvalues $\mu_1, \mu_2, \mu_3$ of the rectangle against $a \in [1, 3]$, divided by $\pi^2$. They decrease. At $a = 1$, $\mu_2 = \mu_3$; at $a = \sqrt{8/3}$ the curve of $\mu_3$ has a corner, where the mode $(j, k) = (1, 2)$ gives way to $(3, 1)$.
:::

Counting the eigenvalues below a level is often easier than finding them.

::: definition def:mmax-counting-function (Counting function)
The **eigenvalue counting function** of $A$ is $N(\lambda, A) = \dim \operatorname{ran} E((-\infty, \lambda))$ for $\lambda \in \mathbb{R}$, a number in $\{0, 1, 2, \ldots\} \cup \{\infty\}$.
:::

For $\lambda \le \Sigma$, $N(\lambda, A)$ is the number of eigenvalues below $\lambda$, counted with multiplicity, and for $\lambda > \Sigma$ it is $\infty$ (part 2 of @prop:essp-characterization). With @thm:mmax-min-max,
$$ N(\lambda, A) = \# \{ k \ge 1 : \mu_k(A) < \lambda \} , $$ {#eq:mmax-counting-mu}
and $N(\cdot, A)$ is an increasing step function, continuous from the left.

::: lemma lem:mmax-glazman (Glazman's lemma)
$N(\lambda, A)$ is the supremum of the dimensions of the subspaces $L \subset Q(A)$ with $q(u) < \lambda \lVert u \rVert^2$ for all $u \in L$, $u \ne 0$.
:::

::: proof
Call the supremum $d$. If $L$ is such a subspace and $\dim L > N(\lambda, A)$, then, as in the proof of @thm:mmax-min-max, the map $u \mapsto E((-\infty, \lambda)) u$ on $L$ has a nonzero kernel, and a $u \ne 0$ in it has $q(u) \ge \lambda \lVert u \rVert^2$ by @eq:mmax-form-measure. So $d \le N(\lambda, A)$. Conversely, let $L$ be a finite-dimensional subspace of $\operatorname{ran} E((-\infty, \lambda))$. For $u \in L$ the measure $\mu_u$ is carried by $[m, \lambda)$, so $u \in D(A)$, and for $u \ne 0$
$$ \lambda \lVert u \rVert^2 - q(u) = \int_{[m, \lambda)} (\lambda - t) \, d\mu_u(t) > 0 , $$
since the integrand is positive and $\mu_u \ne 0$. So $d \ge \dim L$, and $d \ge N(\lambda, A)$, also when $N(\lambda, A) = \infty$.
:::

This is **Glazman's lemma**: $A$ has at least $n$ eigenvalues below $\lambda \le \Sigma$ as soon as the form is below $\lambda$ on the span of $n$ independent functions in $Q(A)$. If $A \le A'$ in the sense of forms, then $N(\lambda, A') \le N(\lambda, A)$, and for $U \subset V$, $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_V)$.

::: example ex:mmax-square-second (The second eigenvalue of the square)
Let $R = (0, 1)^2$, $f(t) = t(1 - t)$ and $g(t) = t(1 - t)(2t - 1)$. With $s = t - \frac12$, $f$ is even and $g$ is odd in $s$, and
$$ \int_0^1 f^2 = \frac{1}{30} , \quad \int_0^1 f'^2 = \frac13 , \quad \int_0^1 g^2 = \frac{1}{210} , \quad \int_0^1 g'^2 = \frac15 . $$
As in @ex:qfrm-box, $\varphi_1(x, y) = f(x) f(y)$ and $\varphi_2(x, y) = g(x) f(y)$ lie in $Q_R$. Since $fg$ and $f'g'$ are odd in $s$, the functions $\varphi_1$, $\varphi_2$ are orthogonal both in $L^2(R)$ and for $q_R$, so on $u = \alpha \varphi_1 + \beta \varphi_2$
$$ \frac{q_R(u)}{\lVert u \rVert^2} = \frac{|\alpha|^2 q_R(\varphi_1) + |\beta|^2 q_R(\varphi_2)}{|\alpha|^2 \lVert \varphi_1 \rVert^2 + |\beta|^2 \lVert \varphi_2 \rVert^2} \le \max \Big( \frac{2 \cdot \frac13}{\frac1{30}} , \ \frac{\frac15}{\frac1{210}} + \frac{\frac13}{\frac1{30}} \Big) = \max(20, 52) . $$
So $\mu_1(-\Delta_R) \le 20$ and $\mu_2(-\Delta_R) \le 52$, against the true values $2\pi^2 \approx 19.74$ and $5\pi^2 \approx 49.35$. The second bound needs no knowledge of the first eigenfunction.
:::

::: check chk:mmax-consequences
1. Find $N(\lambda, A)$ for the Dirichlet Laplacian $A$ of $(0, 1)$, whose eigenvalues are $\pi^2 k^2$, and compute $N(100, A)$.
2. Let $A \le A'$ in the sense of forms. Prove $N(\lambda, A') \le N(\lambda, A)$ from Glazman's lemma, without the min-max principle.
:::
