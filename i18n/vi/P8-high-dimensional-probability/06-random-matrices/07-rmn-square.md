---
title: "Giá trị kỳ dị nhỏ nhất của một ma trận vuông"
source: content/P8-high-dimensional-probability/06-random-matrices/07-rmn-square.md
source_hash: "ce8f612c"
translator: agent
reviewed_by: ""
---

Với $m = n$, cận dưới của @thm:rmn-two-sided là số âm và không cho thông tin gì. Trong mục này, $G$ là một ma trận $n \times n$ có các phần tử độc lập với phân phối $N(0, 1)$. Ma trận $G$ có khả nghịch không, và $\lVert G^{-1} \rVert = 1/s_n(G)$ lớn đến đâu?

::: theorem thm:rmn-smallest (Giá trị kỳ dị nhỏ nhất) {lean="none: không có trong Mathlib"}
Với mọi $n \ge 1$ và mọi $\varepsilon > 0$
$$ \mathbb{P}\Big( s_n(G) \le \frac{\varepsilon}{\sqrt n} \Big) \le C \varepsilon . $$ {#eq:rmn-smallest}
Hằng số $C = 4 \sqrt{2/\pi} = 3.19\ldots$ là đủ.
:::

Ở đây, dùng một lưới của mặt cầu thì quá tốn kém. Lưới phải mịn đến mức phần mất đi do cận hợp lớn hơn phần thu được nhờ xác suất nhỏ ứng với một $x$. Chứng minh xét ma trận nghịch đảo, trước hết theo một hướng cố định rồi theo một hướng ngẫu nhiên.

::: lemma lem:rmn-inverse (Ma trận nghịch đảo theo một hướng) {lean="none: không có trong Mathlib"}
Ma trận $G$ khả nghịch hầu chắc chắn. Với một vectơ đơn vị cố định $x \in \mathbb{R}^n$, biến $1 / \lvert G^{-1} x \rvert$ có cùng phân phối với $\lvert g_1 \rvert$, trong đó $g_1$ có phân phối $N(0, 1)$. Vậy với $r > 0$
$$ \mathbb{P}( \lvert G^{-1} x \rvert \ge r ) = \mathbb{P}\Big( \lvert g_1 \rvert \le \frac1r \Big) \le \sqrt{\frac2\pi} \; \frac1r . $$ {#eq:rmn-inverse}
:::

::: proof
*Tính khả nghịch.* Nếu $G$ suy biến thì một trong các hàng của nó, $G_i$, nằm trong không gian con $H$ sinh bởi các hàng còn lại. Lấy vectơ $e_j$ đầu tiên với $e_j \notin H$, chiếu nó lên phần bù trực giao của $H$, rồi chia cho độ dài. Vectơ đơn vị $\nu$ nhận được trực giao với $H$, kể cả khi các hàng còn lại phụ thuộc tuyến tính. Vectơ $\nu$ là một hàm đo được của các hàng này: nếu $M$ là ma trận gồm các hàng đó thì phép chiếu là giới hạn của $I - M^{\mathsf T} (M M^{\mathsf T} + \delta I)^{-1} M$ khi $\delta \to 0$. Hàng $G_i$ độc lập với $\nu$, nên $\langle G_i, \nu \rangle$ có phân phối $N(0, 1)$, và biến này bằng $0$ với xác suất $0$.

*Một hướng.* Cho $U$ là một ma trận trực giao với $Ux = e_1$. Các cột của $UG$ là các vectơ Gauss chuẩn tắc độc lập (@prop:lind-gaussian-linear), nên $UG$ có cùng phân phối với $G$. Vì $G^{-1} x = (UG)^{-1} e_1$, ta có thể lấy $x = e_1$. Đặt $z = G^{-1} e_1$. Khi đó $Gz = e_1$ có nghĩa là
$$ \langle G_1, z \rangle = 1 , \qquad \langle G_i, z \rangle = 0 \quad \text{với } i \ge 2 . $$
Gọi $H$ là không gian con sinh bởi các hàng $G_2, \ldots, G_n$. Hầu chắc chắn $H$ có số chiều $n - 1$. Gọi $\nu$ là vectơ đơn vị được dựng như trên. Vectơ này chỉ phụ thuộc vào các hàng $G_2, \ldots, G_n$. Khi đó $z = \pm \lvert z \rvert \nu$, nên $1 = \lvert z \rvert \, \lvert \langle G_1, \nu \rangle \rvert$ và
$$ \frac{1}{\lvert G^{-1} e_1 \rvert} = \lvert \langle G_1, \nu \rangle \rvert = \operatorname{dist}(G_1, H) . $$ {#eq:rmn-row-distance}
Vectơ $\nu$ độc lập với $G_1$. Vậy $\langle G_1, \nu \rangle$ có phân phối $N(0, 1)$ ứng với mỗi giá trị của $\nu$, do đó cũng có phân phối này khi không có điều kiện. Mật độ của biến này không vượt quá $1/\sqrt{2\pi}$, và đoạn $[-\frac1r, \frac1r]$ có độ dài $\frac2r$.
:::

::: proof (Chứng minh của @thm:rmn-smallest)
Cho $\theta$ có phân phối đều trên $S^{n-1}$ và độc lập với $G$. Trước hết, cố định một ma trận khả nghịch $G$. Có một vectơ đơn vị $y$ thỏa mãn $\lvert (G^{-1})^{\mathsf T} y \rvert = \lVert G^{-1} \rVert$, và ta viết $(G^{-1})^{\mathsf T} y = \lVert G^{-1} \rVert z$ với một vectơ đơn vị $z$. Khi đó
$$ \lvert G^{-1} \theta \rvert \ge \lvert \langle G^{-1} \theta, y \rangle \rvert = \lvert \langle \theta, (G^{-1})^{\mathsf T} y \rangle \rvert = \lVert G^{-1} \rVert \, \lvert \langle \theta, z \rangle \rvert . $$
Với xác suất ít nhất là $\frac12$ theo $\theta$, ta có $\lvert \langle \theta, z \rangle \rvert \ge \frac{1}{2 \sqrt n}$. Thật vậy, với $n \ge 3$, mật độ của $\sqrt n \langle \theta, z \rangle$ nhỏ hơn $0.4$ (@eq:rvd-density-bound), nên trường hợp ngược lại có xác suất không vượt quá $0.4$. Trường hợp ngược lại có xác suất $\frac2\pi \arcsin \frac{1}{2 \sqrt2} < 0.24$ khi $n = 2$, và có xác suất $0$ khi $n = 1$.

Bây giờ $G$ lại là ngẫu nhiên. Theo ước lượng trên
$$ \mathbb{P}\Big( \lvert G^{-1} \theta \rvert \ge \frac{1}{2 \varepsilon} \Big) \ge \frac12 \, \mathbb{P}\Big( \lVert G^{-1} \rVert \ge \frac{\sqrt n}{\varepsilon} \Big) = \frac12 \, \mathbb{P}\Big( s_n(G) \le \frac{\varepsilon}{\sqrt n} \Big) . $$
Với mỗi giá trị cố định của $\theta$, @lem:rmn-inverse chặn vế trái bởi $\sqrt{2/\pi} \cdot 2 \varepsilon$. Vậy cận này cũng đúng khi $\theta$ ngẫu nhiên.
:::

Nhân tử $\sqrt n$ đến từ hướng ngẫu nhiên: một hướng như vậy chỉ cho thấy một phần có cỡ $1/\sqrt n$ của $\lVert G^{-1} \rVert$. Kết hợp với @thm:rmn-upper, tỉ số $s_1(G)/s_n(G)$, tức là số điều kiện của $G$, có cỡ không quá $n/\varepsilon$ với xác suất ít nhất là $1 - C\varepsilon - 2e^{-n}$. Edelman tìm ra phân phối giới hạn [@edelman1988], mà chúng tôi phát biểu không kèm chứng minh:
$$ \lim_{n \to \infty} \mathbb{P}\big( \sqrt n \, s_n(G) \le \varepsilon \big) = 1 - e^{-\varepsilon - \varepsilon^2/2} . $$ {#eq:rmn-edelman}
Khi $\varepsilon$ nhỏ, giới hạn này vào khoảng $\varepsilon$, nên cỡ của cận trong @eq:rmn-smallest là đúng. @fig:rmn-smallest so sánh giới hạn với các mẫu.

::: figure fig:rmn-smallest {fig=p8-rmn-smallest width=0.85}
Hàm phân phối của $\sqrt n \, s_n(G)$, mỗi hàm tính từ $2000$ mẫu, với $n = 2$ (nét chấm), $n = 10$ (nét đứt) và $n = 100$ (nét liền). Đường đậm màu xám là giới hạn @eq:rmn-edelman. Đường thẳng ở bên trái là cận $4 \sqrt{2/\pi} \, \varepsilon$.
:::

Đối với các dấu ngẫu nhiên, khoảng cách trong @eq:rmn-row-distance có thể bằng $0$ với xác suất lớn, như đã thấy sau @cor:rmn-distance. Hai hàng của một ma trận gồm các dấu bằng nhau hoặc đối nhau với xác suất $2^{1-n}$, nên với $n$ cố định, không thể có một cận tiến tới $0$ cùng với $\varepsilon$. Mark Rudelson và Roman Vershynin đã chứng minh dạng đúng.

::: theorem thm:rmn-signs (Rudelson và Vershynin) {lean="none: còn xa Mathlib; phát biểu được trích dẫn"}
Cho $A$ là một ma trận $n \times n$ có các phần tử là các bản sao độc lập của một biến có kỳ vọng $0$, phương sai $1$ và chuẩn $\psi_2$ không quá $K$. Khi đó có các hằng số $C > 0$ và $c \in (0, 1)$ chỉ phụ thuộc vào $K$ sao cho
$$ \mathbb{P}\Big( s_n(A) \le \frac{\varepsilon}{\sqrt n} \Big) \le C \varepsilon + c^n \qquad \text{với mọi } \varepsilon \ge 0 . $$ {#eq:rmn-signs-bound}
:::

Chứng minh [@rudelsonvershynin2008b] nằm ngoài phạm vi của cuốn này. Chứng minh đó đo xem phải nhân vectơ pháp tuyến $\nu$ với một số lớn đến đâu để bội nhận được nằm gần một vectơ có các tọa độ nguyên. Với các dấu và $\varepsilon = 0$, định lý nói rằng ma trận suy biến với xác suất không vượt quá $c^n$. Konstantin Tikhomirov chứng minh rằng xác suất này là $\big( \frac12 + o(1) \big)^n$ [@tikhomirov2020]. Đây cũng là tốc độ giảm của xác suất để có hai hàng hoặc hai cột bằng nhau hay đối nhau.

::: check chk:rmn-square
1. Với $n = 1$, $G$ và $s_n(G)$ là gì? Hãy so sánh xác suất chính xác với @eq:rmn-smallest.
2. Vì sao $\nu$ không được phụ thuộc vào $G_1$?
3. Định lý không cho một cận nào của $\mathbb{E} \lVert G^{-1} \rVert$. Dùng @lem:rmn-inverse, hãy chứng tỏ rằng kỳ vọng này bằng vô cực.
:::
