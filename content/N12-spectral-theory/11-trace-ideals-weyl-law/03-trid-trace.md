---
title: The trace
---

N7 defined the trace of a positive trace class operator as the sum of its eigenvalues. For every $A \in \mathcal{S}_1$ it is a sum of diagonal entries.

::: proposition prop:trid-trace (The trace)
Let $A \in \mathcal{S}_1$ and let $(u_k)$ be an orthonormal basis of $\mathcal{H}$. Then $\sum_k \langle u_k, A u_k \rangle$ converges absolutely, and its value $\operatorname{tr} A$ does not depend on the basis. The trace is linear, $|\operatorname{tr} A| \le \lVert A \rVert_{\mathcal{S}_1}$, and $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for every bounded $B$.
:::

::: proof
Let $Ax = \sum_n s_n \langle a_n, x \rangle b_n$ with $\sum_n s_n < \infty$ and $\lVert a_n \rVert, \lVert b_n \rVert \le 1$. Then $\sum_k \sum_n s_n |\langle a_n, u_k \rangle| \, |\langle u_k, b_n \rangle| \le \sum_n s_n < \infty$ by the Cauchy-Schwarz inequality in $k$ and Parseval's identity (@thm:hilb-parseval). So the double sum may be summed in either order, and
$$ \sum_k \langle u_k, A u_k \rangle = \sum_n s_n \sum_k \langle a_n, u_k \rangle \langle u_k, b_n \rangle = \sum_n s_n \langle a_n, b_n \rangle , $$ {#eq:trid-trace-pairs}
which does not depend on $(u_k)$. The Schmidt expansion $Ax = \sum_n s_n \langle e_n, x \rangle \tilde e_n$ has this form, so $|\operatorname{tr} A| \le \sum_n s_n$. Linearity is clear. Also $BAx = \sum_n s_n \langle e_n, x \rangle B \tilde e_n$ and $ABx = \sum_n s_n \langle B^* e_n, x \rangle \tilde e_n$. After division by $\lVert B \rVert$ both have the form above, and @eq:trid-trace-pairs gives $\sum_n s_n \langle e_n, B \tilde e_n \rangle$ for both traces.
:::

For positive $A$ an eigenbasis gives the trace of N7, and for $T \in \mathcal{S}_2$, $\operatorname{tr} T^* T = \sum_k \lVert T u_k \rVert^2 = \lVert T \rVert_{\mathcal{S}_2}^2$.

::: proposition prop:trid-trace-holder (Hölder's inequality for the trace)
Let $1 < p < \infty$ and $\frac1p + \frac1q = 1$. If $A \in \mathcal{S}_p$ and $B \in \mathcal{S}_q$, then $|\operatorname{tr}(AB)| \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$. The same holds for $A \in \mathcal{S}_1$ and bounded $B$, with $\lVert B \rVert$ in place of $\lVert B \rVert_{\mathcal{S}_q}$.
:::

This follows from @thm:trid-holder with $r = 1$, @thm:trid-ideal and $|\operatorname{tr}(AB)| \le \lVert AB \rVert_{\mathcal{S}_1}$. @exr:trid-trace-holder avoids Horn's inequality.

::: theorem thm:trid-duality (Duality)
For $B$ let $\ell_B(A) = \operatorname{tr}(AB)$.

1. Let $1 < p < \infty$ and $\frac1p + \frac1q = 1$. Then $B \mapsto \ell_B$ is an isometric isomorphism of $\mathcal{S}_q$ onto the dual of $\mathcal{S}_p$.
2. $B \mapsto \ell_B$ is an isometric isomorphism of $B(\mathcal{H})$ onto the dual of $\mathcal{S}_1$.
3. $B \mapsto \ell_B$ is an isometric isomorphism of $\mathcal{S}_1$ onto the dual of $\mathcal{S}_\infty$.
:::

::: proof
For $x, y \in \mathcal{H}$ let $\theta_{x, y} z = \langle x, z \rangle y$, of rank one with the singular value $\lVert x \rVert \lVert y \rVert$. Then $\operatorname{tr}(\theta_{x, y} B) = \langle x, B y \rangle$ by @eq:trid-trace-pairs. Write $X$ for $\mathcal{S}_p$, $\mathcal{S}_1$ or $\mathcal{S}_\infty$, and $Y$ for $\mathcal{S}_q$, $B(\mathcal{H})$ or $\mathcal{S}_1$.

*Step 1, $\lVert \ell_B \rVert \le \lVert B \rVert_Y$.* This is @prop:trid-trace-holder in parts 1 and 2. In part 3, $|\operatorname{tr}(AB)| = |\operatorname{tr}(BA)| \le \lVert B \rVert_{\mathcal{S}_1} \lVert A \rVert$ by the same proposition.

*Step 2, every functional is some $\ell_B$.* Let $\ell \in X^*$, and let $\beta(x, y) = \ell(\theta_{x, y})$. Then $|\beta(x, y)| \le \lVert \ell \rVert \lVert x \rVert \lVert y \rVert$, and $\beta$ is linear in $y$ and conjugate linear in $x$. For fixed $y$, @thm:hilb-riesz-frechet gives a vector $By$ with $\beta(x, y) = \langle x, B y \rangle$, and $B$ is linear and bounded. So $\ell(A) = \operatorname{tr}(AB)$ for every $A$ of finite rank.

*Step 3, $\lVert B \rVert_Y \le \lVert \ell \rVert$.* Let $(x_n)$ and $(y_n)$, $n \le N$, be orthonormal, and $A = \sum_{n \le N} c_n \theta_{y_n, x_n}$, with the singular values $|c_n|$. Then $\ell(A) = \sum_n c_n \langle y_n, B x_n \rangle$, so
$$ \Big| \sum_{n \le N} c_n \langle y_n, B x_n \rangle \Big| \le \lVert \ell \rVert \, \lVert c \rVert_{X} , $$ {#eq:trid-duality-test}
with the $\ell^p$, $\ell^1$ or $\ell^\infty$ norm of $c$. In part 2, $N = 1$ gives $\lVert B \rVert \le \lVert \ell \rVert$. In parts 1 and 3, suppose first that $B$ is not compact. Then $B^* B$ is not compact, and for some $\varepsilon > 0$ its spectral subspace for $[\varepsilon^2, \infty)$ has infinite dimension. Inside it choose unit vectors $x_n$, each orthogonal to the earlier $x_m$ and $B^* B x_m$, and put $y_n = Bx_n / \lVert Bx_n \rVert$. Then $(y_n)$ is orthonormal and $\langle y_n, B x_n \rangle = \lVert B x_n \rVert \ge \varepsilon$, and @eq:trid-duality-test with $c_n = 1$ fails for large $N$. So $B$ is compact. With its Schmidt pairs, $x_n = e_n$ and $y_n = \tilde e_n$, @eq:trid-duality-test reads $\sum_{n \le N} c_n s_n(B) \le \lVert \ell \rVert \lVert c \rVert_X$. The choice $c_n = s_n^{q - 1}$ in part 1, and $c_n = 1$ in part 3, gives $(\sum_{n \le N} s_n^q)^{1/q} \le \lVert \ell \rVert$ and $\sum_{n \le N} s_n \le \lVert \ell \rVert$. So $B \in Y$ with $\lVert B \rVert_Y \le \lVert \ell \rVert$, and $\ell_B$ is defined and continuous on $X$ by Step 1. The operators of finite rank are dense in $X$: the Schmidt expansion cut after $N$ terms differs from $A$ by an operator with the singular values $s_{N+1}, s_{N+2}, \ldots$. The continuous functionals $\ell$ and $\ell_B$ agree on them, so $\ell = \ell_B$.
:::

On diagonal operators the duality is $(\ell^p)^* = \ell^q$.

::: theorem thm:trid-lidskii (Lidskii's theorem)
Let $A \in \mathcal{S}_1$, and let $\lambda_n$ be its nonzero eigenvalues, each listed as often as its algebraic multiplicity. Then $\sum_n |\lambda_n| < \infty$ and $\operatorname{tr} A = \sum_n \lambda_n$.
:::

*Proof for normal $A$.* The operators $A_1 = \frac12 (A + A^*)$ and $A_2 = \frac{1}{2i} (A - A^*)$ are compact and self-adjoint, and $A_1 A_2 = A_2 A_1$ since $A^* A = A A^*$. By @thm:cst-spectral, $\mathcal{H}$ is the orthogonal sum of $\ker A_1$ and the eigenspaces of $A_1$ for $\mu \ne 0$, each of finite dimension. Since $A_2$ commutes with $A_1$, $A_2$ maps each of these spaces into itself. On an eigenspace of finite dimension, $A_2$ is a Hermitian matrix with an orthonormal eigenbasis. On $\ker A_1$, @thm:cst-spectral applies to the restriction of $A_2$, together with an orthonormal basis of its kernel. Together these give an orthonormal basis $(e_n)$ with $A e_n = \lambda_n e_n$ and $A^* e_n = \overline{\lambda_n} e_n$. In this basis $A$ is diagonal, so the algebraic and geometric multiplicities agree. Then $A^* A e_n = |\lambda_n|^2 e_n$, so $|A| e_n = |\lambda_n| e_n$, and the numbers $|\lambda_n| \ne 0$ in decreasing order are the $s_n(A)$. Thus $\sum_n |\lambda_n| = \lVert A \rVert_{\mathcal{S}_1} < \infty$, and the trace in the basis $(e_n)$ is $\sum_n \langle e_n, A e_n \rangle = \sum_n \lambda_n$. Self-adjoint $A$ is the case $A_2 = 0$. For general $A$ there is no basis of eigenvectors, and Lidskii's proof uses the determinant $\det(I + zA)$ as an entire function [@simon2005, Chapter 3].

::: example ex:trid-mercer (The trace of an integral operator)
Let $k$ be a Mercer kernel on $[0, 1]^2$. By @thm:cst-mercer, $T_k \in \mathcal{S}_1$ with $\operatorname{tr} T_k = \int_0^1 k(x, x) \, dx$, the trace in an eigenbasis. For $k(x, y) = \min(x, y)$ the operator is $J J^*$, since $J J^* g(x) = \int_0^x \int_s^1 g(y) \, dy \, ds = \int_0^1 \min(x, y) g(y) \, dy$. Its trace $\int_0^1 x \, dx = \frac12$ is $\lVert J^* \rVert_{HS}^2 = \lVert J \rVert_{HS}^2$, as in @ex:trid-volterra.
:::

::: check chk:trid-trace
1. Let $A$ have the matrix $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ in a basis of $\mathbb{C}^2$. Compare $\operatorname{tr} A$ with $\lVert A \rVert_{\mathcal{S}_1}$.
2. Find $\operatorname{tr} T_k$ for the kernel $k(x, y) = e^{x + y}$ on $[0, 1]^2$.
:::
