---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/summary.md
source_hash: "23ade947"
translator: agent
reviewed_by: ""
---

- Hai số vô tỉ tương đương qua các ma trận nguyên có định thức $\pm1$ khi và chỉ khi các thương riêng của chúng có chung một phần đuôi (@thm:dcfr-serret).
- Hằng số $1/k(\xi)$ là giới hạn trên của $x_{n+1} + q_{n-1}/q_n$ (@prop:dcfr-constant). Với một số bậc hai, chu kỳ cho ta hằng số này (@prop:dcfr-period).
- Phổ Lagrange bắt đầu bằng $\sqrt5$ và $\sqrt8$, và giữa chúng không có phần tử nào (@thm:dcfr-first-two).
- Các bộ ba Markov tạo thành một cây (@thm:dcfr-markov-tree). Định lý Markov, ở đây chỉ được phát biểu, cho phần của phổ nhỏ hơn $3$ (@thm:dcfr-markov).
- Các tích phân nhỏ chứng minh $e = [2; 1, 2, 1, 1, 4, \dots]$ (@thm:dcfr-e). Chúng cho cấp chính xác của sai số (@cor:dcfr-e-error).
- Số mũ vô tỉ là $2 + \limsup\log a_{n+1}/\log q_n$ (@thm:dcfr-exponent). Mọi giá trị trong $[2, \infty]$ đều xuất hiện (@cor:dcfr-every-exponent).
- Các bội đầu tiên của $\xi$ chia đường tròn thành các cung có không quá ba độ dài (@thm:dcfr-three-distances). Các độ dài này đến từ các phân số hội tụ (@prop:dcfr-arcs-convergents).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k(\xi)$ | hằng số xấp xỉ của $\xi$, tức là giới hạn dưới của $q\lVert q\xi\rVert$ | @sec:dcfr-constant |
| $m(f)$ | cận dưới đúng của $\lvert f\rvert$ tại các điểm nguyên khác $0$ | @sec:dcfr-spectrum |
| $A_n$ | tích phân của $x^n(x-1)^ne^x/n!$ trên $[0, 1]$ | @sec:dcfr-e |
| $B_n$ | tích phân của $x^{n+1}(x-1)^ne^x/n!$ trên $[0, 1]$ | @sec:dcfr-e |
| $C_n$ | tích phân của $x^n(x-1)^{n+1}e^x/n!$ trên $[0, 1]$ | @sec:dcfr-e |
| $\mu(\xi)$ | số mũ vô tỉ của $\xi$ | @sec:dcfr-exponent |
| $z(q)$ | cận nhỏ nhất của các thương riêng của một phân số có mẫu số $q$ | @sec:dcfr-small |
