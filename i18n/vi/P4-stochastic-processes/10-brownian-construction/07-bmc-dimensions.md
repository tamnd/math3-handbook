---
title: Nhiều chiều và không gian quỹ đạo
source: content/P4-stochastic-processes/10-brownian-construction/07-bmc-dimensions.md
source_hash: "479bca62"
translator: agent
reviewed_by: ""
---

Đặt một chuyển động Brown thực trên mỗi trục của $\mathbb{R}^d$. Kết quả không còn nhớ các trục.

::: definition def:bmc-brownian-rd (Chuyển động Brown trong $\mathbb{R}^d$)
Một quá trình $B = (B^1, \ldots, B^d)$ nhận giá trị trong $\mathbb{R}^d$ là một **chuyển động Brown d chiều** nếu các tọa độ $B^1, \ldots, B^d$ của nó là các chuyển động Brown độc lập. Với $x \in \mathbb{R}^d$, quá trình $x + B$ là chuyển động này xuất phát từ $x$.
:::

::: lean def:bmc-brownian-rd
:::

Chuyển động này tồn tại: lấy các tọa độ của một tích của $d$ không gian xác suất, mỗi không gian mang một chuyển động Brown. Với $s < t$, số gia $B_t - B_s$ có hàm mật độ $(2 \pi (t - s))^{-d/2} e^{-\lvert x \rvert^2 / (2 (t - s))}$. Hàm mật độ này chỉ phụ thuộc vào độ dài $\lvert x \rvert$, và tính đối xứng này đúng cho cả quỹ đạo.

::: proposition prop:bmc-rotation (Các phép quay) {lean="none: chứng minh cần tính Gauss đồng thời của các quá trình Gauss độc lập, mà Mathlib không có"}
Cho $B$ là một chuyển động Brown $d$ chiều và $Q$ là một ma trận trực giao cỡ $d \times d$. Khi đó $(Q B_t)_{t \ge 0}$ là một chuyển động Brown $d$ chiều. Đặc biệt, $\langle u, B_t \rangle$ là một chuyển động Brown thực với mỗi vectơ đơn vị $u$.
:::

::: proof
Cho $W_t = Q B_t$. Hầu hết mọi quỹ đạo của $W$ đều liên tục. Với hữu hạn thời điểm $t_1, \ldots, t_m$, các biến $B^i_{t_k}$ tạo thành một vectơ Gauss, vì chúng đến từ $d$ vectơ Gauss độc lập. Vậy các biến $W^i_{t_k}$, tuyến tính theo các biến đó, cũng tạo thành một vectơ Gauss (@prop:lind-gaussian-linear). Các hiệp phương sai của chúng là
$$ \operatorname{Cov}(W^i_s, W^j_t) = \sum_{k, l} Q_{ik} Q_{jl} \operatorname{Cov}(B^k_s, B^l_t) = \sum_k Q_{ik} Q_{jk} \min(s, t) = \begin{cases} \min(s, t) & i = j , \\ 0 & i \ne j , \end{cases} $$
vì $Q Q^{\mathsf T}$ là ma trận đơn vị. Với $i = j$, điều này chứng tỏ mỗi $W^i$ là một chuyển động Brown. Để có tính độc lập, cố định $i \ge 2$. Theo @prop:lind-uncorrelated-independent, các giá trị của $W^i$ tại hữu hạn thời điểm độc lập với các giá trị của $W^1, \ldots, W^{i-1}$ tại hữu hạn thời điểm. Các biến cố như vậy tạo thành các π-hệ sinh ra hai σ-đại số, nên $W^i$ độc lập với $(W^1, \ldots, W^{i-1})$ theo @thm:indep-pi-system. Điều này đúng với $i = 2, \ldots, d$, nên mọi tọa độ đều độc lập.

Với một vectơ đơn vị $u$, lấy một ma trận trực giao $Q$ có hàng đầu tiên là $u$.
:::

@fig:bmc-planar vẽ một quỹ đạo trong mặt phẳng và một phép quay của nó.

::: figure fig:bmc-planar {fig=p4-bmc-planar width=1.0 panels=2}
Một quỹ đạo Brown phẳng mô phỏng trên $[0, 1]$ với $2^{12}$ bước, với hạt giống numpy $8$. (a) Quỹ đạo, với điểm đầu tại $0$ và điểm cuối được đánh dấu. (b) Cùng quỹ đạo đó, quay $60$ độ quanh $0$. Theo @prop:bmc-rotation, cả hai hình đều đến từ cùng một phân phối.
:::

::: example ex:bmc-direction (Hướng có phân phối đều)
Cho $d = 2$ và $t > 0$. Phân phối của $B_t$ không đổi qua mỗi phép quay. Vậy góc của $B_t$ có phân phối đều trên đường tròn và độc lập với $\lvert B_t \rvert$. Độ dài có $\mathbb{P}(\lvert B_t \rvert > r) = e^{-r^2/(2t)}$, nhờ tọa độ cực trong hàm mật độ.
:::

## Không gian các quỹ đạo

Cho $C = C[0, \infty)$ là tập các hàm liên tục $w \colon [0, \infty) \to \mathbb{R}$, với mêtric
$$ \rho(v, w) = \sum_{n=1}^\infty 2^{-n} \min\Big(1, \max_{0 \le t \le n} \lvert v(t) - w(t) \rvert\Big) . $$ {#eq:bmc-path-metric}
Khi đó $\rho(w_k, w) \to 0$ khi và chỉ khi $w_k \to w$ đều trên $[0, n]$ với mỗi $n$, tức là trên mỗi tập compact. Cho $\mathcal{C}$ là σ-đại số trên $C$ sinh bởi các tọa độ $w \mapsto w(t)$, $t \ge 0$, như trong P3.

::: proposition prop:bmc-borel-cylinder (Các tập Borel của không gian quỹ đạo) {lean="none: metric Polish trên không gian các quỹ đạo liên tục trên nửa đường thẳng và sự trùng nhau của σ-đại số Borel với σ-đại số trụ là dài và Lean chưa có"}
Không gian mêtric $(C, \rho)$ đầy đủ và khả li, nên $C$ là một không gian Ba Lan. σ-đại số Borel của nó là $\mathcal{C}$.
:::

::: proof
*Tính đầy đủ.* Cho $(w_k)$ là một dãy Cauchy theo $\rho$. Khi đó với mỗi $n$, nó là một dãy Cauchy đều trên $[0, n]$, nên nó hội tụ đều ở đó tới một hàm liên tục (@cor:cmpl-continuous-functions). Các giới hạn với các $n$ khác nhau trùng nhau và xác định một $w \in C$ với $\rho(w_k, w) \to 0$.

*Tính khả li.* Với mỗi $n$, không gian $C[0, n]$ có một tập con đếm được trù mật (@cor:sw-separable). Kéo dài mỗi hàm $g$ của tập đó bằng hằng số $g(n)$ trên $[n, \infty)$, và cho $A_n \subseteq C$ là tập các hàm này. Hợp $A$ của các $A_n$ là đếm được. Cho $w \in C$ và $\varepsilon > 0$. Chọn $n$ với $2^{-n} < \varepsilon/2$ và $g \in A_n$ với $\lvert g - w \rvert < \varepsilon/2$ trên $[0, n]$. Khi đó $\rho(g, w) < \varepsilon/2 + \sum_{j > n} 2^{-j} < \varepsilon$. Vậy $A$ trù mật.

*Các tập Borel.* Mỗi tọa độ $w \mapsto w(t)$ liên tục theo $\rho$, nên nó đo được Borel, và $\mathcal{C}$ nằm trong σ-đại số Borel. Ngược lại, cố định $v \in C$. Vì các hàm đều liên tục,
$$ \max_{0 \le t \le n} \lvert v(t) - w(t) \rvert = \sup \{ \lvert v(q) - w(q) \rvert : q \in [0, n] \text{ hữu tỉ} \} $$
là một cận trên đúng của đếm được hàm $\mathcal{C}$-đo được của $w$. Vậy $w \mapsto \rho(v, w)$ là $\mathcal{C}$-đo được, và mỗi hình cầu mở nằm trong $\mathcal{C}$. Cho $G$ là một tập mở. Trong một không gian khả li, nó là hợp của các hình cầu nằm trong nó có tâm thuộc $A$ và bán kính hữu tỉ. Đây là một hợp đếm được, nên $G \in \mathcal{C}$.
:::

P3 đã phát biểu phần cuối mà không chứng minh. Bây giờ độ đo Wiener $\mathbb{W}$ (@def:brown-wiener-measure) là một phân phối trên một không gian Ba Lan, và lý thuyết hội tụ yếu của P3, Chương 5 áp dụng được cho nó. Phần cuối của cuốn sách dùng nó cho giới hạn của các bước ngẫu nhiên.

Hãy so sánh điều này với Mục 1.6. Trong $\mathbb{R}^{[0, \infty)}$, tập $C$ không đo được, và ít hàm đáng quan tâm của một quỹ đạo là biến ngẫu nhiên. Trong chính $C$, $\mathcal{C}$ chứa mọi tập mở, nên mỗi hàm liên tục của quỹ đạo là một biến ngẫu nhiên. Ví dụ là $\max_{0 \le t \le 1} w(t)$ và $\int_0^1 w(t)^2 \, dt$. Một quá trình $X$ có mọi quỹ đạo liên tục cũng chính là một phần tử ngẫu nhiên của $C$. Thật vậy, ánh xạ $\omega \mapsto X(\omega)$ đo được theo $\mathcal{C}$ khi và chỉ khi mỗi $X_t$ là một biến ngẫu nhiên.

Chứng minh này cũng đúng cho không gian $C([0, \infty), \mathbb{R}^d)$, với $\lvert \cdot \rvert$ là chuẩn Euclid.

::: check chk:bmc-dimensions
1. Cho $B$ là một chuyển động Brown phẳng. Hãy tìm phân phối của $(B^1_t + B^2_t)/\sqrt2$, và của $B^1_t + 2 B^2_t$.
2. Hãy tính $\rho(v, w)$ với $v = 0$ và $w(t) = t$, và với $v = 0$ và $w = \frac12$.
3. Tập $\{w \in C : w(t) \ge 0 \text{ với mọi } t \in [0, 1]\}$ có thuộc $\mathcal{C}$ không? Hãy đưa ra một lý do qua các tọa độ và một lý do qua mêtric.
:::
