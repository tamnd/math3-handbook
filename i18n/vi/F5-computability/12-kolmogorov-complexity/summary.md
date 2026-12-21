---
title: "Tóm tắt"
source: content/F5-computability/12-kolmogorov-complexity/summary.md
source_hash: "f6669acd"
translator: agent
reviewed_by: ""
---

- $C(x)$ là độ dài của một chương trình ngắn nhất của $U$ cho $x$. Định lý bất biến làm cho nó không phụ thuộc vào $U$, sai khác một hằng số (@def:kolm-complexity, @thm:kolm-invariance, @prop:kolm-upper).
- Có $2^n - 1$ chương trình ngắn hơn $n$, nên các xâu không nén được tồn tại và hầu hết các xâu đều gần như không nén được (@def:kolm-incompressible, @thm:kolm-incompressible, @alg:kolm-count).
- Nghịch lý Berry cho thấy mọi chặn dưới tính được của $C$ đều bị chặn. $C$ tính được từ trên (@thm:kolm-uncomputable, @prop:kolm-from-above).
- Một lý thuyết c.e. nhất quán $T \supseteq \mathsf{Q}$ chỉ chứng minh được $C(x) > L$ với $L < L_T$ (@thm:kolm-chaitin).
- Các máy không tiền tố thỏa mãn bất đẳng thức Kraft. $n$ bit đầu tiên của $\Omega$ quyết định bài toán dừng cho các chương trình độ dài không quá $n$ (@def:kolm-prefix-free, @prop:kolm-kraft, @def:kolm-omega, @thm:kolm-omega-halting).
- Các xâu không nén được chứng minh rằng có vô hạn số nguyên tố và rằng một băng cần cỡ $n^2$ bước cho các xâu đối xứng (@prop:kolm-primes, @thm:kolm-palindromes).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{str}(n)$, $\mathrm{num}(x)$ | xâu số $n$, số thứ tự của xâu $x$ | @sec:kolm-descriptions |
| $\hat{s}$ | mã $1^{\lvert s \rvert} 0 s$ | @sec:kolm-descriptions |
| $C_M(x)$, $C(x)$ | độ phức tạp đối với $M$ và đối với $U$ | @sec:kolm-descriptions |
| $C_s(x)$ | xấp xỉ của $C(x)$ ở giai đoạn $s$ | @sec:kolm-uncomputable |
| $L_T$ | chặn trong định lý Chaitin cho $T$ | @sec:kolm-chaitin |
| $K_M(x)$, $K(x)$ | độ phức tạp không tiền tố | @sec:kolm-prefix |
| $\Omega_M$, $\Omega$ | xác suất dừng | @sec:kolm-prefix |
