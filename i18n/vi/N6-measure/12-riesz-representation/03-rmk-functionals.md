---
title: "Các phiếm hàm tuyến tính dương"
source: content/N6-measure/12-riesz-representation/03-rmk-functionals.md
source_hash: "ebc530e8"
translator: agent
reviewed_by: ""
---

Ánh xạ $f \mapsto f(0)$ trên $C_c(\mathbb{R})$ tuyến tính, và nó nhận các giá trị không âm trên các hàm không âm.

::: definition def:rmk-positive-functional (Phiếm hàm tuyến tính dương)
Một **phiếm hàm tuyến tính dương** trên $C_c(X)$ là một ánh xạ tuyến tính $\Lambda : C_c(X) \to \mathbb{R}$ sao cho $\Lambda f \ge 0$ với mọi $f \ge 0$.
:::

Một phiếm hàm dương thì đơn điệu: nếu $f \le g$, thì $\Lambda g - \Lambda f = \Lambda(g - f) \ge 0$. Vì $-|f| \le f \le |f|$, nó cho $|\Lambda f| \le \Lambda |f|$.

::: example ex:rmk-functionals (Các phiếm hàm dương)
1. Phép lấy giá trị $\Lambda f = f(x)$ tại một điểm $x \in X$.
2. Tích phân $\Lambda f = \int_{\mathbb{R}^n} f \, dm_n$.
3. Tổng $\Lambda f = \sum_{k \in \mathbb{Z}} f(k)$ trên $C_c(\mathbb{R})$. Chỉ hữu hạn số hạng khác $0$, vì giá của $f$ bị chặn.
4. Tích phân $\Lambda f = \int f \, d\mu$ với một độ đo Borel $\mu$ hữu hạn trên các tập compact. Một hàm $f \in C_c(X)$ đo được Borel và $|f| \le M \mathbf{1}_{\operatorname{supp} f}$ với $M = \max |f|$, nên $f$ khả tích.
:::

Ví dụ thứ tư bao gồm các ví dụ kia: ba ví dụ đầu là các tích phân theo $\delta_x$, $m_n$ và độ đo đếm trên $\mathbb{Z}$. Định lý của mục sau nói rằng mọi phiếm hàm dương là một tích phân thuộc loại này.

Trên tập các hàm có giá nằm trong một tập compact $K$ cố định, một phiếm hàm dương bị chặn. Cho $\lVert f \rVert_X$ là [[uniform-norm|chuẩn đều]] của $f$, cận trên đúng của $|f|$ trên $X$. Theo @thm:rmk-urysohn-lch, với $U = X$, có một $\varphi$ với $K \prec \varphi$. Nếu $\operatorname{supp} f \subseteq K$, thì $-\lVert f \rVert_X \varphi \le f \le \lVert f \rVert_X \varphi$, nên
$$ |\Lambda f| \le \Lambda \varphi \, \lVert f \rVert_X . $$ {#eq:rmk-bound}
Vậy nếu $f_k \to f$ đều và mọi giá nằm trong $K$, thì $\Lambda f_k \to \Lambda f$.

Với $X = [a, b]$ ta đã biết câu trả lời từ N3. Ở đó $C_c([a, b])$ là toàn bộ $C[a, b]$, và @prop:bv-riesz-positive viết một phiếm hàm dương dưới dạng $\Lambda f = \int_a^b f \, d\alpha$ với một hàm tăng $\alpha$. Giá trị $\alpha(t)$ là giới hạn của $\Lambda h_{t, n}$, với các hàm dốc $h_{t, n}$ bằng $1$ trên $[a, t]$ và bằng $0$ sau $t + 1/n$. Các hàm dốc này giảm tới hàm chỉ thị của $[a, t]$. Vậy nếu $\Lambda f = \int f \, d\mu$ với một độ đo hữu hạn $\mu$, thì $\alpha(t) = \mu([a, t])$ với $a < t < b$, theo định lý hội tụ bị trội (@thm:mct-dominated). @fig:rmk-stieltjes cho thấy điều này với một phiếm hàm có một khối lượng điểm.

::: figure fig:rmk-stieltjes {fig=n6-rmk-stieltjes width=0.95}
Phiếm hàm $\Lambda f = \int_0^1 2x f(x) \, dx + \frac12 f(\frac12)$ trên $C[0, 1]$. Các đường cong là $t \mapsto \Lambda h_{t, n}$ với $n = 4$ và $n = 16$, và đường cong đậm là $\alpha(t) = \mu([0, t])$, bằng $t^2$ khi $t < \frac12$ và bằng $t^2 + \frac12$ khi $\frac12 \le t < 1$, với $\alpha(1) = \Lambda 1 = \frac32$. Bước nhảy của $\alpha$ tại $\frac12$ là khối lượng điểm.
:::

Một không gian $X$ tổng quát không có thứ tự, nên không có hàm $\alpha$. Thay vào đó, ta thử $\Lambda$ trên các hàm gần các hàm chỉ thị của các tập mở và của các tập compact.

::: check chk:rmk-functionals
1. $\Lambda f = f(0) - f(1)$ có phải là một phiếm hàm dương trên $C_c(\mathbb{R})$ không?
2. Với phiếm hàm của @fig:rmk-stieltjes, tính $\Lambda 1$ và $\Lambda g$ với $g(x) = x$.
3. Cho $\Lambda f = \sum_{k \in \mathbb{Z}} f(k)$ và $K = [0, 2]$. Tìm một $\varphi$ với $K \prec \varphi$ và cận @eq:rmk-bound cho nó.
:::
