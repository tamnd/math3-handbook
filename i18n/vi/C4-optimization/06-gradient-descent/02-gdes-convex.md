---
title: "Tốc độ hội tụ cho hàm lồi L-trơn"
source: content/C4-optimization/06-gradient-descent/02-gdes-convex.md
source_hash: "02aa3a80"
translator: agent
reviewed_by: ""
---

Trong mục này $f$ lồi và L-trơn, và có một điểm cực tiểu $x^*$, nên $f^* = f(x^*)$ và $\nabla f(x^*) = 0$. Ta chứng minh rằng phương pháp hạ gradient với bước $1/L$ đưa khoảng cách giá trị xuống ít nhất như $1/k$. Chứng minh gồm một bất đẳng thức cho một bước rồi một tổng rút gọn được, và đó là khuôn mẫu của mọi chứng minh tốc độ hội tụ về sau trong tập sách này.

## Các điểm lặp không đi ra xa

::: proposition prop:gdes-monotone-distance (Các điểm lặp không đi ra xa một điểm cực tiểu) {lean="none: chứng minh cần tính đồng bức của gradient, mà Mathlib không có"}
Cho $f$ lồi và L-trơn, cho $x^*$ là một điểm cực tiểu của $f$, và cho $0 < t \le 2/L$. Khi đó các điểm lặp của @eq:gdes-iteration với $t_k = t$ thỏa mãn
$$ \lVert x_{k+1} - x^* \rVert^2 \le \lVert x_k - x^* \rVert^2 - t \Big( \frac{2}{L} - t \Big) \lVert \nabla f(x_k) \rVert^2 . $$ {#eq:gdes-monotone-distance}
Nói riêng, $\lVert x_{k+1} - x^* \rVert \le \lVert x_k - x^* \rVert$.
:::

::: proof
Viết $g_k = \nabla f(x_k)$. Khai triển bình phương:
$$ \lVert x_{k+1} - x^* \rVert^2 = \lVert x_k - x^* - t g_k \rVert^2 = \lVert x_k - x^* \rVert^2 - 2t \langle g_k, x_k - x^* \rangle + t^2 \lVert g_k \rVert^2 . $$
Tính đồng bức (@prop:cvxf-cocoercive) với $x = x_k$, $y = x^*$ và $\nabla f(x^*) = 0$ cho $\langle g_k, x_k - x^* \rangle \ge \frac1L \lVert g_k \rVert^2$. Vì $t > 0$,
$$ \lVert x_{k+1} - x^* \rVert^2 \le \lVert x_k - x^* \rVert^2 - \frac{2t}{L} \lVert g_k \rVert^2 + t^2 \lVert g_k \rVert^2 , $$
đó là @eq:gdes-monotone-distance. Với $t \le 2/L$ số hạng cuối của @eq:gdes-monotone-distance không dương.
:::

Vậy mọi điểm lặp nằm trong quả cầu tâm $x^*$ bán kính $\lVert x_0 - x^* \rVert$, với mỗi điểm cực tiểu $x^*$.

## Tốc độ hội tụ

::: theorem thm:gdes-convex-rate (Tốc độ hội tụ của phương pháp hạ gradient cho hàm lồi) {lean="none: Mathlib không có tốc độ hội tụ cho hạ gradient, và chứng minh cần một lập luận tổng lồng dài"}
Cho $f$ lồi và L-trơn với một điểm cực tiểu $x^*$. Phương pháp hạ gradient với bước cố định $t = 1/L$ thỏa mãn, với mỗi $k \ge 1$,
$$ f(x_k) - f^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$ {#eq:gdes-convex-rate}
:::

Chứng minh đi theo một kế hoạch hai bước.

1. Bất đẳng thức một bước. Với mỗi $k \ge 0$,
$$ f(x_{k+1}) - f^* \le \frac{L}{2} \Big( \lVert x_k - x^* \rVert^2 - \lVert x_{k+1} - x^* \rVert^2 \Big) . $$ {#eq:gdes-basic}
Nó đến từ bổ đề giảm và từ tính lồi.
2. Tổng. Cộng @eq:gdes-basic với $j = 0, \dots, k - 1$. Các vế phải rút gọn lại thành nhiều nhất $\frac{L}{2} \lVert x_0 - x^* \rVert^2$. Vì các giá trị $f(x_j)$ giảm, vế trái ít nhất là $k (f(x_k) - f^*)$.

::: proof
Bước 1. Viết $g = \nabla f(x_k)$. Mức giảm đủ @eq:cvxf-sufficient-decrease cho
$$ f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert g \rVert^2 . $$
Điều kiện bậc nhất của tính lồi, @eq:cvxf-first-order với $x = x_k$ và $y = x^*$, cho $f(x_k) \le f^* + \langle g, x_k - x^* \rangle$. Gộp lại,
$$ f(x_{k+1}) - f^* \le \langle g, x_k - x^* \rangle - \frac{1}{2L} \lVert g \rVert^2 . $$
Bây giờ ta đưa về bình phương đủ. Với $a = x_k - x^*$ và $x_{k+1} - x^* = a - g/L$,
$$ \frac{L}{2} \Big( \lVert a \rVert^2 - \lVert a - \tfrac1L g \rVert^2 \Big) = \frac{L}{2} \Big( \frac2L \langle g, a \rangle - \frac{1}{L^2} \lVert g \rVert^2 \Big) = \langle g, a \rangle - \frac{1}{2L} \lVert g \rVert^2 . $$
Vậy vế phải ở trên bằng vế phải của @eq:gdes-basic.

Bước 2. Cộng @eq:gdes-basic với $j = 0, 1, \dots, k - 1$:
$$ \sum_{j=1}^{k} \big( f(x_j) - f^* \big) \le \frac{L}{2} \Big( \lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2 \Big) \le \frac{L}{2} \lVert x_0 - x^* \rVert^2 . $$
Theo @prop:gdes-one-step với $t = 1/L$, các giá trị giảm: $f(x_k) \le f(x_j)$ với $j \le k$. Vậy tổng ở vế trái ít nhất là $k (f(x_k) - f^*)$. Chia cho $k$.
:::

Cận đúng với mỗi điểm cực tiểu, và nó không phụ thuộc vào số chiều $n$. @exr:gdes-convex-rate-proof mở rộng nó cho mỗi bước cố định $t \in (0, 1/L]$, với cận $\lVert x_0 - x^* \rVert^2 / (2tk)$.

## Hội tụ dưới tuyến tính

Một dãy sai số $e_k \to 0$ có **hội tụ dưới tuyến tính** khi nó dần tới $0$ chậm hơn mọi cấp số nhân, như $c/k$ hay $c/k^2$. Trên đồ thị của $\log e_k$ theo $\log k$, sai số $c/k^p$ là một đường thẳng có hệ số góc $-p$, và với $c/k$ mỗi chữ số mới tốn gấp mười lần số bước của chữ số trước.

Tốc độ $1/k$ có thật sự xảy ra không? Tốc độ tuyến tính của @sec:gdes-strong phụ thuộc vào $\mu$, và với $\mu$ nhỏ nó cho biết rất ít. @fig:gdes-sublinear vẽ một trường hợp như vậy. Hàm
$$ f(x) = \frac12 \sum_{i=0}^{29} 2^{-i} x_i^2 \qquad \text{trên } \mathbb{R}^{30} $$ {#eq:gdes-octaves}
có $L = 1$ và $\mu = 2^{-29} \approx 1.9 \cdot 10^{-9}$. Phương pháp hạ gradient với $t = 1$ từ $x_0 = (1, \dots, 1)$ nhân tọa độ $x_i$ với $1 - 2^{-i}$ ở mỗi bước. Vậy
$$ f(x_k) = \frac12 \sum_{i=0}^{29} 2^{-i} \big( 1 - 2^{-i} \big)^{2k} . $$
Cận @eq:gdes-convex-rate là $15/k$. Tích $k f(x_k)$ bằng $0.238$ tại $k = 1$, $0.3589$ tại $k = 100$ và $0.3606$ tại $k = 10^5$ (`TestConvexRate`).

::: figure fig:gdes-sublinear {fig=c4-gdes-sublinear width=0.8}
Phương pháp hạ gradient với $t = 1/L$ trên @eq:gdes-octaves từ $(1, \dots, 1)$, trên các trục lôgarit. Cận $15/k$ của @thm:gdes-convex-rate là một đường thẳng có hệ số góc $-1$. Khoảng cách giá trị $f(x_k)$ lúc đầu cong, và từ khoảng $k = 100$ trở đi nó chạy song song với cận, ở mức khoảng $0.36/k$.
:::

Số hạng của tọa độ $i$ nhiều nhất là $\frac12 \lambda e^{-2k\lambda}$ với $\lambda = 2^{-i}$. Sau $k$ bước, các số hạng có $\lambda$ lớn hơn nhiều so với $1/k$ đã mất. Các số hạng có $\lambda < 1/k$ cộng lại nhỏ hơn $1/k$, và vài số hạng có $\lambda$ gần $1/k$ thêm một lượng cỡ $1/k$. Mỗi quãng tám của độ cong lần lượt được xóa. Tốc độ $1/k$ không phải là tốt nhất cho một phương pháp bậc nhất: Chương 7 đạt cấp $1/k^2$.

## Hàm không lồi

Khi không có tính lồi thì không có khoảng cách giá trị nào để chặn. Nhưng bổ đề giảm không cần tính lồi, và mức giảm đủ cho một tốc độ hội tụ cho chuẩn của gradient.

::: theorem thm:gdes-nonconvex-rate (Tốc độ hội tụ của phương pháp hạ gradient cho hàm không lồi)
Cho $f$ là L-trơn và bị chặn dưới, với $f_{\inf} = \inf f$. Phương pháp hạ gradient với bước cố định $t = 1/L$ thỏa mãn, với mỗi $k \ge 1$,
$$ \min_{0 \le j < k} \lVert \nabla f(x_j) \rVert^2 \le \frac{2L \big( f(x_0) - f_{\inf} \big)}{k} . $$ {#eq:gdes-nonconvex-rate}
Hơn nữa $\nabla f(x_k) \to 0$.
:::

::: proof
Theo @eq:cvxf-sufficient-decrease, $\frac{1}{2L} \lVert \nabla f(x_j) \rVert^2 \le f(x_j) - f(x_{j+1})$ với mỗi $j$. Cộng các bất đẳng thức này với $j = 0, \dots, k - 1$. Các vế phải rút gọn lại:
$$ \frac{1}{2L} \sum_{j=0}^{k-1} \lVert \nabla f(x_j) \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
Giá trị nhỏ nhất của $k$ số nhiều nhất bằng trung bình của chúng, và điều đó cho @eq:gdes-nonconvex-rate. Cận cho các tổng riêng đúng với mọi $k$, nên chuỗi $\sum_j \lVert \nabla f(x_j) \rVert^2$ hội tụ, và các số hạng của nó dần tới $0$.
:::

::: lean thm:gdes-nonconvex-rate
:::

Định lý cho một điểm tới hạn xấp xỉ trong $k$ điểm lặp đầu tiên, không phải một điểm gần một cực tiểu. Lấy
$$ f(x, y) = 1 - \cos x + \tfrac12 (1 - \cos 3y) , $$
với ma trận Hesse $\operatorname{diag}(\cos x, \frac92 \cos 3y)$, nên $L = \frac92$ theo bất đẳng thức giá trị trung bình (@thm:mean-value-inequality). Từ $(\pi, 1)$ tọa độ thứ nhất giữ nguyên ở $\pi$, vì $\sin \pi = 0$, và các điểm lặp hội tụ tới điểm yên ngựa $(\pi, 0)$, nơi ma trận Hesse là $\operatorname{diag}(-1, \frac92)$. Chương 12 trở lại với các điểm yên ngựa và dùng @thm:gdes-nonconvex-rate.

::: check chk:gdes-convex
Phương pháp hạ gradient với $t = 1/L$ chạy trên một hàm lồi với $L = 2$, từ một điểm cách một điểm cực tiểu một khoảng $3$. @thm:gdes-convex-rate cần bao nhiêu bước để bảo đảm $f(x_k) - f^* \le 10^{-2}$? @prop:gdes-monotone-distance nói gì về vị trí của các điểm lặp?
:::
