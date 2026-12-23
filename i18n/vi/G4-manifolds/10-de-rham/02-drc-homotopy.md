---
title: Tính bất biến đồng luân và bổ đề Poincaré
source: content/G4-manifolds/10-de-rham/02-drc-homotopy.md
source_hash: "2ec110e8"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng thủng, một vòng đi một lần quanh gốc tọa độ có thể được dời về đường tròn đơn vị mà không đi qua gốc tọa độ. Tích phân của một $1$-dạng đóng không thay đổi khi dời như vậy, vì hai vòng là biên của một dải mà định lý Stokes áp dụng được trên đó (@exr:df-annulus). @fig:drc-homotopy cho thấy hai vòng như vậy và dải giữa chúng. Mục này chứng minh phát biểu tổng quát: các ánh xạ đồng luân trơn cảm sinh cùng các ánh xạ trên đối đồng điều de Rham.

::: figure fig:drc-homotopy {fig=g4-drc-homotopy width=1.0}
Một phép đồng luân trong mặt phẳng thủng. (a) Đường tròn đơn vị và một vòng thứ hai đi một lần quanh gốc tọa độ, được nối bởi một phép đồng luân trơn $H(\cdot, t)$, vẽ tại năm thời điểm $t$. (b) Hình trụ $S^1 \times [0, 1]$, nơi $H$ được xác định, với hai đường tròn biên của nó. Kéo lùi $H^*\omega$ của một $1$-dạng đóng là đóng trên hình trụ, và định lý Stokes cho cùng một tích phân trên hai đường tròn.
:::

## Toán tử đồng luân

Cho $M$ là một đa tạp, và cho $i_t \colon M \to M \times \mathbb{R}$ là ánh xạ $i_t(p) = (p, t)$. Cho $\partial_t$ là trường vectơ trên $M \times \mathbb{R}$ dọc theo nhân tử $\mathbb{R}$. Dòng của nó là $\theta_s(p, t) = (p, t + s)$, và $i_{t+s} = \theta_s \circ i_t$.

::: definition def:drc-homotopy-operator (Toán tử đồng luân) {lean="none: thư viện này chưa có toán tử đồng luân"}
**Toán tử đồng luân** của $M$ là ánh xạ tuyến tính $K \colon \Omega^k(M \times \mathbb{R}) \to \Omega^{k-1}(M)$, với $k \ge 1$, cho bởi
$$ K\omega = \int_0^1 i_t^* \big( i_{\partial_t} \omega \big) \, dt . $$ {#eq:drc-homotopy-operator}
Với $k = 0$, ta đặt $K\omega = 0$.
:::

Tích phân được lấy theo từng điểm: tại $p \in M$ và với các vectơ tiếp xúc $v_1, \dots, v_{k-1}$, giá trị của $K\omega$ là $\int_0^1 \omega_{(p, t)}(\partial_t, v_1, \dots, v_{k-1}) \, dt$. Hàm dưới dấu tích phân trơn theo $(p, t)$, nên $K\omega$ là một dạng trơn. Trong tọa độ địa phương $x$ trên $M$, viết $\omega = \sum_I a_I \, dx^I + \sum_J b_J \, dt \wedge dx^J$. Khi đó $K\omega = \sum_J \big( \int_0^1 b_J(x, t) \, dt \big) dx^J$.

::: lemma lem:drc-homotopy-formula (Công thức đồng luân) {lean="none: phát biểu dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Với mỗi $k$-dạng $\omega$ trên $M \times \mathbb{R}$,
$$ i_1^*\omega - i_0^*\omega = d(K\omega) + K(d\omega) . $$ {#eq:drc-homotopy-formula}
:::

::: proof
Từ $i_{t+s} = \theta_s \circ i_t$, ta có $i_{t+s}^*\omega = i_t^*(\theta_s^*\omega)$. Lấy đạo hàm tại $s = 0$. Đạo hàm của $\theta_s^*\omega$ tại $s = 0$ là đạo hàm Lie $\mathcal{L}_{\partial_t}\omega$ (@def:tlie-lie-derivative), nên $\frac{d}{dt} i_t^*\omega = i_t^*(\mathcal{L}_{\partial_t}\omega)$. Công thức Cartan @eq:dfm-cartan cho
$$ \frac{d}{dt} i_t^*\omega = i_t^* \, d(i_{\partial_t}\omega) + i_t^* \, i_{\partial_t}(d\omega) = d\big( i_t^* i_{\partial_t}\omega \big) + i_t^* i_{\partial_t}(d\omega) . $$
Lấy tích phân từ $t = 0$ đến $t = 1$. Tích phân của vế trái là $i_1^*\omega - i_0^*\omega$, theo định lý cơ bản của giải tích tại mỗi điểm. Ở vế phải, $d$ giao hoán với tích phân theo $t$, vì trong tọa độ, $d$ lấy đạo hàm các hệ số theo $x$, và ta có thể lấy đạo hàm dưới dấu tích phân. Điều này cho @eq:drc-homotopy-formula.
:::

## Tính bất biến đồng luân

Nhắc lại rằng một đồng luân trơn từ $F$ đến $G$ là một ánh xạ trơn $H \colon M \times \mathbb{R} \to N$ với $H \circ i_0 = F$ và $H \circ i_1 = G$ (@def:pou-smooth-homotopy).

::: theorem thm:drc-homotopy-invariance (Tính bất biến đồng luân) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $F, G \colon M \to N$ đồng luân trơn. Khi đó $F^* = G^*$ như các ánh xạ $H^k(N) \to H^k(M)$, với mỗi $k$.
:::

::: proof
Cho $H$ là một đồng luân trơn từ $F$ đến $G$, và cho $\omega$ là một $k$-dạng đóng trên $N$. Khi đó $H^*\omega$ đóng trên $M \times \mathbb{R}$. Theo @eq:drc-homotopy-formula,
$$ G^*\omega - F^*\omega = i_1^* H^*\omega - i_0^* H^*\omega = d\big( K H^*\omega \big) + K\big( H^* d\omega \big) = d\big( K H^*\omega \big) . $$
Vậy $G^*\omega$ và $F^*\omega$ đối đồng điều với nhau.
:::

Định lý này là **tính bất biến đồng luân** của đối đồng điều de Rham. Một ánh xạ trơn $F \colon M \to N$ là một tương đương đồng luân nếu có một ánh xạ trơn $G \colon N \to M$ với $G \circ F$ đồng luân trơn với $\mathrm{id}_M$ và $F \circ G$ đồng luân trơn với $\mathrm{id}_N$. Khi đó $F^* \circ G^* = \mathrm{id}$ và $G^* \circ F^* = \mathrm{id}$, nên $F^*$ là một đẳng cấu trong mỗi bậc. Các đa tạp tương đương đồng luân có các nhóm de Rham đẳng cấu, ngay cả khi số chiều của chúng khác nhau.

::: example ex:drc-punctured (Không gian bỏ đi một điểm)
Cho $\iota \colon S^{n-1} \to \mathbb{R}^n \setminus \{0\}$ là phép nhúng và $r(x) = x/|x|$. Khi đó $r \circ \iota = \mathrm{id}$, và $\iota \circ r$ đồng luân trơn với ánh xạ đồng nhất qua $H(x, t) = (1 - h(t)) \, x/|x| + h(t) \, x$, với hàm bậc thang $h$ của @eq:pou-step. Nó không bao giờ bằng $0$, vì $h(t) \in [0, 1]$ làm cho nó là một bội dương của $x$. Vậy
$$ H^k(\mathbb{R}^n \setminus \{0\}) \cong H^k(S^{n-1}) \quad \text{với mỗi } k . $$ {#eq:drc-punctured}
Với $n = 2$, $H^1(\mathbb{R}^2 \setminus \{0\}) \cong H^1(S^1) \cong \mathbb{R}$, được sinh bởi lớp của dạng góc. Hình vành khăn $1 < |x| < 2$ của @exr:df-annulus có cùng các nhóm, qua cùng phép đồng luân đó.
:::

## Bổ đề Poincaré

Một tập $U \subseteq \mathbb{R}^n$ là hình sao đối với $0$ nếu $tx \in U$ với mỗi $x \in U$ và mỗi $t \in [0, 1]$. Một quả cầu tâm $0$, một tập lồi chứa $0$, và một nón có đỉnh $0$ đều là hình sao. Hình vành khăn thì không. @fig:drc-star cho thấy các tia mà toán tử đồng luân lấy tích phân dọc theo.

::: figure fig:drc-star {fig=g4-drc-star width=1.0}
Bổ đề Poincaré. (a) Một tập mở hình sao của $\mathbb{R}^2$ không lồi, với các đoạn thẳng từ tâm $0$ đến một số điểm. Nguyên hàm $f(x) = \int_0^1 \omega_{tx}(x) \, dt$ của một $1$-dạng đóng lấy tích phân dọc theo các đoạn thẳng này. (b) Hình vành khăn không phải là hình sao: đoạn thẳng từ $0$ đến một điểm không nằm trong tập, và dạng góc trên đó không có nguyên hàm.
:::

::: theorem thm:drc-poincare-lemma (Bổ đề Poincaré) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $U \subseteq \mathbb{R}^n$ là một tập mở hình sao đối với $0$. Khi đó $H^0(U) \cong \mathbb{R}$ và $H^k(U) = 0$ với $k \ge 1$.
:::

::: proof
Cho $h$ là hàm bậc thang trơn của @eq:pou-step, với $h(t) = 0$ khi $t \le 0$, $h(t) = 1$ khi $t \ge 1$ và nhận giá trị trong $[0, 1]$. Ánh xạ $H(x, t) = h(t) \, x$ gửi $U \times \mathbb{R}$ vào $U$, vì $U$ là hình sao. Nó là một đồng luân trơn từ ánh xạ hằng $c(x) = 0$ đến ánh xạ đồng nhất. Ánh xạ $c$ phân tích qua đa tạp một điểm $\{0\}$, và một điểm không có dạng bậc dương nào. Vậy $c^*\omega = 0$ với mỗi $k$-dạng $\omega$ với $k \ge 1$. Theo @thm:drc-homotopy-invariance, mỗi $k$-dạng đóng $\omega$ trên $U$ với $k \ge 1$ thỏa mãn $[\omega] = \mathrm{id}^*[\omega] = c^*[\omega] = 0$. Trong bậc $0$, $U$ liên thông, vì nó là một hợp của các đoạn thẳng đi qua $0$, và @prop:drc-h0 áp dụng được.
:::

Chứng minh cho một nguyên hàm tường minh, $\omega = d(KH^*\omega)$. Với một $1$-dạng đóng $\omega = \sum_i a_i \, dx^i$, ta có $H^*\omega = \sum_i a_i(h(t)x) \big( h(t) \, dx^i + h'(t) \, x^i \, dt \big)$, và phép đổi biến $s = h(t)$ cho
$$ KH^*\omega = \int_0^1 \sum_{i=1}^n a_i(h(t) x) \, x^i \, h'(t) \, dt = \int_0^1 \sum_{i=1}^n a_i(s x) \, x^i \, ds . $$ {#eq:drc-ray-primitive}
Đây là tích phân đường của $\omega$ dọc theo đoạn thẳng từ $0$ đến $x$. Cùng phép đổi biến đó trong mỗi bậc $k$ biến $KH^*\omega$ thành toán tử nón của N2. Vậy @thm:drc-poincare-lemma chứng minh @thm:poincare-lemma-forms của N2, định lý mà N2 đã phát biểu không chứng minh. Mỗi điểm của một đa tạp có một bản đồ lên một quả cầu, nên mỗi dạng đóng bậc dương đều khớp gần mỗi điểm. Các nhóm de Rham đo sự thất bại trong việc dán các nguyên hàm địa phương lại với nhau.

::: check chk:drc-homotopy
1. Tìm $H^k(\mathbb{R}^n)$ với mỗi $k$, và $H^k$ của một quả cầu mở.
2. Chứng minh rằng $\mathbb{R}^3 \setminus \{0\}$ và $S^2$ có cùng các nhóm de Rham. Dạng nào trên $\mathbb{R}^3 \setminus \{0\}$ khi thu hẹp cho ra dạng diện tích của $S^2$?
3. Tính $K$ của $2$-dạng $\omega = t \, dt \wedge dx$ trên $\mathbb{R} \times \mathbb{R}$, với $M = \mathbb{R}$ và tọa độ $x$.
:::
