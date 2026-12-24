---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/01-dirichlet-series/summary.md
source_hash: "d0c86db2"
translator: agent
reviewed_by: ""
---

- Phép lấy tổng từng phần đổi một tổng $\sum a_n f(n)$ thành một tích phân với $A(x) = \sum_{n \le x} a_n$ (@thm:ands-partial-summation).
- Một chuỗi Dirichlet hội tụ trong một nửa mặt phẳng $\sigma > \sigma_c$, và hội tụ đều trong mỗi góc có đỉnh tại một điểm hội tụ (@thm:ands-convergence). Nó hội tụ tuyệt đối với $\sigma > \sigma_a$, và $\sigma_c \le \sigma_a \le \sigma_c + 1$ (@prop:ands-abscissas).
- Với $\sigma > \max(0, \sigma_c)$, hàm là $s \int_1^\infty A(x) x^{-s-1}\, dx$ (@prop:ands-integral-formula).
- Một hàm có nhiều nhất một chuỗi Dirichlet (@thm:ands-uniqueness). Tích của các hàm ứng với tích chập (@thm:ands-product), và một hàm nhân tính có một tích Euler (@thm:ands-euler-product).
- Chuỗi của $\mu$ là $\frac{1}{\zeta(s)}$, và chuỗi của $\Lambda$ là $-\frac{\zeta'(s)}{\zeta(s)}$ (@prop:ands-first-series).
- Với các hệ số $\ge 0$, có một điểm kỳ dị tại điểm thực $\sigma_c$ (@thm:ands-landau), và điều tương tự đúng với các tích phân (@cor:ands-landau-integral).
- Nếu $f = \mathbf{1} * g$ và $\sum \frac{\lvert g(n) \rvert}{n}$ hội tụ, thì $f$ có giá trị trung bình $\sum \frac{g(n)}{n}$ (@thm:ands-mean-value).
- Phương pháp hyperbol (@lem:ands-hyperbola) cho $D(x) = x \log x + (2\gamma - 1)x + O(\sqrt x)$ (@thm:ands-divisor).
- Theo Mertens, $\sum_{p \le x} \frac1p = \log \log x + B + O(\frac{1}{\log x})$, và $\prod_{p \le x} (1 - \frac1p) \sim \frac{e^{-\gamma}}{\log x}$ (@thm:ands-mertens).
- Giới hạn dưới của $\frac{\varphi(n) \log \log n}{n}$ là $e^{-\gamma}$ (@prop:ands-phi-minimal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \sim g$ | $f$ tiệm cận với $g$, thương $f(x)/g(x)$ tiến tới 1 khi $x$ tiến ra vô hạn | @sec:ands-partial-summation |
| $\sigma_c$ | hoành độ hội tụ của một chuỗi Dirichlet | @sec:ands-convergence |
| $\sigma_a$ | hoành độ hội tụ tuyệt đối của một chuỗi Dirichlet | @sec:ands-convergence |
| $B$ | hằng số Mertens, giới hạn của hiệu giữa tổng của $1/p$ theo $p$ không vượt quá $x$ và $\log \log x$ | @sec:ands-mertens |
| $M(x)$ | tổng của hàm Möbius $\mu(n)$ theo $n$ không vượt quá $x$ | @sec:ands-computing |
