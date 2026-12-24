---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/12-generic-chaining/summary.md
source_hash: "fffaf74c"
translator: agent
reviewed_by: ""
---

- Số $\gamma_2(T, d)$ là giá trị nhỏ nhất của cận trên đúng theo $t$ của $\sum_n 2^{n/2} d(t, T_n)$ với các tập tăng dần có $\lvert T_0 \rvert = 1$ và $\lvert T_n \rvert \le 2^{2^n}$ (@def:gnc-gamma).
- Một quá trình quy tâm có gia số dưới Gauss thỏa mãn $\mathbb{E} \sup_t X_t \le 3.5 K \gamma_2(T, d)$ (@thm:gnc-upper). Ngoại trừ một biến cố có xác suất không vượt quá $2e^{-u^2}$, mọi hiệu không vượt quá $9K(\gamma_2(T, d) + u \Delta(T))$ (@cor:gnc-tail).
- Số $\gamma_2(T, d)$ không vượt quá $9$ lần tích phân entropy (@prop:gnc-dudley). Với các điểm $e_k/\sqrt{1 + \log k}$, số này bị chặn còn tích phân thì không (@ex:gnc-first-points).
- Xét $N$ tập nằm trong các hình cầu bán kính $a/r$ có các tâm cách nhau ít nhất $a$. Các tập này cộng thêm $ca\sqrt{\log N}$ vào giá trị nhỏ nhất của các cận trên đúng trên từng tập (@prop:gnc-growth). Từ điều kiện này, phép cắt tham lam cho một dãy phân hoạch chấp nhận được (@thm:gnc-partition).
- Với một quá trình Gauss quy tâm, $\mathbb{E} \sup_t X_t$ và $\gamma_2(T, d)$ bằng nhau, sai khác các hằng số tuyệt đối (@thm:gnc-majorizing).
- Giả sử các gia số của một quá trình quy tâm có chuẩn $\psi_2$ không vượt quá $K$ lần chuẩn $L^2$ của các gia số của một quá trình Gauss. Khi đó kỳ vọng của cận trên đúng của quá trình này không vượt quá $CK$ lần kỳ vọng tương ứng của quá trình Gauss (@thm:gnc-comparison).
- Với các hàng độc lập, đẳng hướng có $\lVert \langle A_i, x \rangle \rVert_{\psi_2} \le K \lvert x \rvert$, kỳ vọng của $\sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \lvert x \rvert \big\rvert$ không vượt quá $CK^2 \, \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert$ (@thm:gnc-deviation). Từ đó suy ra cận cho ma trận hiệp phương sai mẫu với hạng hữu hiệu (@thm:gnc-effective-rank).
- Một ellipsoid có $\gamma_2$ cỡ căn bậc hai của tổng các bình phương của các bán trục (@prop:gnc-ellipsoid).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_n$ | tập của mức $n$ trong một dãy chấp nhận được | @sec:gnc-gamma |
| $\gamma_2(T, d)$ | phiếm hàm $\gamma_2$ | @sec:gnc-gamma |
| $\Delta(A)$ | đường kính của tập $A$ | @sec:gnc-gamma |
| $A_n(t)$ | phần của phân hoạch $\mathcal{A}_n$ chứa $t$ | @sec:gnc-gamma |
| $F(H)$ | kỳ vọng của cận trên đúng trên $H$, hoặc một phiếm hàm thỏa mãn điều kiện tăng trưởng | @sec:gnc-growth |
| $w(T)$, $r(T)$ | độ rộng Gauss và độ dài lớn nhất trong $T$ | @sec:gnc-comparison |
| $R_x$ | độ lệch $\lvert Ax \rvert - \sqrt m \lvert x \rvert$ | @sec:gnc-deviation |
| $r(\Sigma)$ | hạng hữu hiệu, $\operatorname{tr} \Sigma / \lVert \Sigma \rVert$ | @sec:gnc-deviation |
| $b(T)$ | kỳ vọng của cận trên đúng của quá trình Bernoulli trên $T$ | @sec:gnc-measures |
