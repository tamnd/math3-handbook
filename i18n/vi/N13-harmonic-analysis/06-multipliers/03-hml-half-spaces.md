---
title: "Nửa đường thẳng và đa giác"
source: content/N13-harmonic-analysis/06-multipliers/03-hml-half-spaces.md
source_hash: "b0e788dd"
translator: agent
reviewed_by: ""
---

Biến đổi Hilbert có ký hiệu $-i \operatorname{sgn} \xi$. Vậy $\frac12 (I + iH)$ có ký hiệu $\frac12 (1 + \operatorname{sgn} \xi)$, bằng $1$ với $\xi > 0$ và bằng $0$ với $\xi < 0$ (@ex:hht-half-line). Các quy tắc dời phép cắt này đến mọi chỗ theo mọi hướng, và các tích của những phép cắt cho các đa giác.

::: proposition prop:hml-polygon (Nửa không gian, khoảng, đa giác) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$, và gọi $N_p$ là chuẩn của $H$ trên $L^p(\mathbb{R})$.

1. Hàm chỉ thị của một nửa không gian $\{\xi : a \cdot \xi > r\}$ với $a \in \mathbb{R}^n$, $a \ne 0$ và $r \in \mathbb{R}$ có chuẩn không quá $\frac12 (1 + N_p)$ trong $\mathcal{M}_p(\mathbb{R}^n)$.
2. Hàm chỉ thị của một khoảng bị chặn có chuẩn không quá $N_p$ trong $\mathcal{M}_p(\mathbb{R})$. Với một hình hộp có các cạnh song song với các trục trong $\mathbb{R}^n$ chuẩn không quá $N_p^n$.
3. Hàm chỉ thị của một tập là giao của $k$ nửa không gian có chuẩn không quá $\big( \frac12 (1 + N_p) \big)^k$.

Biên của các tập có thể thuộc chúng hoặc không.
:::

::: proof
Các biên có độ đo $0$, và điều này chứng minh khẳng định cuối.

*Phần 1.* Có một ma trận khả nghịch $L$ sao cho tọa độ thứ nhất của $L\xi$ là $a \cdot \xi$. Vậy ký hiệu là $m(L\xi - (r, 0, \dots, 0))$ với $m(\eta) = 1_{(0, \infty)}(\eta_1)$. Theo quy tắc 4 của @prop:hml-rules chuẩn của nó không quá chuẩn của $1_{(0, \infty)}$ trên đường thẳng. Toán tử $\frac12 (I + iH)$ có chuẩn không quá $\frac12 (1 + N_p)$.

*Phần 2.* Với $c \in \mathbb{R}$ toán tử $M_c H M_{-c}$ có ký hiệu $-i \operatorname{sgn}(\xi - c)$ và chuẩn $N_p$. Với một khoảng có các đầu mút $c < d$ ta có hầu khắp nơi
$$ 1_{(c, d)}(\xi) = \tfrac12 \big( \operatorname{sgn}(\xi - c) - \operatorname{sgn}(\xi - d) \big) , \qquad T_{1_{(c, d)}} = \tfrac i2 \big( M_c H M_{-c} - M_d H M_{-d} \big) . $$ {#eq:hml-interval}
Bất đẳng thức tam giác cho $\frac12 (N_p + N_p) = N_p$. Hàm chỉ thị của một hình hộp là tích của $n$ hàm của một tọa độ, nên quy tắc 1 và quy tắc 4 cho $N_p^n$.

*Phần 3.* Hàm chỉ thị là tích của $k$ hàm chỉ thị như trong phần 1. Dùng quy tắc 1.
:::

Các cận không phụ thuộc vào độ dài hay vị trí của khoảng, và cũng không phụ thuộc vào độ lớn và hình dạng của đa giác. @fig:hml-polygon cho thấy một hình lục giác, với cận $\big( \frac12 (1 + N_p) \big)^6$.

::: figure fig:hml-polygon {fig=n13-hml-polygon width=0.75}
Trái: các tần số trong một nửa mặt phẳng. Chuẩn của phép cắt này trong $\mathcal{M}_p$ không quá $\frac12 (1 + N_p)$. Phải: một hình lục giác là giao của sáu nửa mặt phẳng, nên ký hiệu của nó là tích của sáu phép cắt.
:::

::: pitfall
Số cạnh thì có ảnh hưởng. Các đa giác đều có $k$ cạnh dần tới một hình tròn khi $k \to \infty$. Nhưng với $p \ne 2$ ta có $N_p > 1$, và cận của phần 3 tiến tới vô cực. Vậy quy tắc 5 không cho điều gì về hình tròn.
:::

Trên đường thẳng ta có thể cộng các phép cắt thay vì nhân chúng. Với một hàm $m$ trên $\mathbb{R}$ gọi $V(m)$ là cận trên đúng của $\sum_{i=1}^N |m(t_i) - m(t_{i-1})|$ trên mọi danh sách hữu hạn $t_0 < \dots < t_N$ các số thực. Nếu $V(m) < \infty$, thì các giới hạn $m(-\infty)$ và $m(\infty)$ tồn tại. Trong trường hợp này phần thực và phần ảo của $m$ có biến phân bị chặn trên mỗi khoảng theo nghĩa của @def:bv-bounded-variation. Theo @thm:bv-jordan chúng là hiệu của các hàm đơn điệu, nên $m$ liên tục ở ngoài một tập đếm được.

::: proposition prop:hml-bounded-variation (Biến phân bị chặn) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$, và cho $m$ là một hàm trên $\mathbb{R}$ với $V(m) < \infty$. Khi đó
$$ \lVert m \rVert_{\mathcal{M}_p} \le \tfrac12 \, |m(-\infty) + m(\infty)| + \tfrac12 \, N_p \, V(m) . $$ {#eq:hml-bounded-variation}
:::

::: proof
Với $k \ge 1$ đặt $t_i = i 2^{-k}$ với $|i| \le 4^k$. Cho hàm $m_k$ bằng $m(-\infty)$ ở bên trái điểm đầu tiên, bằng $m(t_i)$ trên $[t_i, t_{i+1})$, và bằng $m(\infty)$ ở bên phải điểm cuối cùng, kể cả điểm này. Nếu $m$ liên tục tại $\xi$, thì $m_k(\xi) \to m(\xi)$. Tập các điểm $\xi$ khác đếm được. Vậy $m_k \to m$ hầu khắp nơi, và các giá trị của $m$ tại các bước nhảy của nó không có vai trò gì.

Gọi $\delta_i$ là bước nhảy của $m_k$ tại $t_i$. Khi đó $\sum_i |\delta_i| \le V(m)$ và $\sum_i \delta_i = m(\infty) - m(-\infty)$. Hầu khắp nơi $1_{[t, \infty)}(\xi) = \frac12 + \frac12 \operatorname{sgn}(\xi - t)$. Do đó
$$ m_k(\xi) = m(-\infty) + \sum_i \delta_i \, 1_{[t_i, \infty)}(\xi) = \tfrac12 \big( m(-\infty) + m(\infty) \big) + \tfrac12 \sum_i \delta_i \operatorname{sgn}(\xi - t_i) . $$
Mỗi hàm $\operatorname{sgn}(\xi - t_i)$ có chuẩn $N_p$. Vậy $\lVert m_k \rVert_{\mathcal{M}_p}$ không quá vế phải của @eq:hml-bounded-variation, với mọi $k$. Quy tắc 5 cho khẳng định.
:::

Với một khoảng $V(m) = 2$, và các giới hạn là $0$. Vậy @eq:hml-bounded-variation lại cho $N_p$. Nếu $m$ có đạo hàm liên tục, thì $V(m) = \int |m'| \, d\xi$.

Điều kiện $V(m) < \infty$ không phải là điều kiện cần. Ký hiệu tiếp theo có môđun $1$ và biến phân vô hạn, và nó là một nhân tử trên đường thẳng.

::: example ex:hml-wave (Ký hiệu của phương trình sóng)
Cho $m(\xi) = e^{i|\xi|}$ và $\tau = \frac{1}{2\pi}$. Trên đường thẳng $m(\xi) = \cos \xi + i \operatorname{sgn} \xi \, \sin \xi$. Các ký hiệu $\cos \xi$ và $\sin \xi$ là $\frac12 (e^{2\pi i \tau \xi} + e^{-2\pi i \tau \xi})$ và $\frac{1}{2i} (e^{2\pi i \tau \xi} - e^{-2\pi i \tau \xi})$, còn $i \operatorname{sgn} \xi$ là $-1$ lần ký hiệu của $H$. Vậy
$$ T_m f(x) = \tfrac12 \big( f(x + \tau) + f(x - \tau) \big) - \tfrac{1}{2i} \big( Hf(x + \tau) - Hf(x - \tau) \big) . $$ {#eq:hml-wave}
Do đó $\lVert T_m f \rVert_p \le (1 + N_p) \lVert f \rVert_p$ với $1 < p < \infty$. Trong $\mathbb{R}^n$ với $n \ge 2$ ký hiệu $e^{i|\xi|}$ là một nhân tử chỉ khi $p = 2$ [@peral1980]. Ta phát biểu điều này mà không chứng minh; bài báo của Peral tìm ra các số mũ chính xác cho phương trình sóng. Các sóng từ mọi điểm của một mặt cầu gặp nhau tại tâm của nó vào cùng một thời điểm, và ở đó nghiệm lớn.
:::

::: check chk:hml-half-spaces
1. Cho $m = 2$ trên $[0, 1)$, $m = 5$ trên $[1, 3)$ và $m = 0$ ở mọi chỗ khác. Tìm cận của @eq:hml-bounded-variation.
2. Vì sao chuẩn của $1_{[c, d]}$ trong $\mathcal{M}_p(\mathbb{R})$ là như nhau với mọi $c < d$?
3. Chặn chuẩn của hàm chỉ thị của một hình tam giác trong mặt phẳng, và của mặt phẳng bỏ đi một hình tam giác.
:::
