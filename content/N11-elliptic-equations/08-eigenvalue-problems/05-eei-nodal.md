---
title: Where the eigenfunctions vanish
---

## Domains of one sign

Strew sand on a vibrating membrane. It moves to the lines that stay at rest, which form the nodal set (@def:psv-nodal). These lines cut the membrane into pieces. In each piece it moves up while it moves down in the next one. How many pieces can there be?

::: definition def:eei-nodal-domain (Nodal domains)
Let $u$ be a continuous function on an open set $U$. A **nodal domain** of $u$ is a connected component of the set $\{ x \in U : u(x) \ne 0 \}$.
:::

A nodal domain is open, and $u$ has one sign on it. On $(0, 1)$ the function $\sin k \pi x$ has $k$ nodal domains, and it is the eigenfunction for $\lambda_k$. In the plane the count is no longer equal to $k$, but one half of the rule stays true.

The idea of the proof is to use the pieces of $u$ as trial functions. So we must know that they are allowed.

::: lemma lem:eei-piece (One piece of a function)
Let $U$ be bounded, let $u \in H_0^1(U)$ be continuous in $U$, and let $N$ be a nodal domain of $u$. Then $u \mathbf{1}_N \in H_0^1(U)$, and its weak gradient is $\mathbf{1}_N \nabla u$.
:::

::: proof
Let $u > 0$ in $N$. Otherwise take $-u$. For $\varepsilon > 0$ let $v = (u - \varepsilon)_+ \mathbf{1}_N$, and let $F = \{ x \in N : u(x) \ge \varepsilon \}$. This set is closed in $U$: let $x_j \in F$ and $x_j \to x \in U$. Then $u(x) \ge \varepsilon$, so $x$ lies in a nodal domain. This domain is open, so it contains $x_j$ for large $j$, and it is $N$.

The open sets $N$ and $U \setminus F$ cover $U$. In the first one $v = (u - \varepsilon)_+$, and in the second one $v = 0$. So $v$ has the weak gradient $\mathbf{1}_N \mathbf{1}_{\{u > \varepsilon\}} \nabla u$, first for test functions with support in one of the two sets, and then for all by a partition of unity. Hence $v \in H^1(U)$. Since $0 \le v \le u_+ \in H_0^1(U)$, part 3 of @prop:esb-zero-rules gives $v \in H_0^1(U)$. For $\varepsilon \to 0$ the functions $v$ and their gradients converge in $L^2(U)$ to $u \mathbf{1}_N$ and $\mathbf{1}_N \nabla u$.
:::

Let $u$ be an eigenfunction of $-\Delta$ for $\lambda$. We put $v = u \mathbf{1}_N$ in the weak equation and get
$$ \int_N |\nabla u|^2 \, dx = \lambda \int_N u^2 \, dx . $$ {#eq:eei-piece}
So each piece has the same Rayleigh quotient as the whole function.

::: theorem thm:eei-courant (Courant's nodal domain theorem)
Let $U$ be bounded, open and connected, and let $u$ be an eigenfunction of $-\Delta$ in $U$ with zero boundary values for the eigenvalue $\lambda_k$. Then $u$ has at most $k$ nodal domains.
:::

::: proof
Let $\lambda = \lambda_k$. We may take the smallest $k$ with this value, so $\lambda_i < \lambda$ for $i < k$. Suppose that $u$ has at least $k + 1$ nodal domains $N_1, \dots, N_{k+1}$. The functions $u_j = u \mathbf{1}_{N_j}$ with $j \le k$ are linearly independent. So there is a function $w = \sum_{j=1}^k \alpha_j u_j \ne 0$ that is orthogonal in $L^2(U)$ to $\varphi_1, \dots, \varphi_{k-1}$: these are $k - 1$ linear equations for $k$ numbers.

By @lem:eei-piece $w \in H_0^1(U)$. The pieces have disjoint supports, so @eq:eei-piece gives $\lVert \nabla w \rVert^2 = \lambda \lVert w \rVert^2$. Let $w = \sum_i c_i \varphi_i$. Here $c_i = 0$ for $i < k$, and part 2 of @thm:eei-spectrum gives
$$ \sum_{i \ge k} (\lambda_i - \lambda) \, c_i^2 = 0 . $$
All terms are $\ge 0$. So $c_i = 0$ whenever $\lambda_i > \lambda$, and $w$ is an eigenfunction for $\lambda$.

But $w = 0$ on the open set $N_{k+1}$. The function $e^{\sqrt\lambda \, s} \, w(x)$ is harmonic on $U \times \mathbb{R}$, because $\partial_s^2$ gives the factor $\lambda$ and $\Delta w = -\lambda w$. By @prop:plp-analytic it is the sum of its Taylor series near each point. So the set of the points at which it vanishes with all its derivatives is open. It is also closed, and it contains $N_{k+1} \times \mathbb{R}$. Since $U \times \mathbb{R}$ is connected, $w = 0$ in $U$. This is a contradiction.
:::

This is **Courant's nodal domain theorem**. The last step is called *unique continuation*: a solution that is $0$ on a small ball is $0$ everywhere. It is where we use the operator $-\Delta$. For the operators of @sec:eei-symmetric with rough $A$ this step is not available. Eigenfunctions are still continuous (Chapter 9), and the min-max formula still gives a bound. Suppose that $\lambda_k = \dots = \lambda_{k+r-1} < \lambda_{k+r}$. If an eigenfunction for this value had $k + r$ nodal domains, then the span of the pieces would have the dimension $k + r$ and quotients $\le \lambda_k$, so $\lambda_{k+r} \le \lambda_k$. Hence there are at most $k + r - 1$ nodal domains.

For $k = 1$ the theorem gives one nodal domain, so $\varphi_1$ has one sign. For $k = 2$ it gives exactly two (@exr:eei-second).

## One tone, several pictures

::: example ex:eei-square-ten (The eigenvalue 10 of a square)
On $(0, \pi)^2$ the eigenvalues are $j^2 + k^2 = 2, 5, 5, 8, 10, 10, \dots$, so $\lambda_5 = \lambda_6 = 10$. Take
$$ u_t = \sin x \sin 3y + t \, \sin 3x \sin y = \sin x \sin y \, \big( 1 + 2 \cos 2y + t \, (1 + 2 \cos 2x) \big) . $$ {#eq:eei-square-ten}
The second form uses $\sin 3y = \sin y \, (1 + 2 \cos 2y)$. For $t = 0$ the nodal set consists of two lines, and there are $3$ nodal domains. For $t = 1$ it is the closed curve $\cos 2x + \cos 2y = -1$, which does not meet the boundary. It leaves $2$ domains. For $t = -1$ it is $\cos 2x = \cos 2y$, the two diagonals, with $4$ domains. By the theorem $5$ is the limit. No function in this family reaches it. The number changes at $t = \frac13$: for $0 \le t \le \frac13$ the nodal lines end on the sides $x = 0$ and $x = \pi$, and for $\frac13 < t < 3$ they do not meet the boundary (@fig:eei-nodal).
:::

::: figure fig:eei-nodal {fig=n11-eei-nodal width=0.95}
Nodal lines of the functions $u_t$ of @eq:eei-square-ten for six values of $t$. All of them belong to the eigenvalue $10$. The number below each square is the number of its nodal domains, counted by @alg:eei-nodal.
:::

::: pitfall pit:eei-courant (Three ways to misread the theorem)
The number $k$ is the place in the list with multiplicity. For the eigenvalue $10$ the place is $5$, the first one, and not $6$. Second, the theorem gives no lower bound: for large $k$ there can be eigenfunctions with $2$ nodal domains. Third, $U$ must be connected. In two disjoint equal discs $\lambda_1 = \lambda_2$, and an eigenfunction for this value can have two nodal domains.
:::

::: check chk:eei-nodal
1. Show that $u_t$ for the eigenvalue $5$ of the square, $u_t = \sin x \sin 2y + t \sin 2x \sin y$, has $2$ nodal domains for all real $t$.
2. On $(0, \pi)^2$ the function $\sin 2x \sin 2y$ has $4$ nodal domains. Which $k$ belongs to it?
3. Let $N$ be a nodal domain of an eigenfunction for $\lambda$. Show that $\lambda_1(N) \le \lambda$. (Equality holds, by the sign of $u$ and part 4 of @thm:eei-principal, if $N$ is smooth.)
4. Where does the proof of @thm:eei-courant fail for two disjoint discs?
:::
