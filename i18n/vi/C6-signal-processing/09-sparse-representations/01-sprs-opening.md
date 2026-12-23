---
title: "Vectơ thưa và xấp xỉ tốt nhất"
source: content/C6-signal-processing/09-sparse-representations/01-sprs-opening.md
source_hash: "b7c5862b"
translator: agent
reviewed_by: ""
---

Một âm thuần cần một số hạng trong cơ sở Fourier và cần mọi số hạng trong cơ sở các mẫu. Với một tiếng tách thì ngược lại.

::: definition def:sprs-sparse (Vectơ thưa, xấp xỉ tốt nhất)
Cho $x \in \mathbb{K}^N$. Giá của nó là $\operatorname{supp} x = \{ j : x_j \ne 0 \}$, và $\lVert x \rVert_0$ là số phần tử của giá. Vectơ $x$ là một **vectơ thưa** với nhiều nhất $k$ thành phần khác không, hay **k-thưa**, nếu $\lVert x \rVert_0 \le k$. Một **xấp xỉ k số hạng tốt nhất** của $x$ là một vectơ $k$-thưa $z$ có sai số $\lVert x - z \rVert$ nhỏ nhất. Sai số này là
$$ \sigma_k(x) = \min \{ \lVert x - z \rVert : \lVert z \rVert_0 \le k \} . $$ {#eq:sprs-sigma}
Với sai số theo chuẩn 1 ta viết $\sigma_k(x)_1 = \min \{ \lVert x - z \rVert_1 : \lVert z \rVert_0 \le k \}$.
:::

::: lean def:sprs-sparse
:::

Số $\lVert x \rVert_0$ không phải là một chuẩn, dù nó được viết giống một chuẩn: $\lVert 2x \rVert_0 = \lVert x \rVert_0$. Nhưng $\lVert x + z \rVert_0 \le \lVert x \rVert_0 + \lVert z \rVert_0$.

Để tìm một xấp xỉ tốt nhất, trước hết hãy chọn tập $S$ chứa giá của nó. Vectơ $z$ tốt nhất có giá trong $S$ có $z_j = x_j$ với $j \in S$, và bình phương sai số là $\sum_{j \notin S} |x_j|^2$. Vậy ta giữ $k$ thành phần có độ lớn lớn nhất và đặt các thành phần khác bằng $0$. Khi hai thành phần có cùng độ lớn, có thể có nhiều hơn một xấp xỉ tốt nhất. Tập ấy cũng là tốt nhất đối với chuẩn 1.

Cho $f = \sum_j x_j g_j$ với một cơ sở trực chuẩn $g_1, \dots, g_N$. Theo đẳng thức Parseval (@thm:hilb-parseval), sai số của một tổng với $k$ số hạng bằng sai số của các hệ số của nó. Vậy $\sigma_k(x)$ cũng cho biết $k$ số hạng của cơ sở xấp xỉ tín hiệu $f$ tốt đến đâu.

## Một cận từ chuẩn 1

Sai số nhỏ khi các thành phần giảm nhanh. Tổng các độ lớn đo sự giảm này.

::: theorem thm:sprs-stechkin (Cận Stechkin) {lean="none: the bound needs the k largest entries of a vector and a comparison of their tail with the 1-norm, which has no short proof from Mathlib"}
Cho $x \in \mathbb{K}^N$ và $1 \le k \le N$. Khi đó
$$ \sigma_k(x) \le \frac{\lVert x \rVert_1}{2 \sqrt k} . $$ {#eq:sprs-stechkin}
:::

::: proof
Xếp độ lớn của các thành phần theo thứ tự: $c_1 \ge c_2 \ge \dots \ge c_N \ge 0$. Cho $\alpha = \sum_{j \le k} c_j$ và $\beta = \sum_{j > k} c_j$, nên $\alpha + \beta = \lVert x \rVert_1$. Với $j > k$, số $c_j$ không vượt quá mỗi số $c_1, \dots, c_k$, nên cũng không vượt quá trung bình $\frac\alpha k$ của chúng. Do đó
$$ \sigma_k(x)^2 = \sum_{j > k} c_j^2 \le \frac\alpha k \sum_{j > k} c_j = \frac{\alpha\beta}{k} \le \frac{(\alpha + \beta)^2}{4k} . $$
Bước cuối là $4\alpha\beta \le (\alpha + \beta)^2$, và nó đúng vì $(\alpha - \beta)^2 \ge 0$.
:::

Không thể làm hằng số $\frac12$ nhỏ hơn, theo @exr:sprs-equality. Hãy để ý một thứ không có mặt trong cận: độ dài $N$. Một vectơ dài có chuẩn 1 nhỏ thì gần một vectơ có ít thành phần khác không.

::: example ex:sprs-harmonic (Các thành phần 1/j)
Cho $x_j = \frac1j$ với $j = 1, \dots, 1000$, và $k = 10$. Xấp xỉ tốt nhất giữ lại $1, \frac12, \dots, \frac1{10}$. Sai số của nó là $0.30687$. Chuẩn 1 là $7.48547$, nên cận là $\frac{7.48547}{2\sqrt{10}} = 1.18356$. Cả hai giảm gần như $k^{-1/2}$ (@fig:sprs-stechkin).
:::

::: figure fig:sprs-stechkin {fig=c6-sprs-stechkin width=0.62}
Sai số của xấp xỉ tốt nhất của $(1, \frac12, \dots, \frac1{1000})$ với $k$ số hạng, và cận của @thm:sprs-stechkin. Cả hai trục theo thang lôgarit. Các chấm đánh dấu $k = 10$.
:::

Nếu biết tốc độ giảm của các thành phần, ta biết được tốc độ giảm của sai số. Cho các độ lớn theo thứ tự giảm dần thỏa mãn $c_j \le C j^{-s}$ với $s > \frac12$. Khi đó $\sigma_k(x)^2 \le C^2 \int_k^\infty t^{-2s} \, dt$, nên $\sigma_k(x) \le C (2s - 1)^{-1/2} k^{1/2 - s}$. Mục tiếp theo tìm các tốc độ như vậy cho các hàm có bước nhảy.

::: check chk:sprs-opening
1. $\lVert x \rVert_0$ và $\sigma_1(x)$ là gì với $x = (0, 3, 0, -4)$?
2. Vì sao $\sigma_k(x)$ không thay đổi khi ta hoán vị các thành phần của $x$?
3. Cho $\lVert x \rVert_1 = 6$. Theo @thm:sprs-stechkin, bao nhiêu số hạng là đủ để sai số không vượt quá $0.5$?
:::
