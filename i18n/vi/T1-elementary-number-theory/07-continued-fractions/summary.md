---
title: Tóm tắt
source: content/T1-elementary-number-theory/07-continued-fractions/summary.md
source_hash: "9c120630"
translator: agent
reviewed_by: ""
---

- Thuật toán Euclid với $a$ và $b$ cho khai triển $a/b = [a_0; a_1, \dots, a_n]$ (@alg:cfr-expand). Các số hữu tỉ chính là các số có khai triển hữu hạn, và mỗi số như vậy có đúng hai khai triển (@prop:cfr-rational-finite).
- Các phân số hội tụ $p_n/q_n$ tuân theo hệ thức truy hồi $p_n = a_n p_{n-1} + p_{n-2}$, $q_n = a_n q_{n-1} + q_{n-2}$ (@thm:cfr-recurrence). Đẳng thức $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$ (@prop:cfr-determinant) cho đẳng thức Bézout và các nghiệm của $ax - by = c$.
- Với $x$ vô tỉ, khai triển là vô hạn, các phân số hội tụ nằm luân phiên hai bên $x$ (@prop:cfr-alternating), và $1/(q_n(q_n + q_{n+1})) < |x - p_n/q_n| < 1/(q_n q_{n+1})$ (@thm:cfr-error).
- Các phân số hội tụ là các xấp xỉ tốt nhất của $x$ (@thm:cfr-best-approximation). Mọi phân số có $|x - p/q| < 1/(2q^2)$ đều là phân số hội tụ (@thm:cfr-legendre-criterion), và $\sqrt 5$ là hằng số tốt nhất trong $|x - p/q| < 1/(c q^2)$ (@prop:cfr-hurwitz). Phân số gần nhất có mẫu số bị chặn là một phân số hội tụ hoặc một phân số trung gian (@alg:cfr-best).
- Một khai triển tuần hoàn khi và chỉ khi $x$ là một số vô tỉ bậc hai (@prop:cfr-euler-periodic, @thm:cfr-lagrange-periodic), và tuần hoàn thuần túy khi và chỉ khi $x$ rút gọn (@prop:cfr-galois). Vậy $\sqrt d = [a_0; \overline{a_1, \dots, a_{k-1}, 2a_0}]$ với một xâu đối xứng trước $2a_0$, tính bằng các số nguyên theo @prop:cfr-sqrt-algorithm.
- Khai triển của $e$ có quy luật $1, 2k, 1$, khai triển của $\pi$ không có quy luật nào đã biết, và các thương riêng của hầu hết mọi số tuân theo luật Gauss-Kuzmin (@prop:cfr-gauss-kuzmin).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[a_0; a_1, \dots, a_n]$ | liên phân số $a_0 + 1/(a_1 + 1/(\dots + 1/a_n))$ | @sec:cfr-finite |
| $x_k$ | thương đầy đủ thứ $k$ của $x$, với $x = [a_0; a_1, \dots, a_{k-1}, x_k]$ | @sec:cfr-finite |
| $p_n/q_n$ | phân số hội tụ thứ $n$ của một liên phân số, ở dạng tối giản | @sec:cfr-convergents |
| $x'$ | số liên hợp $(P - \sqrt d)/Q$ của số vô tỉ bậc hai $x = (P + \sqrt d)/Q$ | @sec:cfr-periodic |
| $\overline{a_m, \dots, a_{m+k-1}}$ | chu kỳ của một liên phân số tuần hoàn | @sec:cfr-periodic |
