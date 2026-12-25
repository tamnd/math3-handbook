---
title: Smooth functions are dense
---

## Inside the open set

The definition of $W^{k,p}(U)$ speaks of test functions, not of limits. We now show that each element is a limit of smooth functions. Two tools are needed: mollification from @sec:esb-weak, and multiplication by a smooth function.

::: lemma lem:esb-leibniz (A smooth factor)
Let $u \in W^{1,p}(U)$, $1 \le p \le \infty$, and let $\zeta \in C^\infty(U)$ be bounded with bounded first derivatives. Then $\zeta u \in W^{1,p}(U)$ and $\partial_i (\zeta u) = \zeta \, \partial_i u + u \, \partial_i \zeta$. If $u \in W^{k,p}(U)$ and all derivatives of $\zeta$ up to order $k$ are bounded, then $\zeta u \in W^{k,p}(U)$, with Leibniz's rule.
:::

::: proof
For a test function $\varphi$ the product $\zeta \varphi$ is a test function too, and
$$ \int_U \zeta u \, \partial_i \varphi \, dx = \int_U u \, \big( \partial_i (\zeta \varphi) - \varphi \, \partial_i \zeta \big) \, dx = -\int_U (\zeta \, \partial_i u + u \, \partial_i \zeta) \, \varphi \, dx . $$
The function in brackets is in $L^p(U)$. For $k > 1$ use this for the derivatives of $u$, one order after the other.
:::

::: proposition prop:esb-local-approximation (Approximation inside)
Let $1 \le p < \infty$ and $u \in W^{k,p}(U)$.

1. If $V \Subset U$, then $u * \rho_\varepsilon \to u$ in $W^{k,p}(V)$ as $\varepsilon \to 0$.
2. If $u = 0$ almost everywhere outside a compact subset of $U$, then $u \in W_0^{k,p}(U)$.
3. $C_c^\infty(\mathbb{R}^n)$ is dense in $W^{k,p}(\mathbb{R}^n)$, so $W_0^{k,p}(\mathbb{R}^n) = W^{k,p}(\mathbb{R}^n)$.
:::

::: proof
*Part 1.* By @lem:esb-mollify $\partial^\alpha (u * \rho_\varepsilon) = (\partial^\alpha u) * \rho_\varepsilon$ on $V$ for small $\varepsilon$. By @prop:lsp-mollify this converges to $\partial^\alpha u$ in $L^p(V)$. To use it, set $\partial^\alpha u = 0$ outside a compact neighborhood of $\bar V$ in $U$.

*Part 2.* For small $\varepsilon$ the functions $u * \rho_\varepsilon$ are $0$ outside one compact subset of $U$, so they are test functions. They converge by part 1.

*Part 3.* Let $\chi$ be a cutoff function for $\bar B_1$ with support in $B_2$, and $\chi_R(x) = \chi(\frac xR)$. The derivatives of $\chi_R$ of order $j$ are at most $C R^{-j}$. So $\chi_R u \to u$ in $W^{k,p}(\mathbb{R}^n)$ as $R \to \infty$, by Leibniz's rule and dominated convergence. The functions $\chi_R u$ are in $W_0^{k,p}(\mathbb{R}^n)$ by part 2.
:::

## The theorem of Meyers and Serrin

Near $\partial U$ the radius of the mollifier must shrink. This is possible with one radius for each layer of $U$.

::: theorem thm:esb-meyers-serrin (Meyers-Serrin theorem)
Let $U$ be any open set and $1 \le p < \infty$. Then the functions in $C^\infty(U) \cap W^{k,p}(U)$ are dense in $W^{k,p}(U)$. This is the **Meyers-Serrin theorem**.
:::

::: proof
The plan: cut $u$ into pieces that live in thin layers, mollify each piece with a radius of its own, and add.

*Layers.* For $j \ge 1$ let $U_j$ be the set of all $x \in U$ with $|x| < j$ and a distance greater than $\frac1j$ from $\mathbb{R}^n \setminus U$, and let $U_0 = U_{-1} = \emptyset$. Then $\bar U_j$ is a compact subset of $U_{j+1}$, and $U$ is the union of the $U_j$. The compact set $K_j = \bar U_j \setminus U_{j-1}$ lies in the open set $V_j = U_{j+1} \setminus \bar U_{j-2}$ (@fig:esb-meyers-serrin). The sets $K_j$ cover $U$, and $U_m$ meets $V_j$ only for $j \le m + 1$.

*Pieces.* Let $\eta_j$ be a cutoff function for $K_j$ with support in $V_j$. Near each point of $U$ only finitely many $\eta_j$ are not $0$, so $\sigma = \sum_j \eta_j$ is smooth, and $\sigma \ge 1$ on $U$. The functions $\zeta_j = \frac{\eta_j}{\sigma}$ are test functions with $\sum_j \zeta_j = 1$ on $U$.

*Mollify.* Let $u \in W^{k,p}(U)$ and $\delta > 0$. The function $\zeta_j u$ is $0$ outside a compact subset of $V_j$. By @prop:esb-local-approximation we can choose $\varepsilon_j > 0$ such that $w_j = (\zeta_j u) * \rho_{\varepsilon_j}$ is in $C_c^\infty(V_j)$ and
$$ \lVert w_j - \zeta_j u \rVert_{W^{k,p}(U)} \le 2^{-j} \delta . $$

*Add.* Let $v = \sum_j w_j$. On each $U_m$ only the terms with $j \le m + 1$ are not $0$, so $v$ is smooth in $U$. On $U_m$ we have $v - u = \sum_{j \le m+1} (w_j - \zeta_j u)$, and so $\lVert v - u \rVert_{W^{k,p}(U_m)} \le \delta$. For $m \to \infty$ monotone convergence gives $\lVert v - u \rVert_{W^{k,p}(U)} \le \delta$. So $v \in W^{k,p}(U)$, and $v$ is close to $u$.
:::

::: figure fig:esb-meyers-serrin {fig=n11-esb-meyers-serrin width=0.7}
The sets $U_1, U_2, \dots$ in an open set $U$. One layer $V_j = U_{j+1} \setminus \bar U_{j-2}$ is shaded, with the compact set $K_j$ inside it in a darker tint. The small discs show the radius $\varepsilon_j$ of the mollifier in each layer. It tends to $0$ at the boundary.
:::

So the two candidates of @sec:esb-opening are the same space: the functions with weak derivatives in $L^p$, and the limits of smooth functions. No condition on $U$ is needed. The price is that the smooth functions may behave badly at $\partial U$.

::: pitfall pit:esb-boundary-smooth (Smooth inside is not smooth up to the boundary)
Let $U$ be the unit disc without the segment $[0, 1) \times \{0\}$, and let $u$ be the angle $\theta \in (0, 2\pi)$ times a cutoff function $\eta(r)$ that is $1$ for $\frac14 \le r \le \frac34$ and $0$ near $r = 0$ and $r = 1$. Then $u$ is smooth in $U$ and in $W^{1,p}(U)$ for all $p$. But $u$ is not a limit of functions $v$ of class $C^1$ on $\bar U$, which is the closed disc. Such $v$ satisfy
$$ \int_{B_1} v \, \partial_2 \varphi \, dx = -\int_{B_1} \partial_2 v \, \varphi \, dx \qquad \text{for } \varphi \in C_c^\infty(B_1) , $$
and so would $u$. But $u$ jumps by $2\pi$ on the segment, and integration by parts gives $2\pi \int_0^1 \eta(r) \varphi(r, 0) \, dr$ in addition.
:::

For $p = \infty$ the theorem is false. If smooth functions $v_j$ converge to $|x|$ in $W^{1,\infty}(-1, 1)$, then $v_j'$ converges uniformly, and the limit is continuous. But $\operatorname{sgn}$ agrees with no continuous function almost everywhere.

::: check chk:esb-density
1. Is $C_c^\infty(U)$ dense in $L^p(U)$? Is it dense in $W^{1,p}(U)$ for $U = (0, 1)$? Take $u = 1$.
2. Where does the proof of @thm:esb-meyers-serrin use that $p < \infty$?
3. Let $u \in W^{1,p}(U)$ with $u \ge 0$. Is the function $v$ of the proof also $\ge 0$?
:::
