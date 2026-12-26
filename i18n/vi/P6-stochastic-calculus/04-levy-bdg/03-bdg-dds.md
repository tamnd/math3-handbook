---
title: Phép đổi thời gian
source: content/P6-stochastic-calculus/04-levy-bdg/03-bdg-dds.md
source_hash: "cd36fd4b"
translator: agent
reviewed_by: ""
---

Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$. Móc $\langle M \rangle$ của nó liên tục và tăng, và có thể không đổi trên một số khoảng. Nghịch đảo phải của móc,
$$ \tau_s = \inf\{t \ge 0 : \langle M \rangle_t > s\}, \qquad s \ge 0 , $$ {#eq:bdg-clock}
với $\inf \emptyset = \infty$, là đồng hồ của $M$. Mục này chứng minh rằng $M$ đọc theo đồng hồ này, $W_s = M_{\tau_s}$, là một chuyển động Brown. Vậy $M_t = W_{\langle M \rangle_t}$: mỗi martingale địa phương liên tục là một chuyển động Brown chạy với tốc độ $d\langle M \rangle_t / dt$.

Bước đầu tiên chứng tỏ rằng $M$ đứng yên trong khi $\langle M \rangle$ không đổi. Nếu không có điều này, $W$ có thể nhảy tại những thời điểm mà $\tau$ nhảy.

::: lemma lem:bdg-constancy (Các khoảng không đổi)
Cho $M$ là một martingale địa phương liên tục. Hầu chắc chắn, với mọi $a < b$, quỹ đạo của $M$ không đổi trên $[a, b]$ khi và chỉ khi $\langle M \rangle_a = \langle M \rangle_b$.
:::

::: proof
Với mỗi số hữu tỉ $q \ge 0$, đặt $\sigma_q = \inf\{t > q : \langle M \rangle_t > \langle M \rangle_q\}$. Vì $\{\sigma_q < t\}$ là hợp của các biến cố $\{\langle M \rangle_r > \langle M \rangle_q\}$ lấy trên các số hữu tỉ $r \in (q, t)$, và bộ lọc liên tục phải, $\sigma_q$ là một thời điểm dừng. Quá trình $N_t = M_{t \wedge \sigma_q} - M_{t \wedge q} = \int_0^t \mathbf{1}_{(q, \sigma_q]}(s) \, dM_s$ có móc $\langle N \rangle_t = \int_0^t \mathbf{1}_{(q, \sigma_q]} \, d\langle M \rangle = \langle M \rangle_{t \wedge \sigma_q} - \langle M \rangle_{t \wedge q} = 0$ theo @prop:itoi-stopping. Theo @cor:qvs-bracket-zero, $N = 0$ hầu chắc chắn, nên $M$ không đổi trên $[q, \sigma_q]$. Ngoài một tập có độ đo không, điều này đúng đồng thời với mọi số hữu tỉ $q$. Nếu $\langle M \rangle_a = \langle M \rangle_b$, thì $\sigma_q \ge b$ với mỗi số hữu tỉ $q \in (a, b)$, nên $M$ không đổi trên $[q, b]$, và nhờ tính liên tục, trên $[a, b]$.

Với chiều ngược lại, đặt $\rho_q = \inf\{t > q : M_t \ne M_q\}$, cũng là một thời điểm dừng. Quá trình $M_{t \wedge \rho_q} - M_{t \wedge q}$ bằng $0$, nên móc $\langle M \rangle_{t \wedge \rho_q} - \langle M \rangle_{t \wedge q}$ của nó bằng $0$. Nếu $M$ không đổi trên $[a, b]$, thì $\rho_q \ge b$ với mỗi số hữu tỉ $q \in (a, b)$, và $\langle M \rangle$ không đổi trên $[q, b]$, do đó cũng không đổi trên $[a, b]$.
:::

::: theorem thm:bdg-dds (Dambis, Dubins và Schwarz)
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$ và $\langle M \rangle_\infty = \infty$ hầu chắc chắn, và cho $\tau_s$ là đồng hồ @eq:bdg-clock của nó.

1. Mỗi $\tau_s$ là một thời điểm dừng hữu hạn, $s \mapsto \tau_s$ tăng và liên tục phải, và $\langle M \rangle_{\tau_s} = s$.
2. Quá trình $W_s = M_{\tau_s}$ là một chuyển động Brown đối với bộ lọc $\mathcal{G}_s = \mathcal{F}_{\tau_s}$, và hầu chắc chắn $M_t = W_{\langle M \rangle_t}$ với mọi $t \ge 0$.
3. Cho $N$ là một martingale địa phương liên tục thứ hai với $N_0 = 0$, $\langle N \rangle = \langle M \rangle$ và $\langle M, N \rangle = 0$. Khi đó $(M_{\tau_s}, N_{\tau_s})_{s \ge 0}$ là một chuyển động Brown trong $\mathbb{R}^2$ đối với $(\mathcal{G}_s)$.
:::

::: proof
Phần 1. Biến cố $\{\tau_s < t\}$ là hợp của các biến cố $\{\langle M \rangle_r > s\}$ lấy trên các số hữu tỉ $r < t$, nên $\tau_s$ là một thời điểm dừng, và nó hữu hạn vì $\langle M \rangle_\infty = \infty$. Nó tăng theo $s$. Tập $\{t : \langle M \rangle_t > s\}$ là hợp của các tập $\{t : \langle M \rangle_t > s'\}$ lấy trên $s' > s$, nên $\tau_s = \inf_{s' > s} \tau_{s'}$, và đó chính là tính liên tục phải. Nhờ tính liên tục của $\langle M \rangle$, ta có $\langle M \rangle_{\tau_s} = s$.

Phần 2. Quỹ đạo $s \mapsto W_s$ liên tục phải theo phần 1. Tại một thời điểm $s$ mà $\tau$ nhảy, $\langle M \rangle$ bằng $s$ trên toàn bộ đoạn $[\tau_{s-}, \tau_s]$, với $\tau_{s-} = \lim_{s' \uparrow s} \tau_{s'}$. Theo @lem:bdg-constancy, $M$ không đổi trên đoạn đó, nên $M_{\tau_{s-}} = M_{\tau_s}$ và $W$ liên tục. Ngoài ra, ta có $\langle M \rangle = 0$ trên $[0, \tau_0]$, nên $M$ không đổi trên đoạn đó theo @lem:bdg-constancy, và $W_0 = M_{\tau_0} = M_0 = 0$. Vì $\tau$ tăng, $(\mathcal{G}_s)$ là một bộ lọc. Nó đầy đủ, và nó liên tục phải. Thật vậy, nếu $A \in \mathcal{G}_{s_n}$ với một dãy $s_n \downarrow s$, thì $A \cap \{\tau_s < t\} = \bigcup_n (A \cap \{\tau_{s_n} < t\}) \in \mathcal{F}_t$. Như trong @lem:ctm-dyadic, điều này có nghĩa là $A \in \mathcal{F}_{\tau_s +}$, và $\mathcal{F}_{\tau_s +} = \mathcal{F}_{\tau_s}$ vì $(\mathcal{F}_t)$ liên tục phải (@def:ctm-usual-conditions). Biến $W_s = M_{\tau_s}$ là $\mathcal{G}_s$-đo được, theo nhận xét sau @lem:ctm-dyadic.

Cố định $n$. Quá trình được dừng $M^{\tau_n}$ có móc $\langle M \rangle^{\tau_n} \le n$, nên nó là một martingale bị chặn trong $L^2$ (@prop:qvs-h2-bracket), và $\mathbb{E} \sup_t \lvert M^{\tau_n}_t \rvert^2 \le 4n$ theo bất đẳng thức Doob @eq:qvs-doob-infinity. Do đó $X = M^{\tau_n}$ và $X = (M^{\tau_n})^2 - \langle M \rangle^{\tau_n}$ là các martingale địa phương bị trội bởi một biến khả tích, nên chúng là các martingale với $\sup_t \lvert X_t \rvert$ khả tích (@prop:qvs-supermartingale). Với một martingale như vậy và các thời điểm dừng hữu hạn $\sigma \le \tau$, ta có $\mathbb{E}[X_\tau \mid \mathcal{F}_\sigma] = X_\sigma$. Thật vậy, với $A \in \mathcal{F}_\sigma$, biến cố $A \cap \{\sigma \le k\}$ thuộc $\mathcal{F}_{\sigma \wedge k}$, nên dừng tùy chọn tại các thời điểm bị chặn $\sigma \wedge k \le \tau \wedge k$ (@thm:ctm-optional-stopping) cho $\mathbb{E}[X_{\tau \wedge k} \mathbf{1}_{A \cap \{\sigma \le k\}}] = \mathbb{E}[X_{\sigma \wedge k} \mathbf{1}_{A \cap \{\sigma \le k\}}]$, và hội tụ bị trội cho phép lấy $k \to \infty$. Với $\sigma = \tau_r \le \tau = \tau_s$ và $r \le s \le n$, hai cách chọn $X$ cho
$$ \mathbb{E}[W_s \mid \mathcal{G}_r] = W_r , \qquad \mathbb{E}[W_s^2 - s \mid \mathcal{G}_r] = W_r^2 - r . $$
Vậy $W$ và $W_s^2 - s$ là các martingale liên tục đối với $(\mathcal{G}_s)$, $\langle W \rangle_s = s$ theo @thm:qvs-bracket, và @thm:bdg-levy cho thấy $W$ là một chuyển động Brown đối với $(\mathcal{G}_s)$. Cuối cùng, $\tau_{\langle M \rangle_t} \ge t$ và $\langle M \rangle$ không đổi trên $[t, \tau_{\langle M \rangle_t}]$, nên theo @lem:bdg-constancy, $M_t = M_{\tau_{\langle M \rangle_t}} = W_{\langle M \rangle_t}$.

Phần 3. Các lập luận trên cũng áp dụng được cho $N$, vì $\langle N \rangle = \langle M \rangle$. Quá trình $W'_s = N_{\tau_s}$ liên tục, và $W'$ cùng $W'^2_s - s$ là các martingale đối với $(\mathcal{G}_s)$. Martingale địa phương $MN = MN - \langle M, N \rangle$, dừng tại $\tau_n$, bị trội bởi $\frac12 \sup_t (\lvert M^{\tau_n}_t \rvert^2 + \lvert N^{\tau_n}_t \rvert^2)$, nên $W W'$ là một martingale đối với $(\mathcal{G}_s)$ và $\langle W, W' \rangle = 0$. @thm:bdg-levy với $d = 2$ kết thúc chứng minh.
:::

Định lý này là **định lý Dambis-Dubins-Schwarz**. Nó đưa các câu hỏi về quỹ đạo của một martingale địa phương liên tục về các câu hỏi về quỹ đạo Brown, đọc theo một đồng hồ ngẫu nhiên.

Để thấy đồng hồ này hoạt động ra sao, lấy $M_t = \int_0^t H_s \, dB_s$ trên $[0, 1]$ với $H_s = 1 + B_s^2$ khi $s \notin [0.4, 0.6)$ và $H_s = 0$ khi $s \in [0.4, 0.6)$. Khi đó $\langle M \rangle_t = \int_0^t H_s^2 \, ds$ nằm ngang trên $[0.4, 0.6]$, và $M$ không đổi trên đoạn đó, đúng như @lem:bdg-constancy nói. @fig:bdg-time-change vẽ $M$ theo $t$ và theo $\langle M \rangle_t$: trong đồ thị thứ hai, đoạn nằm ngang biến mất, và quỹ đạo có độ gồ ghề đồng đều của một quỹ đạo Brown. @fig:bdg-clock vẽ đồng hồ: $\tau_s$ nhảy tại $s = \langle M \rangle_{0.4}$, qua khoảng mà trên đó móc nằm ngang.

::: figure fig:bdg-time-change {fig=p6-bdg-time-change width=0.95}
(a) Một quỹ đạo của $M = \int H \, dB$ theo $t$, với $H = 1 + B^2$ ở ngoài $[0.4, 0.6)$ và $H = 0$ ở trong (phần tô xám). (b) Cũng các giá trị đó, nhưng vẽ theo $\langle M \rangle_t$: đây là quỹ đạo $W_s = M_{\tau_s}$ của @thm:bdg-dds.
:::

::: figure fig:bdg-clock {fig=p6-bdg-clock width=0.95}
(a) Móc $\langle M \rangle_t$ của quá trình trong @fig:bdg-time-change. (b) Nghịch đảo phải $\tau_s$ của nó, với một bước nhảy tại mức mà ở đó móc nằm ngang.
:::

Nếu $\langle M \rangle_\infty < \infty$ với xác suất dương, đồng hồ sẽ hết giờ. Khi đó định lý đúng trên một không gian xác suất lớn hơn, trên đó có một chuyển động Brown $\beta$ độc lập với $\mathcal{F}_\infty$. Ta đặt $W_s = M_{\tau_s}$ với $s < \langle M \rangle_\infty$ và $W_s = M_\infty + \beta_s - \beta_{\langle M \rangle_\infty}$ từ đó trở đi; @exr:bdg-finite-clock chứng minh rằng $W$ là một chuyển động Brown. Giới hạn $M_\infty$ tồn tại theo hệ quả sau đây, và hệ quả này không cần mở rộng không gian.

::: corollary cor:bdg-dds-convergence (Dáng điệu khi thời gian lớn)
Cho $M$ là một martingale địa phương liên tục. Hầu chắc chắn:

1. trên $\{\langle M \rangle_\infty < \infty\}$, $M_t$ hội tụ tới một giới hạn hữu hạn khi $t \to \infty$;
2. trên $\{\langle M \rangle_\infty = \infty\}$, $\limsup_{t \to \infty} M_t = \infty$ và $\liminf_{t \to \infty} M_t = -\infty$.
:::

::: proof
Thay $M$ bằng $M - M_0$; việc này không làm thay đổi móc và cũng không làm thay đổi hai biến cố trên. Đặt $S_n = \inf\{t : \langle M \rangle_t \ge n\}$. Quá trình $M^{S_n}$ là một martingale bị chặn trong $L^2$ (@prop:qvs-h2-bracket), nên nó hội tụ hầu chắc chắn (@prop:ctm-convergence). Trên $\{\langle M \rangle_\infty < n\}$ ta có $S_n = \infty$ và $M = M^{S_n}$. Lấy hợp theo $n$ ta được phần 1.

Với phần 2, cho $a > 0$ và đặt $T_a = \inf\{t : M_t \ge a\}$. Quá trình $a - M^{T_a}$ là một martingale địa phương liên tục nhận giá trị trong $[0, \infty)$, nên nó là một siêu martingale (@prop:qvs-supermartingale) và hội tụ hầu chắc chắn (@prop:ctm-convergence). Trên $\{\sup_t M_t < a\}$ ta có $T_a = \infty$, nên $M$ hội tụ ở đó. Tiếp theo, đặt $R_n = \inf\{t : \lvert M_t \rvert \ge n\}$. Quá trình $M^{R_n}$ bị chặn bởi $n$, nên $\mathbb{E} \langle M \rangle_{R_n} = \mathbb{E} M_{R_n}^2 \le n^2$ theo @prop:qvs-h2-bracket, và $\langle M \rangle_{R_n} < \infty$ hầu chắc chắn. Trên $\{\sup_t \lvert M_t \rvert < n\}$ ta có $R_n = \infty$, nên $\langle M \rangle_\infty < \infty$ ở đó. Một quỹ đạo hội tụ thì bị chặn, nên ta có, sai khác các tập có độ đo không,
$$ \{\sup_t M_t < \infty\} \subseteq \{M \text{ hội tụ}\} \subseteq \{\sup_t \lvert M_t \rvert < \infty\} \subseteq \{\langle M \rangle_\infty < \infty\} . $$
Do đó $\sup_t M_t = \infty$ hầu chắc chắn trên $\{\langle M \rangle_\infty = \infty\}$. Vì $M$ liên tục, điều này có nghĩa là $\limsup_t M_t = \infty$ ở đó. Áp dụng cùng lập luận đó cho $-M$, ta được $\liminf_t M_t = -\infty$.
:::

Vậy $\{M \text{ hội tụ}\} = \{\langle M \rangle_\infty < \infty\}$, sai khác một tập có độ đo không. Nếu $\langle M \rangle_\infty = \infty$ hầu chắc chắn, phần 2 cũng suy ra từ @thm:bdg-dds, vì $\limsup_s W_s = \infty$ và $\liminf_s W_s = -\infty$ với một chuyển động Brown. Cách đọc đó cũng biến luật lôgarit lặp cho $W$ thành một luật cho $M$ (@exr:bdg-lil).

::: check chk:bdg-dds
1. Với $M_t = \int_0^t \sqrt{2} \, dB_s$, hãy tìm $\langle M \rangle_t$, $\tau_s$ và $W_s$.
2. Cho $M_t = \int_0^t \mathbf{1}_{\{s \le 1\}} \, dB_s$. @cor:bdg-dds-convergence nói gì về $M$, và giới hạn là gì?
:::
