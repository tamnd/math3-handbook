---
title: "Bước ngẫu nhiên trên đồ thị"
source: content/D15-randomized-algorithms/05-random-walks-electrical/02-rwg-walks.md
source_hash: "a08d03c5"
translator: agent
reviewed_by: ""
---

Trong chương này, một đồ thị $G = (V, E)$ là hữu hạn, đơn và liên thông, có $n \ge 2$ đỉnh và $m \ge 1$ cạnh, trừ khi chúng tôi nói khác đi. Bậc $d(v)$ là số đỉnh kề của $v$, nên $d(v) \ge 1$ và $\sum_v d(v) = 2m$. Ta viết $x \sim y$ khi $xy$ là một cạnh.

[[simple-random-walk|Bước ngẫu nhiên đơn giản]] trên $G$ là xích Markov $(X_t)_{t \ge 0}$ trên $V$ có ma trận chuyển
$$ P(x, y) = \frac{1}{d(x)} \quad \text{nếu } x \sim y , \qquad P(x, y) = 0 \quad \text{nếu không} . $$ {#eq:rwg-walk}
Ta viết $\mathbb{P}_x$ và $\mathbb{E}_x$ cho bước ngẫu nhiên bắt đầu ở $x$. Vì $G$ liên thông nên xích là tối giản.

::: definition def:rwg-hitting (Thời gian chạm và thời gian khứ hồi) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Với một đỉnh $v$, thời điểm chạm là $\tau_v = \min\{t \ge 0 : X_t = v\}$, và thời điểm quay lại là $\tau_v^+ = \min\{t \ge 1 : X_t = v\}$. Thời gian chạm trung bình là $H(u, v) = \mathbb{E}_u \tau_v$, và **thời gian khứ hồi** là $C(u, v) = H(u, v) + H(v, u)$.
:::

Đây là các [[hitting-time|thời điểm chạm]] của @def:cmc-hitting-time, với tập $\{v\}$, nên $H(v, v) = 0$. Mọi giá trị trung bình này đều hữu hạn, vì thời gian để tới một trạng thái có đuôi hình học (@lem:markov-geometric-tail). Thời gian khứ hồi là đối xứng, nhưng $H(u, v)$ và $H(v, u)$ có thể khác nhau.

Theo phân tích bước đầu (@thm:first-step-analysis), hàm $h(x) = H(x, v)$ thỏa mãn
$$ h(v) = 0 , \qquad h(x) = 1 + \frac{1}{d(x)} \sum_{y \sim x} h(y) \quad (x \ne v) . $$ {#eq:rwg-first-step}
@eq:rwg-first-step chỉ có một nghiệm thực, theo bổ đề tiếp theo. Ta cũng dùng bổ đề này cho các điện thế.

::: lemma lem:rwg-maximum (Nguyên lý cực đại) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $G$ là một đồ thị hữu hạn liên thông, có thể có cạnh bội, và cho $Q$ là một ma trận chuyển trên $V$ với $Q(x, y) > 0$ nếu $x \sim y$ và $Q(x, y) = 0$ nếu không. Cho $D$ là một tập các đỉnh với $D \ne V$, và cho $f : V \to \mathbb{R}$ thỏa mãn $f(x) = \sum_y Q(x, y) f(y)$ với mỗi $x \in D$. Khi đó $f$ đạt giá trị lớn nhất trên $V$ tại một đỉnh nằm ngoài $D$. Nói riêng, nếu $f = 0$ bên ngoài $D$ thì $f = 0$ ở mọi nơi.
:::

::: proof
Gọi $M$ là giá trị lớn nhất của $f$, và cho $f(x_0) = M$. Nếu $x_0 \notin D$ thì ta đã xong. Nếu không, hãy chọn một đường đi ngắn nhất $x_0, x_1, \dots, x_k$ trong $G$ từ $x_0$ tới tập $V \setminus D$. Đường đi này tồn tại vì $G$ liên thông và $V \setminus D$ không rỗng. Khi đó $x_0, \dots, x_{k-1}$ nằm trong $D$ và $x_k \notin D$. Giả sử $f(x_i) = M$ với một $i < k$ nào đó. Giá trị $f(x_i)$ là một trung bình của các giá trị $f(y)$, $y \sim x_i$, với các trọng số dương. Mỗi $f(y)$ nhiều nhất là $M$, nên mỗi giá trị đó bằng $M$. Nói riêng, $f(x_{i+1}) = M$. Theo quy nạp, $f(x_k) = M$, và $x_k$ nằm ngoài $D$.

Nếu $f = 0$ bên ngoài $D$ thì giá trị lớn nhất của $f$ là $0$. Hàm $-f$ thỏa mãn cùng các giả thiết đó, nên giá trị lớn nhất của $-f$ cũng là $0$. Vậy $f = 0$.
:::

Cho $h$ và $h'$ là hai nghiệm thực của @eq:rwg-first-step. Hiệu $f = h - h'$ của chúng thỏa mãn $f(x) = \frac{1}{d(x)}\sum_{y \sim x} f(y)$ với $x \ne v$, và $f(v) = 0$. Với $Q = P$ và $D = V \setminus \{v\}$, bổ đề cho $f = 0$. Vậy các số $H(x, v)$ là nghiệm duy nhất của một hệ tuyến tính. Các chương trình trong `examples/D15/walks/` giải những hệ như vậy bằng số học hữu tỉ chính xác, và các phép thử của chúng kiểm tra các giá trị và các đẳng thức của chương này trên các đồ thị nhỏ.

::: proposition prop:rwg-stationary (Phân phối dừng của bước ngẫu nhiên) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Bước ngẫu nhiên đơn giản trên $G$ có phân phối dừng duy nhất $\pi(v) = d(v)/2m$, và thời gian quay lại trung bình của mỗi đỉnh $v$ là $\mathbb{E}_v \tau_v^+ = 2m/d(v)$.
:::

::: proof
Các số $\pi(v)$ là dương, và chúng có tổng bằng $1$ vì $\sum_v d(v) = 2m$. Với $x \sim y$, ta có $\pi(x)P(x, y) = \frac{d(x)}{2m} \cdot \frac{1}{d(x)} = \frac{1}{2m}$, và biểu thức này đối xứng theo $x$ và $y$. Với các cặp khác, cả hai vế của $\pi(x)P(x, y) = \pi(y)P(y, x)$ đều là $0$. Vậy $\pi$ thỏa mãn [[detailed-balance|cân bằng chi tiết]], và nó là phân phối dừng theo @prop:detailed-balance-stationary. Xích là hữu hạn và tối giản, nên phân phối dừng của nó là duy nhất (@thm:stationary-exists-unique). Theo @thm:cmc-positive-recurrence, một xích tối giản có phân phối dừng là hồi quy dương, và $\pi(v)$ là nghịch đảo của thời gian quay lại trung bình của $v$. Đây là công thức Kac. Vậy $\mathbb{E}_v \tau_v^+ = 1/\pi(v) = 2m/d(v)$.
:::

::: proposition prop:rwg-edge-commute (Thời gian khứ hồi qua một cạnh) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Nếu $uv$ là một cạnh của $G$ thì $C(u, v) = H(u, v) + H(v, u) \le 2m$.
:::

::: proof
Gọi $\vec E$ là tập của $2m$ cạnh có hướng. Định nghĩa một xích trên $\vec E$: từ $(x, y)$, nó đi tới $(y, z)$, trong đó $z$ là một đỉnh kề của $y$ được chọn đều. Vậy $Q((x, y), (y, z)) = 1/d(y)$ với $z \sim y$. Nếu $(X_t)$ là bước ngẫu nhiên trên $G$ thì $(X_{t-1}, X_t)$, $t \ge 1$, là xích này.

Mỗi cạnh có hướng $(y, z)$ có đúng $d(y)$ cạnh đứng trước $(x, y)$, mỗi đỉnh kề $x$ của $y$ cho một cạnh, và mỗi cạnh đó đi tới $(y, z)$ với xác suất $1/d(y)$. Vậy các cột của $Q$ có tổng bằng $1$, và phân phối đều trên $\vec E$ là phân phối dừng. Xích là tối giản: từ $(x, y)$, hãy theo một đường đi từ $y$ tới $a$ rồi theo cạnh $(a, b)$. Vậy theo @thm:cmc-positive-recurrence, thời gian quay lại trung bình của $Q$ tại mỗi cạnh có hướng là $2m$.

Cho xích trên các cạnh bắt đầu ở $(v, u)$. Các trạng thái tiếp theo của nó là $(X_{t-1}, X_t)$ của bước ngẫu nhiên với $X_0 = u$, vì các bước sau $(v, u)$ không phụ thuộc vào $v$. Gọi $T$ là thời điểm đầu tiên $t \ge 1$ với $(X_{t-1}, X_t) = (v, u)$. Đây là thời điểm quay lại của xích trên các cạnh, nên $\mathbb{E}_u T = 2m$. Tại thời điểm $T - 1$, bước ngẫu nhiên ở $v$, nên $T - 1 \ge \tau_v$. Tại thời điểm $T > \tau_v$, bước ngẫu nhiên ở $u$. Vậy $T \ge \tau_v + \tau_u \circ \theta_{\tau_v}$, trong đó $\tau_u \circ \theta_{\tau_v}$ là thời gian từ $\tau_v$ tới lần thăm $u$ tiếp theo. Theo tính Markov mạnh (@thm:mkv-strong-markov) tại thời điểm dừng $\tau_v$, bước ngẫu nhiên sau $\tau_v$ là một bước ngẫu nhiên từ $v$. Vậy $2m = \mathbb{E}_u T \ge \mathbb{E}_u \tau_v + \mathbb{E}_v \tau_u = H(u, v) + H(v, u)$.
:::

::: check chk:rwg-walks

1. Hãy dùng @prop:rwg-edge-commute để chặn $H(0, 1)$ trên $C_4$. Giá trị chính xác là bao nhiêu?
:::
