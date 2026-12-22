---
title: "Bài tập"
source: content/N11-elliptic-equations/04-l2-regularity/exercises.md
source_hash: "d88818cc"
translator: agent
reviewed_by: ""
---

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $D_k^h$ là tỉ sai phân @eq:edq-quotient.

::: exercise exr:edq-square-root {level=1}
Hãy tính tỉ sai phân $D^h u$ của $u(x) = x |x|$ trên $\mathbb{R}$ với $h > 0$. Hãy chứng tỏ rằng nó hội tụ đều tới $2 |x|$. Theo nghĩa yếu, $u$ có đạo hàm cấp hai nào?
:::

::: exercise exr:edq-angles {level=1}
Cho $s$ là hàm góc @eq:edq-corner. Với những góc $\omega$ nào thì $\nabla s$ liên tục trên bao đóng của $S_\omega$? Với những góc nào thì $s \in H^3(S_\omega)$? Đừng quên các góc mà với chúng $s$ là một đa thức.
:::

::: exercise exr:edq-saddle {level=1}
Hãy tính cả hai vế của @eq:edq-caccioppoli với $u = x_1^2 - x_2^2$, $A = I$, $f = 0$, $m = 0$, $\rho = r$ và $R = 2r$ trong mặt phẳng. Vế phải lớn hơn bao nhiêu lần?
:::

::: exercise exr:edq-line {level=1}
Cho $f \in L^2(0, 1)$, và cho $u \in H_0^1(0, 1)$ là nghiệm yếu của $-u'' = f$. Hãy chứng tỏ trực tiếp từ định nghĩa của đạo hàm yếu rằng $u' \in H^1(0, 1)$. Sau đó hãy tìm $u$ với $f(x) = x^{-1/4}$, và xét xem có $u \in C^2[0, 1]$ hay không.
:::

::: exercise exr:edq-fourier {level=2}
Hãy chứng minh phần 2 của @prop:edq-quotients với $U = \mathbb{R}^n$ và $p = 2$ bằng biến đổi Fourier. Chỉ giả thiết cận đó với một dãy $h_j \to 0$. Hãy chứng tỏ thêm rằng $\lVert D_k^h u \rVert \to \lVert \partial_k u \rVert$ khi $h \to 0$ nếu $\partial_k u \in L^2(\mathbb{R}^n)$.
:::

::: exercise exr:edq-rectangle {level=2}
Cho $U = (0, a) \times (0, b)$. Hãy chứng minh $\int_U |D^2 u|^2 \, dx = \int_U (\Delta u)^2 \, dx$ với mọi $u \in H^2(U) \cap H_0^1(U)$. Trước hết hãy lấy một tổng hữu hạn các tích của hàm sin.
:::

::: exercise exr:edq-liouville {level=2}
Cho $u$ là một hàm điều hòa bị chặn trên $\mathbb{R}^n$. Hãy dùng bất đẳng thức Caccioppoli cho $u$ và cho các đạo hàm của nó để chứng tỏ rằng $u$ là hằng số.
:::

::: exercise exr:edq-lipschitz-wall {level=2}
Hãy giải $-(a u')' = 0$ trên $(0, 1)$ với $u(0) = 0$, $u(1) = 1$ và $a(x) = 1 + |x - \frac12|$. Hãy chứng tỏ rằng $u \in H^2(0, 1)$, rằng $u$ không thuộc lớp $C^2$, và rằng $u \notin H^3(0, 1)$. Ví dụ này bổ sung cho định lý nào của chương?
:::

::: exercise exr:edq-neumann {level=2}
Cho $U = \{ x_n > 0 \}$ và $f \in L^2(U)$, và cho $u \in H^1(U)$ thỏa mãn $\int_U (\nabla u \cdot \nabla v + uv) \, dx = \int_U f v \, dx$ với mọi $v \in H^1(U)$.

1. Lấy $v = -D_l^{-h} D_l^h u$ với $l < n$ làm hàm thử, và chứng tỏ $\lVert \partial_l \nabla u \rVert \le \lVert f \rVert$.
2. Hãy chứng tỏ rằng $u \in H^2(U)$ và rằng $\partial_n u = 0$ trên $\partial U$ theo nghĩa vết.
:::

::: exercise exr:edq-hole {level=3}
Cho $n \ge 2$, cho $A$ thỏa mãn @eq:ewk-elliptic trên $B_R$, và cho $u \in H^1(B_R)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = 0$. Ma trận $A$ chỉ được giả thiết là đo được.

1. Hãy chứng tỏ rằng có một hằng số $C_1$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$, với $\int_{B_\rho} |\nabla u|^2 \, dx \le C_1 \int_{B_{2\rho} \setminus B_\rho} |\nabla u|^2 \, dx$ khi $2\rho \le R$.
2. Cộng $C_1 \int_{B_\rho} |\nabla u|^2 \, dx$ vào hai vế ("lấp lỗ hổng"). Hãy suy ra rằng có $C$ và $\alpha > 0$ với
$$ \int_{B_r} |\nabla u|^2 \, dx \le C \Big( \frac rR \Big)^{2\alpha} \int_{B_R} |\nabla u|^2 \, dx \qquad (0 < r \le R) . $$
:::

::: exercise exr:edq-curvature-neumann {level=3}
Cho $U \subset \mathbb{R}^2$ bị chặn với biên thuộc lớp $C^2$, và cho $v$ thuộc lớp $C^3$ trên $\bar U$ với $\partial_\nu v = 0$ trên $\partial U$. Hãy chứng tỏ rằng @eq:edq-curvature đúng khi thay $\partial_\nu v$ bằng đạo hàm theo hướng tiếp tuyến $\partial_\tau v$. Từ đó suy ra điều gì cho bài toán Neumann trong các miền lồi?
:::

::: exercise exr:edq-mixed {level=3}
Tại đỉnh của một hình quạt $S_\omega$, cho $u = 0$ trên cạnh $\theta = 0$ và $\partial_\nu u = 0$ trên cạnh $\theta = \omega$. Hãy tìm hàm điều hòa $r^\beta g(\theta)$ thỏa mãn các điều kiện này và số $\beta > 0$ nhỏ nhất. Với những $\omega$ nào thì hàm này thuộc $H^2(S_\omega)$? Điều gì xảy ra trên một cạnh thẳng ($\omega = \pi$) mà ở đó điều kiện chuyển từ loại này sang loại kia?
:::

::: exercise exr:edq-drift {level=3}
Cho $b$ đo được với $|b| \le M$ trong hình cầu $B_R$, và cho $u \in H^1(B_R)$ là một nghiệm yếu của $-\Delta u + b \cdot \nabla u = 0$. Hãy chứng tỏ rằng
$$ \int_{B_{R/2}} |D^2 u|^2 \, dx \le C \Big( M^2 + \frac{1}{R^2} \Big) \int_{B_R} |\nabla u|^2 \, dx $$
với một hằng số $C$ chỉ phụ thuộc vào $n$. Chỉ dùng @thm:edq-interior cho việc các đạo hàm cấp hai tồn tại, và dùng @lem:ewk-hessian cho cận. Sau đó hãy cho một ví dụ với số chiều $1$ và $u \notin H^3$ trong hình cầu nhỏ hơn.
:::

::: exercise exr:edq-plate {level=3}
Cho $U$ bị chặn, $f \in L^2(U)$, và cho $u \in H_0^2(U)$ là nghiệm yếu của $\Delta^2 u = f$ cho tấm bị ngàm (@prop:ewk-plate). Hãy chứng tỏ rằng $u \in H^4(V)$ với mỗi $V \Subset U$. Trước hết hãy xét $w = \Delta u$, hàm này chỉ thuộc $L^2(U)$, và làm trơn nó.
:::

::: exercise exr:edq-nirenberg {level=4 source=nirenberg1955}
Nirenberg dùng tỉ sai phân cho các phương trình có cấp chẵn $2m$ bất kỳ. Cho $W$ bị chặn và mở, và cho $a_{\alpha\gamma}$ bị chặn và Lipschitz trên $\mathbb{R}^n$ với $|\alpha| = |\gamma| = m$. Đặt $a(u, v) = \sum_{\alpha, \gamma} \int a_{\alpha\gamma} \, \partial^\alpha u \, \partial^\gamma v \, dx$, và giả sử có bất đẳng thức Gårding $a(v, v) \ge c_0 \lVert v \rVert_{H^m}^2 - C_0 \lVert v \rVert^2$ với mọi $v \in H_0^m(W)$, trong đó $c_0 > 0$. Cho $f \in L^2(W)$, và cho $u \in H^m(W)$ thỏa mãn $a(u, v) = \int_W f v \, dx$ với mọi $v \in H_0^m(W)$.

1. Cho $\zeta \in C_c^\infty(W)$ và $w = \zeta u$. Hãy chứng tỏ $|a(w, v)| \le K \lVert v \rVert_{H^{m-1}}$ với mọi $v \in H_0^m(W)$, trong đó $K = C ( \lVert u \rVert_{H^m(W)} + \lVert f \rVert_{L^2(W)} )$.
2. Lấy $v = D_k^{-h} D_k^h w$ làm hàm thử, và chặn $\lVert D_k^h w \rVert_{H^m}$ bằng một hằng số không phụ thuộc vào $h$.
3. Hãy suy ra rằng $u \in H^{m+1}(V)$ với mỗi $V \Subset W$.
:::

::: exercise exr:edq-polygon {level=4 source=grisvard1985}
Đây là bước đầu tiên của lý thuyết Grisvard cho các đa giác. Cho $\pi < \omega < 2\pi$ và $\alpha = \frac\pi\omega$. Cho $f \in L^2(S_\omega)$, và cho $u \in H_0^1(S_\omega)$ là nghiệm yếu của $-\Delta u = f$. Giả sử $u = 0$ khi $r > \frac12$. Hãy chứng tỏ rằng có một số $c$ với $u - c \, s \in H^2(S_\omega)$.

1. Đặt $\beta_j = j\alpha$, và khai triển $u = \sum_j u_j(r) \sin \beta_j \theta$, và khai triển $f$ theo cùng cách đó. Đặt $r = e^t$, $u_j = r y_j$ và $g_j = r f_j$. Hãy chứng tỏ $\big( (\partial_t + 1)^2 - \beta_j^2 \big) y_j = -g_j$.
2. Hãy dùng biến đổi Fourier theo $t$ để tìm một nghiệm $\tilde y_j \in L^2(\mathbb{R})$, với các cận cho $\beta_j^2 \tilde y_j$, $\beta_j \tilde y_j'$ và $\tilde y_j''$ trong $L^2(\mathbb{R})$ không phụ thuộc vào $j$.
3. Hãy chứng tỏ $\tilde y_j = y_j$ với $j \ge 2$. Với $j = 1$ có gì khác?
:::

::: exercise exr:edq-grading {level=2 compute=true}
1. Hãy tìm số mũ $\alpha$ tại góc trong của miền hình chữ L từ các sai số năng lượng của các lưới đều trong @ex:edq-rates.
2. Từ @eq:edq-graded, bạn dự đoán cấp nào trong chuẩn năng lượng với $1 < g < \frac32$? Hãy tính các sai số với $g = 1.25$ và $g = 1.5$ bằng các hàm của `examples/N11/regularity`, rồi so sánh.
:::

::: exercise exr:edq-lean-parts {level=2 lean=true}
Hãy chứng minh trong Lean quy tắc @eq:edq-parts trên các số nguyên với bước $1$. Nếu $v \colon \mathbb{Z} \to \mathbb{R}$ bằng $0$ ngoài một tập hữu hạn, thì $\sum_x u(x) ( v(x + 1) - v(x) ) = \sum_x v(x) ( u(x - 1) - u(x) )$ với mọi $u \colon \mathbb{Z} \to \mathbb{R}$. Hãy dùng `finsum`.
:::

## Thảo luận

- Vì sao chỉ một con số tại mỗi điểm, tức là Laplacian, đủ để kiểm soát mọi đạo hàm cấp hai, nhưng chỉ theo trung bình?
- Những bước nào trong chứng minh của @thm:edq-interior sai với phương trình sóng, và những bước nào sai với phương trình nhiệt?
- Một kỹ sư nói: "Tôi làm mịn lưới ở khắp nơi cho tới khi sai số đủ nhỏ." Khi nào việc này là lãng phí, và làm sao thấy được điều đó từ các số đã tính?
- Dự án: cắt một hình chữ L từ một tấm cao su hoặc vải, rồi kéo ở hai đầu. Những nếp gấp hay vết rách đầu tiên xuất hiện ở đâu? Hãy làm lại với góc trong được bo tròn.
