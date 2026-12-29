---
title: "Điểm khởi đầu, và cột mốc"
source: content/C17-convex-analysis/12-path-following/04-pfol-milestone.md
source_hash: "960a0895"
translator: agent
reviewed_by: ""
---

@thm:pfol-short-step cần một điểm khởi đầu: một cặp $(x_0, t_0)$ với $\lambda_{t_0}(x_0) \le 1/9$. Trong thực tế ta chỉ biết một điểm $y_0 \in \operatorname{int} Q$ nào đó. Mục này tìm một điểm khởi đầu từ $y_0$ và đếm tất cả các bước Newton. Số bước này là cột mốc của lý thuyết.

Chất lượng của $y_0$ thể hiện qua vị trí của nó so với tâm giải tích $x_F$. Đặt
$$ \pi = \inf \{ s > 0 : x_F + (y_0 - x_F)/s \in Q \} . $$
Đây là phiếm hàm Minkowski của $Q - x_F$ tại $y_0 - x_F$. Vì $y_0$ là một điểm trong nên $\pi < 1$, và $1 - \pi$ nhỏ khi $y_0$ gần biên. Ta cũng đặt $V = \max_Q \langle c, \cdot \rangle - \min_Q \langle c, \cdot \rangle$, một số dương vì $c \ne 0$.

::: theorem thm:pfol-milestone (Bám đường từ một điểm trong đã biết) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $Q$, $\varphi$ và $c$ như ở @sec:pfol-path, cho $y_0 \in \operatorname{int} Q$, và cho $0 < \varepsilon \le 1$. Có một phương pháp dùng không quá
$$ 3 + 9 \sqrt{\nu} \Big( \log \frac{108 \, \nu^2}{1 - \pi} + \log \frac{16 \, \nu^2}{\varepsilon} \Big) $$ {#eq:pfol-milestone}
bước Newton và dừng tại một điểm $x \in \operatorname{int} Q$ với $\langle c, x \rangle - c^* \le \varepsilon V$.
:::

Chứng minh có bốn phần. (1) Hai ước lượng so sánh các chuẩn đối ngẫu tại các điểm khác nhau. (2) Một đường phụ dẫn từ $y_0$ về phía $x_F$. (3) Một bước Newton chuyển sang đường trung tâm. (4) Các bước ngắn của @thm:pfol-short-step hoàn tất, và ta đếm số bước.

::: proof
(1) Hai ước lượng. Theo @thm:scbr-dikin, $x + h \in \operatorname{int} Q$ mỗi khi $\lVert h \rVert_x < 1$, và theo @thm:scbr-centre, $Q$ nằm trong ellipsoid $\{ y : \lVert y - x_F \rVert_{x_F} \le \nu + 2 \sqrt{\nu} \}$.

(F1) $\lVert \varphi'(y_0) \rVert_{x_F}^* \le \nu / (1 - \pi)$. Lấy $\pi < \pi' < 1$. Khi đó $w = x_F + (y_0 - x_F)/\pi'$ nằm trong $Q$, vì do tính lồi, tập các $s$ hợp lệ trong định nghĩa của $\pi$ đóng theo chiều tăng. Với $\lVert h \rVert_{x_F} < 1$ ta có
$$ y_0 + (1 - \pi') h = \pi' w + (1 - \pi')(x_F + h) , $$
và điểm này nằm trong $\operatorname{int} Q$ theo @lem:cvxs-segment, vì $x_F + h$ là một điểm trong. Theo @prop:scbr-semiboundedness tại $y_0$, $(1 - \pi') \langle \varphi'(y_0), h \rangle \le \nu$. Điều tương tự đúng với $-h$. Vậy $\lVert \varphi'(y_0) \rVert_{x_F}^* \le \nu / (1 - \pi')$ với mọi $\pi'$ như vậy.

(F2) $\lVert s \rVert_x^* \le (\nu + 2 \sqrt{\nu}) \lVert s \rVert_{x_F}^*$ với mọi $x \in \operatorname{int} Q$. Nếu $\lVert h \rVert_x < 1$ thì $x + h$ và $x - h$ nằm trong $Q$, nên nằm trong ellipsoid. Bất đẳng thức tam giác cho $\lVert h \rVert_{x_F} \le \nu + 2 \sqrt{\nu}$, và $\langle s, h \rangle \le \lVert s \rVert_{x_F}^* \lVert h \rVert_{x_F}$.

Tương tự, $x_F \pm h \in Q$ với $\lVert h \rVert_{x_F} < 1$, nên $2 \langle c, h \rangle \le V$ và $\lVert c \rVert_{x_F}^* \le V/2$.

(2) Đường phụ. Đặt $d = - \varphi'(y_0)$ và $g_\tau(x) = \tau \langle d, x \rangle + \varphi(x)$. Với $\tau = 1$, điểm $y_0$ là điểm cực tiểu của $g_1$. Đặt $u = \gamma / (\beta + \sqrt{\nu})$ như ở @thm:pfol-short-step. Ta giảm $\tau$ theo hệ số $1 + u$, rồi thực hiện một bước Newton đầy đủ cho $g_\tau$. Nếu độ giảm Newton $\lVert \tau d + \varphi'(x) \rVert_x^*$ không lớn hơn $\beta$ thì với $\tau^+ = \tau/(1 + u)$
$$ \lVert \tau^+ d + \varphi'(x) \rVert_x^* \le \beta + \frac{u}{1 + u} \lVert \tau d \rVert_x^* \le \beta + u (\beta + \sqrt{\nu}) = \frac14 , $$
vì $\lVert \tau d \rVert_x^* \le \beta + \sqrt{\nu}$ như trong chứng minh của @prop:pfol-gap. Phần còn lại của chứng minh @thm:pfol-short-step vẫn đúng nguyên văn. Sau $k_1$ bước, $\tau = (1 + u)^{-k_1}$, và theo (F2) và (F1)
$$ \lVert \varphi'(x) \rVert_x^* \le \beta + \tau \lVert d \rVert_x^* \le \frac19 + \tau \, \frac{\nu (\nu + 2 \sqrt{\nu})}{1 - \pi} . $$
Vì $\nu + 2 \sqrt{\nu} \le 3 \nu$, số hạng cuối không lớn hơn $1/36$ khi $(1 + u)^{k_1} \ge 108 \nu^2 / (1 - \pi)$. Khi đó $\lVert \varphi'(x) \rVert_x^* \le 5/36$.

(3) Bước chuyển. Đặt $t_0 = 1 / (9 \lVert c \rVert_x^*)$. Khi đó $\lambda_{t_0}(x) \le 1/9 + 5/36 = 1/4$, và theo @thm:scbr-newton, một bước Newton đầy đủ cho $f_{t_0}$ cho một điểm $x_0$ với $\lambda_{t_0}(x_0) \le 1/9$. Theo (F2), $1/t_0 \le 9 (\nu + 2 \sqrt{\nu}) V / 2$.

(4) Đếm số bước. Sau $k_2$ bước ngắn từ $(x_0, t_0)$, @thm:pfol-short-step cho
$$ \langle c, x_{k_2} \rangle - c^* \le \frac{41 \nu}{36 \, t_0 (1 + u)^{k_2}} \le \frac{41 \nu (\nu + 2 \sqrt{\nu})}{8 \, (1 + u)^{k_2}} \, V \le \frac{16 \nu^2}{(1 + u)^{k_2}} \, V . $$
Vậy chỉ cần $(1 + u)^{k_2} \ge 16 \nu^2 / \varepsilon$. Trong chứng minh của @thm:pfol-short-step ta đã thấy $\log(1 + u) \ge 1 / (9 \sqrt{\nu})$. Vậy ta có thể lấy $k_1$ và $k_2$ là các số nguyên nhỏ nhất không nhỏ hơn $9 \sqrt{\nu} \log(108 \nu^2 / (1 - \pi))$ và $9 \sqrt{\nu} \log(16 \nu^2 / \varepsilon)$. Cộng thêm bước chuyển, $k_1 + 1 + k_2$ không lớn hơn @eq:pfol-milestone.
:::

Phương pháp không bao giờ tính $x_F$ hay $\pi$. Pha một dừng khi $\lVert \varphi'(x) \rVert_x^* \le 5/36$, một điều kiện nó kiểm tra được, và định lý chỉ chặn thời điểm điều kiện đó được thỏa. @fig:pfol-phase-one vẽ cả hai đường trên bài toán quy hoạch của cuốn sách.

::: figure fig:pfol-phase-one {fig=c17-pfol-phase-one width=0.85}
Hai pha trên bài toán quy hoạch của cuốn sách. Đường cong nét đứt là đường phụ $\tau \mapsto \operatorname{argmin} g_\tau$ từ $y_0 = (0.3, 1.75)$, nơi $\tau = 1$, đến tâm giải tích $x_F$, nơi $\tau = 0$. Pha một rời nó ở gần $x_F$. Đường cong liền là đường trung tâm từ $x_F$ đến nghiệm $(3, 1)$. Ở đây $\pi \approx 0.851$.
:::

Với $\varepsilon$ cố định, số bước là $O(\sqrt{\nu} \log(\nu / (1 - \pi)))$. Hai yếu tố quyết định chi phí của một phương pháp: tham số $\nu$, có mặt trong số bước, và chi phí của một bước Newton. @tbl:pfol-costs liệt kê cả hai với các bài toán quy hoạch chính. Ở đây $n$ là số biến.

| Tập $Q$ | hàm chắn | $\nu$ | chi phí của $\varphi''(x)$ |
|---|---|---|---|
| $m$ hàng $\langle a_i, x \rangle \le b_i$ | $- \sum_i \log (b_i - \langle a_i, x \rangle)$ | $m$ | $O(m n^2)$ |
| $\lVert F x + g \rVert \le \langle f, x \rangle + e$, $F$ có $\ell$ hàng | $- \log \big( (\langle f, x \rangle + e)^2 - \lVert F x + g \rVert^2 \big)$ | $2$ | $O(\ell n^2)$ |
| $B - \sum_i x_i A_i \succeq 0$ trong $\mathbb{S}^k$ | $- \log \det (B - \sum_i x_i A_i)$ | $k$ | $O(n k^3 + n^2 k^2)$ |
| quy hoạch hyperbolic bậc $m$ | $- \log p$ (@thm:hpbl-barrier) | $m$ | phụ thuộc vào $p$ |
| mọi $Q$ không chứa đường thẳng | hàm chắn của @cor:scbr-all-domains | không quá $n + 1$ | không có công thức tường minh |

: Tham số và chi phí của ma trận Hesse với các hàm chắn chính. Mỗi bước Newton còn giải một hệ cỡ $n \times n$, với $O(n^3)$ phép tính. {#tbl:pfol-costs}

Ở hàng nửa xác định, các phần tử của ma trận Hesse là $\operatorname{tr}(S^{-1} A_i S^{-1} A_j)$ với $S = B - \sum_i x_i A_i$. Các tích $S^{-1} A_i$ tốn $O(n k^3)$ và các vết tốn $O(n^2 k^2)$. Ở hàng Lorentz, tham số bằng $2$ bất kể cỡ của $F$, nên một bài toán có $r$ ràng buộc như vậy có $\nu = 2r$. Hàm chắn ở hàng cuối là lôgarit của một tích phân trong không gian nhiều chiều (@sec:scbr-entropic). Nói chung một phương pháp chỉ có thể ước lượng nó, nên hàng này chủ yếu có ý nghĩa về lý thuyết.

::: check chk:pfol-milestone
(a) Với bài toán quy hoạch của cuốn sách, với $\nu = 5$, $\pi = 0.851$ và $\varepsilon = 10^{-6}$, hãy tính giá trị của @eq:pfol-milestone. (b) $\pi$ bằng bao nhiêu khi $y_0 = x_F$? (c) Tại sao chứng minh dùng đường phụ, thay vì các bước ngắn trên $f_t$ bắt đầu tại $y_0$ với một $t$ nhỏ?
:::
