---
title: Tóm tắt
source: content/P6-stochastic-calculus/06-martingale-problem/summary.md
source_hash: "8b4313b0"
translator: agent
reviewed_by: ""
---

- Phương trình Tanaka $dX_t = \operatorname{sgn}(X_t) \, dB_t$ xuất phát từ $0$ có một nghiệm được dựng ngược: lấy một chuyển động Brown $X$ và $B = \int \operatorname{sgn}(X) \, dX$ (@eq:wsol-tanaka). Trên một quỹ đạo trên lưới với hạt giống $2027$, $B_1 = -0.3821$ (@ex:wsol-tanaka-path).
- Một nghiệm yếu gồm một không gian, một chuyển động Brown $B$ và một quá trình thích nghi $X$ với $X_t = X_0 + \int b(X) \, ds + \int \sigma(X) \, dB$ (@def:wsol-weak-solution). Tính duy nhất theo phân phối so sánh phân phối của các nghiệm trên các không gian bất kỳ (@def:wsol-uniqueness-in-law). Với $dX_t = \mathbf{1}_{\{X_t \ne 0\}} \, dB_t$, cả tính duy nhất theo phân phối lẫn tính duy nhất theo quỹ đạo đều không đúng (@ex:wsol-indicator).
- Một cặp có là nghiệm hay không chỉ phụ thuộc vào phân phối của $(X, B)$ (@lem:wsol-law). Sự tồn tại nghiệm yếu cùng với tính duy nhất theo quỹ đạo cho một nghiệm mạnh $X = F(B)$ và tính duy nhất theo phân phối (@thm:wsol-yamada-watanabe).
- $\mathbb{P}$ giải bài toán martingale nếu $M^f_t = f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds$ là một martingale với mọi $f \in C_c^\infty$ (@def:wsol-martingale-problem). Các nghiệm của nó là phân phối của các nghiệm yếu (@thm:wsol-equivalence).
- Với $b$ và $\sigma$ bị chặn và liên tục, và $a$ eliptic đều, các phân phối của lược đồ lập thành một họ chặt và các giới hạn của chúng giải bài toán martingale (@thm:wsol-existence). Với một phương trình thử, $\mathbb{E} X_1^2$ ổn định ở gần $2.88$ (@ex:wsol-scheme-law).
- Các nghiệm bị chặn của $\partial_t u = \mathcal{L} u$ cho $\mathbb{E}[f(X_t) \mid \mathcal{C}_s] = u_f(t - s, X_s)$ và tính duy nhất (@thm:wsol-uniqueness). Với $a$ liên tục, eliptic đều và $b$ là hàm Borel bị chặn, bài toán là đặt chỉnh (@thm:wsol-stroock-varadhan).
- Một bài toán đặt chỉnh cho một họ Markov mạnh: $\mathbb{P}_x(\tau < \infty, \, \theta_\tau X \in A \mid \mathcal{C}_\tau) = \mathbb{P}_{X_\tau}(A)$ trên $\{\tau < \infty\}$ (@thm:wsol-strong-markov).
- Phương trình Tanaka có nghiệm yếu và có tính duy nhất theo phân phối, nhưng $-X$ giải nó với cùng một $B$, nên không có tính duy nhất theo quỹ đạo (@prop:wsol-tanaka). Trên $20000$ quỹ đạo, $B_1$ có phương sai $1.0003$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C^d$ | không gian $C([0, \infty), \mathbb{R}^d)$ các quỹ đạo liên tục, với quá trình tọa độ $X$ | @sec:wsol-weak |
| $\mathbb{W}$ | độ đo Wiener, phân phối trên $C^m$ của một chuyển động Brown xuất phát từ $0$ | @sec:wsol-weak |
| $\mathcal{L}$ | toán tử sinh $\sum_i b_i \partial_i + \frac12 \sum_{i, j} a_{ij} \partial_{ij}$ | @sec:wsol-martingale-problem |
| $M^f$ | quá trình $f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds$ | @sec:wsol-martingale-problem |
| $\mathbb{P}_x$ | phân phối của quá trình khuếch tán xuất phát từ $x$ | @sec:wsol-martingale-problem |
| $\theta_\tau X$ | quỹ đạo $t \mapsto X_{\tau + t}$ sau một thời điểm dừng $\tau$ | @sec:wsol-strong-markov |
