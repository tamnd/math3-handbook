---
title: Tóm tắt
source: content/D1-discrete-mathematics/15-probability/summary.md
source_hash: "96272313"
translator: agent
reviewed_by: ""
---

- Một không gian xác suất hữu hạn là một tập hữu hạn $\Omega$ với các trọng số $p(\omega) \ge 0$ có tổng bằng 1 (@def:finite-probability-space). Một biến cố là một tập con $A$, và $\mathbb{P}(A)$ là tổng các trọng số của nó (@def:event). Trong không gian đều, $\mathbb{P}(A) = \lvert A \rvert / \lvert \Omega \rvert$.
- Các quy tắc cho phần bù, hợp và cận hợp suy ra từ tính cộng tính của các tổng hữu hạn (@prop:dp-rules).
- Xác suất có điều kiện là $\mathbb{P}(A \mid B) = \mathbb{P}(A \cap B)/\mathbb{P}(B)$ (@def:conditional-probability-finite). Công thức xác suất toàn phần (@thm:total-probability-finite) và công thức Bayes (@thm:bayes-finite) suy ra từ đó.
- Các biến cố độc lập khi xác suất của các giao của chúng là các tích (@def:independent-events). Các biến cố về các tọa độ khác nhau của một không gian tích thì độc lập (@prop:dp-product-independent).
- Một biến ngẫu nhiên là một hàm trên $\Omega$ (@def:random-variable-finite), và kỳ vọng của nó là tổng có trọng số các giá trị của nó (@def:expectation-finite). Kỳ vọng tuyến tính với mọi biến ngẫu nhiên (@thm:linearity-expectation-finite), và biến chỉ thị của một biến cố có trung bình $\mathbb{P}(A)$ (@def:indicator-variable).
- Phương sai là trung bình của bình phương khoảng cách tới trung bình (@def:variance-finite). Nó cộng được với các biến ngẫu nhiên độc lập (@prop:dp-variance-rules). Bất đẳng thức Chebyshev chặn $\mathbb{P}(\lvert X - \mu \rvert \ge t)$ bởi $\operatorname{Var}(X)/t^2$ (@thm:chebyshev-finite).
- Số lần thành công trong $n$ phép thử độc lập có phân phối nhị thức, với trung bình $nq$ và phương sai $nq(1 - q)$ (@prop:dp-binomial). Thời gian chờ một lần thành công có trung bình $1/q$.
- Với $N$ ngày sinh đồng khả năng, một cặp trùng ngày sinh trở nên nhiều khả năng sau khoảng $\sqrt{N}$ người, 23 người với $N = 365$ (@prop:birthday). Người sưu tầm phiếu cần trung bình $n H_n$ lần rút (@prop:coupon-collector).
- Phương pháp xác suất: một biến ngẫu nhiên nhận một giá trị ít nhất bằng trung bình của nó, và một số đếm có trung bình nhỏ hơn 1 đôi khi bằng 0 (@prop:dp-first-moment). Vì vậy mọi đồ thị đều có một lát cắt chứa một nửa số cạnh của nó (@prop:large-cut), và có một đồ thị trên $2^{k/2}$ đỉnh không có clique và không có tập độc lập kích thước $k$ (@prop:dp-random-graph).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Omega$ | không gian mẫu, tập mọi kết cục | @sec:finite-spaces |
| $\mathbb{P}(A)$ | xác suất của biến cố $A$, tổng các trọng số của các kết cục của nó; với một vạch đứng, $\mathbb{P}(A \mid B)$ là xác suất có điều kiện của $A$ khi biết $B$ | @sec:finite-spaces |
| $\chi_{A}$ | hàm chỉ thị của một tập con, nhận giá trị 1 trên tập con đó và 0 ngoài nó | @sec:expectation-finite |
| $\mathbb{E}[X]$ | kỳ vọng của biến ngẫu nhiên $X$ | @sec:expectation-finite |
| $\operatorname{Var}(X)$ | phương sai của biến ngẫu nhiên $X$ | @sec:variance-chebyshev |
| $H_{n}$ | số điều hòa thứ $n$, $1 + 1/2 + \dots + 1/n$ | @sec:birthdays-coupons |
