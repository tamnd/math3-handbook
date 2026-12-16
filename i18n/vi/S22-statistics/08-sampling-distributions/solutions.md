---
title: Lời giải
source: content/S22-statistics/08-sampling-distributions/solutions.md
source_hash: "5a481b2e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdi-parameter
1. $n = 200$, $X = 6$ và $\hat{p} = \frac{6}{200} = 0.03$. Tham số là tỉ lệ bóng đèn không sáng trong 50000 bóng của tuần đó.
2. (a) Một tham số, vì một cuộc điều tra toàn bộ đo cả tổng thể. (b) Một thống kê, được tính từ một mẫu gồm 30 người. (c) Một thống kê.
3. Mỗi lần rút có xác suất $\frac25$, và các lần rút độc lập, nên xác suất là $\left(\frac25\right)^3 = \frac{8}{125} = 0.064$.
:::

::: answer chk:sdi-simulation
1. $\hat{p} = 0.76$. Trong @fig:sdi-simulate, nhiều mẫu cho giá trị gần 0.44, và gần như không mẫu nào cho giá trị gần 0.76.
2. `=IF(RAND()<1/6,1,0)`.
3. $\hat{p}$ bằng $0$, $\frac12$ hoặc $1$ với các xác suất $\frac14$, $\frac12$ và $\frac14$.
:::

::: answer chk:sdi-proportion
1. $\sqrt{\frac{0.1 \cdot 0.9}{400}} = \sqrt{0.000225} = 0.015$.
2. Sai số chuẩn bằng một nửa cần mẫu gấp bốn lần, nên khoảng 2400 người.
3. $\operatorname{Var}(X + Y) = 4 + 9 = 13$, và độ lệch chuẩn là $\sqrt{13} \approx 3.61$. Số này nhỏ hơn $2 + 3 = 5$: các độ lệch chuẩn không cộng được, các phương sai thì cộng được.
:::

::: answer chk:sdi-mean
1. Giá trị kỳ vọng là 150 g, và sai số chuẩn là $\frac{20}{\sqrt{16}} = 5$ g.
2. $\frac{20}{\sqrt{n}} = 2$ cho $\sqrt{n} = 10$, nên $n = 100$.
3. $\mu = 0.5$ và $\sigma^2 = \frac{4 \cdot 0.25}{4} = 0.25$, nên $\sigma = 0.5$. Sai số chuẩn của trung bình 2 lần rút là $\frac{0.5}{\sqrt2} \approx 0.354$.
:::

::: answer chk:sdi-clt
1. $\operatorname{SE}(\bar{x}) = \frac{12}{6} = 2$, nên 63 có điểm $z$ là 1.5. Xác suất vào khoảng $1 - 0.933 = 0.067$.
2. $np = 5$, nhỏ hơn 10. Vậy đường cong chuẩn không phải là một xấp xỉ tốt.
3. $1.96 \operatorname{SE} \approx 0.031$, nên $\hat{p}$ nằm giữa khoảng 0.469 và 0.531.
:::

## Bài tập

::: solution exr:sdi-name
(a) Một tham số, về tất cả học sinh. (b) Một thống kê, từ một mẫu. (c) Một thống kê, từ một mẫu các quả trứng.
:::

::: solution exr:sdi-phat
Tổng thể là tất cả người lớn của nước hay vùng được khảo sát. Tham số là tỉ lệ những người trong số đó đã đọc một cuốn sách vào tháng trước. Thống kê là $\hat{p} = \frac{840}{1500} = 0.56$.
:::

::: solution exr:sdi-se-calc
(a) $\sqrt{\frac{0.21}{100}} \approx 0.046$. (b) $\sqrt{\frac{0.21}{400}} \approx 0.023$. Mẫu lớn gấp bốn lần, và sai số chuẩn bằng một nửa.
:::

::: solution exr:sdi-se-mean
(a) $\frac{15}{5} = 3$. (b) $\frac{15}{10} = 1.5$.
:::

::: solution exr:sdi-four
Sai số bằng một nửa cần mẫu gấp bốn lần: khoảng 200. Sai số bằng một phần tư cần mẫu gấp mười sáu lần: khoảng 800.
:::

::: solution exr:sdi-var-sum
Theo @thm:sdi-variance-sum, phương sai là $1 + 4 + 4 = 9$, và độ lệch chuẩn là 3.
:::

::: solution exr:sdi-exact-small
$\hat{p}$ nhận các giá trị $0, 0.25, 0.5, 0.75, 1$ với các xác suất $0.4096, 0.4096, 0.1536, 0.0256, 0.0016$. Khi đó $E(\hat{p}) = 0.25 \cdot 0.4096 + 0.5 \cdot 0.1536 + 0.75 \cdot 0.0256 + 1 \cdot 0.0016 = 0.1024 + 0.0768 + 0.0192 + 0.0016 = 0.2$.
:::

::: solution exr:sdi-four-rolls
Giá trị kỳ vọng là 3.5, và sai số chuẩn là $\frac{1.708}{\sqrt4} \approx 0.854$. Số này nằm giữa các độ lệch chuẩn 1.21 cho 2 lần gieo và 0.76 cho 5 lần gieo trong @fig:sdi-dice.
:::

::: solution exr:sdi-poll-normal
$\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.25}{400}} = 0.025$, nên 0.55 có điểm $z$ là 2. Xác suất vào khoảng $1 - 0.977 = 0.023$.
:::

::: solution exr:sdi-bags
Sai số chuẩn là $\frac{6}{\sqrt9} = 2$ g. Giá trị 497 có điểm $z$ là $-1.5$, nên xác suất vào khoảng $\Phi(-1.5) = 1 - 0.933 = 0.067$.
:::

::: solution exr:sdi-rule
(a) $np = 6 < 10$, nên không. (b) $np = 20$ và $n(1 - p) = 180$, nên có. (c) $np = 5 < 10$, nên không, dù $n$ lớn.
:::

::: solution exr:sdi-total
Tổng là $X_1 + \cdots + X_{25}$. Giá trị kỳ vọng của nó là $25 \cdot 150 = 3750$ g. Theo @thm:sdi-variance-sum, phương sai của nó là $25 \cdot 20^2 = 10000$, nên độ lệch chuẩn của nó là 100 g.
:::

::: solution exr:sdi-town-country
Hai sai số chuẩn bằng nhau, vào khoảng $\sqrt{\frac{0.25}{1000}} \approx 0.016$. Công thức của @thm:sdi-proportion chỉ chứa $p$ và $n$, không chứa kích thước của tổng thể. Cuộc thăm dò ở thị trấn được rút từ một tổng thể nhỏ hơn, nên khi rút không hoàn lại, sai số của nó nhỏ hơn một chút, nhưng sự khác biệt là nhỏ, như ở Mục 4.
:::

::: solution exr:sdi-margin
$\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.25}{2500}} = \frac{0.5}{50} = 0.01$. Theo @prop:sdi-95, $\hat{p}$ cách 0.5 không quá $1.96 \cdot 0.01 \approx 0.02$, nên nằm giữa khoảng 0.48 và 0.52. Cuộc thăm dò 1000 người có biên 0.031; một cuộc thăm dò lớn gấp 2.5 lần có biên nhỏ đi $\sqrt{2.5} \approx 1.58$ lần.
:::

::: hint exr:sdi-product-fail
$XY = X^3 = X$, nên $E(XY) = 0 = E(X)$, và $E(X)E(Y) = 0$. Nhưng $P(X = 0 \text{ và } Y = 1) = 0$, trong khi $P(X = 0)P(Y = 1) = \frac13 \cdot \frac23 = \frac29$. Vậy mệnh đề đảo của bổ đề là sai.
:::

::: hint exr:sdi-difference
Biến $-Y$ độc lập với $X$, vì $-Y = -b$ đúng khi $Y = b$. Áp dụng @thm:sdi-variance-sum cho $X$ và $-Y$, và dùng $\operatorname{Var}(-Y) = (-1)^2\operatorname{Var}(Y)$.
:::

::: hint exr:sdi-max-pq
Chứng minh rằng $\frac14 - p(1 - p) = \left(p - \frac12\right)^2$. Một bình phương luôn lớn hơn hoặc bằng 0, và nó bằng 0 chỉ khi $p = \frac12$.
:::

::: hint exr:sdi-sample-size
Theo @exr:sdi-max-pq, chỉ cần có $\frac{1}{2\sqrt{n}} \le 0.01$, tức là $\sqrt{n} \ge 50$. Với $p = \frac12$, điều này cũng là cần thiết, nên đáp số là $n = 2500$.
:::

::: hint exr:sdi-two-groups
Hai mẫu độc lập, nên $\hat{p}_1$ và $-\hat{p}_2$ độc lập. Hãy dùng @exr:sdi-difference và @thm:sdi-proportion. Giá trị là $\sqrt{0.000625 + 0.0004} \approx 0.032$.
:::

::: hint exr:sdi-sim-check
Độ lệch chuẩn của 1000 giá trị mô phỏng bản thân nó là một thống kê: nó dao động từ mô phỏng này sang mô phỏng khác. Với nhiều mẫu mô phỏng hơn, biểu đồ tần số ghép nhóm tiến gần hơn đến phân phối mẫu, và độ lệch chuẩn của các giá trị tiến gần hơn đến 0.098.
:::
