---
title: Dirichlet and Neumann bracketing
---

Cut a region into boxes. A Dirichlet condition on the cuts raises the eigenvalues, and the Neumann Laplacians of the pieces lower them. The boxes are known exactly (@ex:qfrm-box, @prop:qfrm-neumann-box), so this brackets the counting function of the region.

Let $R_1, \ldots, R_m$ be disjoint open boxes in $\mathbb{R}^n$, and let $W$ be the interior of $\bar R_1 \cup \cdots \cup \bar R_m$. Then $W \setminus (R_1 \cup \cdots \cup R_m)$ lies in finitely many hyperplanes, a null set, and $L^2(W) = L^2(R_1) \oplus \cdots \oplus L^2(R_m)$ by restriction. Let
$$ N_D(\lambda) = \sum_{j=1}^m N(\lambda, -\Delta_{R_j}) , \qquad N_N(\lambda) = \sum_{j=1}^m N(\lambda, -\Delta^N_{R_j}) . $$

::: theorem thm:mmax-bracketing (Dirichlet-Neumann bracketing)
1. If $U \subset \mathbb{R}^n$ is open and contains every $R_j$, then $N_D(\lambda) \le N(\lambda, -\Delta_U)$.
2. If $U$ is open and $U \subset W$, then $N(\lambda, -\Delta_U) \le N_N(\lambda)$.
3. If $W$ is a box $R$, then $N_D(\lambda) \le N(\lambda, -\Delta_R) \le N(\lambda, -\Delta^N_R) \le N_N(\lambda)$.
:::

::: proof
*Part 1.* Let $L_j \subset Q_{R_j}$ be the span of the eigenvectors of $-\Delta_{R_j}$ with eigenvalues below $\lambda$, so $\dim L_j = N(\lambda, -\Delta_{R_j})$ (@thm:qfrm-dirichlet-compact). Extended by $0$, the functions of $L_j$ lie in $Q_U$ with the same form (@prop:qfrm-domain-inclusion). Their sums $u = u_1 + \cdots + u_m$, $u_j \in L_j$, form a subspace $L \subset Q_U$ of dimension $N_D(\lambda)$, since the supports are disjoint. For $u \ne 0$,
$$ q_U(u) = \sum_j q_{R_j}(u_j) < \lambda \sum_j \lVert u_j \rVert^2 = \lambda \lVert u \rVert^2 , $$
because $q_{R_j}(u_j) < \lambda \lVert u_j \rVert^2$ for $u_j \ne 0$ by the proof of @lem:mmax-glazman. Glazman's lemma gives $N(\lambda, -\Delta_U) \ge N_D(\lambda)$.

*Part 2.* By part 2 of @cor:mmax-monotone and @eq:mmax-counting-mu, $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_W)$. Let $L \subset Q_W$ be a subspace with $q_W(u) < \lambda \lVert u \rVert^2$ for $u \in L$, $u \ne 0$. Every $u \in Q_W \subset H^1(W)$ restricts to $u_j = u|_{R_j} \in H^1(R_j)$, the form domain of $-\Delta^N_{R_j}$, and since the cuts are a null set,
$$ q_W(u) = \int_W |\nabla u|^2 = \sum_j \int_{R_j} |\nabla u_j|^2 . $$
Let $P_j$ be the spectral projection $E((-\infty, \lambda))$ of $-\Delta^N_{R_j}$, of rank $N(\lambda, -\Delta^N_{R_j})$. If $\dim L > N_N(\lambda)$, the map $u \mapsto (P_1 u_1, \ldots, P_m u_m)$ on $L$ has a nonzero kernel, and a $u \ne 0$ in it has $\int_{R_j} |\nabla u_j|^2 \ge \lambda \lVert u_j \rVert^2$ for every $j$ by @eq:mmax-form-measure. Adding gives $q_W(u) \ge \lambda \lVert u \rVert^2$, which is impossible. So $\dim L \le N_N(\lambda)$, and $N(\lambda, -\Delta_W) \le N_N(\lambda)$ by Glazman's lemma.

*Part 3.* The first inequality is part 1 with $U = R$. The Neumann Laplacian of $R$ has the form $\int_R |\nabla u|^2$ on $H^1(R) \supset Q_R$, so $-\Delta^N_R \le -\Delta_R$ in the sense of forms, which gives the second. The third is the argument of part 2 with $H^1(R)$ in place of $Q_W$.
:::

In the sense of forms, the theorem says $\bigoplus_j (-\Delta^N_{R_j}) \le -\Delta^N_R \le -\Delta_R \le \bigoplus_j (-\Delta_{R_j})$: this is **Dirichlet-Neumann bracketing** (@fig:mmax-bracketing). Parts 1 and 2 cover any bounded open set $U$, with the cubes of a grid of side $h$ that lie in $U$ and those that meet $U$, and they lead to Weyl's law (@exr:mmax-weyl-box).

::: figure fig:mmax-bracketing {fig=n12-mmax-bracketing width=0.95}
The unit square cut into four squares of side $\frac12$. (a) The Dirichlet condition on the cuts and the boundary (thick lines) shrinks the form domain and raises the eigenvalues. (b) No condition on the cuts or the boundary (dashed lines) lowers them. The Dirichlet Laplacian of the square lies in between.
:::

::: example ex:mmax-four-squares (The unit square in four pieces)
Let $R = (0, 1)^2$ be cut into the four squares of side $\frac12$. By @ex:qfrm-box and @prop:qfrm-neumann-box, the square has the Dirichlet eigenvalues $\pi^2 (j^2 + k^2)$ with $j, k \ge 1$ and the Neumann ones with $j, k \ge 0$, and a piece has the same with $4\pi^2$ in place of $\pi^2$. Let $\lambda = 100$, so $\lambda / \pi^2 \approx 10.13$ and $\lambda / (4\pi^2) \approx 2.53$:

- each piece has one Dirichlet eigenvalue below $100$, from $(1, 1)$, so $N_D = 4$;
- the square has six, from $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 2)$, $(1, 3)$, $(3, 1)$;
- the Neumann Laplacian of the square has thirteen, the six and $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 0)$, $(0, 2)$, $(3, 0)$, $(0, 3)$;
- each piece has four Neumann eigenvalues below $100$, from $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$, so $N_N = 16$.

So $4 \le 6 \le 13 \le 16$, as part 3 says. The first eigenvalue of a piece, $8\pi^2$, is the fourth eigenvalue of the square, so $N_D(\lambda) = N(\lambda, -\Delta_R) = 4$ for $\lambda$ slightly above $8\pi^2$ (@fig:mmax-counting).
:::

::: figure fig:mmax-counting {fig=n12-mmax-counting width=0.95}
The counting functions of @ex:mmax-four-squares for $\lambda \in [0, 400]$: $N_D$ (lowest), $N$ of the Dirichlet Laplacian of the square, and $N_N$ (highest), with Weyl's term $\lambda / (4\pi)$ (dashed). (a) The four pieces of side $\frac12$. (b) Sixteen pieces of side $\frac14$, where the bounds are weaker at this range of $\lambda$; for large $\lambda$ both bounds approach $\lambda / (4\pi)$ (@exr:mmax-weyl-box).
:::

::: check chk:mmax-bracketing
1. Find $N_D(\lambda)$ and $N_N(\lambda)$ for $(0, 2)$ cut into $(0, 1)$ and $(1, 2)$, and check part 3 at $\lambda = 50$.
2. Why can part 3 not be used to get a lower bound for the first Dirichlet eigenvalue of the square from the Neumann pieces?
:::
