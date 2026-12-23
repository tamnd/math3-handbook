---
title: "Nguyên lý cực đại"
source: content/N9-partial-differential-equations/05-heat-equation/05-pht-maximum.md
source_hash: "1a47f49f"
translator: agent
reviewed_by: ""
---

## Giá trị lớn nhất nằm ở đâu

Một tấm phẳng có hình dạng $U$. Tại mép và tại thời điểm ban đầu, nhiệt độ của nó không vượt quá $M$, và nó không có nguồn nhiệt. Liệu một điểm bên trong có bao giờ nóng hơn $M$ không? Không: tại một điểm nóng nhất bên trong, $\Delta u \le 0$, nên nhiệt độ ở đó không tăng. Để phát biểu chính xác điều này, ta cần phần biên trong không gian và thời gian nơi dữ kiện được cho.

::: definition def:pht-cylinder (Hình trụ không-thời gian)
Cho $U \subset \mathbb{R}^n$ mở và bị chặn, và cho $T > 0$. **Hình trụ không-thời gian** trên $U$ là tập $U_T = U \times (0, T]$. Bao đóng của nó là $\overline U \times [0, T]$.
:::

::: lean def:pht-cylinder
:::

::: definition def:pht-parabolic-boundary (Biên parabolic)
**Biên parabolic** của $U_T$ là
$$ \Gamma_T = \overline{U_T} \setminus U_T = \big( \overline U \times \{0\} \big) \cup \big( \partial U \times [0, T] \big) . $$ {#eq:pht-parabolic-boundary}
:::

::: lean def:pht-parabolic-boundary
:::

Mặt trên $U \times \{T\}$ thuộc $U_T$: tại thời điểm cuối cùng, phương trình vẫn còn đúng (@fig:pht-boundary).

::: figure fig:pht-boundary {fig=n9-pht-boundary width=0.7}
Hình trụ không-thời gian $U_T$ trên khoảng $U = (0, 1)$, với $T = 1$. Biên parabolic $\Gamma_T$ là đường đậm: mặt đáy và hai cạnh bên. Mặt trên mở, vẽ nét đứt, thuộc $U_T$. Tại một điểm giá trị lớn nhất $P$ bên trong hình trụ ta có $u_t = 0$, và tại một điểm giá trị lớn nhất $Q$ trên mặt trên ta có $u_t \ge 0$.
:::

::: theorem thm:pht-maximum (Nguyên lý cực đại yếu) {lean="none: Mathlib has no weak maximum principle for the heat equation on a cylinder"}
Cho $U$ bị chặn và mở, và cho $u$ liên tục trên $\overline{U_T}$. Giả sử $u_t$, $u_{x_i}$ và $u_{x_i x_j}$ tồn tại và liên tục trên $U_T$, trong đó $u_t$ trên mặt trên $t = T$ là đạo hàm bên trái. Nếu $u_t \le \Delta u$ trên $U_T$ thì
$$ \max_{\overline{U_T}} u = \max_{\Gamma_T} u . $$ {#eq:pht-maximum}
Nếu $u_t \ge \Delta u$ thì điều tương tự đúng với cực tiểu thay cho cực đại.
:::

::: proof
Cả hai giá trị lớn nhất đều tồn tại, vì $\overline{U_T}$ và $\Gamma_T$ compact. Kế hoạch: làm cho bất đẳng thức trở thành ngặt bằng một thay đổi nhỏ của $u$, xét một điểm lớn nhất, rồi bỏ thay đổi đó đi.

Cho $\varepsilon > 0$ và $v(x, t) = u(x, t) - \varepsilon t$. Khi đó $v_t - \Delta v = u_t - \Delta u - \varepsilon < 0$ trên $U_T$. Giả sử $v$ đạt giá trị lớn nhất trên $\overline{U_T}$ tại một điểm $(x_0, t_0) \in U_T$. Hàm $v(\cdot, t_0)$ đạt cực đại trên tập mở $U$ tại $x_0$, nên mỗi $v_{x_i x_i}(x_0, t_0) \le 0$, và $\Delta v(x_0, t_0) \le 0$. Với $t < t_0$ ta có $v(x_0, t) \le v(x_0, t_0)$, nên các tỉ sai phân bên trái đều $\ge 0$, và $v_t(x_0, t_0) \ge 0$. Gộp lại, $v_t - \Delta v \ge 0$ tại điểm này, mâu thuẫn.

Vậy $v$ đạt giá trị lớn nhất trên $\Gamma_T$. Trên $\overline{U_T}$ ta được $u \le v + \varepsilon T \le \max_{\Gamma_T} v + \varepsilon T \le \max_{\Gamma_T} u + \varepsilon T$. Cho $\varepsilon \to 0$. Điều này cho chiều $\le$ trong @eq:pht-maximum, còn chiều $\ge$ là hiển nhiên. Với cực tiểu, hãy dùng $-u$.
:::

::: corollary cor:pht-uniqueness-bounded (Tính duy nhất và tính ổn định trên một tập bị chặn) {lean="none: needs the weak maximum principle for the heat equation, which Mathlib does not have"}
Cho $u_1, u_2$ có độ chính quy như trong @thm:pht-maximum. Giả sử $\partial_t u_i = \Delta u_i + f_i$ trên $U_T$, và $u_i = g_i$ trên $\Gamma_T$, với $|f_1 - f_2| \le F$.

1. $\displaystyle \max_{\overline{U_T}} |u_1 - u_2| \le \max_{\Gamma_T} |g_1 - g_2| + T F$.
2. Nếu $f_1 = f_2$ và $g_1 = g_2$ thì $u_1 = u_2$.
3. Nếu $f_1 \le f_2$ và $g_1 \le g_2$ thì $u_1 \le u_2$.
:::

::: proof
Đặt $w = u_1 - u_2$, khi đó $w_t - \Delta w = f_1 - f_2$. Hàm $w - Ft$ thỏa mãn $(w - Ft)_t - \Delta (w - Ft) \le 0$. Theo định lý, $w - Ft \le \max_{\Gamma_T} (w - Ft) \le \max_{\Gamma_T} |g_1 - g_2|$, nên $w \le \max_{\Gamma_T} |g_1 - g_2| + TF$. Điều tương tự đúng với $-w$, và ta được phần 1. Phần 2 là trường hợp $F = 0$ với dữ kiện bằng nhau. Trong phần 3, $w_t \le \Delta w$ và $w \le 0$ trên $\Gamma_T$, nên $w \le 0$ ở mọi nơi.
:::

Sự tồn tại nghiệm với $U$ tổng quát cần những công cụ khác, và Chương 7 sẽ cung cấp chúng. Nhờ phần 3, ta có thể so sánh một nghiệm chưa biết với một nghiệm đã biết.

::: example ex:pht-rod (Một thanh giữa hai đầu lạnh)
Một thanh $0 < x < 1$ có giá trị ban đầu $g$ với $0 \le g \le M$ và $g(0) = g(1) = 0$, và hai đầu của nó luôn ở $0$. Thanh nguội nhanh đến mức nào? Hàm
$$ w(x, t) = \sqrt2 \, M e^{-\pi^2 t/4} \cos\Big( \frac\pi2 \Big( x - \frac12 \Big) \Big) $$
giải $w_t = w_{xx}$. Trên $[0, 1]$ góc không vượt quá $\frac\pi4$, nên cosin ít nhất bằng $\frac{1}{\sqrt2}$. Vậy $w \ge M \ge g$ tại $t = 0$, và $w \ge 0$ tại hai đầu. Theo phần 3, $0 \le u \le w \le \sqrt2 \, M e^{-\pi^2 t/4}$ với mọi nghiệm $u$. Với $M = 1$, thanh lạnh hơn $0.01$ ở mọi nơi khi $t \ge 2.01$, và ta không phải giải phương trình.

Tốc độ thực sự còn tốt hơn. Giá trị ban đầu $\sin \pi x$ cho $e^{-\pi^2 t} \sin \pi x$, với số mũ $\pi^2$ thay cho $\frac{\pi^2}{4}$. Một hàm so sánh giảm chậm hơn là cái giá phải trả để có giá trị dương tại hai đầu.
:::

## Dạng mạnh

Dạng mạnh cho biết khi nào một giá trị lớn nhất trên $\Gamma_T$ cũng được đạt tại bên trong. Ta phát biểu nó mà không chứng minh. Một chứng minh có trong [@evans2010, Section 2.3], dùng tính chất giá trị trung bình của @exr:pht-mean-value.

*Nguyên lý cực đại mạnh.* Cho $U$ bị chặn, mở và liên thông, cho $u$ như trong @thm:pht-maximum, và cho $u_t = \Delta u$ trên $U_T$. Nếu $u$ đạt giá trị lớn nhất trên $\overline{U_T}$ tại một điểm $(x_0, t_0) \in U_T$ thì $u$ là hằng số trên $\overline U \times [0, t_0]$.

Một hàm điều hòa có cực đại tại điểm trong thì là hằng số (@thm:plp-strong-maximum). Ở đây $u$ chỉ là hằng số cho đến thời điểm $t_0$, vì nhiệt độ tại mép có thể giảm về sau. Louis Nirenberg đã chứng minh khẳng định này năm 1953 cho một lớp lớn các phương trình parabolic [@nirenberg1953].

::: check chk:pht-maximum
1. Hàm $u(x, t) = 1 - x^2 - 2t$ giải $u_t = u_{xx}$. Hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của nó trên $[-1, 1] \times [0, 1]$, và các điểm của $\Gamma_T$ nơi chúng được đạt.
2. Giả sử $u$ liên tục trên $\overline{U_T}$, nhưng $u_t = \Delta u$ chỉ đúng khi $0 < t < T$. Đẳng thức @eq:pht-maximum có còn đúng không?
3. Cho $u_t = u_{xx} + 1$ trên $(0, 1) \times (0, T]$ với $u = 0$ trên $\Gamma_T$. Chứng minh rằng $u \le \frac{x(1 - x)}{2}$ với mọi $t$.
:::
