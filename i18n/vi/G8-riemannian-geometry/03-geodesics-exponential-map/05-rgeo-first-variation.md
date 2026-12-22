---
title: "Biến phân bậc nhất"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/05-rgeo-first-variation.md
source_hash: "7c5010a4"
translator: agent
reviewed_by: ""
---

Một đường cong ngắn nhất không thể ngắn hơn khi ta xê dịch nó một chút. Điều kiện này là một phương trình: đạo hàm của độ dài bằng không. Nó lại cho phương trình đường trắc địa, và nó dùng được cho các đường cong có đầu mút di chuyển được.

Với một đường cong trơn từng khúc $c \colon [a, b] \to M$, ta dùng độ dài và năng lượng
$$ L(c) = \int_a^b |c'| \, dt , \qquad E(c) = \frac12 \int_a^b |c'|^2 \, dt . $$ {#eq:rgeo-energy}
Bất đẳng thức Cauchy-Schwarz cho $L(c)^2 \le 2(b - a) E(c)$, với đẳng thức khi và chỉ khi tốc độ không đổi. Năng lượng không có căn, nên nó dễ lấy đạo hàm hơn.

Một biến phân của $c$ là một ánh xạ liên tục $f \colon (-\delta, \delta) \times [a, b] \to M$ với $f(0, t) = c(t)$. Ánh xạ này trơn trên các dải nằm giữa hữu hạn thời điểm $a = t_0 < t_1 < \dots < t_k = b$. Viết $c_s = f(s, \cdot)$. Trường biến phân là $V(t) = \partial_s f(0, t)$. Nó liên tục dọc theo $c$. Gọi $\Delta_i = c'(t_i^+) - c'(t_i^-)$ là bước nhảy của vận tốc tại $t_i$, với $0 < i < k$.

::: theorem thm:rgeo-first-variation (Biến phân bậc nhất của năng lượng và độ dài)
**Biến phân bậc nhất của năng lượng** là
$$ \frac{d}{ds} E(c_s) \Big|_{s = 0} = \langle V, c' \rangle \Big|_a^b - \sum_{i=1}^{k-1} \langle V(t_i), \Delta_i \rangle - \int_a^b \langle V, D_t c' \rangle \, dt . $$ {#eq:rgeo-first-variation}
Nếu $c$ có tốc độ không đổi $\ell > 0$, thì $\frac{d}{ds} L(c_s)|_{s=0}$ là vế phải chia cho $\ell$.
:::

::: proof
Trên mỗi dải, ta dùng @eq:lcc-symmetry:
$$ \partial_s \, \tfrac12 |\partial_t f|^2 = \langle D_s \partial_t f, \partial_t f \rangle = \langle D_t \partial_s f, \partial_t f \rangle = \partial_t \langle \partial_s f, \partial_t f \rangle - \langle \partial_s f, D_t \partial_t f \rangle . $$
Đặt $s = 0$ và lấy tích phân trên $[t_{i-1}, t_i]$. Số hạng thứ nhất cho $\langle V, c' \rangle$ tại hai đầu của dải. Trong tổng theo $i$, thời điểm $t_i$ đóng góp $\langle V(t_i), c'(t_i^-) - c'(t_i^+) \rangle$. Điều này chứng minh @eq:rgeo-first-variation. Với độ dài, $\partial_s |\partial_t f| = \langle D_s \partial_t f, \partial_t f \rangle / |\partial_t f|$ gần $s = 0$, và tại $s = 0$ mẫu số là $\ell$.
:::

::: corollary cor:rgeo-critical (Các đường cong tới hạn là các đường trắc địa)
Một đường cong trơn từng khúc $c \colon [a, b] \to M$ là một đường trắc địa khi và chỉ khi $\frac{d}{ds} E(c_s)|_{s=0} = 0$ với mỗi biến phân có hai đầu mút cố định $c_s(a) = c(a)$ và $c_s(b) = c(b)$.
:::

::: proof
Nếu $c$ là một đường trắc địa và hai đầu mút cố định, thì mọi số hạng của @eq:rgeo-first-variation bằng $0$. Với chiều ngược lại, mỗi trường trơn từng khúc $V$ dọc theo $c$ với $V(a) = 0$ và $V(b) = 0$ là trường của biến phân $f(s, t) = \exp(sV(t))$. Biến phân này xác định với $|s|$ nhỏ, vì $[a, b]$ compact và $\mathcal{E}$ mở.

Lấy $V = \chi D_t c'$, trong đó $\chi \ge 0$ trơn, $\chi = 0$ tại mọi $t_i$, và $\chi > 0$ ở những nơi khác. Khi đó $\int \chi |D_t c'|^2 dt = 0$, nên $c$ là một đường trắc địa trên mỗi dải. Bây giờ lấy một trường $V$ với $V(t_i) = \Delta_i$. Khi đó $\sum_i |\Delta_i|^2 = 0$. Vậy vận tốc không có bước nhảy nào, và theo tính duy nhất trong @thm:rgeo-geodesic-flow, các khúc là các phần của một đường trắc địa.
:::

Một đường cong tới hạn không nhất thiết là ngắn nhất. Trên $S^2$, một cung đường tròn lớn có độ dài $\frac{3\pi}{2}$ là tới hạn. Nó có phải là một cực tiểu so với các đường cong ở gần hay không là câu hỏi của biến phân bậc hai trong Chương 7.

::: corollary cor:rgeo-perpendicular (Đường cong ngắn nhất giữa hai đa tạp con)
Cho $A, B \subseteq M$ là các đa tạp con nhúng, và cho $c \colon [a, b] \to M$ là một đường cong có tốc độ không đổi $\ell > 0$ với $c(a) \in A$ và $c(b) \in B$. Giả sử không có đường cong trơn từng khúc nào từ $A$ đến $B$ ngắn hơn. Khi đó $c$ là một đường trắc địa, và nó vuông góc với $A$ tại $c(a)$ và với $B$ tại $c(b)$.
:::

::: proof
Đường cong này là một đường ngắn nhất giữa hai đầu mút của chính nó, nên nó là một đường trắc địa theo @cor:rgeo-shortest-is-geodesic. Cho $u \in T_{c(a)}A$, và cho $\alpha$ là một đường cong trong $A$ với $\alpha(0) = c(a)$ và $\alpha'(0) = u$. Trong một bản đồ quanh $c(a)$, đặt
$$ f(s, t) = c(t) + \chi(t) (\alpha(s) - \alpha(0)) , $$
trong đó $\chi$ trơn, $\chi(a) = 1$, và $\chi = 0$ ở ngoài một khoảng ngắn mà trên đó $c$ nằm trong bản đồ. Với các $t$ khác, đặt $f(s, t) = c(t)$. Biến phân này bắt đầu trên $A$ và kết thúc tại $c(b)$, và $V(a) = u$. Vậy $L(c_s)$ có một cực tiểu tại $s = 0$, và biến phân bậc nhất cho $0 = -\langle u, c'(a) \rangle/\ell$. Với đầu mút kia, chứng minh giống như vậy.
:::

::: example ex:rgeo-nearest-line (Điểm gần nhất trên một đường thẳng)
Điểm nào của đường thẳng $x = 0$ trong nửa mặt phẳng gần $p = (1, 1)$ nhất? Các đường trắc địa gặp đường thẳng này theo góc vuông là các nửa đường tròn có tâm $0$. Đường đi qua $p$ gặp đường thẳng này tại $q = (0, \sqrt2)$. Theo @eq:rmet-half-space-distance, khoảng cách từ $p$ đến $(0, y)$ là
$$ \operatorname{arcosh}\Big(1 + \frac{1 + (1 - y)^2}{2y}\Big) = \operatorname{arcosh} \frac{2 + y^2}{2y} . $$
Phân số này đạt giá trị nhỏ nhất $\sqrt2$ tại $y = \sqrt2$. Vậy $q$ là điểm gần nhất, ở khoảng cách $\operatorname{arcosh} \sqrt2 = 0.8814$.
:::

::: check chk:rgeo-first-variation
1. Vì sao @thm:rgeo-first-variation cần $\ell > 0$ cho độ dài?
2. Cho $c$ là một đường cong đóng, và cho mọi $c_s$ đều đóng. Những đường cong đóng nào là tới hạn đối với $E$?
3. Tính $L$ và $E$ cho $c(t) = (t^2, 0)$, $0 \le t \le 1$, trong $\mathbb{R}^2$, và so sánh $L^2$ với $2E$.
:::
