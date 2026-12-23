---
title: Near the ideal case
---

Real graphs are connected, as the Gaussian graph always is. @thm:spc-ideal needs components, so it does not apply. But when a few light edges join the groups, the graph is a small change of one with components. This section bounds the change of the eigenvectors by the sin theta theorem of C3. We work with $L$, where the change is a Laplacian.

## The between edges as a perturbation

Fix a partition of $V$ into groups $A_1, \dots, A_k$. Split the weights as $W = W_0 + W_1$, where $W_0$ keeps the edges inside the groups and $W_1$ the edges between them. The Laplacian is linear in the weights, so $L = L_0 + E$, where $L_0$ is the Laplacian of $W_0$ and $E$ that of $W_1$. Both are positive semidefinite. Let
$$ d_{\mathrm{out}} = \max_i \sum_{j \text{ in another group}} w_{ij} $$
be the largest weight that a vertex sends to other groups.

::: theorem thm:spc-perturbation (Eigenvectors near the ideal case) {lean="none: Mathlib has the Laplacian matrix of a simple graph, but not the canonical angles between two subspaces or the Davis-Kahan theorem"}
In this setting let each group be connected in $W_0$, and let $Z$ have the columns $\mathbf{1}_{A_j} / \sqrt{\lvert A_j \rvert}$. Let $\hat U$ be an $n \times k$ matrix whose orthonormal columns are eigenvectors of $L$ for $\lambda_1(L), \dots, \lambda_k(L)$. Then $\lVert E \rVert \le 2 d_{\mathrm{out}}$ and $\lambda_k(L) \le \lVert E \rVert$. If
$$ \delta = \lambda_{k + 1}(L_0) - \lambda_k(L) > 0, $$
then the canonical angles between the column spaces of $Z$ and $\hat U$ satisfy
$$ \lVert \sin \Theta(Z, \hat U) \rVert \le \frac{\lVert E \rVert}{\delta} \le \frac{2 d_{\mathrm{out}}}{\delta} . $$
:::

::: proof
$E$ is the Laplacian of the graph $W_1$, whose largest degree is $d_{\mathrm{out}}$. By @prop:spc-spectrum-range its eigenvalues lie in $[0, 2 d_{\mathrm{out}}]$, so $\lVert E \rVert \le 2 d_{\mathrm{out}}$.

Each group is a connected component of $W_0$. By @thm:spc-laplacians the null space of $L_0$ has dimension $k$, its orthonormal basis is the columns of $Z$, and $\lambda_k(L_0) = 0$. By Weyl's inequality (@cor:man-weyl), $\lambda_k(L) \le \lambda_k(L_0) + \lVert E \rVert = \lVert E \rVert$.

Now apply @thm:ept-davis-kahan with $A = L_0$, $A + E = L$, $\hat X = \hat U$ and $X_1 = Z$. The eigenvalues of $L$ for $\hat U$ lie in $[a, b] = [0, \lambda_k(L)]$. The other eigenvalues of $L_0$ are at least $\lambda_{k + 1}(L_0) = b + \delta$, so they lie outside $(a - \delta, b + \delta)$. The theorem gives $\lVert \sin \Theta(Z, \hat U) \rVert \le \lVert E \rVert / \delta$.
:::

The gap $\delta$ compares two things. $\lambda_{k + 1}(L_0)$ measures how well each group holds together, by @sec:spc-cheeger. $\lambda_k(L) \le \lVert E \rVert$ measures how strongly the groups are joined. By Weyl again, $\delta \ge \lambda_{k + 1}(L_0) - \lVert E \rVert$. So the bound is useful when the between weights are small compared with the connectivity inside the groups.

A small angle means that $\hat U$ is close to $Z Q$ for some orthogonal $Q$, in the Frobenius norm (@exr:spc-perturbation-rows). The rows of $Z Q$ are the ideal rows $q_j / \sqrt{\lvert A_j \rvert}$ of @thm:spc-ideal, so few rows of $\hat U$ can lie far from their ideal row. Then k-means on the rows finds the groups, up to a few points. Ng, Jordan and Weiss prove a bound of this kind for $L_{\mathrm{sym}}$ and their scaled rows [@ngjordanweiss2002]. For $L_{\mathrm{sym}}$ the argument is less clean, since the between edges also change the degrees in $D^{-1/2}$.

## A path from the ideal case

@fig:spc-perturbation follows the three simulated groups of @fig:spc-spectrum as the between edges grow. We take the Gaussian graph with $\sigma = 0.7$, split by the true groups, and scale the between weights by $t$: $W(t) = W_0 + t W_1$. At $t = 0$ the graph has the three groups as components, with $\lambda_4(L_0) = 1.7174$. At $t = 1$ it is the Gaussian graph.

::: figure fig:spc-perturbation {fig=c5-spc-perturbation width=0.95}
The sine of the largest canonical angle between the indicator vectors of the three simulated groups of @fig:spc-spectrum and the three least eigenvectors of $L$, for the weights $W_0 + t W_1$, with the bound $\lVert E \rVert / \delta$ of @thm:spc-perturbation. At $t = 0.05$ the sine is $0.0181$ and the bound $0.1399$. The bound passes 1 between $t = 0.3$ and $t = 0.35$. At $t = 1$ the sine is $0.1572$, while $\lVert E \rVert = 4.7626$ and $\delta = 1.5488$.
:::

The bound holds at each of the 20 values $t = 0.05, 0.1, \dots, 1$, and it is between 7.7 and 19.6 times the true sine. At $t = 1$ the largest between degree is $d_{\mathrm{out}} = 4.3203$, so $2 d_{\mathrm{out}} = 8.6406$ is a loose bound for $\lVert E \rVert = 4.7626$. The gap shrinks from $1.7174$ at $t = 0$ to $1.5488$ at $t = 1$. The bound uses the worst direction of $E$ on the whole space, while only its action on $\hat U$ matters, as the middle term of @eq:ept-davis-kahan shows.

The bound is not sharp, but it shows the right shape. The angle grows with the between weight, and the gap of $L_0$ sets the scale. At $t = 1$ the angle is still small, and @alg:spc-njw misplaces one point of the 150, the same point as k-means.

::: check chk:spc-perturbation
1. Why is $L = L_0 + E$ with $E$ the Laplacian of $W_1$?
2. What does $\lambda_{k + 1}(L_0)$ measure, and why must it be large for the bound to help?
3. The bound at $t = 1$ exceeds 1. What does it then say about the angle?
:::
