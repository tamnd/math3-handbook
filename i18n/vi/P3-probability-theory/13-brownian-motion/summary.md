---
title: Tóm tắt
source: content/P3-probability-theory/13-brownian-motion/summary.md
source_hash: "b6c280d3"
translator: agent
reviewed_by: ""
---

- Bước ngẫu nhiên co giãn $W_n(t) = S_{\lfloor nt \rfloor}/\sqrt{n}$ có các giới hạn hữu hạn chiều Gauss với hiệp phương sai $\min(s, t)$ (@prop:brown-walk-fdd).
- Một quá trình Gauss có các vectơ Gauss tại hữu hạn thời điểm, và kỳ vọng cùng hiệp phương sai của nó xác định các phân phối này (@def:brown-gaussian-process). Chuyển động Brown là quá trình Gauss với kỳ vọng $0$, hiệp phương sai $\min(s, t)$ và quỹ đạo liên tục (@def:brown-brownian). Một cách tương đương, nó có các số gia độc lập $B_t - B_s \sim N(0, t - s)$ (@prop:brown-increments).
- Cách dựng của Lévy thêm các trung điểm với các hiệu chỉnh chuẩn. Chuỗi các hàm Schauder hội tụ đều nhờ một cận đuôi Gauss và bổ đề Borel-Cantelli, và tổng của nó là chuyển động Brown (@def:brown-schauder, @prop:brown-gaussian-tail, @thm:brown-levy-construction). Phân phối của nó trên $C[0, \infty)$ là độ đo Wiener (@def:brown-wiener-measure).
- $\mathbb{E}\sup_{s \le T} B_s^2 \le 4T$ và $B_t/t \to 0$ (@prop:brown-lln). Tính đối xứng, phép co giãn $c^{-1/2} B_{ct}$, các phép dịch và phép nghịch đảo thời gian $t B_{1/t}$ cho các chuyển động Brown mới (@thm:brown-invariance). Các biến cố của $\mathcal{F}_{0+}$ có xác suất $0$ hoặc $1$ (@prop:brown-blumenthal).
- Tổng bình phương các số gia dần tới $t$ (@thm:brown-quadratic-variation). Vậy các quỹ đạo có biến phân không bị chặn trên mọi khoảng (@prop:brown-unbounded-variation). Các quỹ đạo cũng không đâu có đạo hàm (@thm:brown-nowhere-differentiable).
- $B_t$, $B_t^2 - t$ và $e^{\theta B_t - \theta^2 t/2}$ là các martingale (@prop:brown-martingales). Quá trình thoát khỏi $(-a, b)$ tại $-a$ với xác suất $b/(a + b)$, và thời điểm thoát trung bình là $ab$ (@prop:brown-exit).
- Nguyên lý phản xạ cho phân phối của cực đại của một bước ngẫu nhiên, $\mathbb{P}(M_n \ge a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ (@thm:brown-walk-reflection). Trong giới hạn, $\mathbb{P}(\max_{s \le t} B_s \ge a) = 2\,\mathbb{P}(B_t \ge a)$ (@prop:brown-maximum).
- Một quỹ đạo trên lưới có phân phối chính xác tại các thời điểm của lưới, nhờ các tổng tích lũy, nhờ các trung điểm của Lévy hoặc nhờ phân phối cầu @eq:brown-bridge. Cực đại trên lưới lệch khỏi cực đại thật một độ chệch cỡ $n^{-1/2}$.
- Các bước ngẫu nhiên co giãn hội tụ theo phân phối trên $C[0, 1]$ tới độ đo Wiener (@prop:brown-donsker).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_k$, $W_n(t)$ | bước ngẫu nhiên đơn giản và dạng co giãn của nó | @sec:brown-scaling-walks |
| $B_t$ | một chuyển động Brown | @sec:brown-definition |
| $N(0, t)$ | phân phối chuẩn với kỳ vọng $0$ và phương sai $t$ | @sec:brown-scaling-walks |
| $\mu(t)$ | hàm kỳ vọng của một quá trình | @sec:brown-definition |
| $c(s, t)$ | hàm hiệp phương sai của một quá trình | @sec:brown-definition |
| $D_n$ | các điểm nhị phân $k 2^{-n}$ mức $n$ trong $[0, 1]$ | @sec:brown-levy |
| $s_0$, $s_{n,k}$ | các hàm Schauder | @sec:brown-levy |
| $Z_0$, $Z_{n,k}$ | các hệ số chuẩn của chuỗi Lévy | @sec:brown-levy |
| $F_n$ | phần mức $n$ của chuỗi Lévy | @sec:brown-levy |
| $\varphi$ | hàm mật độ của $N(0, 1)$ | @sec:brown-levy |
| $\Phi$ | hàm phân phối của $N(0, 1)$ | @sec:brown-martingales |
| $C$, $\mathcal{C}$, $\mathbb{W}$ | các quỹ đạo liên tục, σ-đại số tọa độ của chúng, và độ đo Wiener | @sec:brown-levy |
| $\mathcal{F}_t$ | σ-đại số của quỹ đạo đến thời điểm $t$ | @sec:brown-martingales |
| $\mathcal{F}_{0+}$ | σ-đại số mầm tại $0$ | @sec:brown-invariance |
| $M_t$ | cực đại của $B$ trên $[0, t]$ | @sec:brown-invariance |
| $M_n$ | cực đại của $S$ đến $n$ | @sec:brown-martingales |
| $Q(f, \pi)$, $\lvert \pi \rvert$ | tổng bình phương các số gia dọc theo một phân hoạch, và bước lưới của nó | @sec:brown-paths |
| $\tau$ | thời điểm thoát khỏi một khoảng | @sec:brown-martingales |
| $\widetilde{W}_n$ | đường gấp khúc của bước ngẫu nhiên đơn giản co giãn trên $[0, 1]$ | @sec:brown-next |
