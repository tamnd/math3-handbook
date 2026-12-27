---
title: "Hai nhà thống kê và một đồng xu"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/01-brvm-opening.md
source_hash: "cba27216"
translator: agent
reviewed_by: ""
---

Một đồng xu có xác suất ra mặt ngửa $\theta$ chưa biết cho $30$ phần trăm mặt ngửa trong $n$ lần tung. Ann lấy tiên nghiệm đều và có phân phối hậu nghiệm $\operatorname{Beta}(0.3n + 1, 0.7n + 1)$ (@thm:conj-beta-binomial). Bob dùng phân phối chuẩn $N(0.3, 0.21/n)$ của ước lượng hợp lý cực đại. Đối với Ann, $\theta$ là ngẫu nhiên; đối với Bob, dữ liệu là ngẫu nhiên. Với $n = 100$, khoảng của Ann giữa các phân vị $0.025$ và $0.975$ là $(0.219, 0.396)$, còn khoảng của Bob là $(0.210, 0.390)$.

Ta đo sự khác nhau của hai phân phối bằng khoảng cách biến phân toàn phần $d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert$ của @eq:pexp-total-variation. Khoảng cách này bằng một nửa tích phân của $\lvert p - q \rvert$.

| $n$ | $10$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- | --- |
| tiên nghiệm đều | $0.0843$ | $0.0243$ | $0.0074$ | $0.0023$ |
| tiên nghiệm $\operatorname{Beta}(20, 5)$ | $0.8890$ | $0.7365$ | $0.3237$ | $0.1071$ |

Ở hàng thứ nhất, khi dữ liệu nhiều gấp mười lần thì khoảng cách giảm đi xấp xỉ $\sqrt{10}$ lần (@fig:brvm-coin). Hàng thứ hai là của Carl, người tin chắc rằng đồng xu thiên về mặt ngửa.

Điều này có xảy ra với mọi tiên nghiệm và mọi mô hình không? Mục 11.4 chứng minh nó dưới các điều kiện đặt lên cả hai, và Mục 11.5 nói những phát biểu nào của Ann khi đó cũng đúng đối với Bob.

::: check chk:brvm-opening
1. Ann và Bob gán xác suất cho biến cố $\theta \le 0.25$ sau $1000$ lần tung. Hai xác suất này có thể khác nhau nhiều nhất là bao nhiêu?
2. Đối với người nào thì “$\theta$ thuộc $(0.210, 0.390)$ với xác suất $0.95$” là một phát biểu về $\theta$?
:::
