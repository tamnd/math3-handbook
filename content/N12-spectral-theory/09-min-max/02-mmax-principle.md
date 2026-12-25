---
title: The min-max principle
---

In this section $A$ is self-adjoint in $\mathcal{H}$ and bounded below by $m$, with the closed form $q$ on $Q(A)$. For $k \ge 1$ let
$$ \mu_k(A) = \inf_{L} \, \sup \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in L , \ u \ne 0 \Big\} , $$ {#eq:mmax-mu}
where $L$ runs through the subspaces of $Q(A)$ of dimension $k$, and $\mu_k(A) = \infty$ if there are none. Let $\Sigma = \inf \sigma_{ess}(A)$, with $\Sigma = \infty$ if $\sigma_{ess}(A) = \emptyset$.

By part 3 of @thm:qfrm-representation and @prop:spub-integral, $q(u) = \int (t - m) \, d\mu_u(t) + m \lVert u \rVert^2$, that is,
$$ q(u) = \int t \, d\mu_u(t) \qquad (u \in Q(A)) . $$ {#eq:mmax-form-measure}
Since $\mu_u(\Omega) = \lVert E(\Omega) u \rVert^2$, this gives two inequalities for $t \in \mathbb{R}$. If $u \in \operatorname{ran} E((-\infty, t])$, then $\mu_u$ is carried by $[m, t]$, so $\int s^2 \, d\mu_u(s) < \infty$, $u \in D(A)$ and $q(u) \le t \lVert u \rVert^2$. If $u \in Q(A)$ and $E((-\infty, t)) u = 0$, then $\mu_u$ is carried by $[t, \infty)$ and $q(u) \ge t \lVert u \rVert^2$.

Below $\Sigma$ there are only isolated eigenvalues of finite multiplicity, by @def:essp-essential. Only finitely many lie below any $t < \Sigma$, since a limit point in $[m, t]$ would lie in $\sigma_{ess}(A)$ by part 3 of @prop:essp-characterization. So we list them in increasing order, with multiplicity,
$$ \lambda_1 \le \lambda_2 \le \cdots < \Sigma , $$ {#eq:mmax-list}
a finite or an infinite list. For $t < \Sigma$, $E((-\infty, t])$ is the sum of the eigenprojections for the eigenvalues $\le t$ (part 2 of @prop:spub-spectrum-support), so its rank is the number of $j$ with $\lambda_j \le t$, and that of $E((-\infty, t))$ the number with $\lambda_j < t$.

::: theorem thm:mmax-min-max (The min-max principle)
Let $A$ be self-adjoint and bounded below, with the list @eq:mmax-list. For every $k \ge 1$:

1. if the list has at least $k$ entries, then $\mu_k(A) = \lambda_k$, and the infimum in @eq:mmax-mu is attained at the span of $k$ orthonormal eigenvectors for $\lambda_1, \ldots, \lambda_k$;
2. if the list has fewer than $k$ entries, then $\mu_k(A) = \Sigma$.

So $\mu_1(A) \le \mu_2(A) \le \cdots$, $\mu_1(A) = \inf \sigma(A)$, and $\mu_k(A) \to \Sigma$ as $k \to \infty$.
:::

::: proof
*Two bounds.* Let $t \in \mathbb{R}$. If $\operatorname{ran} E((-\infty, t])$ has dimension at least $k$, take a subspace $L$ of it of dimension $k$. Then $L \subset D(A) \subset Q(A)$ and $q(u) \le t \lVert u \rVert^2$ on $L$, so $\mu_k(A) \le t$. If $\operatorname{ran} E((-\infty, t))$ has dimension less than $k$, let $L \subset Q(A)$ have dimension $k$. The linear map $u \mapsto E((-\infty, t)) u$ from $L$ to this range has a nonzero kernel, so some $u \in L$, $u \ne 0$, has $E((-\infty, t)) u = 0$ and $q(u) \ge t \lVert u \rVert^2$. So the supremum over every such $L$ is at least $t$, and $\mu_k(A) \ge t$.

*Part 1.* Let $t = \lambda_k$. The rank of $E((-\infty, \lambda_k])$ is at least $k$, and the rank of $E((-\infty, \lambda_k))$ is at most $k - 1$, since only $\lambda_1, \ldots, \lambda_{k-1}$ can lie below $\lambda_k$. The two bounds give $\mu_k(A) = \lambda_k$. On the span $L$ of the eigenvectors, $q(u) = \sum_j \lambda_j |c_j|^2 \le \lambda_k \lVert u \rVert^2$ for $u = \sum_j c_j e_j$, so the supremum over $L$ is $\lambda_k$.

*Part 2.* Let the list have $K < k$ entries. For $t < \Sigma$ the rank of $E((-\infty, t))$ is at most $K$, so $\mu_k(A) \ge t$, and $\mu_k(A) \ge \Sigma$. If $\Sigma < \infty$, then $\Sigma \in \sigma_{ess}(A)$, which is closed. For $t > \Sigma$ and $\varepsilon = t - \Sigma$, the interval $(\Sigma - \varepsilon, \Sigma + \varepsilon)$ lies in $(-\infty, t]$, and $E((\Sigma - \varepsilon, \Sigma + \varepsilon))$ has infinite rank by part 2 of @prop:essp-characterization. So $\mu_k(A) \le t$, and $\mu_k(A) \le \Sigma$.

*The rest.* The $\lambda_k$ increase and stay below $\Sigma$, so the $\mu_k$ increase. If the list is empty, $\sigma(A) \subset [\Sigma, \infty)$ and $\mu_1 = \Sigma = \inf \sigma(A)$; otherwise $\mu_1 = \lambda_1 = \inf \sigma(A)$. If the list is finite, $\mu_k = \Sigma$ for large $k$. If it is infinite, only finitely many $\lambda_j$ lie below each $t < \Sigma$, as shown above. So $\lambda_k \ge t$ for large $k$, and $\lambda_k \to \Sigma$, also when $\Sigma = \infty$.
:::

This is the **min-max principle for semibounded operators**. In the compact case it is @thm:cst-min-max: for a compact self-adjoint $T$ apply it to $-T$, which has $\sigma_{ess}(-T) \subset \{0\}$, and the $\mu_k(-T)$ are the positive eigenvalues of $T$ with the sign changed, or $0$. In finite dimension it is @thm:man-courant-fischer. The formula @eq:mmax-mu does not mention eigenvectors: any $k$ linearly independent functions in $Q(A)$ bound $\mu_k(A)$ above, and $\mu_k(A) < \Sigma$ means that $A$ has at least $k$ eigenvalues below $\Sigma$ (@fig:mmax-principle).

::: figure fig:mmax-principle {fig=n12-mmax-principle width=0.95}
The min-max values of $A = -\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$. (a) The spectrum: the eigenvalues $-4$ and $-1$ and the essential spectrum $[0, \infty)$. (b) $\mu_k(A)$ against $k$: $\mu_1 = -4$ and $\mu_2 = -1$ are eigenvalues, and $\mu_k = \Sigma = 0$ for every $k \ge 3$.
:::

Smooth functions with compact support are easier trial functions than the whole form domain, and any form core will do.

::: proposition prop:mmax-core (Min-max on a form core)
Let $C$ be a form core of $q$. Then for every $k \ge 1$,
$$ \mu_k(A) = \inf_{L \subset C, \ \dim L = k} \, \sup \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in L , \ u \ne 0 \Big\} . $$
:::

::: proof
Call the right side $\mu_k^C$. Since $C \subset Q(A)$, $\mu_k^C \ge \mu_k(A)$. Conversely, let $L \subset Q(A)$ have dimension $k$, an orthonormal basis $u_1, \ldots, u_k$ and the supremum $s$ in @eq:mmax-mu. For $\delta > 0$ choose $v_j \in C$ with $\lVert v_j - u_j \rVert_q < \delta$ in the form norm of @def:qfrm-closed. For $c \in \mathbb{C}^k$ with $|c| = 1$ let $u = \sum_j c_j u_j$ and $v = \sum_j c_j v_j$. Then $\lVert u \rVert = 1$ and, by Cauchy-Schwarz, $\lVert v - u \rVert \le \lVert v - u \rVert_q \le \sqrt{k} \, \delta$. So for $\delta < k^{-1/2}$, $v \ne 0$ and the $v_j$ span a subspace $L'$ of $C$ of dimension $k$. With $M = \max_j \lVert u_j \rVert_q$, $\lVert u \rVert_q \le \sqrt k M$ and
$$ \big| \lVert v \rVert_q^2 - \lVert u \rVert_q^2 \big| \le \sqrt k \, \delta \big( 2\sqrt k M + \sqrt k \, \delta \big) , \qquad \big| \lVert v \rVert^2 - 1 \big| \le \sqrt k \, \delta \big( 2 + \sqrt k \, \delta \big) . $$
Since $q(w) = \lVert w \rVert_q^2 - (1 - m) \lVert w \rVert^2$, the quotient $q(v) / \lVert v \rVert^2$ tends to $q(u) \le s$ as $\delta \to 0$, uniformly in $c$. Let $\varepsilon > 0$. The supremum over $L'$ is at most $s + \varepsilon$ for small $\delta$, and $\mu_k^C \le s + \varepsilon$. Taking the infimum over $L$ and letting $\varepsilon \to 0$ gives $\mu_k^C \le \mu_k(A)$.
:::

By part 2 of @thm:qfrm-representation, $C = D(A)$ is a form core, and then $q(u) = \langle u, A u \rangle$. So trial functions can be taken in $D(A)$, as for hydrogen in @ex:mmax-gaussian. For $-\Delta_U$ the set $C_c^\infty(U)$ is a form core by @def:qfrm-dirichlet-laplacian. A dense subspace that is not a form core can give other numbers (@exr:mmax-core).

::: check chk:mmax-principle
1. Let $A$ be the multiplication by $x$ on $L^2(0, 1)$. Find $\Sigma$ and all $\mu_k(A)$, and show that the infimum in @eq:mmax-mu is never attained.
2. Let $A$ have compact resolvent. Show that $\mu_k(A) \to \infty$.
:::
