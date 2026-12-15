---
title: Tóm tắt
source: content/N1-calculus/04-series/summary.md
source_hash: "5f53a926"
translator: agent
reviewed_by: ""
---

- Một chuỗi $\sum a_n$ hội tụ khi các tổng riêng $s_n = a_1 + \dots + a_n$ của nó hội tụ; giới hạn đó là tổng của chuỗi (@def:series-converges). Các số hạng đầu làm thay đổi tổng nhưng không làm thay đổi tính hội tụ (@prop:ser-tail).
- Chuỗi hình học $\sum r^n$ hội tụ về $1/(1 - r)$ khi $|r| < 1$ và phân kỳ khi $|r| \ge 1$ (@prop:ser-geometric). Chuỗi rút gọn là loại chuỗi còn lại mà ta tính được tổng bằng tay.
- Nếu $\sum a_n$ hội tụ thì $a_n \to 0$ (@prop:ser-terms-to-zero). Mệnh đề đảo sai: chuỗi điều hòa $\sum 1/n$ phân kỳ, với $s_{2^k} \ge 1 + k/2$ (@prop:harmonic-diverges).
- Một chuỗi với $a_n \ge 0$ hội tụ khi và chỉ khi các tổng riêng của nó bị chặn. Tiêu chuẩn so sánh (@thm:comparison-test), tiêu chuẩn so sánh dạng giới hạn và tiêu chuẩn cô đặc xét được nhiều chuỗi như vậy.
- Chuỗi $p$ $\sum 1/n^p$ hội tụ khi và chỉ khi $p > 1$ (@prop:p-series).
- Tiêu chuẩn tỉ số (@thm:ratio-test) và tiêu chuẩn căn: giới hạn $q < 1$ cho sự hội tụ, $q > 1$ cho sự phân kỳ, còn $q = 1$ không cho câu trả lời. Phần đuôi sau $n$ nhiều nhất bằng $a_{n+1}/(1 - q)$, và điều này cho một quy tắc dừng cho chương trình (@alg:series-sum).
- Một chuỗi đan dấu có các số hạng giảm về 0 thì hội tụ, và tổng của nó cách $s_n$ không quá $a_{n+1}$ (@thm:alternating-series-test).
- Hội tụ tuyệt đối kéo theo hội tụ (@prop:absolute-implies-convergent). Một chuỗi hội tụ nhưng không hội tụ tuyệt đối là chuỗi bán hội tụ.
- Mọi chuỗi sắp xếp lại của một chuỗi hội tụ tuyệt đối đều có cùng tổng. Một chuỗi bán hội tụ có thể được sắp xếp lại để có tổng bất kỳ (@thm:riemann-rearrangement).
- Tích Cauchy $c_n = \sum_{k=0}^n a_k b_{n-k}$ của hai chuỗi hội tụ tuyệt đối hội tụ về tích các tổng của chúng (@thm:cauchy-product).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sum_{n=1}^{\infty} a_n$ | chuỗi với các số hạng $a_n$, hoặc tổng của nó | @sec:series-partial-sums |
| $\sum_{n=1}^{\infty} a_n = \infty$ | các tổng riêng dần tới $\infty$ | @sec:series-partial-sums |
| $\sum_{n=1}^{\infty} a_{\sigma(n)}$ | chuỗi sắp xếp lại của $\sum a_n$ theo song ánh $\sigma$ | @sec:series-absolute |
