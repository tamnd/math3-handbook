---
title: Tóm tắt
source: content/P6-stochastic-calculus/08-martingale-representation/summary.md
source_hash: "a878d292"
translator: agent
reviewed_by: ""
---

- Lập phương của $B_1$ là một tích phân: $B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s$, vì $B_t^3 + 3 (1 - t) B_t$ là một martingale (@eq:mrep-cube). Trên một quỹ đạo với hạt giống $2028$, $B_1^3 = 1.5002$ và các tổng trái kết thúc tại $1.5335$ (@ex:mrep-cube).
- Với bộ lọc Brown (@def:mrep-brownian-filtration), mọi $F \in L^2(\mathcal{F}_T)$ bằng $\mathbb{E} F + \int_0^T H \, dB$ với một $H \in L^2(B^T)$ duy nhất (@thm:mrep-ito). Chứng minh cho thấy bao tuyến tính của các hàm mũ của quỹ đạo là trù mật (@lem:mrep-dense). Với $F = e^{B_1}$, hàm dưới dấu tích phân là $e^{B_s + (1 - s)/2}$ (@ex:mrep-exp).
- Mọi martingale và mọi martingale địa phương liên tục của bộ lọc Brown đều liên tục và bằng $M_0 + \int H \, dB$ (@thm:mrep-martingale). Hàm dưới dấu tích phân của $\mathbf{1}_{\{B_1 > 0\}}$ là $\varphi(B_s/\sqrt{1 - s})/\sqrt{1 - s}$ (@ex:mrep-digital).
- Các tích phân bội $I_n(f)$ của các hàm đối xứng $f \in L^2([0, T]^n)$ thỏa mãn $\mathbb{E} I_n(f) I_m(g) = \delta_{nm} \, n! \langle f, g \rangle$ (@def:mrep-multiple-integral). Các tích cho các đa thức Hermite, $I_n(\mathbf{1}_{[0, 1]^n}) = \mathrm{He}_n(B_1)$ (@prop:mrep-hermite), và $\mathrm{He}_3(B_1) = 3 \int_0^1 (B_s^2 - s) \, dB_s$ (@ex:mrep-hermite-three).
- $L^2(\mathcal{F}_T)$ là tổng trực giao của các hỗn loạn Wiener, với $\mathbb{E} F^2 = \sum_n n! \lVert f_n \rVert^2$ (@thm:mrep-chaos). Với $e^{B_1 - 1/2} = \sum_n \mathrm{He}_n(B_1)/n!$, hỗn loạn Wiener bậc $n$ có mômen bậc hai $1/n!$, và việc cắt sau bậc $4$ để lại sai số $0.099742$ trong $L^2$ (@ex:mrep-exp-chaos).
- Với một biến trụ $F = f(B_{t_1}, \dots, B_{t_n})$, đạo hàm Malliavin là $D_t F = \sum_i \partial_i f \, \mathbf{1}_{[0, t_i]}(t)$ (@def:mrep-malliavin), và $F = \mathbb{E} F + \int_0^T \mathbb{E}[D_t F \mid \mathcal{F}_t] \, dB_t$ (@thm:mrep-clark-ocone). Với $F = B_1^3$, trung bình có điều kiện mô phỏng tại $(t, b) = (0.5, 0.3)$ là $1.7587$, so với $1.77$ (@ex:mrep-cube-clark-ocone).
- Mọi thời điểm dừng của bộ lọc Brown là khả đoán (@prop:mrep-predictable). Một đồng xu được tiết lộ tại thời điểm $1$ cho một martingale $\xi \mathbf{1}_{\{t \ge 1\}}$ của một bộ lọc lớn hơn mà không phải là một tích phân theo $B$ (@ex:mrep-larger).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{F}^0_t$ | bộ lọc tự nhiên $\sigma(B_s : s \le t)$ của $B$ | @sec:mrep-ito-representation |
| $L^2(\mathcal{F}_T)$ | không gian các biến bình phương khả tích và $\mathcal{F}_T$-đo được, tức là các phiếm hàm của quỹ đạo cho đến thời điểm $T$ | @sec:mrep-ito-representation |
| $I_n(f)$ | tích phân Wiener-Itô bội bậc $n$ của một hàm đối xứng $f$ | @sec:mrep-chaos |
| $f^{\otimes n}$ | hàm $f(s_1) \cdots f(s_n)$ trên $[0, T]^n$ | @sec:mrep-chaos |
| $\mathcal{H}_n$ | hỗn loạn Wiener bậc $n$, không gian các tích phân bội $I_n(f)$ | @sec:mrep-chaos |
| $\mathrm{He}_n$ | đa thức Hermite của xác suất bậc $n$ | @sec:mrep-chaos |
| $D_t F$ | đạo hàm Malliavin tại thời điểm $t$ của một phiếm hàm $F$ của quỹ đạo Brown | @sec:mrep-clark-ocone |
