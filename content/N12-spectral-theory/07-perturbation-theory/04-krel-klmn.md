---
title: "Forms: the KLMN theorem and Hardy's inequality"
---

The potential $-c/|x|^2$ in $\mathbb{R}^3$ is not in $L^2 + L^\infty$ (@exr:krel-power), and the delta potential is not a function. Both are small compared with $-\Delta$ in the sense of forms. Let $A \ge 0$ be self-adjoint with the closed form $q$ and the form domain $Q(q) = D(A^{1/2})$ (@thm:qfrm-representation).

::: theorem thm:krel-klmn (The KLMN theorem)
Let $\beta$ be a symmetric sesquilinear form on $Q(q)$ with
$$ |\beta(u)| \le a \, q(u) + b \lVert u \rVert^2 \qquad (u \in Q(q)) $$ {#eq:krel-form-bound}
for some $a < 1$ and $b \ge 0$. Then $q + \beta$ on $Q(q)$ is closed and bounded below by $-b$. So there is exactly one self-adjoint operator $C \ge -b$ with $D(C) \subset Q(q)$ and $\langle u, C v \rangle = q(u, v) + \beta(u, v)$ for $u \in Q(q)$ and $v \in D(C)$. Every form core of $q$ is a form core of $q + \beta$.
:::

This is the **KLMN theorem**, after Kato, Lions, Lax, Milgram and Nelson. If $\beta(u, v) = \int V \bar u v$ for a real function $V$, we write the operator $C$ of @thm:krel-klmn as $A \dotplus V$, which extends the notation of @exr:qfrm-form-sum, and as $-\Delta + V$ when $A = -\Delta$.

::: proof
By @eq:krel-form-bound, $(q + \beta)(u) \ge (1 - a) q(u) - b \lVert u \rVert^2 \ge -b \lVert u \rVert^2$. Take the form norms $\lVert u \rVert_q^2 = q(u) + \lVert u \rVert^2$ of $q$ and $\lVert u \rVert_{q + \beta}^2 = (q + \beta)(u) + (1 + b) \lVert u \rVert^2$ of $q + \beta$. By @eq:krel-form-bound again,
$$ (1 - a) \lVert u \rVert_q^2 \le \lVert u \rVert_{q + \beta}^2 \le (1 + a + 2b) \lVert u \rVert_q^2 . $$
So the two norms are equivalent on $Q(q)$. $Q(q)$ is complete in the first, so in the second, and $q + \beta$ is closed. Equivalent norms have the same dense subspaces, which gives the form cores. @thm:qfrm-representation gives $C$.
:::

For $A = -\Delta$ on $H^2(\mathbb{R}^n)$, $A^{1/2}$ is the multiplier $2\pi |\xi|$ (@prop:spub-laplacian), so $Q(q) = H^1(\mathbb{R}^n)$ and $q(u) = \int 4\pi^2 |\xi|^2 |\hat u|^2 \, d\xi = \lVert \nabla u \rVert^2$. $H^2$ is a form core by part 2 of @thm:qfrm-representation, and so is $C_c^\infty(\mathbb{R}^n)$, which is dense in $H^2$ for the stronger norm of $H^2$ (@prop:ubd-laplacian-core).

## Hardy's inequality

::: theorem thm:krel-hardy (Hardy's inequality)
Let $n \ge 3$. For every $u \in H^1(\mathbb{R}^n)$,
$$ \int_{\mathbb{R}^n} \frac{|u(x)|^2}{|x|^2} \, dx \le \frac{4}{(n - 2)^2} \int_{\mathbb{R}^n} |\nabla u(x)|^2 \, dx , $$ {#eq:krel-hardy}
and no smaller constant holds for all $u \in H^1(\mathbb{R}^n)$.
:::

This is **Hardy's inequality for the Laplacian**. In $\mathbb{R}^3$ the constant is $4$.

::: proof
Let $u \in C_c^\infty(\mathbb{R}^n)$, $c = \frac{n - 2}{2}$ and $F(x) = x / |x|^2$, so that $|F|^2 = |x|^{-2}$ and $\operatorname{div} F = (n - 2) |x|^{-2}$ for $x \ne 0$. Since $2 \operatorname{Re}(\bar u \nabla u) = \nabla |u|^2$,
$$ 0 \le \int |\nabla u + c F u|^2 = \int |\nabla u|^2 + c^2 \int \frac{|u|^2}{|x|^2} + c \int F \cdot \nabla |u|^2 . $$
Integrate the last term by parts on $\{|x| > \varepsilon\}$. The boundary term is at most $\varepsilon^{-1} \sup |u|^2$ times the area $\omega \varepsilon^{n-1}$ of the sphere, which tends to $0$ as $\varepsilon \to 0$ since $n \ge 3$. So $c \int F \cdot \nabla |u|^2 = -c(n - 2) \int |u|^2 |x|^{-2} = -2c^2 \int |u|^2 |x|^{-2}$, and the inequality is $c^2 \int |u|^2 |x|^{-2} \le \int |\nabla u|^2$, which is @eq:krel-hardy. For $u \in H^1$ choose $u_k \in C_c^\infty$ with $u_k \to u$ in $H^1$ and, for a subsequence, almost everywhere (@prop:lsp-riesz-subsequence). Fatou's lemma gives @eq:krel-hardy for $u$.

*The constant.* For $0 < \varepsilon < 1$ let $u_\varepsilon(x) = \varphi(|x|)$ with $\varphi(r) = r^{\varepsilon - c} (1 - r)$ for $r < 1$ and $\varphi = 0$ for $r \ge 1$. Then $u_\varepsilon \in H^1(\mathbb{R}^n)$, and by polar coordinates,
$$ \begin{gathered} \int \frac{|u_\varepsilon|^2}{|x|^2} = \omega \int_0^1 r^{2\varepsilon - 1} (1 - r)^2 \, dr = \frac{\omega}{\varepsilon (2\varepsilon + 1)(2\varepsilon + 2)} , \\ \int |\nabla u_\varepsilon|^2 = \omega \int_0^1 r^{2\varepsilon - 1} \big( (\varepsilon - c) - (\varepsilon - c + 1) r \big)^2 \, dr . \end{gathered} $$
The second integral is $\omega (\varepsilon - c)^2 / 2\varepsilon$ plus a term that stays bounded as $\varepsilon \to 0$. So the ratio of the right integral to the left one tends to $c^2$ (@fig:krel-hardy), and no constant below $1/c^2$ works.
:::

::: figure fig:krel-hardy {fig=n12-krel-hardy width=0.95}
(a) The radial profiles $\varphi(r) = r^{\varepsilon - 1/2} (1 - r)$ of the family $u_\varepsilon$ in $\mathbb{R}^3$, for $\varepsilon = 0.4$, $0.2$ and $0.1$, scaled to the value $1$ at $r = 0.1$. (b) The ratio $\int |\nabla u_\varepsilon|^2 / \int |u_\varepsilon|^2 |x|^{-2}$ against $\varepsilon$. It equals $(\varepsilon + \frac12)^2$ and decreases to $c^2 = \frac14$, the inverse of the best constant $4$, as $\varepsilon \to 0$.
:::

::: example ex:krel-inverse-square (The potential $-c/|x|^2$ in $\mathbb{R}^3$)
Let $\beta(u) = -c \int |u|^2 |x|^{-2}$ on $H^1(\mathbb{R}^3)$ with $c > 0$. By @eq:krel-hardy, $|\beta(u)| \le 4c \lVert \nabla u \rVert^2$.

For $c < \frac14$, @eq:krel-form-bound holds with $a = 4c < 1$ and $b = 0$. By the KLMN theorem $-\Delta \dotplus (-c/|x|^2)$ is self-adjoint and $\ge 0$, and $C_c^\infty(\mathbb{R}^3)$ is a form core.

For $c > \frac14$, the best constant gives $u \in H^1$ with $\lVert \nabla u \rVert^2 < c \int |u|^2 |x|^{-2}$, so $(q + \beta)(u) < 0$. For $u_\lambda(x) = u(\lambda x)$, both integrals scale by $\lambda^{2 - 3}$ and $\lVert u_\lambda \rVert^2$ by $\lambda^{-3}$, so $(q + \beta)(u_\lambda) / \lVert u_\lambda \rVert^2 = \lambda^2 (q + \beta)(u) / \lVert u \rVert^2 \to -\infty$ as $\lambda \to \infty$. The form is not bounded below, so no self-adjoint operator bounded below has it as its form, and $c = \frac14$ is a threshold. @exr:krel-half-line meets it on the half line.
:::

## The delta potential

In one dimension $|u(0)|^2$ is form-bounded with respect to $-\frac{d^2}{dx^2}$ with relative bound $0$. Indeed, for $u \in H^1(\mathbb{R})$, $|u(0)|^2 = -\int_0^\infty (|u|^2)' \, dx \le 2 \int_0^\infty |u| |u'|$, and the same holds on $(-\infty, 0)$. The mean of the two gives $|u(0)|^2 \le \lVert u \rVert \lVert u' \rVert \le \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2$ for every $\varepsilon > 0$.

::: proposition prop:krel-delta (The point interaction)
Let $\alpha \in \mathbb{R}$. The form $q_\alpha(u) = \lVert u' \rVert^2 + \alpha |u(0)|^2$ on $H^1(\mathbb{R})$ is closed and bounded below. Its operator $H_\alpha$ has the domain of the $u \in H^1(\mathbb{R})$ whose restrictions to $(-\infty, 0)$ and $(0, \infty)$ are in $H^2$ and satisfy $u'(0+) - u'(0-) = \alpha u(0)$, and $H_\alpha u = -u''$ off $0$.
:::

$H_\alpha$ is the **point interaction** $-\frac{d^2}{dx^2} + \alpha \delta$, also called the **delta potential**. The proof is @exr:krel-delta. The jump condition comes from integrating $-u'' + \alpha \delta u = E u$ across $0$.

::: example ex:krel-delta-bound-state (The bound state of the delta potential)
Let $\alpha < 0$ and $\psi(x) = e^{\alpha |x| / 2} \in H^1(\mathbb{R})$. Its one-sided derivatives at $0$ are $\pm \frac\alpha2$, so $\psi'(0+) - \psi'(0-) = \alpha = \alpha \psi(0)$, and $\psi \in D(H_\alpha)$. Off $0$, $-\psi'' = -\frac{\alpha^2}{4} \psi$. So $-\frac{\alpha^2}{4}$ is an eigenvalue of $H_\alpha$. For $\alpha \ge 0$ the form is $\ge 0$, so there are no negative eigenvalues.
:::

::: check chk:krel-klmn
1. Show that the inequality $|u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2$ and the KLMN theorem give $H_\alpha \ge -\frac{\alpha^2}{4}$ for $\alpha < 0$, by the choice of $\varepsilon$.
2. In $\mathbb{R}^5$, for which $c$ does the KLMN theorem with Hardy's inequality define $-\Delta \dotplus (-c/|x|^2)$?
:::
