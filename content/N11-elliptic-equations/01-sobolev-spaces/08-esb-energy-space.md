---
title: The energy space again
---

## Two names for one space

N9 solved Dirichlet's problem in the energy space $V(U)$ of @def:psv-energy, and it promised a better description. Here it is.

::: proposition prop:esb-energy-space (The energy space)
For every open set $U$ we have $V(U) = H_0^1(U)$, and the gradient of N9 is the weak gradient.
:::

::: proof
Let $u \in V(U)$ with test functions $v_j \to u$ and $\partial_i v_j \to g_i$ in $L^2(U)$. By the second step in the proof of @thm:esb-complete $g_i$ is the weak derivative $\partial_i u$. So $v_j \to u$ in $H^1(U)$, and $u \in H_0^1(U)$. Conversely, convergence in $H^1(U)$ is convergence of the functions and of their first derivatives in $L^2(U)$.
:::

From now on we write $H_0^1(U)$. All results of N9 on $V(U)$ hold for it. In particular, for bounded $U$ the integral $\int_U |\nabla u|^2 \, dx$ is the square of a norm that is equivalent to the norm of $H^1(U)$ (@prop:psv-poincare).

## Cutting and comparing

::: proposition prop:esb-zero-rules (Rules for zero boundary values)
Let $1 \le p < \infty$.

1. If $u_j \to u$ in $W^{1,p}(U)$, then $(u_j)_+ \to u_+$ in $W^{1,p}(U)$.
2. If $u \in W_0^{1,p}(U)$, then $u_+$, $u_-$ and $|u|$ are in $W_0^{1,p}(U)$, and so are $(u - k)_+$ and $\min(u, k)$ for $k \ge 0$.
3. If $0 \le v \le u$ almost everywhere, with $v \in W^{1,p}(U)$ and $u \in W_0^{1,p}(U)$, then $v \in W_0^{1,p}(U)$.
:::

::: proof
*Part 1.* It is enough to find such a convergence for a subsequence of each subsequence. So we can assume that $u_j \to u$ almost everywhere. Since $|s_+ - t_+| \le |s - t|$, the functions converge in $L^p(U)$. For the gradients @lem:esb-truncation gives
$$ \nabla (u_j)_+ - \nabla u_+ = \mathbf{1}_{\{u_j > 0\}} (\nabla u_j - \nabla u) + \big( \mathbf{1}_{\{u_j > 0\}} - \mathbf{1}_{\{u > 0\}} \big) \nabla u . $$
The first term tends to $0$ in $L^p(U)$. The second is at most $|\nabla u|$. It tends to $0$ where $u \ne 0$, and it is $0$ almost everywhere on $\{ u = 0 \}$, because $\nabla u = 0$ there. Dominated convergence completes the proof.

*Part 2.* Let $\varphi_j$ be test functions with $\varphi_j \to u$. Then $(\varphi_j)_+ \to u_+$ by part 1, and $(\varphi_j)_+ \in W_0^{1,p}(U)$ by @prop:esb-local-approximation, since it is $0$ outside a compact set. So $u_+ \in W_0^{1,p}(U)$, and the same holds for $u_- = (-u)_+$ and $|u| = u_+ + u_-$. The functions $(\varphi_j - k)_+$ are $0$ outside the support of $\varphi_j$ too, and they converge to $(u - k)_+$. The gradients converge as in part 1, with $k$ in place of $0$. Finally $\min(u, k) = u - (u - k)_+$.

*Part 3.* With test functions $\varphi_j \to u$ let $w_j = \min(v, (\varphi_j)_+) = v - (v - (\varphi_j)_+)_+$. Each $w_j$ is in $W^{1,p}(U)$ and is $0$ outside a compact set, so $w_j \in W_0^{1,p}(U)$. By part 1 $w_j \to v - (v - u)_+ = v$.
:::

These rules let us compare two functions at the boundary of any open set. For $u, v \in W^{1,p}(U)$ we say that $u \le v$ *on $\partial U$* if $(u - v)_+ \in W_0^{1,p}(U)$. For a Lipschitz domain this means $Tu \le Tv$ almost everywhere on $\partial U$, by @thm:esb-trace-kernel and @exr:esb-max. Chapter 5 uses the definition in domains without a trace operator.

## Continuous functions that vanish on the boundary

@prop:psv-classical showed for functions of class $C^2$ that the value $0$ at the boundary puts them into the energy space. The truncation lemma gives this for all functions, and in all bounded open sets.

::: proposition prop:esb-zero-boundary (Value zero at each boundary point)
Let $U$ be bounded and open, and let $1 \le p < \infty$. If $u \in W^{1,p}(U)$ is continuous on $\bar U$ and $u = 0$ on $\partial U$, then $u \in W_0^{1,p}(U)$.
:::

::: proof
Let $\varepsilon > 0$. The set $K = \{ x \in \bar U : u(x) \ge \varepsilon \}$ is compact and does not meet $\partial U$. The function $(u - \varepsilon)_+$ is $0$ outside $K$, so it is in $W_0^{1,p}(U)$ by @prop:esb-local-approximation. Let $\varepsilon \to 0$. Then $(u - \varepsilon)_+ \to u_+$ uniformly, and its gradient $\mathbf{1}_{\{u > \varepsilon\}} \nabla u$ converges to $\mathbf{1}_{\{u > 0\}} \nabla u = \nabla u_+$ in $L^p(U)$ by dominated convergence. So $u_+ \in W_0^{1,p}(U)$. The same proof for $-u$ gives $u_-$, and $u = u_+ - u_-$.
:::

::: example ex:esb-distance (The distance to the boundary)
Let $U$ be any bounded open set and $d(x)$ the distance from $x$ to $\partial U$. Then $|d(x) - d(y)| \le |x - y|$, so $|\nabla d| \le 1$ almost everywhere, and $d = 0$ on $\partial U$. By @prop:esb-zero-boundary $d \in W_0^{1,p}(U)$ for all $p < \infty$, however wild the boundary is. So $H_0^1(U)$ always has functions that are positive in all of $U$.
:::

::: pitfall pit:esb-point (The converse is false)
Let $U = B_1 \setminus \{0\}$ in $\mathbb{R}^n$ with $n \ge 2$. The point $0$ belongs to $\partial U$. Let $\varphi \in C_c^\infty(B_1)$ with $\varphi(0) = 1$. Then $\varphi \in H_0^1(U)$, although $\varphi$ is $1$ at a boundary point (@exr:esb-point-capacity). The space $H_0^1$ does not see a single point. In a Lipschitz domain this cannot happen: by @thm:esb-trace-kernel a function in $H_0^1(U)$ that is continuous on $\bar U$ is $0$ at each boundary point.
:::

::: check chk:esb-energy-space
1. Is $1 - |x|$ in $H_0^1(B_1)$? Is $\sqrt{1 - |x|}$?
2. Let $u \in H_0^1(U)$ with $u \ge 0$. Show that there are $\varphi_j \ge 0$ in $C_c^\infty(U)$ with $\varphi_j \to u$ in $H^1(U)$.
3. In dimension $1$ let $U = (-1, 1) \setminus \{0\}$. Is the function $1 - |x|$ in $H_0^1(U)$?
:::
