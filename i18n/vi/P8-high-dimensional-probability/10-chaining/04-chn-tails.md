---
title: "Đuôi của cận trên đúng"
source: content/P8-high-dimensional-probability/10-chaining/04-chn-tails.md
source_hash: "dcb3184b"
translator: agent
reviewed_by: ""
---

Mỗi mắt xích của chuỗi có một đuôi dưới Gauss. Vì vậy, ta có thể dùng cận hợp cho các đuôi thay cho các kỳ vọng.

::: theorem thm:chn-tails (Đuôi của cận trên đúng) {lean="none: dựa trên phương pháp xâu chuỗi, mà Mathlib không có"}
Cho $(X_t)_{t \in T}$ là một quá trình khả li có gia số dưới Gauss đối với $d$ với hằng số $K$, và giả sử $I = \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ hữu hạn. Khi đó với mỗi $u \ge 0$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-u^2}$,
$$ \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 19 K \big( I + u \, \Delta(T) \big) . $$ {#eq:chn-tails}
:::

Quá trình không cần quy tâm, vì chỉ có các gia số của quá trình xuất hiện. Số $u$ chỉ đứng cạnh đường kính: một độ lệch lớn đến từ một số ít mắt xích dài.

Ý tưởng: ở mức $k$, ta cho phép các mắt xích lớn hơn bình thường một nhân tử $x_k$, và $x_k$ tăng chậm theo $k$.

::: proof
Đặt $\Delta = \Delta(T)$. Số này hữu hạn, vì $I$ hữu hạn. Nếu $\Delta = 0$ thì mọi biến của một tập tách đếm được bằng nhau hầu chắc chắn, và cận trên đúng bằng $0$. Vậy cho $\Delta > 0$, và lấy các lưới $T_k$, các số $\varepsilon_k$ và $N_k$ và các điểm cha $\pi_k$ từ chứng minh của @thm:chn-dudley.

*Biến cố tốt.* Đặt
$$ x_k = \sqrt{\log N_k + k \log 2 + u^2} \qquad (k \ge 1) . $$
Theo @thm:sgv-equivalence, $\mathbb{P}(\lvert X_s - X_{\pi_k(s)} \rvert > K \varepsilon_{k-1} x_k) \le 2 e^{-x_k^2}$ với mỗi $s \in T_k$. Ở mức $k$ có $N_k$ mắt xích. Vậy xác suất để có một mắt xích ở một mức nào đó lớn hơn cận này không vượt quá
$$ \sum_{k=1}^\infty N_k \cdot 2 e^{-x_k^2} = 2 e^{-u^2} \sum_{k=1}^\infty 2^{-k} = 2 e^{-u^2} . $$
Từ đây về sau, giả sử không có mắt xích nào lớn hơn cận này.

*Tổng của một chuỗi.* Với một chuỗi từ $t_m \in T_m$ đến $t_0$, các hệ thức $\varepsilon_{k-1} = 2 \varepsilon_k$ và $\sqrt{a + b + c} \le \sqrt a + \sqrt b + \sqrt c$ cho
$$ \lvert X_{t_m} - X_{t_0} \rvert \le 2K \sum_{k=1}^\infty \varepsilon_k x_k \le 2K \Big( \sum_{k=1}^\infty \varepsilon_k \sqrt{\log N_k} + \Delta \sqrt{\log 2} \sum_{k=1}^\infty 2^{-k} \sqrt k + u \Delta \Big) . $$
Tổng thứ nhất không vượt quá $2I$, như trong chứng minh của @thm:chn-dudley. Tổng thứ hai bằng $1.347\ldots$ Với $\varepsilon < \Delta/2$, một hình cầu bán kính $\varepsilon$ không phủ được $T$, nên $I \ge \frac{\Delta}{2} \sqrt{\log 2}$. Vậy $\lvert X_{t_m} - X_{t_0} \rvert \le 2K ( 4.7 \, I + u \Delta )$.

*Giới hạn.* Cho $D$ là một tập tách đếm được, và cho $t \in D$. Với mỗi $m$, chọn $t_m \in T_m$ có $d(t, t_m) < \varepsilon_m$. Khi đó $\mathbb{P}(\lvert X_t - X_{t_m} \rvert > K \varepsilon_m m) \le 2 e^{-m^2}$. Tổng theo $m$ hữu hạn, nên theo @thm:borel-cantelli-first, $X_{t_m} \to X_t$ hầu chắc chắn. Điều này đúng cho mọi $t \in D$ cùng một lúc. Vậy trên biến cố tốt, ngoại trừ một biến cố có xác suất $0$, ta có $\lvert X_t - X_{t_0} \rvert \le 2K ( 4.7 \, I + u \Delta )$ với mọi $t \in D$. Với $s, t \in D$, suy ra $\lvert X_s - X_t \rvert \le K ( 18.8 \, I + 4 u \Delta )$. Do tính khả li, cận trên đúng trên $T$ không lớn hơn cận này.
:::

Nếu quá trình là quy tâm thì kỳ vọng của hiệu lớn nhất cũng được suy ra từ @thm:chn-dudley. Quá trình $(-X_t)$ có cùng các gia số, và $\sup_{s,t} \lvert X_s - X_t \rvert = \sup_s X_s + \sup_t ( -X_t )$. Vậy
$$ \mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 16 K \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$ {#eq:chn-two-point}

::: example ex:chn-matrix-tail (Chuẩn của một ma trận ngẫu nhiên)
Với quá trình $X_{x,y} = \langle Ax, y \rangle$ của @ex:chn-processes, tích phân không vượt quá $C \sqrt{m + n}$ và đường kính là $4$. Vì $X_{-x,y} = -X_{x,y}$, hiệu lớn nhất là $2 \lVert A \rVert$. Vậy ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-u^2}$, ta có
$$ \lVert A \rVert \le C K ( \sqrt m + \sqrt n + u ) . $$
Đây lại là @thm:rmn-upper, lần này không cần một lập luận riêng cho ma trận.
:::

Với một quá trình Gauss trên một tập $T$ hữu hạn, @thm:lsi-herbst cho một cận đuôi chặt hơn quanh kỳ vọng: $\mathbb{P}(\max_t X_t \ge \mathbb{E} \max_t X_t + \sqrt2 \, \sigma u) \le e^{-u^2}$ với $\sigma = \max_t \lVert X_t \rVert_{L^2}$. Phương pháp xâu chuỗi cho một hằng số kém hơn, nhưng không cần phân phối Gauss.

::: check chk:chn-tails
1. Với những $u$ nào, xác suất của biến cố ngoại trừ trong @eq:chn-tails không vượt quá $0.001$?
2. Chứng minh hỏng ở đâu nếu ta lấy $x_k = \sqrt{\log N_k + u^2}$?
3. Cho $T$ có hai điểm với khoảng cách $\Delta$. Hãy so sánh @eq:chn-tails với phát biểu (1) của @thm:sgv-equivalence.
:::
