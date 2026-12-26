---
title: Tóm tắt
source: content/P6-stochastic-calculus/04-levy-bdg/summary.md
source_hash: "cc3a626d"
translator: agent
reviewed_by: ""
---

- Đặc trưng Lévy: các martingale địa phương liên tục $M^1, \dots, M^d$ xuất phát từ $0$ với $\langle M^i, M^j \rangle_t = \delta_{ij} t$ tạo thành một chuyển động Brown trong $\mathbb{R}^d$ (@thm:bdg-levy). Chứng minh dùng công thức Itô để chứng tỏ rằng $\exp(i u \cdot M_t + \lvert u \rvert^2 t/2)$ là một martingale, bị chặn trên mỗi đoạn $[0, T]$. Vậy $\int \operatorname{sgn}(B) \, dB$ là một chuyển động Brown (@ex:bdg-sgn-bm), và một mô phỏng $10000$ quỹ đạo cho $\mathbb{P}(Y_1 \le 1) = 0.8437$, so với $\Phi(1) = 0.8413$ (@ex:bdg-sgn-sample).
- Mỗi martingale địa phương liên tục là một chuyển động Brown đã đổi thời gian: nếu $\langle M \rangle_\infty = \infty$, thì $M_t = W_{\langle M \rangle_t}$ với chuyển động Brown $W_s = M_{\tau_s}$ (@thm:bdg-dds). Quỹ đạo của $M$ không đổi ở đúng những nơi mà móc không đổi (@lem:bdg-constancy). $M$ hội tụ ở nơi $\langle M \rangle_\infty < \infty$, và dao động giữa $-\infty$ và $\infty$ ở những nơi khác (@cor:bdg-dds-convergence).
- Một ánh xạ giải tích biến chuyển động Brown phức thành chuyển động Brown phức với đồng hồ $\int \lvert f'(Z_s) \rvert^2 \, ds$ (@thm:bdg-conformal). Khi xuất phát từ $i$, điểm thoát khỏi nửa mặt phẳng trên có phân phối Cauchy (@prop:bdg-cauchy-exit), và nó rơi vào $[-1, 1]$ với xác suất $\frac12$; $100000$ bước đi trên các mặt cầu cho $0.4990$ (@ex:bdg-cauchy-half).
- Các bất đẳng thức λ tốt so sánh các đuôi của $M^*_\infty$ và $\langle M \rangle_\infty^{1/2}$ (@lem:bdg-good-lambda). Chúng cho bất đẳng thức Burkholder-Davis-Gundy $c_p \, \mathbb{E} \langle M \rangle_\tau^{p/2} \le \mathbb{E} (M^*_\tau)^p \le C_p \, \mathbb{E} \langle M \rangle_\tau^{p/2}$ với mọi $p > 0$ (@thm:bdg-bdg). Với $p \ge 2$, công thức Itô cho bất đẳng thức chặn trên với hằng số $K_p^{p/2}$ (@eq:bdg-ito-bound).
- Nếu $\mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$, thì $M$ là một martingale khả tích đều (@cor:bdg-martingale-criterion). Vậy thời điểm $T$ chạm $1$ có $\mathbb{E} T^{1/2} = \infty$ (@ex:bdg-hitting-sqrt).
- Với chuyển động Brown trên $[0, 1]$, $\mathbb{E} \sup B = \sqrt{2/\pi} = 0.7979$ và $\mathbb{E} \sup \lvert B \rvert = \sqrt{\pi/2} = 1.2533$ (@eq:bdg-sup-mean, @prop:bdg-sup-abs). Giá trị thứ hai có được từ thời điểm $\tau$ thoát khỏi $(-1, 1)$, vì $B^*_1$ có cùng phân phối với $\tau^{-1/2}$ và $\mathbb{E} e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$. Các cực đại của cầu Brown trên $100$ bước của lưới cho $0.7967$ và $1.2535$ (@ex:bdg-sup-values), và $20000$ thời điểm thoát mô phỏng cho $\mathbb{E} \tau = 0.9950$ (@ex:bdg-exit-time).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau_s$ | nghịch đảo $\inf\{t : \langle M \rangle_t > s\}$ của móc của một martingale địa phương liên tục $M$ | @sec:bdg-dds |
| $W_s$ | chuyển động Brown $M_{\tau_s}$ của phép đổi thời gian | @sec:bdg-dds |
| $Z_t$ | một chuyển động Brown phức $B^1_t + i B^2_t$ | @sec:bdg-conformal |
| $M^*_t$ | cực đại tích lũy $\sup_{s \le t} \lvert M_s \rvert$ của một martingale địa phương liên tục $M$ | @sec:bdg-inequalities |
| $c_p$ | hằng số dưới của bất đẳng thức Burkholder-Davis-Gundy, đi cùng hằng số trên $C_p$ | @sec:bdg-inequalities |
| $B^*_1$ | cực đại $\sup_{s \le 1} \lvert B_s \rvert$ của một chuyển động Brown $B$ trên $[0, 1]$ | @sec:bdg-consequences |
