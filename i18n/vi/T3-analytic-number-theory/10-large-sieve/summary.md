---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/10-large-sieve/summary.md
source_hash: "db3ead6c"
translator: agent
reviewed_by: ""
---

- Bất đẳng thức sàng lớn chặn $\sum_r |S(\alpha_r)|^2$ bởi $(N + \frac1\delta) \sum |a_n|^2$ cho các điểm với khoảng cách $\delta$ (@thm:anls-additive). Với mọi phân số có mẫu số không vượt quá $Q$, hằng số là $N + Q^2$ (@cor:anls-farey).
- Một cận cho một ma trận cũng là một cận cho ma trận chuyển vị của nó (@lem:anls-duality). Chứng minh dùng điều này và bất đẳng thức Hilbert tổng quát (@thm:anls-hilbert).
- Một tập bỏ trống $\nu(p)$ lớp modulo $p$ có các tổng lớn tại các phân số. Điều này cho cái sàng (@thm:anls-sieve), thừa số 2 cho các số nguyên tố trong một khoảng hoặc một lớp (@thm:anls-brun-titchmarsh) và cỡ của Brun cho các số nguyên tố sinh đôi (@cor:anls-twin).
- Các tổng Gauss chuyển bất đẳng thức sang các đặc trưng nguyên thủy (@thm:anls-multiplicative). Một giá trị lớn nhất theo $mn \le u$ tốn một lôgarit (@thm:anls-bilinear).
- Tích phân của $\big|\sum a_n n^{-it}\big|^2$ trên một khoảng có độ dài $T$ là $\sum |a_n|^2 (T + O(n))$ (@thm:anls-mean-value). Vậy $\int_0^T |\zeta(\frac12 + it)|^2 \, dt = T \log T + O(T)$ (@thm:anls-zeta-mean-square).
- Trong các số nguyên tố không vượt quá $N$, chỉ một số lượng bị chặn không có phi thặng dư bậc hai nào từ 1 đến $N^\varepsilon$ (@thm:anls-linnik).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S(\alpha)$ | $\sum a_n e(n\alpha)$ trên $M < n \le M + N$ | @sec:anls-opening |
| $\Delta$ | một hằng số trong bất đẳng thức sàng lớn | @sec:anls-opening |
| $\delta$ | khoảng cách nhỏ nhất của các điểm trên đường tròn | @sec:anls-points |
| $\nu(p)$ | số các lớp modulo $p$ mà một tập bỏ trống | @sec:anls-sieve |
| $h(q)$, $L$ | tích của $\frac{\nu(p)}{p - \nu(p)}$ trên $p \mid q$, và tổng của nó trên các $q \le Q$ không có ước chính phương | @sec:anls-sieve |
| $\pi(x; q, a)$ | số các số nguyên tố $p \le x$ với $p \equiv a \pmod q$ | @sec:anls-sieve |
| $n_p$ | phi thặng dư bậc hai nhỏ nhất modulo $p$ | @sec:anls-nonresidues |
