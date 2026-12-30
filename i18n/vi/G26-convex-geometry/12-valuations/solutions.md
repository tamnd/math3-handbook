---
title: "Lời giải"
source: content/G26-convex-geometry/12-valuations/solutions.md
source_hash: "39214c0c"
translator: agent
reviewed_by: ""
---

::: solution exr:vltn-parallelogram
Đoạn thẳng đứng từ $(2, 0)$ đến $(2, 2)$ cắt hình bình hành thành tam giác $T = \operatorname{conv}\{(0, 0), (2, 0), (2, 2)\}$ và tứ giác $Q = \operatorname{conv}\{(2, 0), (3, 0), (5, 2), (2, 2)\}$. Dời $T$ bằng phép tịnh tiến $x \mapsto x + (3, 0)$ đến $\operatorname{conv}\{(3, 0), (5, 0), (5, 2)\}$. Tam giác này nằm dưới đường thẳng qua $(3, 0)$ và $(5, 2)$, còn $Q$ nằm trên đường thẳng đó. Vì vậy hai mảnh không có điểm trong chung nào, và hợp của chúng là hình chữ nhật $[2, 5] \times [0, 2]$ có các cạnh $3$ và $2$. Diện tích $6$ của nó bằng cạnh đáy $3$ nhân với chiều cao $2$ của hình bình hành.
:::

::: solution exr:vltn-two-boxes
Hộp $K$ có các cạnh $2, 1, 1$, nên $V_1(K) = 4$, $V_2(K) = 2 + 2 + 1 = 5$ và $V_3(K) = 2$. Hộp $L$ có các cạnh $2, 2, 1$, nên $V_1(L) = 5$, $V_2(L) = 8$ và $V_3(L) = 4$. Giao $K \cap L = [1, 2] \times [0, 1] \times [0, 1]$ là một hình lập phương đơn vị với $V_1 = V_2 = 3$ và $V_3 = 1$. Theo @eq:vltn-inclusion-exclusion,
$$ V_0(A) = 1, \quad V_1(A) = 6, \quad V_2(A) = 10, \quad V_3(A) = 5 . $$
Tập $A$ là lăng trụ chiều cao $1$ trên tập phẳng $M = [0, 2] \times [0, 1] \cup [1, 3] \times [0, 2]$, tập này có diện tích $5$ và đường biên $(0, 0)$, $(3, 0)$, $(3, 2)$, $(1, 2)$, $(1, 1)$, $(0, 1)$ dài $10$. Vì vậy $\partial A$ có diện tích $2 \cdot 5 + 10 = 20$, và một nửa diện tích đó bằng $V_2(A)$.

Các cạnh của $A$ ở mặt trên và mặt dưới có tổng độ dài $20$ và góc $\pi/2$. Sáu cạnh thẳng đứng có độ dài $1$. Năm cạnh trong số đó có góc $\pi/2$, và cạnh nằm trên đỉnh $(1, 1)$ có góc $3\pi/2$. Vậy tổng bằng $\frac{1}{2\pi} \big( 20 \cdot \frac{\pi}{2} + 5 \cdot \frac{\pi}{2} - \frac{\pi}{2} \big) = 6 = V_1(A)$. Hàm `BoxUnionV` trả về $1, 6, 10, 5$.
:::

::: solution exr:vltn-six-figures
Ta dùng @eq:vltn-nerve. (a) Hai điểm phân biệt cho $\chi = 2$. (b) Ba cạnh gặp nhau từng đôi một, và không có điểm nào nằm trên cả ba cạnh, nên $\chi = 3 - 3 = 0$. Kết quả này khớp với $\chi(\partial P) = 1 - (-1)^2$. (c) Hai cạnh gặp nhau khi và chỉ khi chúng có chung một đỉnh. Mỗi đỉnh nằm trên ba cạnh, nên có $4 \cdot 3 = 12$ cặp gặp nhau và $4$ bộ ba gặp nhau, và không có bốn cạnh nào gặp nhau. Vậy $\chi = 6 - 12 + 4 = -2$. (d) Ta có $\chi = 1 - (-1)^3 = 2$. (e) Khung là hợp của $[0, 3] \times [0, 1]$, $[0, 3] \times [2, 3]$, $[0, 1] \times [0, 3]$ và $[2, 3] \times [0, 3]$. Hai dải nằm ngang rời nhau, và hai dải thẳng đứng cũng vậy. Mỗi dải nằm ngang gặp mỗi dải thẳng đứng, và mỗi bộ ba chứa một cặp rời nhau. Vậy $\chi = 4 - 4 = 0$. (f) Có hai cặp gặp nhau và không có bộ ba nào gặp nhau, nên $\chi = 3 - 2 = 1$.
:::

::: solution exr:vltn-dehn-box
Các mặt tối đa của $R$ là ba hình vuông $x_i = 1$, ba tam giác $x_i = 0$, $x_j + x_k \ge 1$, và tam giác $\operatorname{conv}\{e_1, e_2, e_3\}$. Các cạnh là chín cạnh của hình lập phương không chứa $0$, có độ dài $1$ và góc $\pi/2$, và ba đoạn thẳng $[e_i, e_j]$, có độ dài $\sqrt{2}$. Gần một điểm của $[e_1, e_2]$, hình lập phương là nửa không gian $x_3 \ge 0$, và mặt cắt chia góc $\pi$ thành góc $\varphi = \arccos(1/\sqrt{3})$ của $T$ và góc $\pi - \varphi$ của $R$. Đặt $\theta = \arccos(1/3)$ và gọi $V$ là không gian con trên $\mathbb{Q}$ sinh bởi $\pi$ và $\theta$; không gian này chứa $\varphi = (\pi - \theta)/2$ và $\pi/2$. Khi đó
$$ D_f(R) = 9 f(\pi/2) + 3\sqrt{2} f(\pi - \varphi) = -3\sqrt{2} f(\varphi) = \frac{3\sqrt{2}}{2} f(\theta) . $$
Với $D_f(T) = -\frac{3\sqrt{2}}{2} f(\theta)$, tổng bằng $0 = D_f([0, 1]^3)$, đúng như @prop:vltn-dehn-invariant đòi hỏi.
:::

::: solution exr:vltn-diameter
Đặt $K = [0, 1]^2$ và $L = [1, 2] \times [0, 1]$. Khi đó $K \cup L = [0, 2] \times [0, 1]$ lồi và $K \cap L = \{1\} \times [0, 1]$. Các đường kính cho $\sqrt{5} + 1 \approx 3.236$ ở vế trái của @eq:vltn-valuation và $2\sqrt{2} \approx 2.828$ ở vế phải. Vậy đường kính không phải là một hàm định giá.

Cho $K \cup L$ lồi và $u$ là một vectơ. Khi đó $h_{K \cup L} = \max(h_K, h_L)$ và $h_{K \cap L} \le \min(h_K, h_L)$. Không mất tổng quát, cho $h_K(u) \le h_L(u)$, và chọn $k \in K$ và $l \in L$ với $\langle k, u \rangle = h_K(u)$ và $\langle l, u \rangle = h_L(u)$. Như trong chứng minh của @prop:vltn-intrinsic, đoạn thẳng $[k, l]$ chứa một điểm $z \in K \cap L$. Vì vậy $h_{K \cap L}(u) \ge \langle z, u \rangle \ge \min(\langle k, u \rangle, \langle l, u \rangle) = h_K(u)$, và $h_{K \cap L} = \min(h_K, h_L)$. Vì $\max(a, b) + \min(a, b) = a + b$, cả $h(u)$ và $h(-u)$ đều thỏa mãn @eq:vltn-valuation, và tổng của chúng, tức là bề rộng, cũng vậy.
:::

::: solution exr:vltn-buffon-test
Thay lời gọi trong phần kiểm thử bằng `Needle(1000000, 0.5, 1, 12)`. Lần chạy của chúng tôi cho tỉ lệ $0.318462$. Theo @cor:vltn-buffon, xác suất là $p = 2\ell/(\pi d) = 1/\pi \approx 0.318310$. Sai số chuẩn là $\sqrt{p(1 - p)/N} \approx 0.000466$, và hiệu $0.000152$ bằng $0.33$ lần sai số chuẩn. Giá trị ước lượng của $\pi$ là $1/0.318462 \approx 3.14009$.

Với giá trị ước lượng $1/\hat p$, một thay đổi $\delta$ của $\hat p$ cho thay đổi $\delta/p^2 = \pi^2 \delta$, chính xác đến bậc nhất. Vì vậy sai số chuẩn của giá trị ước lượng của $\pi$ vào khoảng $\pi^2 \sqrt{p(1 - p)/N} \approx 4.60/\sqrt{N}$. Ba lần sai số chuẩn nhỏ hơn $10^{-4}$ nếu $\sqrt{N} > 1.38 \cdot 10^5$, tức là $N > 1.9 \cdot 10^{10}$ lần ném.
:::

::: solution exr:vltn-inclusion-exclusion
(a) Ta quy nạp theo $m$; trường hợp $m = 1$ là rõ ràng. Đặt $A = A_1 \cup \dots \cup A_{m-1}$. Khi đó @eq:vltn-valuation cho $\mu(A \cup A_m) = \mu(A) + \mu(A_m) - \mu(A \cap A_m)$, và $A \cap A_m$ là hợp của các tập $A_i \cap A_m$, $i < m$, tất cả đều thuộc $\mathcal{U}^n$. Theo trường hợp $m - 1$,
$$ \mu(A) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m-1\}} (-1)^{|I| - 1} \mu(A_I), \qquad \mu(A \cap A_m) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m-1\}} (-1)^{|I| - 1} \mu(A_{I \cup \{m\}}) . $$
Trong $-\mu(A \cap A_m)$, tập $J = I \cup \{m\}$ có dấu $(-1)^{|J| - 1}$. Cùng với $\mu(A_m)$ ứng với $J = \{m\}$, mỗi tập khác rỗng $J \subseteq \{1, \dots, m\}$ xuất hiện đúng một lần với dấu $(-1)^{|J| - 1}$.

(b) Cho $m \ge 3$. Mỗi họ con có ít nhất ba phần tử thỏa mãn giả thiết của @thm:cvxh-helly trong mặt phẳng, nên có một điểm chung. Một cặp nằm trong một bộ ba. Vì vậy $K_I \ne \emptyset$ với mỗi $I$ khác rỗng, và @eq:vltn-nerve cho $\chi = \sum_{k=1}^m \binom{m}{k} (-1)^{k-1} = 1 - (1 - 1)^m = 1$.

(c) Ba cạnh của một tam giác gặp nhau từng đôi một, và theo @exr:vltn-six-figures, $\chi$ của hợp của chúng bằng $0$.
:::

::: solution exr:vltn-hill
(a) Ta có $\varphi(x) = \rho x + e_1$, trong đó $\rho(x_1, x_2, x_3) = (x_3, x_1, x_2)$ hoán vị các tọa độ. Vì vậy $\rho$ là ánh xạ trực giao. Nó là một hoán vị vòng quanh của ba tọa độ, tích của hai phép đổi chỗ, nên $\det \rho = 1$.

(b) Đặt $s = x_1 + x_2 + x_3$. Các đỉnh $0$, $e_1$, $e_1 + e_2$, $e_1 + e_2 + e_3$ của $O$ có $s = 0, 1, 2, 3$. Vì $s$ tuyến tính, mỗi mảnh là bao lồi của các đỉnh của $O$ nằm trong mảnh đó và các giao điểm của các mặt phẳng với các cạnh của $O$:
$$ \tau_0 = \operatorname{conv}\{0, \, e_1, \, (\tfrac12, \tfrac12, 0), \, (\tfrac13, \tfrac13, \tfrac13)\}, \qquad \tau_2 = \operatorname{conv}\{(1, 1, 0), \, (1, 1, 1), \, (1, \tfrac12, \tfrac12), \, (\tfrac23, \tfrac23, \tfrac23)\}, $$
và $\tau_1$ có sáu đỉnh $e_1$, $(\frac12, \frac12, 0)$, $(\frac13, \frac13, \frac13)$, $(1, 1, 0)$, $(1, \frac12, \frac12)$, $(\frac23, \frac23, \frac23)$.

(c) Ta có $\varphi^{-1}(y) = (y_2, y_3, y_1 - 1)$ và $\varphi^{-2}(y) = (y_3, y_1 - 1, y_2 - 1)$. Vì vậy
$$ \varphi^{-1} \tau_1 = \operatorname{conv}\{0, \, (\tfrac12, 0, -\tfrac12), \, (\tfrac13, \tfrac13, -\tfrac23), \, e_1, \, (\tfrac12, \tfrac12, 0), \, (\tfrac23, \tfrac23, -\tfrac13)\} , $$
và
$$ \varphi^{-2} \tau_2 = \operatorname{conv}\{0, \, e_1, \, (\tfrac12, 0, -\tfrac12), \, (\tfrac23, -\tfrac13, -\tfrac13)\} . $$
Gọi $W$ là lăng trụ. Mỗi đỉnh ở trên thỏa mãn $x_1 \ge x_2 \ge x_3 \ge x_1 - 1$ và $0 \le s \le 1$, nên ba mảnh nằm trong $W$. Mỗi đỉnh của $\tau_0$ có $x_3 \ge 0$. Mỗi đỉnh của $\varphi^{-1}\tau_1$ có $x_3 \le 0$ và $x_2 \ge 0$. Mỗi đỉnh của $\varphi^{-2}\tau_2$ có $x_2 \le 0$ và $x_3 \le 0$. Vì vậy các mặt phẳng $x_3 = 0$ và $x_2 = 0$ tách các mảnh, và không có hai mảnh nào có chung một điểm trong.

Trong mặt phẳng $s = 0$, ba bất đẳng thức của $W$ cho tam giác có các đỉnh $0$, $(\frac23, -\frac13, -\frac13)$ và $(\frac13, \frac13, -\frac23)$; tam giác này đều, có cạnh $\sqrt{2/3}$ và diện tích $\sqrt{3}/6$. Hai mặt phẳng $s = 0$ và $s = 1$ cách nhau $1/\sqrt{3}$, và các mặt bên của $W$ chứa hướng $(1, 1, 1)$. Vì vậy $W$ là một lăng trụ đứng có thể tích $1/6 = \operatorname{vol}(O)$. Hợp $U$ của các mảnh là tập đóng, và $W \setminus U$ là tập mở trong $W$ có thể tích $0$. Nếu $x \in W \setminus U$, thì theo @lem:cvxh-segment, các điểm gần $x$ trên một đoạn thẳng nối $x$ với một điểm trong của $W$ là các điểm trong của $W$ nằm ngoài $U$, và một hình cầu nhỏ quanh một điểm như vậy không gặp $U$. Hình cầu này có thể tích dương, mâu thuẫn. Vậy các mảnh là một cách cắt của $W$.

(d) Trước hết, hai hộp có cùng thể tích thì đồng dư cắt ghép. Đặt $B = [0, a] \times [0, b] \times [0, c]$. Các hình chữ nhật $[0, a] \times [0, b]$ và $[0, 1] \times [0, ab]$ có cùng diện tích. Theo @thm:vltn-bolyai-gerwien, chúng có các cách cắt $Q_i$ và $Q'_i$ với các phép dời hình thuận $g_i$ của mặt phẳng, $g_i Q_i = Q'_i$. Các ánh xạ $(y, x_3) \mapsto (g_i y, x_3)$ là các phép dời hình thuận của không gian, và chúng biến cách cắt $Q_i \times [0, c]$ của $B$ thành cách cắt $Q'_i \times [0, c]$ của $[0, 1] \times [0, ab] \times [0, c]$. Theo cùng cách đó, trong các tọa độ $x_2, x_3$, ta được $[0, 1] \times [0, ab] \times [0, c] \sim [0, 1]^2 \times [0, abc]$. Theo @lem:vltn-transitive, hai hộp có cùng thể tích thì đồng dư cắt ghép.

Bây giờ, theo @thm:vltn-bolyai-gerwien, tam giác đáy của $W$ đồng dư cắt ghép với một hình vuông có cùng diện tích, với các cách cắt và các phép dời hình trong mặt phẳng $s = 0$. Mở rộng mỗi phép dời hình lên không gian sao cho nó giữ nguyên hướng $(1, 1, 1)$; mở rộng này là phép dời hình thuận. Các lăng trụ trên các mảnh là một cách cắt của $W$, và ảnh của chúng là một cách cắt của một hộp. Theo bước thứ nhất, hộp này đồng dư cắt ghép với một hình lập phương, và @lem:vltn-transitive cho $O \sim$ hình lập phương. Trong @ex:vltn-hilbert-pair, ta đã tìm được $D_f(O) = 0$, đúng như kết quả này đòi hỏi.
:::

::: solution exr:vltn-lean-interval
Trên giấy: hợp là $[\min(a, c), \max(b, d)] = [a, d]$, giao là $[\max(a, c), \min(b, d)] = [c, b]$, và cả hai vế của đẳng thức thứ ba đều bằng $2c_0 + c_1(d - a + b - c)$.

```lean
import Mathlib

theorem g26_vltn_interval (c0 c1 a b c d : ℝ) (hac : a ≤ c) (hcb : c ≤ b) (hbd : b ≤ d) :
    Set.Icc a b ∪ Set.Icc c d = Set.Icc a d ∧
    Set.Icc a b ∩ Set.Icc c d = Set.Icc c b ∧
    (c0 + c1 * (d - a)) + (c0 + c1 * (b - c))
      = (c0 + c1 * (b - a)) + (c0 + c1 * (d - c)) := by
  refine ⟨?_, ?_, by ring⟩
  · rw [Set.Icc_union_Icc' hcb (hac.trans (hcb.trans hbd)), min_eq_left hac, max_eq_right hbd]
  · rw [Set.Icc_inter_Icc, max_eq_right hac, min_eq_left hbd]
```

Bổ đề `Set.Icc_union_Icc'` cần $c \le b$ và $a \le d$, và nó cho khoảng từ $\min(a, c)$ đến $\max(b, d)$. Bổ đề `Set.Icc_inter_Icc` cho khoảng từ $\max(a, c)$ đến $\min(b, d)$. Các quy tắc `min_eq_left` và `max_eq_right` bỏ đi giá trị nhỏ nhất và giá trị lớn nhất, và `ring` kiểm tra đẳng thức giữa các số. Lean và Mathlib chấp nhận chứng minh này trên máy thử của chúng tôi.
:::

::: solution exr:vltn-lattice
(a) Vật thể $K$ nằm trong một hình cầu bán kính $R$, và hình cầu này chứa nhiều nhất $(2R + 1)^n$ điểm của $\mathbb{Z}^n$. Tại mỗi điểm $x$, ta có $\mathbf{1}_{K \cup L}(x) + \mathbf{1}_{K \cap L}(x) = \mathbf{1}_K(x) + \mathbf{1}_L(x)$. Lấy tổng trên $x \in \mathbb{Z}^n$, ta được @eq:vltn-valuation. Một phép tịnh tiến theo $z \in \mathbb{Z}^n$ biến $\mathbb{Z}^n$ lên chính nó, nên $N(K + z) = N(K)$.

(b) Các tập một điểm $\{e_1/k\}$ tiến tới $\{0\}$, nhưng $N(\{e_1/k\}) = 0$ với $k \ge 2$ và $N(\{0\}) = 1$. Cũng các điểm này cho thấy $N$ thay đổi dưới phép tịnh tiến theo $e_1/2$.

(c) Có. Hàm $N(A) = \#(A \cap \mathbb{Z}^n)$ được định nghĩa với mọi tập bị chặn, và đẳng thức giữa các hàm chỉ thị cho @eq:vltn-valuation trên $\mathcal{U}^n$. Vậy tính liên tục là điều kiện đủ cho sự tồn tại của một mở rộng, nhưng không phải là điều kiện cần.
:::

::: solution exr:vltn-random-line
Một đường thẳng gặp $K$ thì gặp $D$. Theo @thm:vltn-crofton với $n = 2$, $j = 0$ và $q = 1$, tập các đường thẳng gặp một vật thể $C$ có độ đo $c_{2,0,1} V_1(C) = (2/\pi) V_1(C)$. Vì $V_1(D) = \pi R$, xác suất bằng
$$ \frac{(2/\pi) V_1(K)}{(2/\pi) \pi R} = \frac{V_1(K)}{\pi R} . $$
Một đoạn thẳng có độ dài $\ell$ có $V_1 = \ell$, nên xác suất bằng $\ell/(\pi R)$. Một hình tròn bán kính $R/2$ có $V_1 = \pi R/2$, nên xác suất bằng $1/2$.
:::

::: solution exr:vltn-regular-solids
Với các cạnh dài $1$, @eq:vltn-dehn cho $D_f = 6 f(\theta)$ với tứ diện, $0$ với hình lập phương, $12 f(\pi - \theta) = -12 f(\theta)$ với bát diện, $30 f(\alpha_D)$ với khối mười hai mặt và $30 f(\alpha_I)$ với khối hai mươi mặt, trong đó $\theta = \arccos(1/3)$, $\alpha_D = \arccos(-1/\sqrt{5})$ và $\alpha_I = \arccos(-\sqrt{5}/3)$.

Ta chứng minh rằng $\alpha_D/\pi$ và $\alpha_I/\pi$ là số vô tỉ. Đặt $\beta = 2\alpha_D$, khi đó $\cos\beta = 2 \cdot \frac15 - 1 = -\frac35$. Đặt $a_k = 5^k \cos(k\beta)$. Khi đó $a_0 = 1$, $a_1 = -3$ và $a_{k+1} = -6a_k - 25a_{k-1}$, nên $a_{k+1} \equiv -a_k \pmod 5$ và $5 \nmid a_k$ với $k \ge 1$. Nếu $\beta = p\pi/q$ với $q \ge 1$, thì $a_q = \pm 5^q$, mâu thuẫn. Với $\gamma = 2\alpha_I$, ta được $\cos\gamma = 2 \cdot \frac59 - 1 = \frac19$. Đặt $b_k = 9^k \cos(k\gamma)$. Khi đó $b_0 = b_1 = 1$ và $b_{k+1} = 2b_k - 81 b_{k-1}$, nên $b_k \equiv 2^{k-1} \pmod 3$ với $k \ge 1$, và cùng lập luận đó áp dụng được. Còn $\theta/\pi$ là số vô tỉ theo @lem:vltn-arccos.

Vậy mỗi khối khác hình lập phương có một góc $\alpha$ sao cho $\pi$ và $\alpha$ độc lập tuyến tính trên $\mathbb{Q}$. Như trong chứng minh của @thm:vltn-dehn, có một $f$ với $f(\pi) = 0$, $f(\alpha) = 1$, xác định trên một không gian $V$ chứa mọi góc của các mảnh của một cách cắt được giả định là tồn tại. Khi đó $D_f$ của khối đó khác $0$, còn $D_f$ của hình lập phương bằng $0$. Vậy chỉ có hình lập phương là đồng dư cắt ghép với một hình lập phương.
:::

::: solution exr:vltn-chord
Phân phối là độ đo $\mu_1$ bất biến qua phép dời hình trên các đường thẳng, thu hẹp lên các đường thẳng gặp $K$. Một dây cung $K \cap E$ là một đoạn thẳng hoặc một điểm, và $V_1$ của nó là độ dài của nó. Theo @eq:vltn-crofton với $n = 2$ và $q = 1$, tích phân của độ dài bằng $c_{2,1,2} V_2(K) = A$, và độ đo của tập các đường thẳng gặp $K$ bằng $c_{2,0,1} V_1(K) = (2/\pi)(L/2) = L/\pi$. Vậy giá trị trung bình bằng $\pi A/L$. Với một hình tròn bán kính $R$, giá trị này bằng $\pi \cdot \pi R^2 / (2\pi R) = \pi R/2 \approx 1.571 R$.

Với hai điểm có phân phối đều trên đường tròn, quay điểm thứ nhất đến một vị trí cố định. Góc $\Theta$ giữa hai điểm có phân phối đều trên $[0, 2\pi]$, và dây cung có độ dài $2R \sin(\Theta/2)$. Giá trị trung bình của nó là $\frac{1}{2\pi} \int_0^{2\pi} 2R \sin(t/2) \, dt = 4R/\pi \approx 1.273 R$. Vì vậy cụm từ "một dây cung ngẫu nhiên" chỉ có nghĩa khi phân phối được nêu rõ.
:::

::: solution exr:vltn-width
Theo @exr:vltn-diameter, $w$ là một hàm định giá. Vì $h_{K + t}(u) = h_K(u) + \langle t, u \rangle$, các số hạng chứa $t$ triệt tiêu nhau trong $w$. Theo @eq:cbod-metric, $|w(K) - w(K')| \le 2 d_H(K, K')$, nên $w$ liên tục. Vì $h_{sK} = s h_K$ với $s > 0$, $w$ thuần nhất bậc $1$.

Giả sử $w = \sum_j c_j V_j$. Với $s > 0$, $\sum_j c_j V_j(K)(s^j - s) = 0$, nên $c_j V_j(K) = 0$ với $j \ne 1$ và mọi $K$. Với $K = B$, ta được $c_0 = c_2 = 0$, và $w = c_1 V_1$. Nhưng $w([0, e_1]) = 0$ và $w([0, e_2]) = 1$, trong khi cả hai đoạn thẳng đều có $V_1 = 1$. Đây là một mâu thuẫn. Giả thiết không thỏa mãn là tính bất biến qua các phép quay: $w$ chỉ bất biến qua các phép tịnh tiến.
:::

::: solution exr:vltn-constants
Dùng $\kappa_0 = 1$, $\kappa_1 = 2$, $\kappa_2 = \pi$ và $\kappa_3 = 4\pi/3$ trong @eq:vltn-kinematic. Khi đó $c_{3jj} = c_{3j3} = 1$ với mọi $j$, và
$$ c_{301} = \frac{\kappa_1 \kappa_2}{3 \kappa_3} = \frac12, \qquad c_{302} = \frac{\kappa_2 \kappa_1}{3 \kappa_3} = \frac12, \qquad c_{312} = \frac{2 \kappa_2^2}{3 \kappa_3 \kappa_1} = \frac{\pi}{4} . $$
Với $j = 0$: hình cầu $rB$ gặp $\rho sB + t$ khi và chỉ khi $|t| \le r + s$, nên vế trái bằng $\frac{4\pi}{3}(r + s)^3$. Theo @eq:vltn-balls, $V_1(rB) = 4r$, $V_2(rB) = 2\pi r^2$ và $V_3(rB) = \frac{4\pi}{3} r^3$. Vế phải bằng
$$ \tfrac{4\pi}{3} s^3 + \tfrac12 \cdot 4r \cdot 2\pi s^2 + \tfrac12 \cdot 2\pi r^2 \cdot 4s + \tfrac{4\pi}{3} r^3 = \tfrac{4\pi}{3} (r + s)^3 . $$
Với $j = 3$: với mỗi $\rho$, @thm:fub-tonelli cho
$$ \int \operatorname{vol}(K \cap (\rho L + t)) \, dt = \int_K \int \mathbf{1}_{\rho L}(x - t) \, dt \, dx = \operatorname{vol}(K) \operatorname{vol}(L) , $$
và $\nu_+$ có khối lượng $1$. Vế phải bằng $c_{333} V_3(K) V_3(L) = \operatorname{vol}(K) \operatorname{vol}(L)$.
:::

::: solution exr:vltn-translations
(a) Đặt $D^\pm = \{y : |y| \le 1, \ \pm\langle y, u \rangle \ge 0\}$, và với một đa giác $P$, đặt
$$ \beta_P(x) = \frac{2}{\pi r^2} \big( \operatorname{area}(P \cap (x + rD^-)) - \operatorname{area}(P \cap (x + rD^+)) \big) $$
với $r > 0$ nhỏ. Như trong @sec:vltn-dehn, gần $x \in P$, tập $P$ trùng với $x + T$ với một nón $T$, và với $x \notin P$ giá trị này bằng $0$. Vì vậy $\beta_P(x)$ không phụ thuộc vào $r$ nhỏ. Nếu $P_1, \dots, P_m$ là một cách cắt của $P$, thì diện tích có tính cộng, nên $\beta_P = \sum_i \beta_{P_i}$.

Cố định một đường thẳng $M$ vuông góc với $u$, và đánh dấu trên $M$ các đầu mút của $M \cap F$ với các mặt $F$ của $P$. Gọi $s$ là một đoạn mở nằm giữa hai điểm được đánh dấu liên tiếp. Nếu $s$ nằm trong $\partial P$, thì $s$ nằm trong một cạnh $F$, và khi đó $F \subseteq M$, nên $F$ có pháp tuyến ngoài $u$ hoặc $-u$. Gần một điểm của $s$, tập $P$ là nửa mặt phẳng $\{y : \langle y - x, u \rangle \le 0\}$ trong trường hợp thứ nhất, nên $\beta_P = 1$ trên $s$; trong trường hợp thứ hai, $\beta_P = -1$. Nếu $s$ nằm trong $\operatorname{int} P$, thì $\beta_P = 1 - 1 = 0$, và nếu $s$ không gặp $P$, thì $\beta_P = 0$. Vì vậy $\int_M \beta_P$ bằng độ dài của cạnh của $P$ nằm trên $M$ có pháp tuyến $u$ trừ đi độ dài của cạnh nằm trên $M$ có pháp tuyến $-u$. Lấy tổng trên hữu hạn đường thẳng $M$ vuông góc với $u$ chứa một cạnh của $P$ hoặc của một $P_i$ nào đó:
$$ H_u(P) = \sum_M \int_M \beta_P = \sum_i \sum_M \int_M \beta_{P_i} = \sum_i H_u(P_i) . $$
(b) Ta có $H_u(P + t) = H_u(P)$, nên cũng như $D_f$, $H_u$ được định nghĩa trên các tập đa giác ghép và bằng nhau với hai tập đồng dư cắt ghép bằng các phép tịnh tiến. Tam giác $\operatorname{conv}\{(0, 0), (1, 0), (0, 1)\}$ có một cạnh dài $1$ với pháp tuyến $-e_2$, và mặt của nó ứng với $e_2$ là một điểm, nên $H_{-e_2} = 1$. Với một hình vuông, $F(P, -u)$ là mặt đối diện của $F(P, u)$ và có cùng độ dài, nên $H_u = 0$ với mọi $u$.

(c) Nếu $P = 2c - P$, thì mặt ứng với $-u$ bằng $2c$ trừ đi mặt ứng với $u$, nên $H_u(P) = 0$ với mọi $u$.
:::

::: solution exr:vltn-hadwiger-low
*Trường hợp $n = 1$.* Các phép dời hình thuận của $\mathbb{R}$ là các phép tịnh tiến, và các vật thể là các điểm và các đoạn thẳng. Mọi điểm có cùng giá trị $c_0 = \mu(\{0\})$. Đặt $f(a) = \mu([0, a]) - c_0$ với $a \ge 0$. Các đoạn thẳng $[0, a]$ và $[a, a + b]$ có hợp là $[0, a + b]$ và giao là $\{a\}$, nên $f(a + b) = f(a) + f(b)$. Ánh xạ $a \mapsto [0, a]$ liên tục theo $d_H$, nên $f$ liên tục. Tính cộng cho $f(q) = q f(1)$ với $q \ge 0$ hữu tỉ, và tính liên tục cho $f(a) = c_1 a$ với $c_1 = f(1)$. Vậy $\mu = c_0 V_0 + c_1 V_1$.

*Trường hợp $n = 2$.* Theo trường hợp $n = 1$ trên đường thẳng $\mathbb{R} e_1$, có $c_0, c_1$ sao cho $\psi = \mu - c_0 V_0 - c_1 V_1$ bằng không trên các điểm và các đoạn thẳng nằm trên đường thẳng này. Như trong chứng minh của @thm:vltn-hadwiger, $\psi$ là một hàm định giá đơn liên tục, bất biến qua các phép dời hình thuận. Với hình chữ nhật $R(a, b) = [0, a] \times [0, b]$, các tập $R(a, b)$ và $R(a', b) + a e_1$ gặp nhau theo một đoạn thẳng và ghép thành $R(a + a', b)$. Theo @prop:vltn-simple-additive, $a \mapsto \psi(R(a, b))$ cộng tính và liên tục, nên bằng $a \, \psi(R(1, b))$. Điều tương tự đúng theo $b$, nên $\psi(R(a, b)) = cab$ với $c = \psi([0, 1]^2)$, và điều này cũng đúng với các hình chữ nhật bị quay.

Một tam giác vuông có hai cạnh góc vuông $a$ và $b$ và ảnh của nó qua phép quay một góc $\pi$ quanh trung điểm của cạnh huyền ghép thành một hình chữ nhật có các cạnh $a$ và $b$. Chúng gặp nhau theo cạnh huyền, nên tam giác có $\psi = cab/2 = c \operatorname{area}$. Trong mỗi tam giác, hai góc không phải là góc lớn nhất là các góc nhọn. Vì vậy đường cao kẻ từ đỉnh có góc lớn nhất có chân nằm bên trong cạnh đối diện, và nó cắt tam giác thành hai tam giác vuông. Vậy $\psi = c \operatorname{area}$ trên các tam giác. Theo @lem:vltn-triangulation và @prop:vltn-simple-additive, điều này đúng với các đa giác có điểm trong, và với các đa giác còn lại, cả hai vế đều bằng $0$. Theo @thm:cbod-polytopes và tính liên tục, $\psi = c V_2$, và $\mu = c_0 V_0 + c_1 V_1 + c V_2$.
:::

::: solution exr:vltn-sydler
(a) Đây là bước thứ nhất trong lời giải của phần (d) của @exr:vltn-hill.

(b) Một phép quay và một phép tịnh tiến dời $E$ đến mặt phẳng $x_3 = 0$ và dời $v$ đến $h e_3$ với $h = |v|$. Khi đó lập luận của (a), với cách cắt $Q$ thành một hình chữ nhật thay vì cách cắt $[0, a] \times [0, b]$, cho ta $Q + [0, h e_3] \sim [0, 1] \times [0, \operatorname{area} Q] \times [0, h]$.

(c) Vì $v$ không song song với $E$, mỗi điểm của $Z$ viết được duy nhất dưới dạng $x + sv$ với $x \in Q$ và $s \in \mathbb{R}$, và $P + kv$ là phần có $k \le s \le k + 1$. Đặt $H = \{z : \langle z, v \rangle = a\}$ và $\tau(z) = (\langle z, v \rangle - a)/|v|^2$. Khi đó $\tau(z + kv) = \tau(z) + k$, và $R + kv$ là phần của $Z$ có $k \le \tau \le k + 1$. Vì vậy các tập $R + kv$ phủ $Z$, và hai tập trong số đó chỉ gặp nhau tại nơi $\tau$ là số nguyên. Vì $\tau$ bị chặn trên $P$, chỉ có hữu hạn tập $P \cap (R + kv)$ khác rỗng. Mỗi tập là một đa diện lồi, và hợp $U$ của các tập có điểm trong là tập đóng. Các tập còn lại nằm trong hữu hạn mặt phẳng, nên $P \setminus U$ là tập mở trong $P$ có thể tích $0$, và như trong lời giải của @exr:vltn-hill, $U = P$. Vậy các mảnh này là một cách cắt của $P$. Cùng lập luận đó, với vai trò của $P$ và $R$ đổi chỗ cho nhau, cho thấy các mảnh $(P - kv) \cap R = (P \cap (R + kv)) - kv$ là một cách cắt của $R$. Vậy $P \sim R$. Mỗi $z \in R$ có dạng $y + \tau(z) v$ với $y \in Z \cap H$, nên $R = (Z \cap H) + [0, v]$. Ở đây $Z \cap H$ là ảnh của $Q$ qua phép chiếu dọc theo $v$ lên $H$, một đa giác lồi. Vậy $R$ là một lăng trụ với $v \perp H$.

Theo (c), (b) và (a), mỗi lăng trụ có thể tích $w$ đồng dư cắt ghép với $[0, 1]^2 \times [0, w]$, và @lem:vltn-transitive cho khẳng định.

(d) Jessen phát biểu kết quả này cho các lăng trụ trong Mục 3 [@jessen1968, page 242]. Các hình vẽ của ông cho thấy cùng ba bước như (a) đến (c) [@jessen1968, page 243]. Định lý 1 của ông trong Mục 4 phát biểu: hai phần tử của nhóm các khối đa diện của ông là tương đương khi và chỉ khi chúng có cùng thể tích và tương đương modulo các lăng trụ [@jessen1968, page 243]. Ở đây hai khối đa diện là tương đương nếu hiệu của chúng nằm trong nhóm con sinh bởi các hiệu $P - P_1 - \dots - P_k$ ứng với các cách cắt và các hiệu $P - gP$ ứng với các phép dời hình [@jessen1968, Section 2]. Các khối đa diện đồng dư cắt ghép thì tương đương. Điều ngược lại cũng đúng, nhưng đó là một định lý riêng mà ta không chứng minh ở đây. Theo nhận xét sau @prop:vltn-dehn-invariant và theo (c), các lăng trụ có $D_f = 0$. Vì vậy định lý Sydler được đưa về phát biểu rằng các khối đa diện có cùng các bất biến Dehn thì tương đương modulo các lăng trụ. Thể tích không đóng vai trò gì trong phát biểu đó.
:::

::: answer chk:vltn-opening

1. Cho tam giác có các đỉnh $a = (0, 0)$, $b = (4, 0)$ và $c = (1, 1)$. Bước 2 cắt dọc theo đoạn thẳng nối hai trung điểm $M = (\frac12, \frac12)$ và $N = (\frac52, \frac12)$ và quay tam giác phía trên một góc $\pi$ quanh $N$. Kết quả là hình bình hành có các đỉnh $(0, 0)$, $(4, 0)$, $(\frac92, \frac12)$, $(\frac12, \frac12)$. Một nhát cắt thẳng đứng tại $x = \frac12$ và một phép dời tam giác bên trái đi $(4, 0)$ cho hình chữ nhật $[\frac12, \frac92] \times [0, \frac12]$ có các cạnh $4$ và $\frac12$.
2. Không. Cắt $[0, 1]^2$ dọc theo $x_2 = \frac12$ và đặt nửa trên vào bên phải nửa dưới. Hình vuông có chu vi $4$ trở thành $[0, 2] \times [0, \frac12]$ có chu vi $5$.
3. Ta có $T = \operatorname{conv}\{(0, 0), (1, 1), (0, 1)\}$, $Q = \operatorname{conv}\{(0, 0), (1, 0), (1, 1)\}$ và $T + (1, 0) = \operatorname{conv}\{(1, 0), (2, 1), (1, 1)\}$. Khi đó $Q \cup (T + (1, 0))$ là hình bình hành $P(1)$ có các đỉnh $(0, 0)$, $(1, 0)$, $(2, 1)$, $(1, 1)$.
:::

::: answer chk:vltn-valuations

1. Mỗi cạnh gặp hai cạnh bên cạnh nó, và hai cặp cạnh đối diện rời nhau. Mỗi bộ ba chứa một cặp cạnh đối diện. Vậy $\chi = 4 - 4 = 0$.
2. Không. Với $K = [0, 1]^2$ và $L = [1, 2] \times [0, 1]$, vế trái của @eq:vltn-valuation bằng $2^2 + 0 = 4$ và vế phải bằng $1 + 1 = 2$.
3. Vật thể $K_1$ nằm trong phần trong của mỗi nửa không gian $\langle x, w_i \rangle \le h_{K_1}(w_i) + 1/k$, nên Bước 1 áp dụng được mỗi lần. Bước 1 giữ lại một phản ví dụ có $m$ phần tử và tổng bằng $1$. Nếu một phần tử trở thành rỗng, thì sẽ có một phản ví dụ có ít hơn $m$ phần tử khác rỗng, trái với cách chọn $m$.
:::

::: answer chk:vltn-dehn

1. Cả $12$ cạnh đều có góc $\pi/2$, và $f(\pi/2) = f(\pi)/2 = 0$. Vậy $D_f = 0$.
2. Mặt phẳng qua hai cạnh đối diện cắt hình lập phương thành hai lăng trụ. Đường chéo của hai mặt trở thành cạnh của cả hai lăng trụ, có độ dài $\sqrt{2}$, với các góc $\pi/2$ và $\pi/2$. Chúng không phải là cạnh của hình lập phương. Vì vậy @prop:vltn-dehn-invariant đòi hỏi $2\sqrt{2} f(\pi/2) + 2\sqrt{2} f(\pi/2) = 2\sqrt{2} f(\pi) = 0$.
3. Ta có $\cos(\pi - \theta) = -\cos\theta = -\frac13$ và $\pi - \theta \in [0, \pi]$. Hai mặt kề nhau của bát diện có các đỉnh $\pm e_i$ có các pháp tuyến $(1, 1, 1)/\sqrt{3}$ và $(1, 1, -1)/\sqrt{3}$, với tích vô hướng $\frac13$, nên góc bằng $\pi - \theta$. Với các cạnh dài $2$, $D_f = 12 \cdot 2 \cdot f(\pi - \theta) = -24 f(\theta)$.
:::

::: answer chk:vltn-klain

1. Ta có $\varphi(v_1, v_2) = |\det(v_1, v_2)| \, \mu([0, 1]^2) = 6 \mu([0, 1]^2)$, và giá trị này bằng $0$ dưới giả thiết của @thm:vltn-klain.
2. Các cạnh phía trên là các cạnh có $\langle u_F, v \rangle > 0$: cạnh bên phải, với $u_F = e_1$, và cạnh trên cùng, với $u_F = e_2$. Bóng $\pi(P)$ trên đường thẳng $v^\perp$ là đoạn thẳng từ $(\frac12, -\frac12)$ đến $(-\frac12, \frac12)$, có độ dài $\sqrt{2}$.
3. Bước 3 cho $\mu(P + [0, v]) = \mu(P)$ chỉ khi $\psi_v(\pi(P)) = 0$, và Bước 2 chỉ cho điều này với các bóng đối xứng. Trong ví dụ đặt sau phần chứng minh, $\psi_{e_3} = \frac34$ trên một tam giác. Ngoài ra, $K + [0, v]$ phải lại đối xứng để quy nạp theo các đoạn thẳng của một zonotope.
:::

::: answer chk:vltn-volume

1. Các cạnh đối diện với $(0, 0)$, $(4, 0)$ và $(0, 3)$ có độ dài $5$, $3$ và $4$. Vì vậy $z = (5 \cdot (0, 0) + 3 \cdot (4, 0) + 4 \cdot (0, 3))/12 = (1, 1)$ và $\rho = 2 \cdot 6/12 = 1$. Các chân đường vuông góc là $(1, 0)$, $(0, 1)$ và $(1, 1) + \frac15 (3, 4) = (\frac85, \frac95)$.
2. Tập $M$ là hình lập phương bỏ đi hai tứ diện ở góc tại $0$ và tại $(1, 1, 1)$. Nó có sáu đỉnh $e_i$ và $e_i + e_j$, và tám mặt tam giác: hai mặt nằm trong các mặt phẳng cắt và một mặt nằm trong mỗi mặt của hình lập phương. Đó là một bát diện, đối xứng dưới ánh xạ $\lambda \mapsto (1, 1, 1) - \lambda$, có thể tích $1 - 2 \cdot \frac16 = \frac23$.
3. Ánh xạ $x \mapsto v - x$ có phần tuyến tính $-I$ với $\det(-I) = (-1)^n$. Với $n = 2$, đó là một phép quay, nên $v - \Delta$ là ảnh của $\Delta$ qua một phép dời hình thuận. Với $n = 3$, ánh xạ này đảo hướng, và một đơn hình không nhất thiết có một phép đối xứng gương. Vì vậy Bước 1 cắt $\Delta$ thành các mảnh đi thành từng cặp đối xứng.
:::

::: answer chk:vltn-hadwiger

1. Hằng số $1$ bằng $1 \cdot V_0 + 0 \cdot V_1$, và độ dài bằng $0 \cdot V_0 + 1 \cdot V_1$.
2. Theo @thm:mixv-steiner với $s = 1$, $\operatorname{area}(K + B) = \kappa_2 V_0 + \kappa_1 V_1 + V_2 = \pi V_0 + 2V_1 + V_2$.
3. Không. Hàm này liên tục, bất biến qua phép dời hình và thuần nhất bậc $2$. Nếu nó là một hàm định giá, thì @cor:vltn-homogeneous sẽ cho $V_1^2 = c V_2$. Một đoạn thẳng có độ dài $1$ có $V_1^2 = 1$ và $V_2 = 0$.
:::

::: answer chk:vltn-kinematic

1. Ta được $2\pi(\pi + \pi) + 2\pi \cdot 2\pi = 8\pi^2$. Kiểm tra trực tiếp: hai hình tròn gặp nhau khi và chỉ khi $|t| \le 2$, một hình tròn có diện tích $4\pi$, với mỗi phép quay trong tập các phép quay có độ đo toàn phần $2\pi$.
2. Theo @eq:vltn-crofton với $n = 3$, $q = 1$ và $j = 0$, độ đo bằng $c_{302} V_2([0, 1]^3) = \frac12 \cdot 3 = \frac32$.
3. Giá trị trung bình bằng $2\ell/(\pi d) = 4/\pi \approx 1.27$. Giá trị này lớn hơn $1$, nên nó không phải là một xác suất: một cái kim có độ dài $2d$ có thể gặp hai hoặc ba đường thẳng.
:::

::: answer chk:vltn-beyond

1. Tập $K + [0, e_1]$ là hợp của $K$ và miền mà $K$ quét qua khi nó dời đi $e_1$, nên $\operatorname{vol}(K + [0, e_1]) = \operatorname{vol}(K) + h_K(e_2) + h_K(-e_2)$. Vậy $\mu_0 = 0$, $\mu_1(K) = h_K(e_2) + h_K(-e_2)$ là bề rộng theo hướng $e_2$, và $\mu_2$ là diện tích.
2. Từ $\operatorname{vol}(K + t[0, e_1]) = \operatorname{vol}(K) + 2t V(K, [0, e_1])$, ta được $V(K, [0, e_1]) = \frac12 \mu_1(K)$. Giá trị này bằng $0$ với $[0, e_1]$ và bằng $\frac12$ với $[0, e_2]$, nên hàm này không bất biến qua các phép quay. Nó là hàm chẵn, vì $h_{-K}(u) = h_K(-u)$.
3. @thm:vltn-alesker chỉ cho các giới hạn của các tổ hợp của thể tích hỗn hợp, và các tổ hợp này không nhất thiết bất biến qua các phép quay. Để được @thm:vltn-hadwiger, ta vẫn phải chứng minh rằng các giới hạn bất biến là các tổ hợp của các $V_j$, và đó là nội dung của định lý đó.
:::
