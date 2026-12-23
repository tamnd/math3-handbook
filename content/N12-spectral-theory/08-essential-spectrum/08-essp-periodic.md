---
title: Periodic operators
---

A periodic potential does not decay, and its spectrum is not $[0, \infty)$. Let $v$ be a real sequence of period $p \ge 1$, and let
$$ (H u)(n) = u(n + 1) + u(n - 1) + v(n) u(n) \qquad (u \in \ell^2(\mathbb{Z})) . $$ {#eq:essp-jacobi}
$H$ is bounded and self-adjoint. On $L^2_p = L^2([0, 2\pi], \frac{d\theta}{2\pi}; \mathbb{C}^p)$ let
$$ (U u)(\theta)_j = \sum_{m \in \mathbb{Z}} u(j + mp) e^{-im\theta} \qquad (j = 0, \ldots, p - 1) , $$
and let $H(\theta)$ be the Hermitian $p \times p$ matrix with $v(0), \ldots, v(p - 1)$ on the diagonal, the entries $1$ next to the diagonal, and $e^{-i\theta}$ added in the corner $(0, p - 1)$ and $e^{i\theta}$ in the corner $(p - 1, 0)$. For $p = 2$ the off-diagonal entries are $1 + e^{-i\theta}$ and $1 + e^{i\theta}$, and for $p = 1$, $H(\theta) = v(0) + 2 \cos \theta$. Let $E_1(\theta) \le \cdots \le E_p(\theta)$ be the eigenvalues of $H(\theta)$.

::: theorem thm:essp-floquet-bloch (Floquet-Bloch decomposition)
1. $U$ is unitary from $\ell^2(\mathbb{Z})$ onto $L^2_p$, and $U H U^{-1}$ is the multiplication by $H(\theta)$.
2. Each $E_k$ is continuous, and $\sigma(H) = \sigma_{ess}(H) = \bigcup_{k=1}^p B_k$ with the closed intervals $B_k = E_k([0, 2\pi])$.
:::

The map $U$ is the **Floquet-Bloch decomposition**, and the intervals $B_k$ are the **spectral bands** of $H$. Two bands can touch but not overlap, so the spectrum is a union of at most $p$ intervals; the open intervals between them are the gaps.

::: proof
*Part 1.* $\ell^2(\mathbb{Z})$ is the orthogonal sum of the spaces of sequences supported on the classes $j + p\mathbb{Z}$. On each class, $m \mapsto u(j + mp)$ goes to its Fourier series $\sum_m u(j + mp) e^{-im\theta}$, which is unitary from $\ell^2(\mathbb{Z})$ onto $L^2([0, 2\pi], \frac{d\theta}{2\pi})$ by @thm:ltwo-riesz-fischer. So $U$ is unitary. For $u$ of finite support and $0 \le j < p - 1$, the term $u(j + 1 + mp)$ of $(Hu)(j + mp)$ gives $(U u)_{j+1}$. For $j = p - 1$ it is $u(0 + (m + 1)p)$, and $\sum_m u((m + 1)p) e^{-im\theta} = e^{i\theta} (U u)_0$. In the same way $u(j - 1 + mp)$ gives $(U u)_{j-1}$ for $j > 0$ and $e^{-i\theta} (U u)_{p-1}$ for $j = 0$. So $U H u = H(\theta) U u$ on a dense set, and so everywhere, as both sides are bounded.

*Part 2.* By @cor:man-weyl, $|E_k(\theta) - E_k(\theta')| \le \lVert H(\theta) - H(\theta') \rVert \le 2 |e^{i\theta} - e^{i\theta'}|$, so $E_k$ is continuous and $B_k$ is a closed interval. Let $\lambda \notin \bigcup_k B_k$. The distance $d(\theta)$ from $\lambda$ to the eigenvalues of $H(\theta)$ is continuous and positive on $[0, 2\pi]$, so it has a minimum $\delta > 0$. Then $\lVert (H(\theta) - \lambda)^{-1} \rVert = 1/d(\theta) \le 1/\delta$, and the multiplication by $(H(\theta) - \lambda)^{-1}$ is a bounded inverse of $U (H - \lambda) U^{-1}$. So $\lambda \in \rho(H)$.

Now let $\lambda = E_k(\theta_0)$ with a unit eigenvector $w$ of $H(\theta_0)$. Let $I_n$ be the set of $\theta \in [0, 2\pi]$ with $|\theta - \theta_0 - 2\pi m| < \frac1n$ for some integer $m$, an arc of length $\frac2n$ of the circle, and let $f_n = \sqrt{\pi n} \, \chi_{I_n} w$, so $\lVert f_n \rVert = 1$. Since $H(\theta)$ is continuous and of period $2\pi$, the supremum below tends to $0$. For $g \in L^2_p$, $|\langle g, f_n \rangle| \le \lVert \chi_{I_n} g \rVert \to 0$, so $f_n \rightharpoonup 0$, and
$$ \lVert (H(\theta) - \lambda) f_n \rVert = \lVert \chi_{I_n} \sqrt{\pi n} \, (H(\theta) - H(\theta_0)) w \rVert \le \sup_{\theta \in I_n} \lVert H(\theta) - H(\theta_0) \rVert \to 0 . $$
So $U^{-1} f_n$ is a singular Weyl sequence for $H$ and $\lambda$, and $\lambda \in \sigma_{ess}(H)$ by @thm:essp-weyl-criterion.
:::

The bands can also be found from the solutions of $H u = E u$ on $\mathbb{Z}$, with no condition at infinity. Such a $u$ satisfies $(u(n + 1), u(n)) = M_n (u(n), u(n - 1))$ with the transfer matrix $M_n = \begin{pmatrix} E - v(n) & -1 \\ 1 & 0 \end{pmatrix}$, of determinant $1$. The discriminant is $\Delta(E) = \operatorname{tr} (M_{p-1} \cdots M_0)$, a real polynomial of degree $p$. In this section $\Delta(E)$ is always the discriminant, not the Laplacian. The monodromy $M_{p-1} \cdots M_0$ has determinant $1$, so its eigenvalues are $\rho$ and $1/\rho$ with $\rho + 1/\rho = \Delta(E)$. An eigenvector $w$ of $H(\theta)$ gives the solution $u(j + mp) = e^{im\theta} w_j$, with $u(n + p) = e^{i\theta} u(n)$, by the computation of part 1, and conversely. So $E \in \sigma(H(\theta))$ if and only if $e^{i\theta}$ is an eigenvalue of the monodromy, that is, $\Delta(E) = 2 \cos \theta$, and
$$ \sigma(H) = \{ E \in \mathbb{R} : |\Delta(E)| \le 2 \} . $$ {#eq:essp-discriminant}

::: example ex:essp-period-two (Period two)
Let $p = 2$ and $v = (a, -a)$ with $a \in \mathbb{R}$. The eigenvalues of $H(\theta)$ are $\pm (a^2 + |1 + e^{i\theta}|^2)^{1/2} = \pm (a^2 + 2 + 2\cos\theta)^{1/2}$. As $\theta$ runs through $[0, 2\pi]$, $2 + 2\cos\theta$ takes all values in $[0, 4]$, so
$$ \sigma(H) = \big[ -\sqrt{a^2 + 4}, -|a| \big] \cup \big[ |a|, \sqrt{a^2 + 4} \big] , $$
with the gap $(-|a|, |a|)$ (@fig:essp-bands). The discriminant agrees: $M_1 M_0$ has the trace $\Delta(E) = (E + a)(E - a) - 2 = E^2 - a^2 - 2$, and $|\Delta(E)| \le 2$ means $a^2 \le E^2 \le a^2 + 4$. For $a = 0$ the two bands meet at $0$ and give the free band $[-2, 2]$ (@exr:essp-free-band).
:::

::: figure fig:essp-bands {fig=n12-essp-bands width=0.95}
(a) The eigenvalues $\pm (a^2 + 2 + 2\cos\theta)^{1/2}$ of $H(\theta)$ for $a = 1$, against $\theta \in [0, 2\pi]$, and the two bands they sweep out on the vertical axis. (b) The bands of @ex:essp-period-two against $a \in [0, 3]$, shaded. The gap $(-|a|, |a|)$ opens linearly in $a$.
:::

For $-\frac{d^2}{dx^2} + V$ on $L^2(\mathbb{R})$ with $V$ of period $1$ and integrable on $[0, 1]$, the same holds with the monodromy of the differential equation over one period, as in Floquet's theory [@floquet1883]. Let $u_1$ and $u_2$ solve $-u'' + V u = E u$ with $u_1(0) = u_2'(0) = 1$ and $u_1'(0) = u_2(0) = 0$, and let $\Delta(E) = u_1(1) + u_2'(1)$. Then $\sigma = \{ E : |\Delta(E)| \le 2 \}$, a union of infinitely many bands that can be separated by gaps, and the spectrum is purely absolutely continuous [@reedsimon1978, Section XIII.16]. We state this without proof.

The **Kronig-Penney model** is the case of the point interactions $\alpha \sum_{n \in \mathbb{Z}} \delta(x - n)$. Its operator $H_\alpha$ belongs to the form $\lVert u' \rVert^2 + \alpha \sum_{n \in \mathbb{Z}} |u(n)|^2$ on $H^1(\mathbb{R})$. Since $|u(n)|^2 \le \varepsilon \int_n^{n+1} |u'|^2 + (1 + \frac1\varepsilon) \int_n^{n+1} |u|^2$ for every $\varepsilon > 0$, this form is closed and bounded below for every real $\alpha$, and @thm:qfrm-representation applies. As in @prop:krel-delta, $u$ is continuous and $u'(n+) - u'(n-) = \alpha u(n)$ at every integer $n$. For $E = k^2 > 0$, $u_1 = \cos kx$ and $u_2 = \frac{\sin kx}{k}$ on $(0, 1)$, and the jump at $1$ adds $\alpha u_2(1)$ to $u_2'(1)$. So $\Delta(E) = 2 \cos k + \frac{\alpha}{k} \sin k$, and the band condition $\Delta(E) = 2 \cos\theta$ reads
$$ \cos\theta = \cos k + \frac{\alpha}{2k} \sin k . $$ {#eq:essp-kronig-penney}
The bands are the sets of $k$ where the right side lies in $[-1, 1]$ (@fig:essp-kronig-penney). Near $k = m\pi$ the right side is close to $\pm 1$, so there is a gap above each $k = m\pi$ for $\alpha > 0$, and it shrinks as $k$ grows, since $\frac{\alpha}{2k} \to 0$.

::: figure fig:essp-kronig-penney {fig=n12-essp-kronig-penney width=0.95}
The function $\cos k + \frac{\alpha}{2k} \sin k$ for $\alpha = 5$ and $0 < k \le 4\pi$, with the strip $[-1, 1]$ shaded. The bands are the intervals of $k$ on the axis where the graph lies in the strip; each one ends at $k = m\pi$ on the right. The gaps above $\pi$, $2\pi$ and $3\pi$ narrow as $k$ grows.
:::

The almost Mathieu operator, with $v(n) = 2\lambda \cos(2\pi \omega n + \phi)$ and irrational $\omega$, is not periodic, and its spectrum can be a Cantor set. Volume N47 treats it.

::: check chk:essp-periodic
1. For $p = 1$ and $v(0) = c$, find $\sigma(H)$ from $H(\theta)$ and from $\Delta$.
2. In @ex:essp-period-two, find the $\theta$ at which the band edges $\pm |a|$ and $\pm \sqrt{a^2 + 4}$ are attained.
:::
