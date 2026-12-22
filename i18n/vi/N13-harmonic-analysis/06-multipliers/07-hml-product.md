---
title: "Nhiều tham số"
source: content/N13-harmonic-analysis/06-multipliers/07-hml-product.md
source_hash: "428e03fc"
translator: agent
reviewed_by: ""
---

Nghiệm của phương trình truyền nhiệt $\partial_t u - \Delta u = f$ trên $\mathbb{R}^n \times \mathbb{R}$ có một tỉ lệ riêng: $t$ xử sự như bình phương của $x$. Ta xét ký hiệu của nó trong mặt phẳng.

::: example ex:hml-heat (Ký hiệu của $\partial_1^2 (\partial_t - \Delta)^{-1}$)
Cho $n = 1$, và gọi $\xi_1$ và $\tau$ là các tần số của $x$ và $t$. Toán tử $\partial_1^2 (\partial_t - \partial_1^2)^{-1}$ có ký hiệu
$$ \frac{-4\pi^2 \xi_1^2}{2\pi i \tau + 4\pi^2 \xi_1^2} = - m(\xi_1, \xi_2) , \qquad m(\xi) = \frac{\xi_1^2}{\xi_1^2 + i \xi_2} , \quad \xi_2 = \frac{\tau}{2\pi} . $$ {#eq:hml-heat}
Theo quy tắc 4 phép đổi tỉ lệ theo $\tau$ không thay đổi chuẩn. Hàm $m$ trơn ở ngoài $0$, $|m| \le 1$, và $m(\lambda \xi_1, \lambda^2 \xi_2) = m(\xi)$ với $\lambda > 0$ (@fig:hml-heat). Vậy $\partial_1 m(\lambda, \lambda^2) = \lambda^{-1} \partial_1 m(1, 1)$, và $|\partial_1 m(1, 1)| = \big| \frac{2i}{(1 + i)^2} \big| = 1$. Tại điểm này $|\xi| = \lambda \sqrt{1 + \lambda^2}$. Do đó $|\xi| \, |\partial_1 m| = \sqrt{1 + \lambda^2}$, và đại lượng này không bị chặn. Điều kiện Mikhlin @eq:hml-mikhlin không đúng.
:::

::: figure fig:hml-heat {fig=n13-hml-heat width=0.62}
Môđun của $m = \xi_1^2 / (\xi_1^2 + i\xi_2)$: màu trắng là gần $0$, và sắc độ đậm nhất là gần $1$. Các đường mức là các parabol. Trên parabol nét đứt $\xi_2 = \xi_1^2$ môđun là $\frac{1}{\sqrt2}$, và đạo hàm $\partial_1 m$ có môđun $\frac{1}{|\xi_1|}$. Khi $|\xi_1|$ lớn, số này lớn hơn $\frac{1}{|\xi|}$ nhiều.
:::

Nhưng $\xi_1 \partial_1 m$ bị chặn, vì nó liên tục ở ngoài $0$ và có cùng tính bất biến như $m$. Vậy khi $\xi_1$ thay đổi theo thừa số $2$, độ thay đổi của $m$ bị chặn, và điều này cũng đúng với $\xi_2$. Ta cần một định lý xét mỗi biến theo tỉ lệ riêng của nó. Các quãng tám của $|\xi|$ nhường chỗ cho các hình chữ nhật nhị phân (@fig:hml-octaves).

::: figure fig:hml-octaves {fig=n13-hml-octaves width=0.92}
Trái: các quãng tám của mặt phẳng, với $1 \le |\xi| < 2$ được tô. Phải: các hình chữ nhật nhị phân. Hai hình được tô là $2 \le \xi_1 < 4$, $1 \le \xi_2 < 2$ trong góc phần tư thứ nhất, và $\frac14 \le |\xi_1| < \frac12$, $2 \le |\xi_2| < 4$ trong góc phần tư thứ ba.
:::

Ở đây một khoảng nhị phân là một tập $[2^j, 2^{j+1})$ hoặc $(-2^{j+1}, -2^j]$, $j \in \mathbb{Z}$, và một hình chữ nhật nhị phân là một tích $I_1 \times \dots \times I_n$ các khoảng nhị phân. Với $\beta \in \{0, 1\}^n$ đạo hàm $\partial^\beta$ có cấp nhiều nhất là một theo mỗi biến. Ta viết $d\xi_\beta$ cho tích của các $d\xi_i$ với $\beta_i = 1$, và $I_\beta$ cho tích của các $I_i$ với $\beta_i = 1$.

::: theorem thm:hml-product (Marcinkiewicz trong $\mathbb{R}^n$) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Cho $1 < p < \infty$. Cho $m$ là một hàm trên $\mathbb{R}^n$ với $|m| \le A$. Giả sử trên tập các điểm có mọi $\xi_i \ne 0$, các đạo hàm $\partial^\beta m$ tồn tại và liên tục với mọi $\beta \in \{0, 1\}^n$. Giả sử thêm rằng với mọi $\beta \ne 0$ trong $\{0, 1\}^n$ và mọi hình chữ nhật nhị phân
$$ \int_{I_\beta} |\partial^\beta m(\xi)| \, d\xi_\beta \le A \qquad \text{với mọi } \xi_i \in I_i \text{ mà } \beta_i = 0 . $$ {#eq:hml-product-condition}
Khi đó $m \in \mathcal{M}_p(\mathbb{R}^n)$ với $\lVert m \rVert_{\mathcal{M}_p} \le C_{p,n} A$. Điều này đúng với một $C_{p,n}$ khác nếu $|\xi^\beta \partial^\beta m(\xi)| \le A$ với mọi $\beta \in \{0, 1\}^n$ và mọi $\xi$ với tất cả các $\xi_i \ne 0$.
:::

Câu cuối đúng vì $\int_{I_i} |\xi_i|^{-1} d\xi_i = \log 2$. Chứng minh giống chứng minh của @thm:hml-marcinkiewicz, với hai thay đổi. Hàm bình phương phải có một mảnh cho mỗi hình chữ nhật, và các bước nhảy đến từ một tích phân của các đạo hàm hỗn hợp. Với thay đổi thứ nhất ta áp dụng các mảnh một chiều theo từng biến, và dùng các tích của những dấu ngẫu nhiên.

Với $j \in \mathbb{Z}^n$ gọi $D_j$ là toán tử có ký hiệu bằng $1$ trên tập $2^{j_i} \le |\xi_i| < 2^{j_i + 1}$, $i = 1, \dots, n$, và bằng $0$ ở mọi chỗ khác. Tập này gồm $2^n$ hình chữ nhật nhị phân.

::: lemma lem:hml-rectangles (Hàm bình phương cho các hình chữ nhật) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Cho $1 < p < \infty$. Có $c, C > 0$ chỉ phụ thuộc vào $p$ và $n$ sao cho
$$ c \lVert f \rVert_p \le \Big\lVert \Big( \sum_{j \in \mathbb{Z}^n} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le C \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) . $$ {#eq:hml-rectangles}
:::

::: proof
*Các dấu ngẫu nhiên.* Ta đánh số các hàm Rademacher của @def:hlp-rademacher bằng $\mathbb{Z}$. Với $j \in \mathbb{Z}^n$ và $t \in [0, 1)^n$ đặt $r_j(t) = r_{j_1}(t_1) \cdots r_{j_n}(t_n)$. Các hàm này trực chuẩn trong $L^2([0, 1)^n)$. Cho $F = \sum_j a_j r_j$ là một tổng hữu hạn. Ta khẳng định rằng
$$ \Big( \sum_j |a_j|^2 \Big)^{1/2} = \lVert F \rVert_2 \le B \lVert F \rVert_1 , \qquad B = B_4^{2n} , $$ {#eq:hml-signs}
với hằng số $B_4$ của @thm:hlp-khinchin. Trước hết, $\lVert F \rVert_4 \le B_4^n \lVert F \rVert_2$. Với $n = 1$ đây là bất đẳng thức Khinchin. Với $n > 1$ viết $F = \sum_l r_l(t_1) G_l(t_2, \dots, t_n)$. Bất đẳng thức Khinchin theo $t_1$ và bất đẳng thức tam giác trong $L^2([0, 1)^{n-1})$ cho
$$ \lVert F \rVert_4^4 \le B_4^4 \int \Big( \sum_l |G_l|^2 \Big)^2 \le B_4^4 \Big( \sum_l \lVert G_l \rVert_4^2 \Big)^2 , $$
và ta dùng quy nạp cho các $G_l$. Bây giờ bất đẳng thức Hölder cho $\lVert F \rVert_2 \le \lVert F \rVert_1^{1/3} \lVert F \rVert_4^{2/3} \le B_4^{2n/3} \lVert F \rVert_1^{1/3} \lVert F \rVert_2^{2/3}$, và đây là @eq:hml-signs.

*Cận trên.* Cố định $J$. Với $1 \le i \le n$ và $s \in [0, 1)$ gọi $R^{(i)}_s$ là toán tử có ký hiệu $r_l(s)$ khi $2^l \le |\xi_i| < 2^{l+1}$, $|l| \le J$, và $0$ với mọi $\xi_i$ khác. Trên đường thẳng @thm:hlp-sharp cho
$$ c_p \lVert R_s h \rVert_p \le \Big\lVert \Big( \sum_{|l| \le J} |r_l(s) D_l h|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert h \rVert_p . $$
Vậy theo quy tắc 4 toán tử $R^{(i)}_s$ có chuẩn không quá $E = C_p / c_p$ trên $L^p(\mathbb{R}^n)$. Tích $R^{(1)}_{t_1} \cdots R^{(n)}_{t_n}$ là $\sum_j r_j(t) D_j$, ở đó tổng lấy trên mọi $j$ có $|j_i| \le J$ với mỗi $i$. Theo @eq:hml-signs và bất đẳng thức Hölder theo $t$
$$ \int_{\mathbb{R}^n} \Big( \sum_j |D_j f|^2 \Big)^{p/2} dx \le B^p \int_{[0, 1)^n} \int_{\mathbb{R}^n} \Big| \sum_j r_j(t) D_j f(x) \Big|^p dx \, dt \le B^p E^{np} \lVert f \rVert_p^p . $$
Cho $J \to \infty$, và dùng sự hội tụ đơn điệu.

*Cận dưới.* Cho $f \in L^2 \cap L^p$, và cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Các ký hiệu của các $D_j$ là các hàm chỉ thị của những tập rời nhau phủ hầu hết $\mathbb{R}^n$. Vậy
$$ \Big| \int f \, \overline h \, dx \Big| = \Big| \sum_j \int D_j f \, \overline{D_j h} \, dx \Big| \le \int \Big( \sum_j |D_j f|^2 \Big)^{1/2} \Big( \sum_j |D_j h|^2 \Big)^{1/2} dx . $$
Bất đẳng thức Hölder và cận trên với $p'$ và $h$ chặn đại lượng này bởi $C \lVert (\sum_j |D_j f|^2)^{1/2} \rVert_p \lVert h \rVert_{p'}$. Theo @lem:hip-converse ta được khẳng định.
:::

::: proof (Chứng minh của @thm:hml-product)
*Chuẩn bị.* Hầu khắp nơi $m$ là tổng của các thu hẹp của nó lên $2^n$ góc tọa độ, mỗi góc ứng với một cách chọn dấu của các tọa độ. Các phép phản xạ theo từng tọa độ không làm thay đổi chuẩn và các giả thiết. Vậy ta có thể giả sử $m = 0$ ở ngoài $(0, \infty)^n$. Với một hình chữ nhật $R$ gọi $S_R$ là toán tử có ký hiệu $1_R$. Ta cần @lem:hlp-intervals cho các hình chữ nhật bị chặn $R_1, \dots, R_N$ có các cạnh song song với các trục:
$$ \Big\lVert \Big( \sum_l |S_{R_l} f_l|^2 \Big)^{1/2} \Big\rVert_p \le C \, \Big\lVert \Big( \sum_l |f_l|^2 \Big)^{1/2} \Big\rVert_p , $$ {#eq:hml-rectangle-list}
ở đó $C$ chỉ phụ thuộc vào $p$ và $n$. Điều này suy ra từ bổ đề áp dụng lần lượt cho từng biến, với các biến khác cố định, và từ định lý Tonelli.

*Một hình chữ nhật.* Cho $R = I_1 \times \dots \times I_n$ với $I_i = [a_i, b_i)$, $a_i = 2^{j_i}$ và $b_i = 2a_i$. Trên bao đóng của $R$ các $\partial^\beta m$ liên tục. Áp dụng định lý cơ bản của giải tích theo từng biến, với $\xi \in R$ ta được
$$ m(\xi) = \sum_{\beta \in \{0, 1\}^n} \int_{\{\eta_\beta : \, a_i \le \eta_i \le \xi_i\}} \partial^\beta m(\eta_\beta, a) \, d\eta_\beta . $$ {#eq:hml-mixed}
Ở đây $(\eta_\beta, a)$ có các tọa độ $\eta_i$ khi $\beta_i = 1$ và $a_i$ khi $\beta_i = 0$, và số hạng với $\beta = 0$ là $m(a)$. Số $\xi_i$ chỉ xuất hiện qua phép cắt $\eta_i \le \xi_i$. Vậy xét như một hàm của $\xi \in R$, số hạng ứng với $\beta$ là một tích phân theo $\eta_\beta$. Hàm dưới dấu tích phân là $\partial^\beta m(\eta_\beta, a)$ nhân với hàm chỉ thị của
$$ R(\beta, \eta_\beta) = \{\xi \in R : \xi_i \ge \eta_i \text{ nếu } \beta_i = 1\} . $$

*Các ký hiệu đơn giản.* Cho $k \ge 1$. Ta chia bao đóng của $I_\beta$ thành $2^{k|\beta|}$ hình hộp $Q$ bằng nhau, và chọn trong mỗi hình hộp một điểm $\eta_Q$ mà tại đó $|\partial^\beta m(\cdot, a)|$ nhỏ nhất. Với $\xi \in R$ đặt
$$ m_k(\xi) = \sum_\beta \sum_Q \partial^\beta m(\eta_Q, a) \, |Q| \, 1_{R(\beta, \eta_Q)}(\xi) , \qquad \sum_\beta \sum_Q |\partial^\beta m(\eta_Q, a)| \, |Q| \le 2^n A . $$ {#eq:hml-mixed-steps}
Công thức thứ hai đúng do cách chọn $\eta_Q$ và @eq:hml-product-condition. Ta làm điều này với các hình chữ nhật có $|j_i| \le k$ với mọi $i$, và đặt $m_k = 0$ ở mọi chỗ khác. Các tổng $m_k(\xi)$ là các tổng Riemann của @eq:hml-mixed, nên $m_k \to m$ tại mỗi điểm của $(0, \infty)^n$. Theo quy tắc 5 chỉ cần chặn $\lVert m_k \rVert_{\mathcal{M}_p}$ bởi $CA$.

*Mọi hình chữ nhật.* Trên mỗi $R$ ta có $m_k = \sum_l \delta_{R,l} 1_{R_l}$, với $R_l \subset R$ và $\sum_l |\delta_{R,l}| \le 2^n A$. Đây là @eq:hml-steps với $2^n A$ thay cho $2A$. Đặt $f_R = S_R f$ và $g_R = S_R T_{m_k} f$. Như trong @eq:hml-weights, bất đẳng thức Cauchy-Schwarz và @eq:hml-rectangle-list cho
$$ \Big\lVert \Big( \sum_R |g_R|^2 \Big)^{1/2} \Big\rVert_p \le 2^n A C \, \Big\lVert \Big( \sum_R |f_R|^2 \Big)^{1/2} \Big\rVert_p . $$
Gọi $F$ là hàm có biến đổi $1_{(0, \infty)^n} \hat f$. Ký hiệu $m_k$ là một tổng hữu hạn các phép cắt, nên $T_{m_k} f \in L^2 \cap L^p$ theo @prop:hml-polygon. Với $R$ ứng với bộ số $j$ ta có $D_j F = f_R$ và $D_j T_{m_k} f = g_R$. Mệnh đề đó cũng cho $\lVert F \rVert_p \le C \lVert f \rVert_p$. Vậy áp dụng @lem:hml-rectangles cho $T_{m_k} f$ và cho $F$ ta được $\lVert T_{m_k} f \rVert_p \le CA \lVert f \rVert_p$.
:::

Với $n \le 2$ điều kiện @eq:hml-mikhlin kéo theo điều kiện cuối của @thm:hml-product, vì $|\xi_i| \le |\xi|$ và $[\frac n2] + 1 = n$. Với $n \ge 3$ không định lý nào chứa định lý kia. Định lý Mikhlin chỉ cần $[\frac n2] + 1$ đạo hàm, nhưng mỗi đạo hàm phải không quá một hằng số nhân với $|\xi|^{-|\beta|}$. Còn @thm:hml-product cần $n$ đạo hàm, mỗi biến một đạo hàm, nhưng chỉ cần $|\xi^\beta \partial^\beta m|$ bị chặn.

Với ký hiệu $m$ của @ex:hml-heat các hàm $\xi_1 \partial_1 m$, $\xi_2 \partial_2 m$ và $\xi_1 \xi_2 \partial_1 \partial_2 m$ bất biến qua $(\xi_1, \xi_2) \mapsto (\lambda \xi_1, \lambda^2 \xi_2)$ và liên tục ở ngoài $0$. Vậy chúng bị chặn bởi các giá trị của chúng trên đường cong compact $\xi_1^4 + \xi_2^2 = 1$. Theo @thm:hml-product $m$ là một nhân tử với $1 < p < \infty$, và
$$ \lVert \partial_1^2 u \rVert_p \le C_p \lVert \partial_t u - \partial_1^2 u \rVert_p , \qquad \lVert \partial_t u \rVert_p \le (1 + C_p) \lVert \partial_t u - \partial_1^2 u \rVert_p $$ {#eq:hml-heat-estimate}
với $u \in \mathcal{S}(\mathbb{R}^2)$. Trong @exr:hml-heat ta xét trường hợp $\mathbb{R}^n \times \mathbb{R}$.

::: check chk:hml-product
1. Hàm $m(\xi) = \operatorname{sgn}(\xi_1) \operatorname{sgn}(\xi_2)$ có thỏa mãn các giả thiết của @thm:hml-product không? Của @thm:hml-mikhlin thì sao?
2. Hàm $m(\xi) = \operatorname{sgn}(\xi_1 - \xi_2)$ có thỏa mãn các giả thiết của @thm:hml-product không? Nó có phải là một nhân tử không?
3. Tìm $\lambda$ sao cho $(\lambda \xi_1, \lambda^2 \xi_2)$ nằm trên đường cong $\xi_1^4 + \xi_2^2 = 1$, với $\xi = (1, 0)$ và với $\xi = (0, 4)$.
:::
