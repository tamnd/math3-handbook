---
title: "Tóm tắt"
source: content/S21-counting-and-probability/11-numbers-from-chance/summary.md
source_hash: "49138d61"
translator: agent
reviewed_by: ""
---

1. Một biến ngẫu nhiên $X$ là một quy tắc gán một số $X(\omega)$ cho mỗi kết quả $\omega$ của một không gian mẫu. Nó là một hàm cố định; chỉ có kết quả là ngẫu nhiên. Mỗi giá trị cho một biến cố $X = x$, tập các kết quả với $X(\omega) = x$.
2. Phân phối xác suất của $X$ là danh sách các giá trị của nó cùng với các xác suất $P(X = x)$ của chúng. Các xác suất ít nhất bằng 0 và có tổng bằng 1. Các biến ngẫu nhiên khác nhau có thể có cùng một phân phối.
3. Giá trị kỳ vọng của $X$ là $E(X) = \sum_i x_i P(X = x_i)$, điểm cân bằng của biểu đồ cột. Nó cũng bằng $\sum_\omega X(\omega)\, p(\omega)$, một tổng theo các kết quả. Nó không nhất thiết là một giá trị của $X$.
4. $E(aX + b) = aE(X) + b$, nhưng nói chung $E(X^2) \ne E(X)^2$ và $E(XY) \ne E(X)E(Y)$.
5. Tính tuyến tính của kỳ vọng: $E(X + Y) = E(X) + E(Y)$ với mọi biến ngẫu nhiên trên cùng một không gian mẫu, không cần điều kiện nào.
6. Biến chỉ thị $I_A$ bằng 1 khi $A$ xảy ra và bằng 0 trong trường hợp còn lại, và $E(I_A) = P(A)$. Một số đếm các biến cố là một tổng các biến chỉ thị, nên trung bình của nó là tổng các xác suất của các biến cố đó.
7. Khi phát ngẫu nhiên $n$ tấm thẻ cho $n$ người chủ của chúng, số người chủ kỳ vọng nhận được thẻ của chính mình là 1, với mọi $n$.
8. Phương sai $\operatorname{Var}(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$ và độ lệch chuẩn $\sigma = \sqrt{\operatorname{Var}(X)}$ đo độ trải rộng của $X$ quanh trung bình của nó. $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, và $\operatorname{Var}(I_A) = p(1 - p)$ với $p = P(A)$.
9. Với các biến ngẫu nhiên độc lập, $E(XY) = E(X)E(Y)$ và $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$. Không có tính độc lập, quy tắc cho phương sai có thể sai: $\operatorname{Var}(X + X) = 4\operatorname{Var}(X)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(.)$ | xác suất của một biến cố, như $P(X = 2)$ | @sec:rvr-numbers |
| $E(.)$ | giá trị kỳ vọng của một biến ngẫu nhiên | @sec:rvr-expected |
| $\operatorname{Var}(.)$ | phương sai của một biến ngẫu nhiên | @sec:rvr-spread |
| $\sigma$ | độ lệch chuẩn của một biến ngẫu nhiên | @sec:rvr-spread |
