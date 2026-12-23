---
title: Thời điểm chạm và các lần quay lại
source: content/P4-stochastic-processes/02-countable-chains/02-cmc-hitting.md
source_hash: "748aa2f3"
translator: agent
reviewed_by: ""
---

Trong suốt chương, $S$ là một tập đếm được và $P$ là một ma trận chuyển trên $S$. P3 đã dựng xích chính tắc trên không gian quỹ đạo $S^{\mathbb{N}}$, với các tọa độ $X_n$, các phân phối $\mathbb{P}_x$ của xích xuất phát từ $x$, và các phép dịch $\theta_n$ (@def:mkv-canonical). Sự tồn tại của nó là định lý Ionescu-Tulcea (@thm:mkv-ionescu-tulcea). @thm:kext-ionescu-tulcea chứng minh lại định lý này cho các không gian trạng thái Ba Lan, và một tập đếm được với tôpô rời rạc là một không gian như vậy. Với một phân phối $\mu$ trên $S$, ta viết $\mathbb{P}_\mu = \sum_x \mu(x) \, \mathbb{P}_x$, và $\mathcal{F}_n$ là $\sigma$-đại số của $X_0, \ldots, X_n$.

## Thời điểm chạm và thời điểm quay lại

P1 đã dùng thời điểm chạm $H_A$ của một tập và thời điểm quay lại $T_i$ của một trạng thái, cho các xích được cho bởi các xác suất chuyển của chúng (@def:hitting-probability). Trên xích chính tắc, các thời điểm này là thời điểm dừng, và tính Markov mạnh áp dụng được cho chúng. Ta dùng chữ $\tau$ cho chúng.

::: definition def:cmc-hitting-time (Thời điểm chạm)
Cho $A \subseteq S$. **Thời điểm chạm** của $A$ là
$$ \tau_A = \inf\{n \ge 0 : X_n \in A\} , $$
với $\inf \emptyset = \infty$. Ta viết $\tau_x = \tau_{\{x\}}$.
:::

::: lean def:cmc-hitting-time
:::

Thời điểm $\tau_A$ là một thời điểm dừng (@def:mart-stopping-time), vì $\{\tau_A \le n\} = \bigcup_{k \le n} \{X_k \in A\}$ thuộc $\mathcal{F}_n$. Xác suất chạm của P1 là $h_x = \mathbb{P}_x(\tau_A < \infty)$.

::: definition def:cmc-return-time (Các thời điểm quay lại)
Cho $x \in S$. **Thời điểm quay lại đầu tiên** về $x$ là
$$ \tau_x^+ = \inf\{n \ge 1 : X_n = x\} , $$
và số $m_x = \mathbb{E}_x[\tau_x^+]$, một số trong $[1, \infty]$, là thời gian quay lại trung bình về $x$. Đặt $\tau_x^{(0)} = 0$ và $\tau_x^{(k)} = \inf\{n > \tau_x^{(k-1)} : X_n = x\}$ với $k \ge 1$.
:::

::: lean def:cmc-return-time
:::

Khác biệt duy nhất giữa $\tau_x$ và $\tau_x^+$ là thời điểm $0$. Dưới $\mathbb{P}_x$ ta có $\tau_x = 0$, còn $\tau_x^+ = 1 + \tau_x \circ \theta_1$ là thời điểm của lần thăm đầu tiên sau lúc xuất phát. Vậy $\tau_x^{(1)} = \tau_x^+$, và $\tau_x^{(k)}$ là thời điểm của lần thăm thứ $k$ đến $x$ sau thời điểm $0$. Mỗi $\tau_x^{(k)}$ là một thời điểm dừng, và $\tau_x^{(k)} = \tau_x^{(k-1)} + \tau_x^+ \circ \theta_{\tau_x^{(k-1)}}$ trên $\{\tau_x^{(k-1)} < \infty\}$. P3 đã viết $T_y$ cho $\tau_y^+$ và $T_y^{(k)}$ cho $\tau_y^{(k)}$.

Với ký hiệu này, một trạng thái $x$ là hồi quy khi $\mathbb{P}_x(\tau_x^+ < \infty) = 1$ (@def:recurrent-state). Tính Markov mạnh (@thm:mkv-strong-markov) nói rằng với một thời điểm dừng $T$ và một hàm đo được bị chặn $F$ trên các quỹ đạo,
$$ \mathbb{E}_\mu\big[F \circ \theta_T \, \mathbf{1}_{\{T < \infty\}} \,\big|\, \mathcal{F}_T\big] = \mathbb{E}_{X_T}[F] \, \mathbf{1}_{\{T < \infty\}} \quad \text{hầu chắc chắn} . $$ {#eq:cmc-strong-markov}
Với $T = \tau_x^{(k-1)}$ và $F = \mathbf{1}_{\{\tau_x^+ < \infty\}}$, đẳng thức này cho $\mathbb{P}_x(\tau_x^{(k)} < \infty) = \mathbb{P}_x(\tau_x^+ < \infty)^k$. Đây là @prop:markov-returns-geometric: với xác suất $1$, một trạng thái hồi quy được thăm vô hạn lần, và một trạng thái tạm thời được thăm hữu hạn lần.

## Các lớp hồi quy là đóng

P1 đã chứng tỏ rằng tính hồi quy là một tính chất của một lớp liên thông (@prop:markov-recurrence-class). Trên một tập vô hạn ta cần nhiều hơn: một xích xuất phát từ một trạng thái hồi quy không thể rời khỏi lớp của nó, và nó chạm mỗi trạng thái của lớp.

::: proposition prop:cmc-recurrent-closed (Các lớp hồi quy là đóng) {lean="none: Mathlib không có tính Markov mạnh và không có lý thuyết hồi quy cho xích Markov"}
Cho $x$ là một trạng thái hồi quy, và giả sử $\mathbb{P}_x(\tau_y < \infty) > 0$. Khi đó $\mathbb{P}_y(\tau_x < \infty) = 1$, $\mathbb{P}_x(\tau_y < \infty) = 1$, và $y$ là hồi quy. Nói riêng, nếu $P$ tối giản và hồi quy thì $\mathbb{P}_\mu(\tau_y < \infty) = 1$ với mỗi phân phối ban đầu $\mu$ và mỗi trạng thái $y$.
:::

::: proof
Trường hợp $y = x$ là hiển nhiên. Cho $y \ne x$. Dưới $\mathbb{P}_x$, mọi thời điểm $\tau_x^{(k)}$ đều hữu hạn hầu chắc chắn. Giả sử $\mathbb{P}_x(\tau_y < \tau_x^+) = 0$. Theo @eq:cmc-strong-markov tại các thời điểm $\tau_x^{(k)}$, khi đó mỗi chuyến đi giữa hai lần thăm $x$ đều tránh $y$ hầu chắc chắn, và cả quỹ đạo cũng vậy. Điều này mâu thuẫn với $\mathbb{P}_x(\tau_y < \infty) > 0$. Vậy $\mathbb{P}_x(\tau_y < \tau_x^+) > 0$.

Trên biến cố $\{\tau_y < \tau_x^+\}$, vốn thuộc $\mathcal{F}_{\tau_y}$, quỹ đạo không quay lại $x$ nếu phần quỹ đạo sau $\tau_y$ không bao giờ chạm $x$. Theo @eq:cmc-strong-markov tại $\tau_y$, nơi $X_{\tau_y} = y$,
$$ 0 = \mathbb{P}_x(\tau_x^+ = \infty) \ge \mathbb{P}_x(\tau_y < \tau_x^+) \, \mathbb{P}_y(\tau_x = \infty) . $$
Vậy $\mathbb{P}_y(\tau_x = \infty) = 0$. Khi đó $x$ và $y$ đến được nhau, nên chúng nằm trong cùng một lớp, và $y$ là hồi quy theo @prop:markov-recurrence-class. Phần đầu, với vai trò của $x$ và $y$ đổi chỗ cho nhau, cho $\mathbb{P}_x(\tau_y < \infty) = 1$. Nếu $P$ tối giản và hồi quy thì $\mathbb{P}_x(\tau_y < \infty) = 1$ với mọi $x$ và $y$, và $\mathbb{P}_\mu(\tau_y < \infty) = \sum_x \mu(x) \mathbb{P}_x(\tau_y < \infty) = 1$.
:::

Vậy một lớp hồi quy $C$ là đóng: nếu $x \in C$ và $P(x, y) > 0$ thì $\mathbb{P}_x(\tau_y < \infty) > 0$, và $y \in C$. Một xích đi vào một lớp hồi quy thì ở lại trong lớp đó và thăm mỗi trạng thái của nó vô hạn lần. Một lớp tạm thời cũng có thể là đóng. Bước ngẫu nhiên trên $\mathbb{Z}$ bước lên với xác suất $p \ne \frac12$ là tối giản, nên lớp duy nhất của nó là đóng, nhưng nó là tạm thời (@exr:cmc-walk-transient). Trên một tập hữu hạn điều này không thể xảy ra, vì một lớp đóng hữu hạn là hồi quy.

Trong xích mưa của @sec:cmc-opening, cả hai trạng thái đều hồi quy. Từ một ngày khô, thời gian chờ mưa có phân phối hình học: $\mathbb{P}_0(\tau_1 > n) = (1 - a)^n$. Với bước ngẫu nhiên phản xạ, câu trả lời phụ thuộc vào $p$. @sec:cmc-positive chứng tỏ rằng nó hồi quy dương khi $p < \frac12$, và @exr:cmc-reflected-walk xét trường hợp $p \ge \frac12$. Các mục tiếp theo nghiên cứu các thời điểm $\tau_x^{(k)}$ của một trạng thái hồi quy.

::: check chk:cmc-hitting
1. Hãy chứng tỏ rằng $\tau_x^+$ là một thời điểm dừng, và rằng $\tau_x^+ = 1 + \tau_x \circ \theta_1$.
2. Với xích mưa @eq:cmc-rain-chain, hãy tìm $\mathbb{P}_1(\tau_0 > n)$ và $\mathbb{E}_1[\tau_0]$.
3. Một xích trên $\{0, 1, 2\}$ có $P(0, 0) = P(0, 1) = \frac12$, $P(1, 2) = 1$ và $P(2, 1) = 1$. Những lớp nào là đóng, và những lớp nào là hồi quy?
:::
