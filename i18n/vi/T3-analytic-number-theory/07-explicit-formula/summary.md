---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/07-explicit-formula/summary.md
source_hash: "c1eedea1"
translator: agent
reviewed_by: ""
---

- Tích phân của $\frac{y^s}{s}$ trên một đoạn thẳng đứng gần $0$ khi $y < 1$ và gần $1$ khi $y > 1$ (@lem:anxf-perron-kernel). Vì thế công thức Perron cho một tổng các hệ số từ chuỗi Dirichlet, với một sai số (@thm:anxf-perron). Với một trọng số thuộc lớp $C^2$, tích phân hội tụ tuyệt đối (@prop:anxf-mellin-inversion).
- Số $N(T)$ bằng $\frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78 + S(T) + O(\frac1T)$ (@thm:anxf-riemann-von-mangoldt), và $S(T) = O(\log T)$ (@prop:anxf-s-bound). Với $L(s, \chi)$, xem @thm:anxf-count-l.
- Một khoảng có độ dài $1$ chứa $O(\log T)$ độ cao (@lem:anxf-unit-interval). Tại $s$, hàm $\frac{\zeta'}{\zeta}$ bằng tổng theo các không điểm ở gần $s$, với sai số $O(\log T)$ (@prop:anxf-local-sum), và ở các độ cao tốt, nó là $O(\log^2 T)$ (@lem:anxf-good-heights).
- Hàm $\psi_0(x)$ bằng $x$ trừ tổng của $\frac{x^\rho}{\rho}$ rồi trừ các số hạng nhỏ (@thm:anxf-explicit). Với một trọng số trơn, tổng hội tụ tuyệt đối (@thm:anxf-smooth).
- Một miền không chứa không điểm cho một số hạng sai số (@prop:anxf-region-to-error). Miền cổ điển cho $O(x e^{-c \sqrt{\log x}})$ với $\psi$, $\pi$ và $M$ (@thm:anxf-prime-number-error).
- Với một đặc trưng $\chi \neq \chi_0$, không có số hạng $x$, và các hằng số không phụ thuộc vào $q$ (@thm:anxf-explicit-l).
- Giả thuyết Riemann tương đương với $\psi(x) = x + O(\sqrt x \log^2 x)$ (@thm:anxf-rh-error). Hiệu $\psi(x) - x$ không bao giờ là $o(\sqrt x)$ (@thm:anxf-oscillation). Giả thuyết tổng quát cho một sai số với mọi cấp số cộng có $q \le x$ (@cor:anxf-grh-progressions).
- Độ biến thiên của acgumen cho số các không điểm, kèm theo một chứng minh (@alg:anxf-zero-count), và một danh sách các không điểm cho $\psi(x)$ (@alg:anxf-psi-from-zeros).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho = \beta_\rho + i\gamma_\rho$ | một không điểm không tầm thường | @sec:anxf-opening |
| $A_0(x)$, $\psi_0(x)$ | tổng với một nửa số hạng tại $x$ | @sec:anxf-perron |
| $\langle x \rangle$ | khoảng cách tới lũy thừa nguyên tố khác gần nhất | @sec:anxf-perron |
| $W(s)$ | biến đổi Mellin của trọng số $w$ | @sec:anxf-perron |
| $N(T)$, $N(T, \chi)$ | số các không điểm tới độ cao $T$; với một đặc trưng, tính ở cả hai phía | @sec:anxf-counting |
| $S(T)$ | hàm acgumen | @sec:anxf-counting |
| $M(x)$ | tổng của hàm Möbius | @sec:anxf-error |
