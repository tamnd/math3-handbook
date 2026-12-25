---
title: "Tóm tắt"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/summary.md
source_hash: "e7780ae6"
translator: agent
reviewed_by: ""
---

- Phép biến đổi theo $x$ biến một phương trình với hệ số hằng thành một phương trình vi phân thường theo $t$ cho mỗi tần số. Thử với một nghiệm đi ngược thời gian chứng minh tính duy nhất (@lem:fpde-product).
- $K_t * f$ là nghiệm của phương trình truyền nhiệt với mỗi $f \in \mathcal{S}'(\mathbb{R}^n)$, và nó dần đến $f$ theo nghĩa phù hợp với $f$, nhưng không theo chuẩn của $L^\infty$ (@thm:fpde-heat). Nó trơn với $t > 0$ (@cor:fpde-heat-smoothing), và nó là duy nhất trong các nghiệm có độ tăng đa thức (@prop:fpde-heat-uniqueness).
- Phương trình sóng có các thừa số $\cos(2\pi t|\xi|)$ và $\frac{\sin(2\pi t|\xi|)}{2\pi|\xi|}$ (@thm:fpde-wave). Với $n = 1$ đây là công thức d’Alembert (@prop:fpde-dalembert). Năng lượng không đổi (@prop:fpde-wave-energy).
- $P_y * f$ là hàm điều hòa bị chặn duy nhất trên nửa mặt phẳng với các giá trị biên $f$ bị chặn và liên tục (@thm:fpde-half-plane). Hàm liên hợp của nó có các giá trị biên $Hf$ (@prop:fpde-conjugate).
- Một nhân tử Fourier tăng ôn hòa tác động trên $\mathcal{S}'$, và một nhân tử bị chặn tác động trên $L^2$ (@def:fpde-multiplier). Với $u - \Delta u = f$ nghiệm có nhiều hơn $f$ hai đạo hàm (@thm:fpde-elliptic).
- Phương trình Schrödinger tự do giữ nguyên mọi chuẩn $H^s$ (@thm:fpde-schrodinger), trong khi $|u| \le (4\pi|t|)^{-n/2} \lVert f \rVert_1$ (@prop:fpde-dispersion).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K_t$ | nhân nhiệt trên cả không gian | @sec:fpde-heat |
| $C_t$ | thừa số của vị trí trong phương trình sóng | @sec:fpde-wave |
| $S_t$ | thừa số của vận tốc trong phương trình sóng | @sec:fpde-wave |
| $E(t)$ | năng lượng của một sóng tại thời điểm $t$ | @sec:fpde-wave |
| $P_y$ | nhân Poisson cho nửa mặt phẳng | @sec:fpde-half-plane |
| $\tilde P_y$ | nhân liên hợp cho nửa mặt phẳng | @sec:fpde-half-plane |
| $T_m$ | toán tử với nhân tử $m$ | @sec:fpde-multipliers |
| $h_t$ | nhân tử của phương trình Schrödinger tự do | @sec:fpde-schrodinger |
| $g_z$ | nhân nhiệt tại một thời gian phức $z$ | @sec:fpde-schrodinger |
