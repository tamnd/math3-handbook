---
title: Tóm tắt
source: content/P1-probability/09-generating-functions-and-transforms/summary.md
source_hash: "84cbaed9"
translator: agent
reviewed_by: ""
---

- Hàm sinh xác suất của một số đếm $X$ là $G_X(s) = \mathbb{E}[s^X] = \sum_k \mathbb{P}(X = k) s^k$ (@def:pgf). Nó hội tụ với $|s| \le 1$, các hệ số của nó là các xác suất, và nó xác định phân phối. Kỳ vọng là $G'(1)$, và $\operatorname{Var}(X) = G''(1) + G'(1) - G'(1)^2$ (@prop:gf-pgf-moments).
- Hàm sinh xác suất của tổng các số đếm độc lập là tích các hàm sinh xác suất (@thm:pgf-sum-independent). Một tổng với số số hạng ngẫu nhiên $N$ có hàm sinh xác suất $G_N \circ G_X$ (@prop:gf-random-sum).
- Trong một quá trình phân nhánh, thế hệ $n$ có hàm sinh xác suất $G_n$, phép lặp thứ $n$ của hàm sinh xác suất số con (@def:branching-process). Xác suất tuyệt chủng là điểm bất động nhỏ nhất của $G$ trong $[0, 1]$, và nó bằng 1 đúng khi $\mu \le 1$, nếu $p_1 < 1$ (@thm:extinction-probability).
- Hàm sinh mômen của một biến ngẫu nhiên là $M_X(t) = \mathbb{E}[e^{tX}]$ (@def:mgf). Với một phân phối chuẩn, nó bằng $e^{\mu t + \sigma^2 t^2/2}$ (@prop:mgf-normal).
- Nếu hàm sinh mômen hữu hạn gần 0, thì nó là chuỗi $\sum_n \mathbb{E}[X^n] t^n / n!$, và $M_X^{(n)}(0) = \mathbb{E}[X^n]$ (@thm:mgf-moments).
- Hàm sinh mômen của tổng các biến độc lập là tích các hàm sinh mômen (@thm:mgf-sum-independent). Một hàm sinh mômen hữu hạn gần 0 xác định phân phối (@thm:mgf-uniqueness, chứng minh trong Tập P3). Các mômen không phải lúc nào cũng xác định một phân phối (@ex:gf-lognormal).
- Hàm sinh mômen chặn các đuôi: $\mathbb{P}(X \ge a) \le e^{-ta} M_X(t)$ với $t > 0$ (@sec:gf-forward).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_X(s)$ | hàm sinh xác suất của một số đếm $X$ | @sec:gf-pgf |
| $M_X(t)$ | hàm sinh mômen của $X$ | @sec:gf-mgf |
