---
title: "Tính chặt trong không gian các quỹ đạo"
source: content/P4-stochastic-processes/13-donsker/03-dnsk-tightness.md
source_hash: "51342371"
translator: agent
reviewed_by: ""
---

Cái lều của @ex:dnsk-tent hội tụ tại mỗi thời điểm, vậy mà phân phối của nó không có giới hạn trên $C[0, 1]$. Nguyên nhân là một đoạn đi lên có độ cao $1$ trong một thời gian ngày càng ngắn. Trong mục này ta chỉ ra rằng một đoạn đi lên như thế là trở ngại duy nhất.

## Các tập quỹ đạo compact

Môđun liên tục của một quỹ đạo $x \in C[0, 1]$ là
$$ \omega_x(\delta) = \max\{\lvert x(s) - x(t) \rvert : s, t \in [0, 1], \ \lvert s - t \rvert \le \delta\} , \qquad \delta > 0 . $$ {#eq:dnsk-modulus}
Một hàm liên tục trên $[0, 1]$ thì liên tục đều, nên $\omega_x(\delta) \to 0$ khi $\delta \to 0$, với mỗi quỹ đạo $x$. Theo bất đẳng thức tam giác $\lvert \omega_x(\delta) - \omega_y(\delta) \rvert \le 2 \lVert x - y \rVert_\infty$, nên ánh xạ $x \mapsto \omega_x(\delta)$ liên tục với $\delta$ cố định.

Theo định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli), một tập $F \subseteq C[0, 1]$ có bao đóng compact khi và chỉ khi nó bị chặn và đồng liên tục. Đồng liên tục có nghĩa là $\sup_{x \in F} \omega_x(\delta) \to 0$ khi $\delta \to 0$: một môđun dùng được cho mọi quỹ đạo của $F$ (@fig:dnsk-compact).

::: figure fig:dnsk-compact {fig=p4-dnsk-compact width=1.0 panels=2}
(a) Bốn quỹ đạo xuất phát từ $0$ với $\omega_x(\delta) \le \sqrt\delta$ với mọi $\delta$. Chúng ở trong miền màu xám $\lvert x(t) \rvert \le \sqrt t$, và tất cả các quỹ đạo từ $0$ có chung môđun này tạo thành một tập compact. (b) Các cái lều của @ex:dnsk-tent với $n = 2, 4, 8, 16$. Chúng bị chặn, nhưng không môđun nào dùng được cho tất cả.
:::

::: definition def:dnsk-modulus-tight (Môđun nhỏ đều)
Cho $\mu_1, \mu_2, \ldots$ là các phân phối trên $C[0, 1]$. Chúng có môđun nhỏ đều nếu với mỗi $\varepsilon > 0$
$$ \lim_{\delta \to 0} \limsup_{n \to \infty} \mu_n\{x : \omega_x(\delta) \ge \varepsilon\} = 0 . $$ {#eq:dnsk-small-modulus}
:::

::: lean def:dnsk-modulus-tight
:::

::: theorem thm:dnsk-tightness (Tính chặt trong $C[0, 1]$) {lean="none: chứng minh kết hợp định lý Arzelà-Ascoli với một ước lượng dài cho môđun liên tục, mà Lean chưa có"}
Một dãy $(\mu_n)$ các phân phối trên $C[0, 1]$ là [[tight-family|chặt]] khi và chỉ khi

1. với mỗi $\eta > 0$ có một $a$ sao cho $\mu_n\{x : \lvert x(0) \rvert > a\} \le \eta$ với mọi $n$, và
2. các phân phối này có môđun nhỏ đều.
:::

::: proof
*Các điều kiện là cần.* Cho $\eta > 0$, và cho $K$ là một tập compact với $\mu_n(K) \ge 1 - \eta$ với mọi $n$. Khi đó $K$ bị chặn và đồng liên tục. Vậy có một $a$ với $\lvert x(0) \rvert \le a$ trên $K$, và với mỗi $\varepsilon > 0$ có một $\delta_0$ với $\omega_x(\delta_0) < \varepsilon$ trên $K$. Do đó $\mu_n\{\lvert x(0) \rvert > a\} \le \eta$, và $\mu_n\{\omega_x(\delta) \ge \varepsilon\} \le \eta$ với mọi $n$ và mọi $\delta \le \delta_0$.

*Từ $n$ lớn đến mọi $n$.* Giả sử có 1 và 2. Trước hết ta chỉ ra rằng với $\varepsilon, \eta > 0$ có một $\delta$ sao cho
$$ \mu_n\{x : \omega_x(\delta) \ge \varepsilon\} \le \eta \qquad \text{với mọi } n . $$ {#eq:dnsk-all-n}
Theo điều kiện 2, có $\delta_0$ và $n_0$ sao cho điều này đúng với $\delta = \delta_0$ và mọi $n \ge n_0$. Với một $n < n_0$ riêng lẻ, các biến cố $\{\omega_x(\delta) \ge \varepsilon\}$ giảm tới tập rỗng khi $\delta \downarrow 0$, vì $\omega_x(\delta) \to 0$ với mỗi $x$. Vậy xác suất của chúng tiến tới $0$. Hữu hạn giá trị $n < n_0$ chỉ đòi hỏi một $\delta$ nhỏ hơn, và một $\delta$ nhỏ hơn vẫn cho cận đúng với $n \ge n_0$.

*Các điều kiện là đủ.* Cho $\eta > 0$. Chọn $a$ với $\mu_n\{\lvert x(0) \rvert > a\} \le \frac\eta2$ với mọi $n$. Theo @eq:dnsk-all-n, với $k \ge 1$ ta chọn $\delta_k > 0$ sao cho $\mu_n\{\omega_x(\delta_k) \ge \frac1k\} \le 2^{-k-1} \eta$ với mọi $n$. Đặt
$$ K = \big\{x : \lvert x(0) \rvert \le a , \ \omega_x(\delta_k) \le \tfrac1k \text{ với mọi } k \ge 1\big\} . $$
Khi đó $\mu_n(K) \ge 1 - \frac\eta2 - \sum_k 2^{-k-1} \eta = 1 - \eta$ với mọi $n$. Tập $K$ đóng, vì $x(0)$ và $\omega_x(\delta_k)$ liên tục theo $x$. Nó đồng liên tục. Nó cũng bị chặn: từ $0$ ta đến được mỗi $t$ sau nhiều nhất $\frac{1}{\delta_1} + 1$ bước có độ dài nhiều nhất $\delta_1$, nên $\lvert x(t) \rvert \le a + \frac{1}{\delta_1} + 1$. Theo định lý Arzelà-Ascoli, $K$ compact.
:::

Với một phân phối duy nhất, cả hai điều kiện đều đúng mà không cần làm gì. Vì thế chỉ cần lấy giới hạn trên theo $n$ là đủ trong @eq:dnsk-small-modulus.

## Kiểm tra môđun trên các khối

Môđun so sánh mọi cặp thời điểm. Với một quỹ đạo ngẫu nhiên, nhìn vào các khối thời gian thì dễ hơn, mỗi khối có điểm bắt đầu riêng.

::: lemma lem:dnsk-blocks (Các cặp và các khối)
Cho $0 = t_0 < t_1 < \cdots < t_r = 1$ với $t_j - t_{j-1} \ge \delta$ với mọi $j < r$. Khi đó với mỗi $x \in C[0, 1]$
$$ \omega_x(\delta) \le 3 \max_{1 \le j \le r} \ \max_{t_{j-1} \le s \le t_j} \lvert x(s) - x(t_{j-1}) \rvert . $$
:::

::: proof
Gọi $m$ là cực đại kép, và cho $s < t \le s + \delta$. Nếu $s$ và $t$ nằm trong cùng một khối, thì $\lvert x(s) - x(t) \rvert \le 2m$. Nếu không, chúng nằm trong hai khối kề nhau, $t_{j-1} \le s \le t_j \le t$, vì nếu có cả một khối nằm hẳn giữa chúng thì khối đó dài ít nhất $\delta$. Khi đó
$$ \lvert x(s) - x(t) \rvert \le \lvert x(s) - x(t_{j-1}) \rvert + \lvert x(t_{j-1}) - x(t_j) \rvert + \lvert x(t_j) - x(t) \rvert \le 3m . $$
:::

::: lean lem:dnsk-blocks
:::

Khối cuối cùng có thể ngắn hơn $\delta$. Đối với các phân phối, bổ đề và cận hợp cho
$$ \mu\{\omega_x(\delta) \ge \varepsilon\} \le \sum_{j=1}^r \mu\Big\{ \max_{t_{j-1} \le s \le t_j} \lvert x(s) - x(t_{j-1}) \rvert \ge \tfrac\varepsilon3 \Big\} . $$ {#eq:dnsk-block-bound}
Có khoảng $\frac1\delta$ khối. Vậy điều kiện 2 đúng nếu dao động trong một khối có độ dài $\delta$ vượt quá $\frac\varepsilon3$ với một xác suất nhỏ so với $\delta$. Với các bước ngẫu nhiên co giãn, môđun ổn định dần khi $n$ tăng (@fig:dnsk-modulus).

::: figure fig:dnsk-modulus {fig=p4-dnsk-modulus width=0.72}
Trung vị của $\omega_x(\delta)$ trên $400$ quỹ đạo mô phỏng từ hạt giống numpy $5$, trên thang lôgarit ở cả hai trục. Với các bước ngẫu nhiên co giãn có $n = 100$ và $n = 1600$ bước $\pm 1$, các điểm tại $\delta \ge 0.08$ khác nhau ít hơn $15$ phần trăm. Bước ngẫu nhiên với $1600$ bước mà chia cho $10$ thay vì $40$ thì cao gấp $4$ lần.
:::

## Từ các điểm đến quỹ đạo

::: proposition prop:dnsk-fdd-tight (Phân phối hữu hạn chiều và tính chặt) {lean="none: chứng minh cần định lý Prokhorov qua isCompact_closure_of_isTightMeasureSet và sự kiện các phân phối hữu hạn chiều xác định một phân phối trên không gian các hàm liên tục trên đoạn đơn vị, mà Lean chưa có"}
Cho $(\mu_n)$ là một dãy chặt các phân phối trên $C[0, 1]$. Giả sử với mọi $t_1, \ldots, t_m \in [0, 1]$, các ảnh của $\mu_n$ qua $x \mapsto (x(t_1), \ldots, x(t_m))$ hội tụ yếu tới một phân phối trên $\mathbb{R}^m$. Khi đó có một phân phối $\mu$ trên $C[0, 1]$ nhận các giới hạn này làm các phân phối hữu hạn chiều, và $\mu_n \Rightarrow \mu$.
:::

::: proof
Theo định lý Prokhorov (@thm:wconv-prokhorov), mỗi dãy con của $(\mu_n)$ lại có một dãy con hội tụ yếu tới một phân phối nào đó trên $C[0, 1]$. Ánh xạ $x \mapsto (x(t_1), \ldots, x(t_m))$ liên tục. Vậy theo định lý ánh xạ liên tục, mỗi phân phối giới hạn như thế có các phân phối hữu hạn chiều đã cho. Theo @sec:dnsk-space chúng xác định phân phối, nên tất cả các giới hạn này là cùng một phân phối $\mu$.

Giả sử $\int f \, d\mu_n \not\to \int f \, d\mu$ với một hàm liên tục bị chặn $f$ nào đó. Khi đó có một $\varepsilon > 0$ và một dãy con mà dọc theo nó hai tích phân khác nhau ít nhất $\varepsilon$. Một dãy con của dãy con này hội tụ yếu tới $\mu$, và đây là một mâu thuẫn.
:::

Mệnh đề này cũng cho sự tồn tại của $\mu$. Với chuyển động Brown ta không cần điều đó, vì Chương 10 có những chứng minh khác (@thm:bmc-existence).

::: check chk:dnsk-tightness
1. Điều kiện nào của @thm:dnsk-tightness không đúng với các cái lều của @ex:dnsk-tent, và điều kiện nào không đúng với các quỹ đạo hằng $x_n = n$?
2. Cho $Z \sim N(0, 1)$ và $X_n(t) = Z \sin(nt)$. Các phân phối của $X_n$ có môđun nhỏ đều không?
3. Cho dãy các $\mu_n$ là chặt. Các phân phối của $\max_t \lvert x(t) \rvert$ dưới $\mu_n$ có chặt trên $\mathbb{R}$ không?
:::
