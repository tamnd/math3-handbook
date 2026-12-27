---
title: The Birman-Schwinger principle
---

How many bound states does $-\Delta + V$ have in $\mathbb{R}^3$? Trial functions give lower bounds. Here we find an upper bound.

Let $V \le 0$ be in $L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$, let $W = |V|^{1/2}$, and let $H = -\Delta + V$ on $H^2(\mathbb{R}^3)$. By @thm:essp-schrodinger, $H$ is self-adjoint and its negative spectrum consists of eigenvalues of finite multiplicity. Its form is $q(u) = \lVert \nabla u \rVert^2 - \lVert W u \rVert^2$ on $H^1(\mathbb{R}^3)$. For $E > 0$, $R_E = (-\Delta + E)^{-1}$ is the convolution with $e^{-\sqrt E |x|} / (4\pi |x|)$ (@prop:tdis-helmholtz). The Birman-Schwinger operator is
$$ K_E = W R_E W , \qquad k_E(x, y) = W(x) \, \frac{e^{-\sqrt E |x - y|}}{4\pi |x - y|} \, W(y) . $$ {#eq:trid-bs-kernel}
Let $\lVert V \rVert_R^2 = \int\!\!\int |V(x)| |V(y)| \, |x - y|^{-2} \, dx \, dy$. It is finite: the part with $|x - y| \ge 1$ is at most $\lVert V \rVert_1^2$, and the part with $|x - y| < 1$ at most $4\pi \lVert V \rVert_\infty \lVert V \rVert_1$. So $k_E \in L^2$, and as in the proof of @prop:trid-kss-two, $K_E \ge 0$ is a Hilbert-Schmidt operator with
$$ \lVert K_E \rVert_{\mathcal{S}_2}^2 = \frac{1}{16\pi^2} \int\!\!\int \frac{|V(x)| |V(y)|}{|x - y|^2} \, e^{-2\sqrt E |x - y|} \, dx \, dy \le \frac{\lVert V \rVert_R^2}{16\pi^2} . $$ {#eq:trid-bs-hs}

::: theorem thm:trid-birman-schwinger (The Birman-Schwinger principle)
Let $V$ be as above and $E > 0$.

1. $-E$ is an eigenvalue of $H$ of multiplicity $m$ if and only if $1$ is an eigenvalue of $K_E$ of multiplicity $m$.
2. The number $N(-E, H)$ of eigenvalues of $H$ below $-E$ equals the number of eigenvalues of $K_E$ above $1$, both counted with multiplicity.
:::

::: proof
*Part 1.* If $Hu = -Eu$ with $u \in H^2$, then $(-\Delta + E) u = W^2 u$, so $u = R_E W \varphi$ with $\varphi = W u$, and $K_E \varphi = W u = \varphi$. Conversely, if $K_E \varphi = \varphi$, let $u = R_E W \varphi \in H^2$. Then $W u = \varphi$, so $(-\Delta + E) u = W \varphi = W^2 u$ and $Hu = -Eu$. The maps $u \mapsto Wu$ and $\varphi \mapsto R_E W \varphi$ are inverse bijections between the two eigenspaces.

*Part 2.* Let $X = W R_E^{1/2}$, a bounded operator with $X X^* = K_E$. Since $\lVert X^* \varphi \rVert^2 = \langle \varphi, K_E \varphi \rangle$, $X^*$ is compact with $K_E$, and so are $X$ and $X^* X$. For $\mu \ne 0$, $X$ maps the eigenspace of $X^* X$ for $\mu$ injectively into that of $X X^*$, and $X^*$ maps back, so $X^* X$ and $K_E$ have the same eigenvalues above $1$. Now $R_E^{1/2}$ maps $L^2$ onto $H^1$, and for $u = R_E^{1/2} w$ Plancherel's theorem gives $\lVert \nabla u \rVert^2 + E \lVert u \rVert^2 = \lVert w \rVert^2$. So $q(u) + E \lVert u \rVert^2 = \lVert w \rVert^2 - \langle w, X^* X w \rangle$. By @lem:mmax-glazman, $N(-E, H)$ is the largest dimension of a subspace of $H^1$ on which the left side is negative. So it is the largest dimension of a subspace of $L^2$ on which $\langle w, X^* X w \rangle > \lVert w \rVert^2$, which is the number of eigenvalues of $X^* X$ above $1$, by the same lemma for $-X^* X$.
:::

This is the **Birman-Schwinger principle** [@birman1961; @schwinger1961]. The eigenvalues of $K_E$ decrease in $E$, and each crossing of $1$ at $E$ gives the eigenvalue $-E$ of $H$ (@fig:trid-birman-schwinger).

::: figure fig:trid-birman-schwinger {fig=n12-trid-birman-schwinger width=0.95}
The well $V = -12 \cdot \mathbf{1}_{|x| < 1}$ in $\mathbb{R}^3$. (a) The two largest radial eigenvalues of $K_E$ (solid) and the largest for the angular momentum $1$ (dashed, multiplicity $3$) against $E$. (b) The same against $\log_{10} E$. The crossings of $1$ are at $E = 6.32$ and $E = 1.12$, so $H$ has four negative eigenvalues with multiplicity, against the bound $36$ of @ex:trid-square-well.
:::

::: corollary cor:trid-bs-bound (The Birman-Schwinger bound)
The number of negative eigenvalues of $H$ satisfies
$$ N(0, H) \le \frac{1}{16\pi^2} \int\!\!\int \frac{|V(x)| |V(y)|}{|x - y|^2} \, dx \, dy . $$ {#eq:trid-bs-bound}
:::

::: proof
An operator $K_E \ge 0$ has at most $\sum_k \mu_k(K_E)^2 = \lVert K_E \rVert_{\mathcal{S}_2}^2$ eigenvalues above $1$. By the theorem and @eq:trid-bs-hs, $N(-E, H)$ is at most the right side for every $E > 0$. As $E \downarrow 0$, $N(-E, H)$ increases to $N(0, H)$.
:::

Both hold for every $V \le 0$ with $\lVert V \rVert_R < \infty$, the Rollnik class, which contains $L^{3/2}(\mathbb{R}^3)$, with $H$ as a form sum [@reedsimon1978, Section XIII.3]. The bound passes to this class by truncation. Let $V_k = \max(V, -k) \mathbf{1}_{|x| < k}$ and $H_k = -\Delta + V_k$, with the form $q_k \ge q$ on $H^1(\mathbb{R}^3)$. Let $L$ be a subspace of finite dimension with $q < 0$ on $L \setminus \{0\}$. By monotone convergence, $q_k \to q$ on $L$, uniformly on its unit sphere since $\dim L < \infty$, so $q_k < 0$ on the unit sphere of $L$ for large $k$. By @lem:mmax-glazman, $N(0, H) \le \sup_k N(0, H_k) \le \lVert V \rVert_R^2 / (16\pi^2)$, since $|V_k| \le |V|$. Monotonicity in $V$ does not give this, because $V_k \ge V$.

::: example ex:trid-square-well (The square well)
Let $V = -g \mathbf{1}_{B_a}$ with $g > 0$ and the ball $B_a$ of radius $a$. Two balls of radius $a$ with centres at the distance $r \le 2a$ meet in a set of volume $\pi (4a + r)(2a - r)^2 / 12$. In polar coordinates in $z = x - y$, $\int_{B_a}\!\int_{B_a} |x - y|^{-2} \, dx \, dy = \int_0^{2a} \frac{\pi (4a + r)(2a - r)^2}{12} \, 4\pi \, dr = 4\pi^2 a^4$. So $N(0, H) \le g^2 a^4 / 4$, and $H$ has no bound state for $g a^2 < 2$; the first one appears at $g a^2 = \pi^2 / 4$ (@exr:trid-bs-ball). For large $g$ the bound grows like $g^2$, and the true number like $g^{3/2}$.
:::

::: theorem thm:trid-clr (The Cwikel-Lieb-Rozenblum bound)
There is a constant $C$ such that $N(0, -\Delta + V) \le C \int_{\mathbb{R}^3} |V|^{3/2} \, dx$ for every $V \le 0$ in $L^{3/2}(\mathbb{R}^3)$.
:::

This bound has the right power. Cwikel, Lieb and Rozenblum found three proofs in the 1970s [@cwikel1977; @lieb1976; @rozenblum1972]. Lieb's proof replaces $\lVert K_E \rVert_{\mathcal{S}_2}^2$ by $\operatorname{tr} F(K_E)$ for a suitable $F$ [@franklaptevweidl2022, Chapter 4].

::: check chk:trid-birman-schwinger
1. Why does @eq:trid-bs-bound not change under $V(x) \mapsto \lambda^2 V(\lambda x)$ with $\lambda > 0$? Does the number of bound states change?
2. Show that $H$ has no bound state if $\lVert V \rVert_R < 4\pi$.
:::
