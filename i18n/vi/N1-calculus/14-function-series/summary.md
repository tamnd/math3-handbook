---
title: Tóm tắt
source: content/N1-calculus/14-function-series/summary.md
source_hash: "446f839b"
translator: agent
reviewed_by: ""
---

- $f_n \to f$ theo từng điểm trên $D$ khi $f_n(x) \to f(x)$ tại mỗi $x \in D$ (@def:pointwise-convergence). Giới hạn điểm giữ được tổng, tích và bất đẳng thức (@prop:fs-pointwise-keeps), nhưng không giữ được tính liên tục ($x^n$), tích phân (các hàm lều $g_n$) hay đạo hàm ($x^n/n$).
- $f_n \to f$ đều trên $D$ khi một $N$ dùng được cho mọi $x \in D$ (@def:uniform-convergence), tức là khi $\lVert f_n - f \rVert_D \to 0$ với chuẩn đều $\lVert g \rVert_D = \sup_D |g|$ (@def:uniform-norm, @prop:fs-uniform-norm). Để bác bỏ điều này, hãy tìm các điểm $x_n$ với $|f_n(x_n) - f(x_n)| \ge \varepsilon$.
- Tiêu chuẩn Cauchy: $(f_n)$ hội tụ đều khi và chỉ khi $|f_n(x) - f_m(x)| < \varepsilon$ với mọi $m, n \ge N$ và mọi $x$ (@prop:uniform-cauchy).
- Giới hạn đều của các hàm liên tục là hàm liên tục (@thm:uniform-limit-continuous). Định lý Dini: một dãy đơn điệu các hàm liên tục có giới hạn điểm liên tục trên $[a, b]$ thì hội tụ đều (@prop:fs-dini).
- Tích phân: $\big|\int_a^b f_n - \int_a^b f\big| \le (b - a)\lVert f_n - f \rVert$ với $f_n$ liên tục (@thm:uniform-limit-integral). Đạo hàm: nếu $f_n' \to g$ đều và $(f_n(c))$ hội tụ, thì $f_n \to f$ đều với $f' = g$ (@thm:uniform-limit-derivative). Riêng sự hội tụ đều của $f_n$ không nói gì về $f_n'$.
- Tiêu chuẩn M: $|u_k| \le M_k$ trên $D$ với $\sum M_k$ hội tụ thì $\sum u_k$ hội tụ đều, với sai số của $s_n$ không vượt quá $\sum_{k > n} M_k$ (@thm:weierstrass-m-test). Khi đó có thể lấy tích phân từng số hạng của tổng, và với một cận cho $u_k'$, có thể lấy đạo hàm từng số hạng (@cor:fs-termwise).
- Hàm Takagi $T(x) = \sum s(2^k x)/2^k$ liên tục và không có đạo hàm tại bất kỳ điểm nào (@thm:fs-takagi-nowhere): hệ số góc của nó trên các khoảng nhị phân thay đổi một số nguyên lẻ ở mỗi bước.
- Đa thức Bernstein $B_n f$ (@def:bernstein-polynomial) hội tụ đều về mỗi hàm liên tục $f$ trên $[0, 1]$, nhờ ba tổng của @lem:fs-bernstein-moments. Do đó mỗi hàm liên tục trên $[a, b]$ là giới hạn đều của các đa thức (@thm:weierstrass-approximation). Thuật toán de Casteljau tính $B_n f(x)$ bằng các phép lấy trung bình có trọng số lặp lại (@alg:bernstein).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert g \rVert_D$ | chuẩn đều $\sup_{x \in D} \lvert g(x) \rvert$ của một hàm bị chặn $g$ | @sec:fs-uniform |
| $B_n f$ | đa thức Bernstein bậc $n$ của $f$ | @sec:fs-approximation |
| $b_{n,k}$ | đa thức cơ sở Bernstein $\binom nk x^k (1 - x)^{n-k}$ | @sec:fs-approximation |
