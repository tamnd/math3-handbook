---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/summary.md
source_hash: "23dda2cd"
translator: agent
reviewed_by: ""
---

- Tính đến tháng 12 năm 2026, giả thuyết Riemann chưa có chứng minh hay phản chứng nào đã được bình duyệt. Nó tương đương với $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ (@thm:anrh-mobius) và với các số hạng sai số mạnh cho $\psi(x)$, $\pi(x)$ và $\log \operatorname{lcm}(1, \dots, n)$ (@cor:anrh-equivalents).
- Có vô hạn không điểm nằm trên đường tới hạn (@thm:anrh-hardy). Với $T$ lớn, hơn $\frac{5}{12}$ số không điểm tới $T$ nằm trên đường này.
- Bổ đề Littlewood đếm các không điểm kèm theo khoảng cách từ chúng tới một đường thẳng (@lem:anrh-littlewood). Nó cho $N(\sigma, T) = O(T^{4\sigma(1 - \sigma)} \log^6 T)$ (@thm:anrh-density).
- Một ước lượng mật độ và một miền không chứa không điểm cùng cho ta các số nguyên tố trong $(x, x + x^\theta]$ với $\theta < 1$ (@thm:anrh-hoheisel). Số mũ tốt nhất cho công thức tiệm cận là $\theta > \frac{17}{30}$, và giả thuyết Riemann cho $\theta > \frac12$.
- Giả thuyết Riemann kéo theo giả thuyết Lindelöf (@thm:anrh-lindelof).
- Tích phân của $S(t)$ tăng không nhanh hơn cỡ $\log T$ (@thm:anrh-turing). Vì thế các dấu của $Z(t)$ chứng minh được rằng một danh sách các không điểm là đầy đủ (@alg:anrh-turing). Mọi không điểm tới độ cao $3 \cdot 10^{12}$ đều nằm trên đường tới hạn.
- Dưới giả thuyết tổng quát, phi thặng dư bậc hai nhỏ nhất modulo $p$ là $O(\log^2 p)$ (@cor:anrh-nonresidue).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z(t)$ | hàm thực $e^{i\vartheta(t)} \zeta(\frac12 + it)$ | @sec:anrh-hardy |
| $N(\sigma, T)$ | số các không điểm với $\beta_\rho \ge \sigma$ và $0 < \gamma_\rho \le T$ | @sec:anrh-density |
| $\mu_\zeta(\sigma)$ | số mũ tăng trưởng của $\zeta(\sigma + it)$ | @sec:anrh-lindelof |
| $g_n$ | điểm Gram với $\vartheta(g_n) = \pi n$ | @sec:anrh-turing |
| $F(\alpha, T)$ | hàm tương quan cặp của Montgomery cho các không điểm tới $T$ | @sec:anrh-consequences |
| $\delta_n$ | khoảng cách chuẩn hóa giữa hai không điểm liền nhau | @sec:anrh-computing |
