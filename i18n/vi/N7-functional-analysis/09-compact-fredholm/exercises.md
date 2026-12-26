---
title: Bài tập
source: content/N7-functional-analysis/09-compact-fredholm/exercises.md
source_hash: "0b4bfc09"
translator: agent
reviewed_by: ""
---

::: exercise exr:fred-degenerate-rank {level=1}
Cho $a_1, \dots, a_m, b_1, \dots, b_m$ liên tục trên $[0, 1]$, và cho $T$ là toán tử tích phân trên $L^2[0, 1]$ với nhân $\sum_{i=1}^m a_i(x) b_i(y)$.

1. Chứng minh rằng ảnh của $T$ nằm trong không gian sinh bởi $a_1, \dots, a_m$, với dấu bằng nếu $b_1, \dots, b_m$ độc lập tuyến tính.
2. Tìm hạng của toán tử tích phân với nhân $(x + y)^2$.
3. Chứng minh rằng ảnh của $K$ vô hạn chiều.
:::

::: exercise exr:fred-diagonal {level=1}
Cho $d = (d_n)$ là một dãy bị chặn, và cho $T_d x = (d_1 x_1, d_2 x_2, \ldots)$ trên $\ell^p$ với $1 \le p < \infty$, hoặc trên $c_0$. Chứng minh rằng $T_d$ compact khi và chỉ khi $d_n \to 0$.
:::

::: exercise exr:fred-distance-compact {level=1}
1. Chứng minh rằng $\lVert S - T \rVert \ge 1$ với mỗi $T \in B(\ell^2)$ compact. Dùng @prop:fred-weak-to-norm.
2. Cho $u_n = \sqrt{n} \, \mathbf{1}_{[1 - 1/n, 1]}$ trong $L^2[0, 1]$. Chứng minh rằng $u_n \rightharpoonup 0$ và $\lVert M u_n \rVert \to 1$. Suy ra rằng $\lVert M - T \rVert \ge 1$ với mỗi $T$ compact trên $L^2[0, 1]$.
:::

::: exercise exr:fred-sum-kernel {level=2}
Lấy vô hướng thực, và cho $T$ là toán tử tích phân trên $C[0, 1]$ với nhân $x + y$.

1. Giải $f - \lambda T f = 1$. Với những $\lambda$ nào thì không có nghiệm hoặc có nhiều hơn một nghiệm?
2. Cho $\lambda_0 = 4 \sqrt3 - 6$. Tìm hạt nhân của $I - \lambda_0 T$. Với những $a, b \in \mathbb{R}$ nào thì $f - \lambda_0 T f = a + b x$ giải được?
:::

::: exercise exr:fred-shift-powers {level=2}
Trên $\ell^2$:

1. Chứng minh rằng $\operatorname{ind} S^k = -k$ và $\operatorname{ind} (S^*)^k = k$.
2. Chứng minh rằng $S^j (S^*)^k$ là một toán tử Fredholm với $j, k \ge 0$, và tìm chỉ số của nó. Tìm hạt nhân của nó khi $j = k$.
3. Chứng minh rằng $S^k + T$ không khả nghịch với $k \ge 1$ và mỗi $T$ compact.
:::

::: exercise exr:fred-ideal-hilbert {level=2}
Cho $H$ là một không gian Hilbert, với toán tử liên hợp $T^*$ của @def:sptr-hilbert-adjoint.

1. Chứng minh rằng $T \in B(H)$ compact khi và chỉ khi $T^* T$ compact. Dùng $\lVert T x \rVert^2 = \langle x, T^* T x \rangle$.
2. Cho $\mathcal{J} \ne \{0\}$ là một iđêan hai phía của $B(\ell^2)$. Chứng minh rằng $\mathcal{J}$ chứa mọi toán tử $x \mapsto \langle u, x \rangle v$, và do đó chứa mọi toán tử hạng hữu hạn.
3. Suy ra rằng mỗi iđêan hai phía đóng $\mathcal{J} \ne \{0\}$ của $B(\ell^2)$ chứa mọi toán tử compact.
:::

::: exercise exr:fred-rank-two-spectrum {level=2}
Lấy vô hướng phức. Cho $T$ là toán tử tích phân trên $L^2[0, 1]$ với nhân $\sum_{i=1}^m a_i(x) b_i(y)$, với $a_i, b_i$ liên tục và $a_1, \dots, a_m$ độc lập tuyến tính. Cho $B_{ij} = \int_0^1 b_i a_j$, như trong Mục 9.1.

1. Chứng minh rằng $z \ne 0$ là một trị riêng của $T$ khi và chỉ khi nó là một trị riêng của ma trận $B$, với cùng số chiều của không gian riêng.
2. Phần 1 vẫn đúng trên $[0, 2\pi]$, với các tích phân trên $[0, 2\pi]$. Tìm phổ của toán tử tích phân với nhân $\cos(x - y)$ trên $L^2[0, 2\pi]$, và các không gian riêng.
:::

::: exercise exr:fred-power-compact {level=3}
Cho $X$ là một không gian Banach phức, và cho $T \in B(X)$ với $T^m$ compact với một $m \ge 1$ nào đó. Cho $z \ne 0$.

1. Tìm một toán tử $Q$, là một đa thức của $T$, với $z^m - T^m = (z - T) Q = Q (z - T)$.
2. Chứng minh rằng $z - T$ là một toán tử Fredholm với chỉ số $0$. Dùng @prop:fred-open dọc theo đường $z - t T$, $0 \le t \le 1$.
3. Suy ra rằng $z - T$ là đơn ánh khi và chỉ khi nó là toàn ánh, và rằng $\sigma(T)$ đếm được với $0$ là điểm giới hạn duy nhất có thể có của nó.
4. Trên $\ell^2 \times \ell^2$ cho $T(x, y) = (y, 0)$. Chứng minh rằng $T$ không compact, $T^2 = 0$ và $\sigma(T) = \{0\}$.
:::

::: exercise exr:fred-alternative-index {level=3}
Bài tập này chứng minh @thm:fred-alternative bằng chỉ số. Cho $T \in B(X)$ compact.

1. Chứng minh rằng ảnh của $I - T$ có đối chiều hữu hạn. Chỉ dùng @thm:fred-schauder, @thm:fred-riesz và nửa đầu của chứng minh phần 2 của @prop:fred-solvability.
2. Suy ra từ @prop:fred-open, áp dụng dọc theo đường $I - t T$, rằng $\operatorname{ind} (I - T) = 0$.
3. Suy ra phần 1 của @thm:fred-alternative.
4. Chứng minh rằng đối chiều của ảnh của $I - T$ là $\dim \ker(I - T')$, và suy ra phần 2 của @thm:fred-alternative. Kiểm tra rằng không bước nào dùng định lý này.
:::

::: exercise exr:fred-schauder-weak-star {level=3}
Bài tập này chứng minh @thm:fred-schauder bằng tôpô yếu-sao. Cho $T \in B(X, Y)$ compact, và cho $(g_n)$ là một dãy bị chặn trong $Y^*$.

1. Chứng minh rằng bao đóng $Y_0$ của $T(X)$ khả li.
2. Chứng minh rằng một dãy con $(g_{n_k})$ hội tụ tại mỗi điểm của $Y_0$. Dùng @prop:wtop-sequential.
3. Chứng minh rằng $(g_{n_k})$ hội tụ đều trên bao đóng compact của $T(\overline{B}_X)$, và suy ra rằng $(T' g_{n_k})$ hội tụ trong $X^*$.
4. Cho $S \in B(X, Y)$ với $S'$ compact. Áp dụng các phần 1 đến 3 cho $S'$, và suy ra rằng $S$ compact.
:::

::: exercise exr:fred-coordinate-projections {level=3}
Cho $X$ là $\ell^p$ với $1 \le p < \infty$, hoặc $c_0$, và cho $P_n x = (x_1, \dots, x_n, 0, \ldots)$.

1. Chứng minh rằng $P_n y \to y$ đều theo $y$ trên mỗi tập compact $L \subseteq X$.
2. Suy ra rằng mỗi $T \in B(Z, X)$ compact, với $Z$ là một không gian Banach, là giới hạn theo chuẩn của các toán tử hạng hữu hạn $P_n T$.
3. Trên $\ell^1$ cho $T x = (\sum_k x_k) e_1$. Chứng minh rằng $\lVert T - T P_n \rVert = 1$ với mỗi $n$.
:::

::: exercise exr:fred-fredholm1903 {level=4 source=fredholm1903}
Fredholm xây dựng lý thuyết của mình trên một định thức. Cho $k$ liên tục trên $[0, 1]^2$, với giá trị phức, và đặt
$$ c_n = \int_0^1 \!\! \cdots \! \int_0^1 \det \big( k(x_i, x_j) \big)_{i, j \le n} \, dx_1 \cdots dx_n , \qquad d(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} \, c_n , $$
với $c_0 = 1$.

1. Với nhân $\sum_{i=1}^m a_i(x) b_i(y)$ và ma trận $B$ của Mục 9.1, chứng minh rằng $c_n$ bằng $n!$ nhân với tổng các định thức con chính cấp $n$ của $B$. Suy ra rằng $d(\lambda) = \det(I - \lambda B)$.
2. Tính $d$ cho nhân $1 + x y$ theo hai cách.
3. Cho $|k| \le \beta$. Dùng bất đẳng thức Hadamard, $|\det(v_1, \dots, v_n)| \le \prod_i |v_i|$, chứng minh rằng $|c_n| \le n^{n/2} \beta^n$. Suy ra rằng $d$ là một hàm nguyên của $\lambda$ với mỗi nhân liên tục.
:::

::: exercise exr:fred-riesz1918 {level=4 source=riesz1918}
Cho $X$ là một không gian Banach và $T \in B(X)$ compact, với các xích $N_k$ và $R_k$ của Mục 9.4. Cho $p$ và $q$ là các số nguyên nhỏ nhất của @prop:fred-chains.

1. Chứng minh rằng $p = q$.
2. Chứng minh rằng $X = N_p \oplus R_p$, và $T$ ánh xạ $N_p$ và $R_p$ vào chính chúng.
3. Chứng minh rằng $I - T$ ánh xạ $R_p$ lên chính nó với một nghịch đảo bị chặn, và $(I - T)^p = 0$ trên $N_p$.
4. Tìm $p$, $N_p$ và $R_p$ trong @ex:fred-chains-example.
:::

::: exercise exr:fred-nystrom-compute {level=2 compute=true}
Dùng @alg:fred-nystrom với công thức hình thang cho $f - \lambda A f = 1$, với $\lambda = 1$, $2$ và $2.9$ và với $n = 10$, $100$ và $1000$ nút.

1. Lập bảng sai số tại $x = 1$. Chứng minh rằng sai số xấp xỉ $C h^2$, và tìm $C$ như một hàm của $\lambda$.
2. Giải thích vì sao sai số với $\lambda = 2.9$ lớn hơn nhiều so với $\lambda = 1$.
:::

::: exercise exr:fred-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `X` là một không gian Banach phức, cho `T : X →L[ℂ] X` compact, và cho `c ≠ 0`. Chứng minh rằng `c` là một trị riêng của `T` hoặc nằm trong tập giải, như trong @thm:fred-spectrum. Dùng `hT.hasEigenvalue_or_mem_resolventSet hc`.
:::

::: lean exr:fred-lean
:::

::: exercise exr:fred-completely-continuous {level=3}
Một toán tử $T \in B(X, Y)$ là hoàn toàn liên tục nếu $x_n \rightharpoonup x$ kéo theo $T x_n \to T x$ theo chuẩn.

1. Cho $X$ phản xạ. Chứng minh rằng mỗi $T$ hoàn toàn liên tục là compact. Dùng @thm:wtop-reflexive-ball.
2. Chứng minh rằng ánh xạ đồng nhất của $\ell^1$ hoàn toàn liên tục nhưng không compact. Dùng định lý Schur của Mục 7.2.
:::

::: exercise exr:fred-diagonal-fredholm {level=2}
1. Với ký hiệu của @exr:fred-diagonal trên $\ell^2$, chứng minh rằng $T_d$ là một toán tử Fredholm khi và chỉ khi chỉ có hữu hạn $d_n$ bằng $0$ và $\liminf |d_n| > 0$. Tìm chỉ số.
2. Chứng minh rằng $M$ trên $L^2[0, 1]$ không là một toán tử Fredholm.
:::

::: exercise exr:fred-bifurcation {level=2}
Lấy vô hướng thực và $\lambda \in \mathbb{R}$. Xét $u(x) = \lambda x \int_0^1 y \sin u(y) \, dy$ với $u \in C[0, 1]$.

1. Chứng minh rằng mỗi nghiệm có dạng $u = a x$ với $a = \lambda \varphi(a)$, trong đó $\varphi(a) = \int_0^1 y \sin(a y) \, dy$.
2. Chứng minh rằng $u = 0$ là nghiệm duy nhất khi $|\lambda| \le 3$.
3. Chứng minh rằng có một nghiệm $u \ne 0$ với mỗi $\lambda > 3$.
:::
