---
title: "Bộ lọc và thời điểm dừng"
source: content/P4-stochastic-processes/12-continuous-martingales/02-ctm-filtrations.md
source_hash: "91eff96d"
translator: agent
reviewed_by: ""
---

Chương 10 của P3 có một bộ lọc $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots$ và các thời điểm dừng nhận giá trị nguyên. Khi thời gian là số thực, một câu hỏi mới xuất hiện: ta có được phép nhìn vào khoảnh khắc ngay sau $t$ không?

Cố định một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$. Một bộ lọc trong thời gian liên tục là một họ $(\mathcal{F}_t)_{t \ge 0}$ các σ-đại số với $\mathcal{F}_s \subseteq \mathcal{F}_t \subseteq \mathcal{F}$ khi $s \le t$. Một quá trình $X$ là thích nghi nếu $X_t$ là $\mathcal{F}_t$-đo được với mỗi $t$.

::: definition def:ctm-right-continuous (Bộ lọc liên tục phải)
Đặt $\mathcal{F}_{t+} = \bigcap_{s > t} \mathcal{F}_s$. Bộ lọc là một **bộ lọc liên tục phải** nếu $\mathcal{F}_{t+} = \mathcal{F}_t$ với mọi $t \ge 0$.
:::

::: lean def:ctm-right-continuous
:::

Họ $(\mathcal{F}_{t+})$ luôn liên tục phải, vì $\bigcap_{s > t} \mathcal{F}_{s+} = \mathcal{F}_{t+}$. Bộ lọc tự nhiên $\mathcal{F}_t = \sigma(B_u : u \le t)$ của một chuyển động Brown thì không. Trên không gian các quỹ đạo liên tục, xét biến cố rằng trong mỗi khoảng $(t, t + \varepsilon)$ có một thời điểm mà $B$ ở trên $B_t$. Biến cố này thuộc $\mathcal{F}_{t+}$, nhưng quỹ đạo cho đến $t$ không quyết định được nó. Chương 11 trình bày các chi tiết.

::: definition def:ctm-usual-conditions (Các điều kiện thông thường)
Cho $\mathcal{F}$ là đầy đủ. Bộ lọc thỏa mãn **các điều kiện thông thường** nếu nó liên tục phải và $\mathcal{F}_0$ chứa mọi tập con của mọi biến cố có xác suất $0$.
:::

::: lean def:ctm-usual-conditions
:::

Mỗi bộ lọc có thể được mở rộng thành một bộ lọc thỏa mãn các điều kiện thông thường. Làm đầy đủ $\mathcal{F}$, và gọi $\bar{\mathcal{F}}_t$ là lớp các tập sai khác một tập của $\mathcal{F}_{t+}$ một tập có độ đo không. Nếu $A \in \bar{\mathcal{F}}_{t + 1/n}$ với mọi $n$, hãy chọn $A_n \in \mathcal{F}_{(t + 1/n)+}$ sai khác $A$ một tập có độ đo không. Khi đó $A$ sai khác $\limsup_n A_n$ một tập có độ đo không, và tập giới hạn này thuộc $\mathcal{F}_{t+}$. Vậy $\bar{\mathcal{F}}$ liên tục phải.

::: definition def:ctm-stopping-time (Thời điểm dừng trong thời gian liên tục)
Một ánh xạ $\tau \colon \Omega \to [0, \infty]$ là một thời điểm dừng đối với $(\mathcal{F}_t)$ nếu $\{\tau \le t\} \in \mathcal{F}_t$ với mọi $t \ge 0$. Quá khứ $\mathcal{F}_\tau$ của nó là σ-đại số gồm các $A \in \mathcal{F}$ thỏa mãn $A \cap \{\tau \le t\} \in \mathcal{F}_t$ với mọi $t \ge 0$. Nếu $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$, thì quá khứ của nó trong bộ lọc lớn hơn này được viết là $\mathcal{F}_{\tau+}$.
:::

::: lean def:ctm-stopping-time
:::

Mỗi thời điểm dừng đối với $(\mathcal{F}_t)$ cũng là thời điểm dừng đối với $(\mathcal{F}_{t+})$. Lớp lớn hơn có một phép thử đơn giản: $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$ khi và chỉ khi $\{\tau < t\} \in \mathcal{F}_t$ với mọi $t > 0$. Một chiều là $\{\tau < t\} = \bigcup_n \{\tau \le t - \frac1n\}$, và chiều kia là $\{\tau \le t\} = \bigcap_{n \ge m} \{\tau < t + \frac1n\}$ với mỗi $m$. Tương tự, $A \in \mathcal{F}_{\tau+}$ khi và chỉ khi $A \cap \{\tau < t\} \in \mathcal{F}_t$ với mọi $t > 0$. Như trong thời gian rời rạc, $\sigma \wedge \tau$ là một thời điểm dừng, và $\sigma \le \tau$ kéo theo $\mathcal{F}_\sigma \subseteq \mathcal{F}_\tau$ và $\mathcal{F}_{\sigma+} \subseteq \mathcal{F}_{\tau+}$.

Các ví dụ chính là các thời điểm chạm $T_A = \inf\{t \ge 0 : X_t \in A\}$, với $\inf \emptyset = \infty$. Nếu $X_0 \in A$ thì $T_A = 0$.

::: proposition prop:ctm-hitting-times (Thời điểm chạm) {lean="none: thời điểm chạm các tập đóng của quỹ đạo liên tục cần một lập luận xấp xỉ đếm được, mà Lean chưa có"}
Cho $X$ thích nghi, nhận giá trị trong $\mathbb{R}^d$, và cho mọi quỹ đạo của nó liên tục.

1. Nếu $A$ đóng, thì $T_A$ là một thời điểm dừng đối với $(\mathcal{F}_t)$, và $X_{T_A} \in A$ trên $\{T_A < \infty\}$.
2. Nếu $A$ mở, thì $T_A$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$.
:::

::: proof
1. Cho $A \ne \emptyset$. Tập $\{s : X_s \in A\}$ đóng, nên nó chứa infimum của nó nếu nó khác rỗng. Do đó $T_A \le t$ khi và chỉ khi $X_s \in A$ với một $s \le t$ nào đó. Gọi $d(x)$ là khoảng cách từ $x$ đến $A$, một hàm liên tục, và cho $Q_t$ gồm $t$ và các số hữu tỉ trong $[0, t]$. Hàm liên tục $s \mapsto d(X_s)$ có giá trị nhỏ nhất trên $[0, t]$. Vậy $\{T_A \le t\} = \{\inf_{q \in Q_t} d(X_q) = 0\}$, và biến cố này thuộc $\mathcal{F}_t$.
2. Ta có $T_A < t$ khi và chỉ khi $X_s \in A$ với một $s < t$ nào đó. Vì $A$ mở và quỹ đạo liên tục, khi đó có một số hữu tỉ $s$ như vậy. Vậy $\{T_A < t\} = \bigcup_{q < t} \{X_q \in A\} \in \mathcal{F}_t$, với $q$ hữu tỉ.
:::

Trong phần 2, bộ lọc $(\mathcal{F}_t)$ là không đủ. Xét một quỹ đạo đến mức $1$ lần đầu tiên tại $t$. Thời điểm đầu tiên ở trên $1$ là $t$ nếu quỹ đạo lên trên $1$ ngay lập tức, và nó muộn hơn nếu quỹ đạo quay lại.

Một thời điểm ngẫu nhiên $\tau$ có quá nhiều giá trị để dùng được các phương pháp của P3. Ta xấp xỉ nó từ phía trên bằng các thời điểm trên một lưới nhị phân (@fig:ctm-dyadic).

::: lemma lem:ctm-dyadic (Xấp xỉ từ phía trên)
Cho $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$. Đặt $\tau_n = 2^{-n} \big( \lfloor 2^n \tau \rfloor + 1 \big)$ trên $\{\tau < \infty\}$ và $\tau_n = \infty$ ở những nơi khác. Khi đó $\tau_n$ là một thời điểm dừng đối với $(\mathcal{F}_t)$, và $\tau < \tau_n \le \tau + 2^{-n}$ nếu $\tau < \infty$. Các thời điểm $\tau_n$ giảm dần tới $\tau$, và $\bigcap_n \mathcal{F}_{\tau_n} = \mathcal{F}_{\tau+}$.
:::

::: proof
Đặt $k = \lfloor 2^n t \rfloor$ và $r = k 2^{-n} \le t$. Khi đó $\{\tau_n \le t\} = \{\tau < r\} \in \mathcal{F}_r$. Với $A \in \mathcal{F}_{\tau+}$ ta cũng có $A \cap \{\tau_n \le t\} = A \cap \{\tau < r\} \in \mathcal{F}_r$, nên $A \in \mathcal{F}_{\tau_n}$. Các cận là rõ ràng, và một lưới mịn hơn cho $\tau_n$ nhỏ hơn. Nếu $A$ thuộc mọi $\mathcal{F}_{\tau_n}$, thì $A \cap \{\tau < t\} = \bigcup_n (A \cap \{\tau_n < t\}) \in \mathcal{F}_t$, nên $A \in \mathcal{F}_{\tau+}$.
:::

::: lean lem:ctm-dyadic
:::

::: figure fig:ctm-dyadic {fig=p4-ctm-dyadic width=1.0}
Một quỹ đạo mô phỏng từ hạt giống numpy $89$, với thời điểm $\tau$ chạm mức $\frac12$ lần đầu tiên và các thời điểm lưới $\tau_1 > \tau_2 > \tau_3 > \tau_4$ sau nó. Tại $\tau_n$ ta biết rằng $\tau$ đã qua. Muốn biết thời điểm lưới cuối cùng trước $\tau$ thì phải biết trước tương lai.
:::

Nếu $X$ thích nghi, mọi quỹ đạo của nó liên tục phải và $\tau < \infty$, thì $X_\tau = \lim_n X_{\tau_n}$. Mỗi $X_{\tau_n}$ là $\mathcal{F}_{\tau_n}$-đo được, nên $X_\tau$ là $\mathcal{F}_{\tau+}$-đo được. Nếu $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_t)$, thì $X_\tau$ thậm chí là $\mathcal{F}_\tau$-đo được. Trên $\{\tau < t\}$, nó là giới hạn của các biến $\mathcal{F}_t$-đo được $X_{\min(\tau_n, t)}$, và trên $\{\tau = t\}$, nó là $X_t$.

::: definition def:ctm-martingale (Martingale thời gian liên tục)
Một quá trình thích nghi $(M_t)_{t \ge 0}$ gồm các biến khả tích là một **martingale thời gian liên tục** nếu $\mathbb{E}[M_t \mid \mathcal{F}_s] = M_s$ hầu chắc chắn với mọi $s < t$. Với $\ge$ thay cho $=$, nó là một martingale dưới, và với $\le$, nó là một martingale trên.
:::

::: lean def:ctm-martingale
:::

Đối với bộ lọc tự nhiên của $B$, các quá trình $B_t$, $B_t^2 - t$ và $e^{\theta B_t - \theta^2 t/2}$ là các martingale theo @prop:brown-martingales. Gọi $N_t$ là số điểm của một quá trình Poisson cường độ $\lambda$ trong $[0, t]$. Khi đó $N_t - \lambda t$ là một martingale đối với bộ lọc tự nhiên của nó, vì các số gia độc lập và có trung bình $0$. Các quỹ đạo của nó có bước nhảy.

::: definition def:ctm-cadlag (Quỹ đạo càdlàg)
Một hàm trên $[0, \infty)$ là một **quỹ đạo càdlàg** nếu nó liên tục phải tại mỗi $t \ge 0$ và có giới hạn bên trái hữu hạn tại mỗi $t > 0$.
:::

::: lean def:ctm-cadlag
:::

Từ này viết tắt cụm từ tiếng Pháp “continue à droite, limite à gauche”, nghĩa là liên tục phải, có giới hạn bên trái. Định nghĩa của martingale không nói gì về các quỹ đạo, và đây là một điểm quan trọng.

::: example ex:ctm-bad-version (Một martingale có quỹ đạo xấu)
Cho $U$ có phân phối đều trên $[0, 1]$. Đặt $M_t = 1$ nếu $t = U$ và $M_t = 0$ trong trường hợp ngược lại. Với mỗi $t$ cố định, $M_t = 0$ hầu chắc chắn. Vậy $M$ là một martingale đối với các σ-đại số chỉ chứa các biến cố có xác suất $0$ và $1$. Nhưng $\sup_{t \le 1} M_t = 1$ và $\mathbb{E}[M_1^+] = 0$. Ở đây không bất đẳng thức cực đại nào có thể đúng.
:::

::: check chk:ctm-filtrations
1. Cho $\tau$ là một thời điểm dừng và $c > 0$. Biến $\tau + c$ có phải là một thời điểm dừng không? Còn $\max(\tau - c, 0)$ thì sao?
2. Với một chuyển động Brown $B$ và $A = (0, \infty)$, hầu chắc chắn $T_A$ bằng bao nhiêu? Có đúng là $B_{T_A} \in A$ không?
3. Biến $\lfloor 2^n \tau \rfloor 2^{-n}$ có phải là một thời điểm dừng không?
:::
