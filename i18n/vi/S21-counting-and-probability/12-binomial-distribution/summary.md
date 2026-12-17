---
title: "Tóm tắt"
source: content/S21-counting-and-probability/12-binomial-distribution/summary.md
source_hash: "5e7027c6"
translator: agent
reviewed_by: ""
---

1. Một phép thử Bernoulli có hai kết quả, thành công với xác suất $p$ và thất bại với xác suất $q = 1 - p$. Các phép thử Bernoulli là $n$ lần lặp lại độc lập với cùng một $p$, với một $n$ cố định.
2. Trong $n$ phép thử Bernoulli, mỗi dãy kết quả có $k$ lần thành công có xác suất $p^k q^{n-k}$, dù các lần thành công nằm ở đâu.
3. Số lần thành công $X$ có phân phối nhị thức $\operatorname{Bin}(n, p)$: $P(X = k) = \binom{n}{k} p^k q^{n-k}$ với $k = 0, \dots, n$. Hệ số $\binom{n}{k}$ đếm các dãy có $k$ lần thành công.
4. Theo định lý nhị thức, các xác suất là các số hạng của $(q + p)^n = 1$, nên tổng của chúng bằng 1.
5. Tỉ số của hai cột kề nhau là $\frac{P(X = k + 1)}{P(X = k)} = \frac{n - k}{k + 1} \cdot \frac{p}{q}$. Các cột tăng rồi giảm. Giá trị có khả năng nhất là $\lfloor (n + 1)p \rfloor$, và có hai giá trị có khả năng nhất khi $(n + 1)p$ là một số tự nhiên.
6. Biểu đồ của $\operatorname{Bin}(n, \frac{1}{2})$ đối xứng. Biểu đồ của $\operatorname{Bin}(n, q)$ là ảnh qua gương của biểu đồ của $\operatorname{Bin}(n, p)$.
7. Là tổng của $n$ biến chỉ thị độc lập, $X$ có $E(X) = np$, $\operatorname{Var}(X) = np(1 - p)$ và $\sigma = \sqrt{np(1 - p)}$. Tỉ lệ $\frac{X}{n}$ có trung bình $p$ và độ lệch chuẩn $\sqrt{\frac{p(1 - p)}{n}}$, độ lệch chuẩn này trở nên nhỏ khi $n$ tăng.
8. Để đánh giá một khẳng định như “đồng xu cân đối”, hãy tính xác suất, theo khẳng định đó, của một kết quả cách trung bình ít nhất xa bằng kết quả quan sát được. Một xác suất nhỏ cho một lý do để nghi ngờ khẳng định. Nó không phải là xác suất để khẳng định đúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\binom{.}{.}$ | hệ số nhị thức, số dãy có $k$ lần thành công | @sec:bdi-formula |
| $\operatorname{Bin}(.)$ | phân phối nhị thức $\operatorname{Bin}(n, p)$ | @sec:bdi-formula |
| $\lfloor . \rfloor$ | số nguyên lớn nhất không vượt quá một số | @sec:bdi-shape |
| $\operatorname{Var}(.)$ | phương sai, ở đây là $np(1 - p)$ | @sec:bdi-mean |
