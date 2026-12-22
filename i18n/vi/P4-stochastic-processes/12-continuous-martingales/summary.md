---
title: "Tóm tắt"
source: content/P4-stochastic-processes/12-continuous-martingales/summary.md
source_hash: "d3c28591"
translator: agent
reviewed_by: ""
---

- Với một quá trình thích nghi liên tục, thời điểm chạm một tập đóng là một thời điểm dừng đối với $(\mathcal{F}_t)$. Với một tập mở, đó là một thời điểm dừng đối với $(\mathcal{F}_{t+})$ (@prop:ctm-hitting-times). Mỗi thời điểm dừng là giới hạn từ phía trên của các thời điểm dừng trên các lưới nhị phân (@lem:ctm-dyadic).
- Dưới các điều kiện thông thường, mỗi martingale có một bản sửa đổi càdlàg (@thm:ctm-cadlag). Với các quỹ đạo liên tục phải, các bất đẳng thức Doob và định lý hội tụ đúng như trong thời gian rời rạc (@prop:ctm-doob, @prop:ctm-convergence).
- Với một martingale liên tục phải và các thời điểm dừng bị chặn $\sigma \le \tau$, ta có $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ hầu chắc chắn (@thm:ctm-optional-stopping). Với $\tau < \infty$ không bị chặn, tính khả tích đều của $(M_{\tau \wedge t})$ cho $\mathbb{E}[M_\tau] = \mathbb{E}[M_0]$ (@cor:ctm-unbounded).
- Quá trình $B_t + \mu t$ với $\mu \ne 0$ rời $(-b, a)$ tại $a$ với xác suất $\frac{e^{2 \mu b} - 1}{e^{2 \mu b} - e^{-2 \mu a}}$ (@prop:ctm-wald).
- Sau một thời điểm dừng hữu hạn hầu chắc chắn, một chuyển động Brown bắt đầu lại từ đầu, độc lập với $\mathcal{F}_{\tau+}$ (@thm:ctm-strong-markov). Vậy hầu chắc chắn mọi không điểm đều không cô lập (@cor:ctm-zero-set-perfect).
- Quỹ đạo phản xạ sau một thời điểm dừng là một chuyển động Brown (@thm:ctm-reflection). Điều này cho phân phối của $(M_t, B_t)$ (@cor:ctm-maximum), các thời điểm chạm mức (@prop:ctm-first-passage) và luật arcsin của không điểm cuối cùng (@prop:ctm-arcsine-last-zero).
- Với $f \in C^2$ có giá compact và $\mathbb{E}_x[\tau] < \infty$, công thức Dynkin cho trung bình của $f(B_\tau)$ (@thm:ctm-dynkin). Chuyển động Brown thăm mỗi tập mở khác rỗng tại những thời điểm lớn tùy ý khi $d \le 2$, và tiến ra vô cùng khi $d \ge 3$, cả hai đều hầu chắc chắn (@prop:ctm-recurrence).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{F}_\tau$ | σ-đại số các biến cố trước thời điểm dừng $\tau$ | @sec:ctm-filtrations |
| $\mu$ | độ trôi của một chuyển động Brown | @sec:ctm-opening |
| $X_t$ | chuyển động có độ trôi | @sec:ctm-opening |
| $W$ | chuyển động sau một thời điểm dừng | @sec:ctm-strong-markov |
| $\mathbb{P}_x$, $\mathbb{E}_x$ | xác suất và trung bình cho một chuyển động Brown xuất phát từ $x$ | @sec:ctm-strong-markov |
| $M_t$ | một martingale, và trong @sec:ctm-reflection là cực đại của một chuyển động Brown trên $[0, t]$ | @sec:ctm-filtrations |
| $T_a$ | thời điểm đầu tiên mà một quỹ đạo ở mức $a$ | @sec:ctm-reflection |
| $K_t$ | số chuyến khứ hồi đã hoàn thành cho đến thời điểm $t$ | @sec:ctm-reflection |
| $g$ | không điểm cuối cùng của một chuyển động Brown trước thời điểm $1$ | @sec:ctm-reflection |
| $S_\rho$ | thời điểm đầu tiên ở khoảng cách $\rho$ tới $0$ | @sec:ctm-dynkin |
| $N_t$ | martingale của công thức Dynkin | @sec:ctm-dynkin |
| $p_t(z)$ | mật độ của số gia của một chuyển động Brown trong khoảng thời gian $t$ | @sec:ctm-dynkin |

Bộ lọc $\mathcal{F}_{t+} = \bigcap_{s > t} \mathcal{F}_s$, quá khứ $\mathcal{F}_{\tau+}$ và các thời điểm lưới $\tau_n$ sau $\tau$ được định nghĩa trong @sec:ctm-filtrations. Quỹ đạo phản xạ $\widetilde{B}$ được định nghĩa trong @eq:ctm-reflected.
