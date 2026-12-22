---
title: "Tóm tắt"
source: content/D5-coding-theory/10-macwilliams/summary.md
source_hash: "705c6267"
translator: agent
reviewed_by: ""
---

- Đa thức trọng số $W_C(x, y) = \sum_i A_i x^{n-i} y^i$ ghi lại số từ mã có mỗi trọng số. Một mã tuyến tính nhị phân bỏ sót một lỗi với xác suất $W_C(1 - p, p) - (1 - p)^n$.
- Tổng của $\chi(u \cdot v)$ trên một mã tuyến tính bằng $|C|$ khi $v \in C^{\perp}$ và bằng 0 trong trường hợp ngược lại.
- Đồng nhất thức MacWilliams: $W_{C^{\perp}}(x, y) = |C|^{-1} W_C(x + (q - 1)y, x - y)$. Viết theo các hệ số, $A'_k = |C|^{-1} \sum_i A_i K_k(i)$ với các đa thức Krawtchouk.
- Các trọng số của một mã MDS chỉ phụ thuộc vào $n$, $k$ và $q$. Với mọi mã tuyến tính, $r$ mômen lũy thừa đầu tiên chỉ phụ thuộc vào $|C|$ và $A'_1, \dots, A'_r$.
- Một mã nhị phân tự đối ngẫu có các trọng số chia hết cho 4 thì thỏa $8 \mid n$ và $d \le 4\lfloor n/24 \rfloor + 4$.
- Cận quy hoạch tuyến tính: nếu $\beta = 1 + \sum_{k \ge 1} \beta_k K_k$ với $\beta_k \ge 0$ và $\beta(i) \le 0$ khi $d \le i \le n$ thì $A_q(n, d) \le \beta(0)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_i$, $A'_i$ | số từ có trọng số $i$ trong $C$ và trong $C^{\perp}$ | @sec:macw-opening |
| $W_C(x, y)$ | đa thức trọng số của $C$ | @sec:macw-opening |
| $P_{\mathrm{ud}}(C, p)$ | xác suất của một lỗi không bị phát hiện | @sec:macw-opening |
| $\chi_a$ | đặc trưng cộng tính $x \mapsto \omega^{\operatorname{Tr}(ax)}$ của $\mathbb{F}_q$ | @sec:macw-characters |
| $K_k(X)$ | đa thức Krawtchouk bậc $k$ | @sec:macw-krawtchouk |
| $L_t$ | tổng $K_0 + \dots + K_t$ | @sec:macw-krawtchouk |
| $\varphi$, $\xi$ | hai đa thức trong định lý Gleason | @sec:macw-gleason |
