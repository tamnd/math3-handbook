---
title: "Tính Markov mạnh"
source: content/P4-stochastic-processes/12-continuous-martingales/05-ctm-strong-markov.md
source_hash: "226e9f59"
translator: agent
reviewed_by: ""
---

Sau một thời điểm cố định $s$, chuyển động Brown bắt đầu lại từ đầu. Điều tương tự đúng sau một thời điểm dừng, chẳng hạn lần đầu tiên đến một mức (@fig:ctm-strong-markov).

Trong mục này và hai mục tiếp theo, $B$ là một chuyển động Brown trong $\mathbb{R}^d$ với $B_0 = 0$, nên các tọa độ của nó là các chuyển động Brown thực độc lập. Ta định nghĩa lại nó trên một biến cố không đáng kể để mọi quỹ đạo của nó liên tục. Đặt $\mathcal{F}_t = \sigma(B_u : u \le t)$. Với $x \in \mathbb{R}^d$, quá trình $x + B$ là một chuyển động Brown với điểm xuất phát $x$, và ta viết $\mathbb{P}_x$ và $\mathbb{E}_x$ nếu $B$ có điểm xuất phát $x$.

::: theorem thm:ctm-strong-markov (Tính Markov mạnh) {lean="none: tính Markov mạnh của chuyển động Brown có một chứng minh dài mà Lean chưa có"}
Cho $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$ với $\tau < \infty$ hầu chắc chắn. Khi đó $W_t = B_{\tau + t} - B_\tau$, $t \ge 0$, là một chuyển động Brown với điểm xuất phát $0$, và nó độc lập với $\mathcal{F}_{\tau+}$.
:::

::: proof
Lấy $\tau_n$ từ @lem:ctm-dyadic, và đặt $W^n_t = B_{\tau_n + t} - B_{\tau_n}$. Cho $A \in \mathcal{F}_{\tau+}$ với $A \subseteq \{\tau < \infty\}$, cho $t_1, \ldots, t_m \ge 0$, và cho $f$ bị chặn và liên tục trên $(\mathbb{R}^d)^m$. Với $r = k 2^{-n}$, biến cố $A \cap \{\tau_n = r\}$ thuộc $\mathcal{F}_r$, vì $A \in \mathcal{F}_{\tau_n}$. Trên biến cố đó, $W^n_t = B_{r + t} - B_r$. Quá trình này là một chuyển động Brown độc lập với $\mathcal{F}_r$: dùng @thm:brown-invariance cho mỗi tọa độ, và tính độc lập của các tọa độ. Lấy tổng theo $k$:
$$ \mathbb{E}\big[f(W^n_{t_1}, \ldots, W^n_{t_m}) ; A\big] = \sum_{k \ge 1} \mathbb{P}(A \cap \{\tau_n = k 2^{-n}\}) \, \mathbb{E}\big[f(B_{t_1}, \ldots, B_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(B_{t_1}, \ldots, B_{t_m})\big] . $$ {#eq:ctm-strong-grid}
Khi $n \to \infty$, $\tau_n$ giảm dần tới $\tau$, và $W^n_{t_i} \to W_{t_i}$ do tính liên tục. Theo định lý hội tụ bị trội, @eq:ctm-strong-grid đúng với $W$ thay cho $W^n$.

Hàm chỉ thị của một tập đóng $F$ là giới hạn giảm của các hàm $\max(0, 1 - k \operatorname{dist}(\cdot, F))$, nên nó có thể thay cho $f$. Với $A = \{\tau < \infty\}$, điều này nói rằng $W$ có các phân phối hữu hạn chiều của $B$. Các quỹ đạo của nó liên tục, nên nó là một chuyển động Brown. Với $A$ tổng quát, nó cho tính độc lập, vì các biến cố $\{(W_{t_1}, \ldots, W_{t_m}) \in F\}$ tạo thành một π-hệ (@thm:indep-pi-system).
:::

Nếu chỉ có $\mathbb{P}(\tau < \infty) > 0$, thì cùng chứng minh đó dùng được trên $\{\tau < \infty\}$. Với $A \in \mathcal{F}_{\tau+}$ thỏa mãn $A \subseteq \{\tau < \infty\}$ và với mỗi tập đo được $C$ các quỹ đạo, $\mathbb{P}(A, W \in C) = \mathbb{P}(A) \, \mathbb{P}(B \in C)$. Ta cũng dùng định lý dưới dạng này. Với chuyển động có điểm xuất phát $x$, quỹ đạo sau $\tau$ là một chuyển động Brown với điểm xuất phát $B_\tau$.

Hằng số $\tau = 0$ là một thời điểm dừng. Với nó, định lý nói rằng $B$ độc lập với $\mathcal{F}_{0+}$. Nhưng bản thân mỗi $A \in \mathcal{F}_{0+}$ là một biến cố về $B$, nên nó độc lập với chính nó, và $\mathbb{P}(A) = \mathbb{P}(A)^2$. Ta gặp lại luật Blumenthal: một biến cố như vậy có xác suất $0$ hoặc $1$. Vì thế dạng với $\mathcal{F}_{\tau+}$ nói được nhiều hơn dạng với $\mathcal{F}_\tau$, vốn không có nội dung gì tại $\tau = 0$.

::: figure fig:ctm-strong-markov {fig=p4-ctm-strong-markov width=1.0 panels=2}
(a) Một quỹ đạo mô phỏng từ hạt giống numpy $162$ cho đến thời điểm $T_1$ chạm mức $1$ lần đầu tiên, và ba cách độc lập để tiếp tục nó. (b) Ba phần tiếp nối theo thời gian riêng của chúng, được dời về điểm xuất phát $0$. Chúng là các chuyển động Brown, và chúng không phụ thuộc vào quỹ đạo trước $T_1$.
:::

Định lý này cần một thời điểm dừng.

::: example ex:ctm-last-zero-not (Sau không điểm cuối cùng)
Cho $g = \sup\{t \le 1 : B_t = 0\}$ với $d = 1$. Khi đó $g < 1$ hầu chắc chắn, và $B$ không triệt tiêu trong $(g, 1]$. Nếu $g$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$, thì $W_t = B_{g + t}$ sẽ là một chuyển động Brown. Theo luật Blumenthal, hầu chắc chắn nó sẽ có không điểm trong mỗi khoảng $(0, \varepsilon)$ (Chương 11). Đây là một mâu thuẫn, nên $g$ không phải là một thời điểm dừng. Việc $g \le t$ có đúng hay không phụ thuộc vào quỹ đạo sau $t$.
:::

Chương 11 chứng minh điều sau với $d = 1$. Hầu chắc chắn tập không điểm $\mathcal{Z} = \{t \ge 0 : B_t = 0\}$ đóng và không bị chặn, nó có độ đo Lebesgue $0$, và $0$ không cô lập trong nó. Chương đó để ngỏ câu hỏi liệu một không điểm khác, tại một thời điểm ngẫu nhiên, có thể cô lập hay không.

::: corollary cor:ctm-zero-set-perfect (Các không điểm không cô lập) {lean="none: chứng minh dựa vào tính Markov mạnh của chuyển động Brown, mà Lean chưa có"}
Cho $d = 1$. Hầu chắc chắn mọi điểm của $\mathcal{Z}$ đều không cô lập trong $\mathcal{Z}$. Vậy hầu chắc chắn $\mathcal{Z}$ không đếm được.
:::

::: proof
Với $q \ge 0$ hữu tỉ, đặt $d_q = \inf\{t \ge q : B_t = 0\}$. Đây là một thời điểm dừng theo chứng minh của @prop:ctm-hitting-times, với các thời điểm hữu tỉ trong $[q, t]$. Nếu $d_q < \infty$, thì $B_{d_q} = 0$ và $W_t = B_{d_q + t}$. Theo tính Markov mạnh và luật Blumenthal, hầu chắc chắn trên $\{d_q < \infty\}$ có các không điểm trong $(d_q, d_q + \varepsilon)$ với mỗi $\varepsilon > 0$. Vậy ở ngoài một biến cố không đáng kể chung, không $d_q$ nào cô lập từ bên phải.

Cho $t \in \mathcal{Z}$ khác mọi $d_q$. Khi đó $t > 0$. Với mỗi số hữu tỉ $q < t$ ta có $q \le d_q \le t$, nên $q \le d_q < t$. Khi $q \uparrow t$, các không điểm $d_q$ tiến tới $t$, và $t$ không cô lập.

Tập $\mathcal{Z}$ đóng và khác rỗng, nên nó là một không gian mêtric đầy đủ. Vì không có điểm cô lập, nó không đếm được theo @prop:baire-perfect-uncountable.
:::

Hầu hết các không điểm không có dạng $d_q$, vì chỉ có đếm được các số như vậy. Hầu chắc chắn mọi không điểm dạng $d_q$ đều không có khoảng trống ở bên phải, nhưng có thể có một khoảng trống ở bên trái.

::: check chk:ctm-strong-markov
1. Cho $\tau$ là thời điểm đầu tiên sau $T_1$ mà $B$ bằng $0$. Đó có phải là một thời điểm dừng không? Phân phối của $B_{\tau + 1}$ là gì?
2. Chứng minh của @thm:ctm-strong-markov dùng tính liên tục của các quỹ đạo ở đâu?
3. Cho $\tau$ là thời điểm trong $[0, 1]$ mà $B$ đạt cực đại. Đó có phải là một thời điểm dừng không?
:::
