---
title: Tóm tắt
source: content/P6-stochastic-calculus/05-strong-solutions/summary.md
source_hash: "dfe02794"
translator: agent
reviewed_by: ""
---

- Một nghiệm mạnh của $dX = b(t, X) \, dt + \sigma(t, X) \, dB$ dùng không gian và chuyển động Brown cho trước; tính duy nhất theo quỹ đạo nói rằng hai nghiệm mạnh có cùng $B$ và cùng giá trị ban đầu thì trùng nhau (@def:ssde-sde, @def:ssde-strong-solution, @def:ssde-pathwise-uniqueness).
- Chuyển động Brown hình học với $\mu = 0.05$, $\sigma = 0.2$ và $S_0 = 100$ có trung bình $105.13$ và trung vị $103.05$ tại $t = 1$ (@ex:ssde-stock, @prop:ssde-gbm).
- Với các hệ số Lipschitz có tăng trưởng tuyến tính, phép lặp Picard cho một nghiệm mạnh duy nhất xuất phát từ mỗi $\xi \in L^2$, và nghiệm này phụ thuộc liên tục vào $\xi$ (@lem:ssde-gronwall, @thm:ssde-existence, @prop:ssde-dependence).
- Các cận $\mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C_R (\lvert x - y \rvert^p + \lvert t - s \rvert^{p/2})$ cho một luồng liên tục theo $(t, x)$ (@prop:ssde-moments, @thm:ssde-flow).
- Nghiệm là một quá trình Markov mạnh với nửa nhóm Feller $P_s f(x) = \mathbb{E} f(X^x_s)$ (@thm:ssde-markov, @prop:ssde-feller).
- Các phương trình tuyến tính được giải bằng phép biến thiên hằng số. Phân phối của quá trình Ornstein-Uhlenbeck dần tới $N(0, \sigma^2/(2\theta))$, và $dX = -X/(1 - t) \, dt + dB$ cho cầu Brown (@eq:ssde-linear-solution, @prop:ssde-ou, @ex:ssde-ou-variance, @prop:ssde-bridge).
- Các hệ số Lipschitz địa phương cho một nghiệm cho tới một thời điểm bùng nổ, và $\mathcal{L} V \le c V$ loại trừ sự bùng nổ (@prop:ssde-local, @ex:ssde-blowup, @thm:ssde-khasminskii).
- Trong trường hợp một chiều, nhiễu $\sqrt{\lvert x \rvert}$ vẫn giữ tính duy nhất theo quỹ đạo, và nghiệm của phương trình Cox-Ingersoll-Ross không chạm $0$ khi $2\kappa\theta \ge \sigma^2$ (@thm:ssde-yamada, @ex:ssde-cir).
- Lược đồ Euler-Maruyama có bậc mạnh $\frac12$ và lược đồ Milstein có bậc $1$; tại $h = 2^{-10}$, các sai số của chúng cho chuyển động Brown hình học là $0.0954$ và $0.00113$ (@thm:ssde-euler, @ex:ssde-em-gbm).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $b(t, x)$ | độ trôi của một phương trình vi phân ngẫu nhiên, viết là $b(x)$ khi nó không phụ thuộc vào $t$ | @sec:ssde-definitions |
| $\sigma(t, x)$ | hệ số khuếch tán của một phương trình vi phân ngẫu nhiên, viết là $\sigma(x)$ khi nó không phụ thuộc vào $t$ | @sec:ssde-definitions |
| $X^x_t$ | nghiệm tại thời điểm $t$ xuất phát từ $x$, liên tục theo $(t, x)$ | @sec:ssde-flows |
| $P_s f$ | hàm $x \mapsto \mathbb{E} f(X^x_s)$ của nửa nhóm của nghiệm | @sec:ssde-markov |
| $\zeta$ | thời điểm bùng nổ | @sec:ssde-explosion |
| $\mathcal{L}$ | toán tử sinh của một quá trình khuếch tán, $\frac12 \sum a_{ij} \partial_i \partial_j + \sum b_i \partial_i$ với $a = \sigma \sigma^{\mathsf T}$ | @sec:ssde-explosion |
| $V(x)$ | một hàm Lyapunov trong tiêu chuẩn Khasminskii cho sự bùng nổ | @sec:ssde-explosion |
| $X^h_t$ | lược đồ Euler-Maruyama với bước $h$ | @sec:ssde-euler |
