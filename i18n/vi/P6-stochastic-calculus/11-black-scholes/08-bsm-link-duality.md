---
title: "Liên hệ: sự vắng mặt của cơ hội kinh doanh chênh lệch giá như một quan hệ đối ngẫu"
source: content/P6-stochastic-calculus/11-black-scholes/08-bsm-link-duality.md
source_hash: "7bc13878"
translator: agent
reviewed_by: ""
---

Mục này xem @thm:bsm-no-arbitrage như một phát biểu của C4 Tối ưu hóa. Không có phần nào phía sau phụ thuộc vào mục này.

## Giá trạng thái trong một thị trường một kỳ {#sec:bsm-state-prices link=C4}

Xét một thị trường một kỳ có $m$ trạng thái $\omega_1, \dots, \omega_m$, mỗi trạng thái có xác suất dương, và có lãi suất $0$. Có $d$ tài sản. Tài sản $i$ có giá $p_i$ lúc này và chi trả $D_{ij}$ trong trạng thái $\omega_j$; tài sản thứ nhất là trái phiếu, với $p_1 = 1$ và $D_{1j} = 1$. Một danh mục đầu tư $\eta \in \mathbb{R}^d$ có chi phí $\eta \cdot p$ và chi trả vectơ $D^\top \eta \in \mathbb{R}^m$. Như trong @def:bsm-arbitrage, một cơ hội kinh doanh chênh lệch giá là một danh mục với $\eta \cdot p \le 0$ và $D^\top \eta \ge 0$, trong đó $\eta \cdot p < 0$ hoặc $D^\top \eta \neq 0$. Một vectơ $q \in \mathbb{R}^m$ với mọi $q_j > 0$ và $p = D q$ là một vectơ giá trạng thái (state prices): $q_j$ là giá lúc này của một đơn vị chỉ được trả trong trạng thái $\omega_j$.

::: proposition prop:bsm-state-prices (Giá trạng thái)
Thị trường không có cơ hội kinh doanh chênh lệch giá khi và chỉ khi nó có một vectơ giá trạng thái. Khi đó $\sum_j q_j = 1$, và $\mathbb{Q}(\omega_j) = q_j$ là một độ đo xác suất tương đương với $\mathbb{P}$ mà dưới nó mỗi giá là trung bình của khoản chi trả: $p_i = \mathbb{E}_{\mathbb{Q}} D_{i \cdot}$.
:::

::: proof
Cho $q$ là một vectơ giá trạng thái và cho $D^\top \eta \ge 0$. Khi đó $\eta \cdot p = \eta \cdot D q = (D^\top \eta) \cdot q \ge 0$, và dấu bằng chỉ xảy ra khi $D^\top \eta = 0$, vì mọi $q_j > 0$. Vậy không có danh mục nào là một cơ hội kinh doanh chênh lệch giá. Hàng của trái phiếu cho $1 = p_1 = \sum_j q_j$, và $p_i = \sum_j D_{ij} q_j$ là trung bình dưới $\mathbb{Q}$.

Chiều ngược lại khó hơn. Thị trường không có cơ hội kinh doanh chênh lệch giá khi và chỉ khi không gian con $L = \{ (-\eta \cdot p, D^\top \eta) : \eta \in \mathbb{R}^d \}$ của $\mathbb{R}^{1+m}$ chỉ gặp góc tọa độ không âm tại $0$. Khi đó một định lý luân phiên cùng loại với bổ đề Farkas, do Stiemke chứng minh, cho một vectơ có mọi tọa độ dương và trực giao với $L$. Sau khi nhân vectơ này với một hằng số để nó có dạng $(1, q)$, tính trực giao nói rằng $-\eta \cdot p + \eta \cdot D q = 0$ với mọi $\eta$, tức là $p = D q$. Ở đây ta không chứng minh định lý luân phiên này; xem Harrison và Pliska [@harrisonpliska1981].
:::

Mệnh đề này là dạng rời rạc của Mục 11.3. Mật độ $d\mathbb{Q}/d\mathbb{P}$ nhận giá trị $q_j/\mathbb{P}(\omega_j)$ trên $\omega_j$, tức là giá trạng thái trên một đơn vị xác suất, và giá thị trường của rủi ro $\theta$ của @prop:bsm-emm xác định mật độ này khi thời gian liên tục. C4 Chương 1 chứng minh bổ đề Farkas (@thm:cvxs-farkas): đúng một trong hai hệ $A x = b$, $x \ge 0$ và $A^\top y \ge 0$, $b^\top y < 0$ có nghiệm. Theo ngôn ngữ đó, các giá trạng thái là các biến đối ngẫu của bài toán tìm danh mục rẻ nhất chi trả ít nhất bằng một quyền lợi tài chính cho trước.

::: example ex:bsm-binomial (Một bước của một cây)
Một cổ phiếu có giá $100$ và chi trả $120$ hoặc $90$, và lãi suất là $0$. Các giá trạng thái là nghiệm của $q_u + q_d = 1$ và $120 q_u + 90 q_d = 100$, nên $q_u = 1/3$ và $q_d = 2/3$. Quyền chọn mua với giá thực hiện $100$ chi trả $20$ hoặc $0$, nên giá của nó là $20/3 = 6.6667$. Đó cũng là chi phí của một danh mục sao chép: với $\xi$ cổ phiếu và $b$ trong trái phiếu, các phương trình $120 \xi + b = 20$ và $90 \xi + b = 0$ cho $\xi = 2/3$ và $b = -60$, và $100 \cdot \frac23 - 60 = 6.6667$. Một danh mục gồm $\xi$ cổ phiếu mua bằng tiền đi vay có lãi $\xi (20, -10)$ trong hai trạng thái. Đường thẳng này chỉ gặp góc phần tư không âm tại $0$, và $q = (1/3, 2/3)$ trực giao với nó (@fig:bsm-binomial).
:::

::: figure fig:bsm-binomial {fig=p6-bsm-binomial width=0.95}
(a) Cây một bước: cổ phiếu ở mức $100$ đi tới $120$ với giá trạng thái $1/3$ hoặc tới $90$ với giá trạng thái $2/3$, và quyền chọn mua chi trả $20$ hoặc $0$. (b) Mặt phẳng của các khoản lãi trong hai trạng thái. Góc phần tư không âm được tô màu. Các khoản lãi $\xi (20, -10)$ của các danh mục gồm $\xi$ cổ phiếu mua bằng tiền đi vay tạo thành một đường thẳng qua $0$ chỉ gặp góc phần tư này tại $0$. Mũi tên theo hướng của $q = (1/3, 2/3)$ trực giao với đường thẳng.
:::
