---
title: The best degenerate approximation
---

A degenerate kernel is a finite sum of products, $h(x, y) = \sum_{j=1}^N a_j(x) \overline{b_j(y)}$ with $a_j \in L^2(J)$ and $b_j \in L^2(I)$. Its operator $H f = \sum_j \langle b_j, f \rangle a_j$ has rank at most $N$. Conversely, a bounded operator $H$ of rank at most $N$ has such a kernel: take an orthonormal basis $a_1, \dots, a_r$ of its range, and $b_j = H^* a_j$. We say that $h$ has rank at most $N$. With a degenerate kernel an integral equation becomes a system of $N$ linear equations, as in @prop:fdet-degenerate. So we want to know how close such kernels can come to $k$.

The first $N$ terms of the singular value expansion are a candidate. Erhard Schmidt proved in 1907 that nothing is better.

::: theorem thm:hske-schmidt (Schmidt's approximation theorem) {lean="none: the library has no Schmidt expansion of a compact operator"}
Let $k \in L^2(J \times I)$ have the singular value expansion @eq:hske-expansion, and let $N \ge 0$. For each degenerate kernel $h$ of rank at most $N$,
$$ \lVert k - h \rVert_{L^2(J \times I)} \ge \Big( \sum_{n > N} s_n^2 \Big)^{1/2} , $$ {#eq:hske-best-error}
and $k_N = \sum_{n \le N} s_n \tilde e_n \overline{e_n}$ gives equality. If $N \ge 1$ and $s_N > s_{N+1}$, then $k_N$ is the only kernel with equality. Here $s_n = 0$ if $K$ has fewer than $n$ singular values.
:::

::: proof
The plan: we project on the range of $h$, and we compare how much of each $\tilde e_n$ the projection can catch.

For $k_N$ the equality is part of @eq:hske-expansion. Let $H$ be the operator with the kernel $h$, let $M \subset L^2(J)$ be a subspace of dimension $N$ that contains the range of $H$, and let $P$ be the orthogonal projection onto $M$. Complete $(e_n)$ by an orthonormal basis $(z_m)$ of the kernel of $K$ to a complete orthonormal system of $L^2(I)$. For each vector $v$ of this system $\lVert (K - H) v \rVert \ge \lVert (I - P)(K - H) v \rVert = \lVert (I - P) K v \rVert$, since $(I - P) H = 0$. The sum of the squares is
$$ \lVert k - h \rVert^2 = \lVert K - H \rVert_{\mathrm{HS}}^2 \ge \sum_n \lVert (I - P) K e_n \rVert^2 = \sum_n s_n^2 \big( 1 - \lVert P \tilde e_n \rVert^2 \big) . $$ {#eq:hske-projected}
Let $t_n = \lVert P \tilde e_n \rVert^2$. Then $0 \le t_n \le 1$. If $\varphi_1, \dots, \varphi_N$ is an orthonormal basis of $M$, then $t_n = \sum_j |\langle \tilde e_n, \varphi_j \rangle|^2$, and Bessel's inequality for each $\varphi_j$ gives $\sum_n t_n \le N$. So $\sum_{n > N} t_n \le N - \sum_{n \le N} t_n = \sum_{n \le N} (1 - t_n)$, and
$$ \sum_n s_n^2 t_n \le \sum_{n \le N} s_n^2 t_n + s_{N+1}^2 \sum_{n \le N} (1 - t_n) = \sum_{n \le N} s_n^2 - \sum_{n \le N} \big( s_n^2 - s_{N+1}^2 \big) (1 - t_n) . $$
The last sum is not negative. With @eq:hske-projected we get @eq:hske-best-error. If the list of singular values ends before $N$, then we put $t_n = 1$ and $s_n = 0$ for the missing $n \le N$, and the same lines hold.

Now let $s_N > s_{N+1}$, and let $h$ give equality. Then $K$ has at least $N$ singular values, and $t_n = 1$ for all $n \le N$. So $\tilde e_1, \dots, \tilde e_N$ lie in $M$, and they span it. Also $\lVert (K - H) v \rVert = \lVert (I - P)(K - H) v \rVert$ for all $v$ of the complete system, so $P (K - H) v = 0$. Hence $H = PH = PK$, and this is the operator with the kernel $k_N$.
:::

The kernel $k_N$ is the **best degenerate approximation** of rank $N$. If $s_N = s_{N+1} > 0$, there are other kernels that are equally good, since we can choose $e_N$ in many ways.

::: example ex:hske-exp-rank (The kernel $e^{xy}$)
On $[0, 1]^2$ the kernel $e^{xy}$ has the singular values $1.35303$, $0.105983$, $0.00356075$, $0.0000763797$ and $1.2 \cdot 10^{-6}$. Another degenerate approximation comes from the exponential series: the sum $\sum_{n < N} \frac{(xy)^n}{n!}$ has rank $N$. The table compares the errors in $L^2$ of the square.

| $N$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| best approximation | 0.10604 | 0.0035616 | 0.000076389 | 0.0000012129 |
| exponential series | 0.45402 | 0.12839 | 0.029218 | 0.0054986 |

With two products the best approximation has a smaller error than the series with four. The operator is self-adjoint and positive, since $e^{xy} = \sum \frac{x^n y^n}{n!}$. So $\tilde e_n = e_n$, and $k_2(x, y) = s_1 e_1(x) e_1(y) + s_2 e_2(x) e_2(y)$ with the values

| $x$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
| --- | --- | --- | --- | --- | --- |
| $e_1(x)$ | 0.7286 | 0.8379 | 0.9685 | 1.1249 | 1.3129 |
| $e_2(x)$ | -1.5819 | -1.0392 | -0.3188 | 0.6269 | 1.8579 |

For example $k_2(1, 1) = 1.35303 \cdot 1.3129^2 + 0.105983 \cdot 1.8579^2 = 2.698$, and $e = 2.718$. This corner has the largest error of the square, $0.0201$. @fig:hske-rank shows the approximations on the diagonal. There the error is $\sum_{n > N} s_n e_n(x)^2$, a sum of terms that are not negative.
:::

::: figure fig:hske-rank {fig=n24-hske-rank width=1.0}
(a) The kernel $k = e^{xy}$ on the diagonal $x = y$ (wide line), and its best degenerate approximations of rank 1 and 2. (b) The errors of the ranks 1, 2 and 3 on the diagonal. The second is multiplied by 20 and the third by 600.
:::

## The same numbers in the operator norm

For operators we often need the error in the operator norm. The sum of the first $N$ terms is best there too, and this gives a description of $s_n$ without $K^* K$. It is the tool of the next sections.

::: definition def:hske-approximation-number (Approximation numbers) {lean="none: the library has no approximation numbers"}
Let $T \colon H_1 \to H_2$ be a bounded operator between Hilbert spaces, and let $n \ge 1$. The $n$-th **approximation number** of $T$ is
$$ a_n(T) = \inf \{ \lVert T - F \rVert : F \in B(H_1, H_2), \ \operatorname{rank} F < n \} . $$
:::

::: lemma lem:hske-approximation-numbers (Singular values as approximation numbers) {lean="none: the library has singular values only between spaces of finite dimension"}
Let $A$, $B$ and $T$ be compact operators between Hilbert spaces, and let $R$ and $Q$ be bounded. We suppose that the sums and products below are defined. Put $s_n(T) = 0$ if $T$ has fewer than $n$ singular values. Let $m, n, N \ge 0$ be integers.

1. $s_{N+1}(T) = \min \{ \lVert T - F \rVert : \operatorname{rank} F \le N \}$, and the first $N$ terms of the Schmidt expansion give the minimum.
2. $s_{m+n+1}(A + B) \le s_{m+1}(A) + s_{n+1}(B)$.
3. $s_{m+n+1}(AB) \le s_{m+1}(A) \, s_{n+1}(B)$.
4. For $j \ge 1$, $s_j(T^*) = s_j(T)$, $s_j(RTQ) \le \lVert R \rVert \, s_j(T) \, \lVert Q \rVert$ and $|s_j(A) - s_j(B)| \le \lVert A - B \rVert$.
:::

::: proof
*Part 1.* Let $T = \sum s_n \langle e_n, \cdot \rangle \tilde e_n$, and let $T_N$ be the sum of the terms with $n \le N$. By Parseval's identity $\lVert (T - T_N) x \rVert^2 = \sum_{n > N} s_n^2 |\langle e_n, x \rangle|^2 \le s_{N+1}^2 \lVert x \rVert^2$. So $\lVert T - T_N \rVert \le s_{N+1}$. Now let $\operatorname{rank} F \le N$. If $s_{N+1} = 0$, there is nothing to show. If not, then $F$ is not one to one on the span of $e_1, \dots, e_{N+1}$. So there is a unit vector $x = \sum_{n \le N+1} c_n e_n$ with $F x = 0$, and
$$ \lVert T - F \rVert^2 \ge \lVert T x \rVert^2 = \sum_{n \le N+1} s_n^2 |c_n|^2 \ge s_{N+1}^2 . $$

*Part 2.* Choose $F$ with rank at most $m$ and $\lVert A - F \rVert = s_{m+1}(A)$, and $G$ with rank at most $n$ and $\lVert B - G \rVert = s_{n+1}(B)$. Then $F + G$ has rank at most $m + n$, and $\lVert A + B - (F + G) \rVert \le s_{m+1}(A) + s_{n+1}(B)$.

*Part 3.* With the same $F$ and $G$,
$$ (A - F)(B - G) = AB - \big( A G + F (B - G) \big) . $$
The operator in the large brackets has rank at most $n + m$. So $s_{m+n+1}(AB) \le \lVert A - F \rVert \lVert B - G \rVert$.

*Part 4.* The adjoint of an operator of finite rank has the same rank, and $\lVert T^* - F^* \rVert = \lVert T - F \rVert$. If $\operatorname{rank} F < j$, then $\operatorname{rank} RFQ < j$ and $\lVert RTQ - RFQ \rVert \le \lVert R \rVert \lVert T - F \rVert \lVert Q \rVert$. If $\operatorname{rank} F < j$ and $\lVert B - F \rVert = s_j(B)$, then $s_j(A) \le \lVert A - F \rVert \le \lVert A - B \rVert + s_j(B)$, and we may exchange $A$ and $B$.
:::

Part 1 says that $a_n(T) = s_n(T)$ for a compact operator. In the operator norm many operators can give the minimum, even if $s_N > s_{N+1}$. Take the diagonal matrix with the entries 2 and 1, and $N = 1$. Each diagonal matrix with the entries $c$ and 0, where $1 \le c \le 3$, has the distance 1.

The last bound in part 4 completes the remark about the midpoint rule in @sec:hske-expansion: the computed singular values differ from the true ones by at most $\lVert K - K_\square \rVert \le \lVert k - k_\square \rVert$. So a small singular value has a small absolute error, but its relative error can be large.

::: check chk:hske-schmidt
1. How good is the best approximation of $\min(x, y)$ by one product $a(x) b(y)$, in $L^2$ of the square and in the operator norm?
2. Let $T$ be compact. Show with @lem:hske-approximation-numbers that $s_{2n+1}(T^2) \le s_{n+1}(T)^2$.
3. Let $k = k_1 + k_2$ with a degenerate kernel $k_1$ of rank 3. Compare $s_{n+3}(K)$ with $s_n(K_2)$.
:::
