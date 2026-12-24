---
title: Tóm tắt
source: content/P1-probability/03-random-variables/summary.md
source_hash: "9f59d4b9"
translator: agent
reviewed_by: ""
---

- Một biến ngẫu nhiên là một hàm $X : \Omega \to \mathbb{R}$ sao cho mỗi tập $\{X \in B\}$, với $B$ là một tập Borel, là một biến cố (@def:random-variable). Chỉ cần kiểm tra các tập $\{X \le x\}$ (@prop:rv-halflines). Tổng, tích, giá trị lớn nhất và các hàm liên tục hoặc đơn điệu của biến ngẫu nhiên đều là biến ngẫu nhiên.
- Phân phối $\mu_X(B) = \mathbb{P}(X \in B)$ là một xác suất trên các tập Borel của $\mathbb{R}$ (@def:distribution). Các biến ngẫu nhiên khác nhau có thể có cùng phân phối, và mỗi xác suất trên $\mathbb{R}$ là phân phối của một biến ngẫu nhiên nào đó.
- Hàm phân phối $F_X(x) = \mathbb{P}(X \le x)$ không giảm, liên tục bên phải, và đi từ 0 đến 1 (@thm:cdf-properties). Bước nhảy của nó tại $x$ là $\mathbb{P}(X = x)$. Mọi hàm có các tính chất này đều là một hàm phân phối (@thm:quantile-transform).
- Hàm phân phối xác định phân phối (@thm:cdf-determines-distribution). Chứng minh dùng định lý duy nhất cho các xác suất trùng nhau trên các nửa đường thẳng.
- Một biến ngẫu nhiên rời rạc tập trung trên một tập đếm được. Hàm khối xác suất $p_X(x) = \mathbb{P}(X = x)$ của nó không âm và có tổng bằng 1, và $\mathbb{P}(X \in B)$ là tổng của $p_X$ trên $B$ (@prop:pmf-sums-to-one).
- Một mật độ $f_X$ cho $F_X(x) = \int_{-\infty}^{x} f_X$ (@def:density). Xác suất là diện tích, mỗi điểm riêng lẻ có xác suất 0, và $F_X' = f_X$ tại những nơi $f_X$ liên tục. Một giá trị của mật độ không phải là một xác suất và có thể lớn hơn 1.
- Có những biến ngẫu nhiên không rời rạc mà cũng không có mật độ: một hỗn hợp như thời gian chờ ở đèn giao thông, hoặc phân phối Cantor, với hàm phân phối liên tục.
- Với $Y = g(X)$, hãy tìm $F_Y$ từ các biến cố $\{g(X) \le y\}$. Với $g$ trơn, một đối một và có hàm ngược $h$, ta có $f_Y(y) = f_X(h(y)) \lvert h'(y) \rvert$ (@thm:density-transform).
- Hàm phân vị $F^{-1}(u) = \inf \{ x : F(x) \ge u \}$ thỏa mãn $F^{-1}(u) \le x$ khi và chỉ khi $u \le F(x)$ (@prop:rv-quantile-switch). Nếu $U$ đều trên $(0, 1)$ thì $F^{-1}(U)$ có hàm phân phối $F$. Đây là phương pháp đầu tiên để mô phỏng một biến ngẫu nhiên.
- Hàm phân phối thực nghiệm của một mẫu tiến gần đến hàm phân phối thật, và trong thí nghiệm của @sec:rv-quantiles, khoảng cách lớn nhất $D_n$ giảm như $\frac{1}{\sqrt n}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_X$ | phân phối của biến ngẫu nhiên $X$, xác suất $B \mapsto \mathbb{P}(X \in B)$ trên các tập Borel | @sec:rv-distributions |
| $X \sim \mu$ | biến ngẫu nhiên $X$ có phân phối $\mu$ | @sec:rv-distributions |
| $F_X(x)$ | hàm phân phối của $X$, hàm $x \mapsto \mathbb{P}(X \le x)$ | @sec:rv-distribution-functions |
| $p_X(x)$ | hàm khối xác suất của $X$, hàm $x \mapsto \mathbb{P}(X = x)$ | @sec:rv-discrete |
| $f_X(x)$ | một mật độ của $X$ | @sec:rv-densities |
| $F_X^{-1}(u)$ | hàm phân vị của $X$, hàm $u \mapsto \inf \{ x : F_X(x) \ge u \}$ trên $(0, 1)$ | @sec:rv-quantiles |
