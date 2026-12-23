---
title: Weyl sequences
---

An eigenvector satisfies $(A - \lambda) x = 0$. A point of the spectrum needs only vectors with $(A - \lambda) x$ small, and a point of the essential spectrum needs infinitely many such vectors in different directions.

::: definition def:essp-weyl-sequence (Weyl sequence)
Let $A$ be self-adjoint and $\lambda \in \mathbb{R}$. A **Weyl sequence** for $\lambda$ is an orthonormal sequence $(x_n)$ in $D(A)$ with $\lVert (A - \lambda) x_n \rVert \to 0$. A **singular Weyl sequence** for $\lambda$ is a sequence of unit vectors $x_n \in D(A)$ with $x_n \rightharpoonup 0$ and $\lVert (A - \lambda) x_n \rVert \to 0$.
:::

An orthonormal sequence converges weakly to $0$, since $\sum_n |\langle y, x_n \rangle|^2 \le \lVert y \rVert^2$ by Bessel's inequality (@prop:hilb-bessel). So every Weyl sequence is a singular Weyl sequence. The name "Weyl's criterion" for the next theorem is standard; it is not the criterion for equidistribution of N8.

::: theorem thm:essp-weyl-criterion (Weyl's criterion)
Let $A$ be self-adjoint and $\lambda \in \mathbb{R}$.

1. $\lambda \in \sigma(A)$ if and only if there are unit vectors $x_n \in D(A)$ with $\lVert (A - \lambda) x_n \rVert \to 0$.
2. The following are equivalent: (a) $\lambda \in \sigma_{ess}(A)$; (b) there is a Weyl sequence for $\lambda$; (c) there is a singular Weyl sequence for $\lambda$.
:::

::: proof
Let $I_n = (\lambda - \frac1n, \lambda + \frac1n)$. A vector $x \in \operatorname{ran} E(I_n)$ has $\mu_x(\mathbb{R} \setminus I_n) = 0$. So $x \in D(A)$, and by @eq:spub-unbounded-norm
$$ \lVert (A - \lambda) x \rVert^2 = \int_{I_n} (t - \lambda)^2 \, d\mu_x(t) \le \frac{1}{n^2} \lVert x \rVert^2 . $$ {#eq:essp-small-interval}

*Part 1.* If $\lambda \in \rho(A)$, then $\lVert x \rVert = \lVert R(\lambda) (\lambda - A) x \rVert \le \lVert R(\lambda) \rVert \lVert (A - \lambda) x \rVert$ for $x \in D(A)$, so $\lVert (A - \lambda) x_n \rVert$ cannot tend to $0$ for unit vectors. If $\lambda \in \sigma(A)$, then $E(I_n) \ne 0$ by @prop:spub-spectrum-support. A unit vector $x_n \in \operatorname{ran} E(I_n)$ has $\lVert (A - \lambda) x_n \rVert \le \frac1n$ by @eq:essp-small-interval.

*(a) implies (b).* By @prop:essp-characterization each $\operatorname{ran} E(I_n)$ has infinite dimension. So we can choose a unit vector $x_n \in \operatorname{ran} E(I_n)$ orthogonal to $x_1, \ldots, x_{n-1}$. Then $(x_n)$ is orthonormal, and $\lVert (A - \lambda) x_n \rVert \le \frac1n$.

*(b) implies (c)* by Bessel's inequality, as above.

*(c) implies (a).* Let $(x_n)$ be a singular Weyl sequence. By part 1, $\lambda \in \sigma(A)$. Suppose that $\lambda \in \sigma_d(A)$. By @prop:essp-characterization there is an $\varepsilon > 0$ such that $P = E((\lambda - \varepsilon, \lambda + \varepsilon))$ has finite rank. Let $e_1, \ldots, e_m$ be an orthonormal basis of $\operatorname{ran} P$. Then $P x_n = \sum_k \langle e_k, x_n \rangle e_k \to 0$, since $x_n \rightharpoonup 0$. On the other side, $|t - \lambda| \ge \varepsilon$ off $(\lambda - \varepsilon, \lambda + \varepsilon)$, so
$$ \lVert (A - \lambda) x_n \rVert^2 \ge \int_{|t - \lambda| \ge \varepsilon} (t - \lambda)^2 \, d\mu_{x_n}(t) \ge \varepsilon^2 \lVert (I - P) x_n \rVert^2 . $$
So $(I - P) x_n \to 0$ as well, and $1 = \lVert x_n \rVert \le \lVert P x_n \rVert + \lVert (I - P) x_n \rVert \to 0$, a contradiction. So $\lambda \in \sigma_{ess}(A)$.
:::

Part 1 says that the spectrum of a self-adjoint operator consists of approximate eigenvalues, as in @def:sptr-approximate for bounded operators. Part 2 is the form of the criterion used most: to put $\lambda$ into $\sigma_{ess}$, build test functions that are almost solutions and move away to infinity or oscillate faster.

::: example ex:essp-cutoff-waves (Waves cut off at larger scales)
Let $H_0 = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$ and $\lambda = k^2$ with $k \ge 0$. Fix a real $\varphi \in C_c^\infty(-1, 1)$ with $\lVert \varphi \rVert = 1$, and let
$$ u_n(x) = L_n^{-1/2} \varphi \Big( \frac{x - c_n}{L_n} \Big) e^{ikx} , \qquad L_n = 2^n , \quad c_n = 4^n . $$
Then $\lVert u_n \rVert = 1$, and $u_n$ vanishes outside $(4^n - 2^n, 4^n + 2^n)$. These open intervals are disjoint, since $4^{n+1} - 2^{n+1} \ge 4^n + 2^n$, so $(u_n)$ is orthonormal. With $g_n(x) = \varphi((x - c_n)/L_n)$,
$$ (H_0 - k^2) u_n = -L_n^{-1/2} (g_n'' + 2ik \, g_n') e^{ikx} , \qquad \lVert (H_0 - k^2) u_n \rVert \le \frac{2k \lVert \varphi' \rVert}{L_n} + \frac{\lVert \varphi'' \rVert}{L_n^2} \to 0 , $$
since $\lVert L_n^{-1/2} g_n' \rVert = L_n^{-1} \lVert \varphi' \rVert$ and $\lVert L_n^{-1/2} g_n'' \rVert = L_n^{-2} \lVert \varphi'' \rVert$. So $(u_n)$ is a Weyl sequence for $k^2$ (@fig:essp-weyl-sequence). So $[0, \infty) \subset \sigma_{ess}(H_0)$. Since $\langle u, H_0 u \rangle = \lVert u' \rVert^2 \ge 0$, also $\sigma(H_0) \subset [0, \infty)$, and this proves again that $\sigma_{ess}(H_0) = [0, \infty)$, without the Fourier transform.
:::

::: figure fig:essp-weyl-sequence {fig=n12-essp-weyl-sequence width=0.95}
(a) The real parts of $u_1$, $u_2$ and $u_3$ of @ex:essp-cutoff-waves for $k = 2$ and the bump $\varphi(x) = c \, e^{-1/(1 - x^2)}$: wider and lower bumps, farther and farther out. (b) The norm $\lVert (H_0 - k^2) u_n \rVert$ against $L_n = 2^n$ on logarithmic scales. It falls like $4 \lVert \varphi' \rVert / L_n$, the dashed line.
:::

::: check chk:essp-weyl-sequences
1. Why is the sequence $u_n$ with $c_n = 0$ for all $n$ not a Weyl sequence? Is it a singular Weyl sequence?
2. Let $A$ be bounded with an eigenvalue $\lambda$ of infinite multiplicity. Give a Weyl sequence for $\lambda$.
:::
