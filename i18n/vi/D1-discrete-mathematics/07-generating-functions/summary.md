---
title: Tóm tắt
source: content/D1-discrete-mathematics/07-generating-functions/summary.md
source_hash: "6403a50b"
translator: agent
reviewed_by: ""
---

- Một chuỗi lũy thừa hình thức $A(x) = \sum a_n x^n$ là một dãy với các quy tắc của đa thức cho tổng và tích (@def:formal-power-series). Tích là tích chập $c_n = \sum_k a_k b_{n-k}$ (@prop:convolution-product). Hàm sinh thường của một dãy là chuỗi của nó (@def:ordinary-generating-function), và $[x^n] A(x)$ là hệ số của $x^n$ trong nó.
- Một chuỗi có nghịch đảo khi và chỉ khi hệ số tự do của nó khác 0 (@prop:gf-inverse). Chuỗi hình học cho $\frac{1}{1 - x} = \sum x^n$ (@thm:geometric-series-formal), và $\frac{1}{(1 - cx)^k}$ có các hệ số $\binom{n + k - 1}{k - 1} c^n$ (@prop:gf-negative-powers). Chỉ thay vào một chuỗi có hệ số tự do bằng 0 (@pit:gf-substitute).
- Một dãy thỏa mãn một hệ thức truy hồi tuyến tính hệ số hằng khi và chỉ khi chuỗi của nó là $P(x)/Q(x)$ với $Q(x) = 1 - c_1 x - \dots - c_k x^k$ (@thm:gf-rational). Khi đó phân thức đơn giản cho $a_n$ (@rem:gf-partial-fractions). Chuỗi của các cách trả bằng các đồng xu mệnh giá $d_1, \dots, d_m$ là $\prod_i \frac{1}{1 - x^{d_i}}$ (@prop:gf-change).
- Các số Catalan tuân theo $C_{n+1} = \sum_k C_k C_{n-k}$ (@def:catalan-number). Chuỗi của chúng là nghiệm của $C(x) = 1 + x C(x)^2$ (@prop:gf-catalan-equation), và $C_n = \frac{1}{n + 1} \binom{2n}{n}$ (@thm:catalan-formula). Chúng đếm cây nhị phân, đường Dyck (@prop:gf-dyck-count), cách đặt dấu ngoặc và các phép tam giác phân một đa giác lồi (@prop:gf-triangulations).
- Một phân hoạch số nguyên của $n$ là một danh sách không tăng các số nguyên dương có tổng $n$ (@def:integer-partition), và $p(n)$ là số các phân hoạch đó. Tích Euler cho $\sum p(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k}$ (@thm:euler-partition-product). Số phân hoạch thành các phần lẻ bằng số phân hoạch thành các phần phân biệt (@thm:odd-equals-distinct), chứng minh bằng chuỗi hoặc bằng song ánh Glaisher.
- @alg:partition-numbers tính $p(0), \dots, p(n)$ với khoảng $n^2/2$ phép cộng, mỗi lần một nhân tử của tích Euler. Các số $p(n)$ tăng như $\exp(\pi \sqrt{2n/3})$, sai khác một nhân tử cỡ $1/n$.
- Hàm sinh mũ của $(a_n)$ là $\sum a_n \frac{x^n}{n!}$ (@def:exponential-generating-function). Tích của nó đếm số cách chia một tập có nhãn thành hai phần với một cấu trúc trên mỗi phần (@prop:gf-binomial-convolution). Chuỗi $E(x) = \sum \frac{x^n}{n!}$ thỏa mãn $E(ax) E(bx) = E((a + b) x)$ (@prop:gf-exp-add). Nó cho chuỗi $\frac{E(-x)}{1 - x}$ của các hoán vị không điểm bất động và chuỗi của các toàn ánh (@prop:gf-surjection-egf).
- Dùng chuỗi thường cho các đối tượng không có nhãn, như đồng xu và phân hoạch, và chuỗi mũ cho các đối tượng có nhãn, như hoán vị và phân hoạch tập hợp. Với các công cụ của N1, một chuỗi có bán kính hội tụ dương là một hàm, và bán kính cho biết các hệ số của nó tăng nhanh tới mức nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[x^n]$ | hệ số của $x^n$ trong một chuỗi lũy thừa hình thức, như $[x^n] A(x)$ | @sec:formal-power-series |
| $C_n$ | số Catalan $C_n$, số các cây nhị phân có $n$ nút | @sec:catalan-numbers |
| $p(n)$ | số các phân hoạch số nguyên của $n$, như $p(n)$ | @sec:integer-partitions |
| $E(x)$ | chuỗi mũ, tổng của $x^n/n!$ theo $n$ | @sec:exponential-gf |
