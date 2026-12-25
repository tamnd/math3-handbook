---
title: The Fredholm alternative
---

## An equation with a condition on the data

Without a shift the Dirichlet problem can fail. It fails in an orderly way.

::: example ex:ewk-resonance (Resonance)
Let $U = (0, 1)$ and $Lu = -u'' - \pi^2 u$. The function $s(x) = \sin \pi x$ solves $Ls = 0$ with $s(0) = s(1) = 0$. So solutions are not unique. Let $u \in H_0^1(0, 1)$ solve $Lu = f$ with $f \in L^2(0, 1)$. Test this equation with $s$, and the equation $Ls = 0$ with $u$:
$$ \int_0^1 f s \, dx = \int_0^1 (u' s' - \pi^2 u s) \, dx = 0 . $$
So $f$ must be orthogonal to $s$. For $f = 1$ there is no solution, because $\int_0^1 \sin \pi x \, dx = \frac2\pi$. For $f = x - \frac12$ the integral is $0$, and there are solutions:
$$ u(x) = \frac{1}{\pi^2} \Big( \frac12 - x - \frac12 \cos \pi x \Big) + t \sin \pi x , \qquad t \in \mathbb{R} . $$
:::

The general case is the same, with the *adjoint form* $a^*(v, u) = a(u, v)$. For smooth coefficients it belongs to the operator $L^* v = -\operatorname{div}(A^T \nabla v) - \operatorname{div}(b v) + c v$. Let
$$ \begin{gathered} N = \{ u \in H_0^1(U) : a(u, v) = 0 \text{ for all } v \in H_0^1(U) \} , \\ N^* = \{ v \in H_0^1(U) : a(u, v) = 0 \text{ for all } u \in H_0^1(U) \} . \end{gathered} $$
$N$ is the set of the solutions of $Lu = 0$, and $N^*$ is the set of the solutions of $L^* v = 0$.

::: theorem thm:ewk-fredholm (Fredholm alternative for elliptic operators)
Let $U$ be bounded and $L$ uniformly elliptic with bounded coefficients.

1. Either $Lu = \ell$ has exactly one weak solution $u \in H_0^1(U)$ for each $\ell \in H^{-1}(U)$, or $N \ne \{0\}$.
2. $\dim N = \dim N^* < \infty$.
3. The equation $Lu = \ell$ has a weak solution $u \in H_0^1(U)$ if and only if $\ell(v) = 0$ for all $v \in N^*$.
4. If $N = \{0\}$, there is a constant $C$ with $\lVert u \rVert_{H^1(U)} \le C \lVert Lu \rVert_{H^{-1}(U)}$ for all $u \in H_0^1(U)$. It depends only on $U$ and on the coefficients of $L$.
:::

::: proof
The plan: invert $L + \mu$ with a large $\mu$, and see the term $\mu u$ as a compact perturbation.

*The compact operator.* Fix $\mu = \beta + \frac{a_0}{2} > 0$. By @thm:ewk-existence there is a bounded solution operator $G \colon H^{-1}(U) \to H_0^1(U)$ of $L + \mu$. Let $K g = \mu G g$ for $g \in L^2(U)$. This is a bounded map from $L^2(U)$ to $H_0^1(U)$. By @thm:esm-rellich-kondrachov the inclusion of $H_0^1(U)$ in $L^2(U)$ is compact, so $K$ is a compact operator on $L^2(U)$.

*The equation in $L^2$.* A function $u \in H_0^1(U)$ solves $Lu = \ell$ if and only if $(L + \mu) u = \ell + \mu u$, that is
$$ u - K u = G \ell . $$ {#eq:ewk-integral-equation}
Conversely, if $u \in L^2(U)$ satisfies @eq:ewk-integral-equation, then $u \in H_0^1(U)$, because $G$ has its values there. So $N = \ker(1 - K)$. By @thm:fred-alternative $1 - K$ is onto if and only if it is injective, and then its inverse is bounded. This is claim 1: if $N = \{0\}$, solve @eq:ewk-integral-equation. If $N \ne \{0\}$, there is no uniqueness.

*The estimate.* If $N = \{0\}$, then $\lVert u \rVert \le C \lVert G\ell \rVert \le C' \lVert \ell \rVert_{H^{-1}(U)}$. From $u = G(\ell + \mu u)$ we get the bound in $H^1(U)$. This is claim 4.

*The adjoint operator.* The adjoint form plus $\mu \int_U uv \, dx$ is bounded and coercive with the same constants, so it has a solution operator $G^*$. For $f, g \in L^2(U)$ let $u = Gf$ and $v = G^* g$. Then
$$ \int_U (Gf) \, g \, dx = a(u, v) + \mu \int_U uv \, dx = \int_U f \, (G^* g) \, dx . $$
So $K^* = \mu G^*$ is the adjoint of $K$ in $L^2(U)$, and $N^* = \ker(1 - K^*)$ as before. For real scalars the Riesz-Fréchet theorem identifies the transpose $K'$ with $K^*$. By part 2 of @thm:fred-alternative the two dimensions are finite and equal. This is claim 2.

*Solvability.* By @prop:fred-solvability equation @eq:ewk-integral-equation has a solution if and only if $\int_U (G \ell) \, v \, dx = 0$ for all $v \in N^*$. For such $v$ we have $v = \mu G^* v$. With $w = G\ell$
$$ \int_U w v \, dx = a(w, G^* v) + \mu \int_U w \, G^* v \, dx = \ell(G^* v) = \frac1\mu \ell(v) . $$
So the condition is $\ell(v) = 0$ for all $v \in N^*$.
:::

In words: *uniqueness implies existence*. To prove that a problem has a solution for all data it is enough to show that $Lu = 0$ has only the solution $0$. The maximum principle of Chapter 5 will do this for $c \ge 0$ and any bounded $b$.

In part 3 the condition is necessary for any linear equation, because $\ell(v) = a(u, v) = 0$. The theorem says that nothing else can go wrong.

## Which numbers are exceptions

::: corollary cor:ewk-spectrum (The exceptional numbers)
Let $U$ and $L$ be as in @thm:ewk-fredholm. Let $\Sigma$ be the set of all $\mu \in \mathbb{R}$ for which $Lu = \mu u$ has a solution $u \ne 0$ in $H_0^1(U)$. Then $\Sigma \subset (-\beta, \infty)$, and each bounded interval contains only finitely many points of $\Sigma$. For $\mu \notin \Sigma$ the equation $Lu - \mu u = \ell$ has exactly one weak solution $u \in H_0^1(U)$ for each $\ell \in H^{-1}(U)$.
:::

::: proof
Let $\mu \le -\beta$ and $Lu = \mu u$ with $u \in H_0^1(U)$. By @eq:ewk-energy $0 = a(u, u) - \mu \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2$, so $u = 0$ by @eq:ewk-poincare. Hence $\Sigma \subset (-\beta, \infty)$.

Let $\mu_0 = \beta + \frac{a_0}{2}$, and let $G$ be the solution operator of $L + \mu_0$. Then $Lu = \mu u$ means $u = (\mu + \mu_0) G u$. So for $\mu \in \Sigma$ the number $\frac{1}{\mu + \mu_0}$ is an eigenvalue of the compact operator $G$ on $L^2(U)$, or on its complex version. By @thm:fred-spectrum only finitely many eigenvalues have $\frac{1}{\mu + \mu_0} \ge \varepsilon$. The last claim is @thm:ewk-fredholm for $L - \mu$.
:::

For $L = -\Delta$ the set $\Sigma$ is the set of the eigenvalues $\lambda_k$ of N9 (@thm:psv-eigenfunctions). @fig:ewk-fredholm shows how the solution grows when $\mu$ comes near an exceptional number. Chapter 8 studies $\Sigma$ for general $L$.

::: figure fig:ewk-fredholm {fig=n11-ewk-fredholm width=0.95}
The norm $\lVert u \rVert$ in $L^2(0, 1)$ of the solution of $-u'' - \mu u = f$, $u(0) = u(1) = 0$, against $\frac{\mu}{\pi^2}$, on a logarithmic scale. (a) For $f = x$ there is a pole at each eigenvalue $\pi^2 k^2$. (b) For $f = 1$ there is none at $\mu = 4\pi^2$, because $\int_0^1 \sin 2\pi x \, dx = 0$.
:::

::: check chk:ewk-fredholm
1. For which $m \ge 1$ has $-u'' - 4\pi^2 u = \sin m \pi x$ a solution in $H_0^1(0, 1)$?
2. Let $U$ be bounded and $N = \{0\}$. Is $N^* = \{0\}$?
3. Where does the proof of @thm:ewk-fredholm use that $U$ is bounded?
4. Show that $-u'' + 3u' = f$ has exactly one solution in $H_0^1(0, 1)$ for each $f \in L^2(0, 1)$, by uniqueness.
:::
