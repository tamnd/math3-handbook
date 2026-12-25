---
title: "So sánh nhiều trung bình"
source: content/P2-statistics/11-analysis-of-variance/01-anova-one-way.md
source_hash: "6bf40da8"
translator: agent
reviewed_by: ""
---

Câu hỏi của Lan là một trong nhiều câu hỏi giống nhau. Một bác sĩ so sánh ba cách điều trị, một kỹ sư so sánh bốn hợp kim, một giáo viên so sánh năm cách dạy phân số. Trong mỗi trường hợp, $k$ nhóm đơn vị nhận $k$ cách xử lý, và ta muốn biết các cách xử lý có làm thay đổi trung bình của đáp ứng hay không. S22 đã gặp các thí nghiệm kiểu này, cùng lý do để phân các cách xử lý một cách ngẫu nhiên.

## Mô hình

Viết $Y_{ij}$ cho đáp ứng của đơn vị $j$ trong nhóm $i$, với $i = 1, \ldots, k$ và $j = 1, \ldots, n_i$. Tổng số đơn vị là $N = n_1 + \cdots + n_k$.

::: definition def:anova-one-way-model (Mô hình một nhân tố)
Mô hình **phân tích phương sai một nhân tố** là
$$ Y_{ij} = \mu + \alpha_i + \varepsilon_{ij} , \qquad i = 1, \ldots, k , \quad j = 1, \ldots, n_i , $$ {#eq:anova-one-way}
trong đó các sai số $\varepsilon_{ij}$ độc lập và có phân phối $\mathcal{N}(0, \sigma^2)$, và các tham số thỏa điều kiện phụ $\sum_i n_i\alpha_i = 0$. Số $\alpha_i$ là **hiệu ứng xử lý** của nhóm $i$, và $\mu_i = \mu + \alpha_i$ là trung bình của nhóm $i$.
:::

::: lean def:anova-one-way-model
:::

Các trung bình nhóm $\mu_1, \ldots, \mu_k$ là $k$ số tự do. Mô hình viết chúng bằng $k + 1$ tham số, nên cần một điều kiện để cố định $\mu$ và các $\alpha_i$. Với điều kiện phụ, $\mu = \frac1N\sum_i n_i\mu_i$ là trung bình có trọng số của các trung bình nhóm, và $\alpha_i = \mu_i - \mu$. Mô hình giả định rằng các nhóm chỉ khác nhau ở trung bình: phương sai $\sigma^2$ như nhau trong mọi nhóm. @sec:anova-assumptions kiểm tra điều này.

Câu hỏi của Lan là giả thuyết không
$$ H_0 : \alpha_1 = \cdots = \alpha_k = 0 , $$
tức là $\mu_1 = \cdots = \mu_k$. Giả thuyết đối là có ít nhất hai trung bình khác nhau.

## Các ước lượng

Viết $\overline{Y}_{i\cdot} = \frac{1}{n_i}\sum_j Y_{ij}$ cho trung bình của nhóm $i$ và $\overline{Y}_{\cdot\cdot} = \frac1N\sum_{i,j} Y_{ij}$ cho trung bình chung. Dấu chấm đánh dấu chỉ số được lấy trung bình. Tổng $\sum_{i,j}(Y_{ij} - \mu_i)^2$ tách thành $k$ tổng, mỗi nhóm một tổng, và tổng của nhóm $i$ nhỏ nhất khi $\mu_i = \overline{Y}_{i\cdot}$. Vậy các ước lượng bình phương tối thiểu là
$$ \hat\mu_i = \overline{Y}_{i\cdot} , \qquad \hat\mu = \overline{Y}_{\cdot\cdot} , \qquad \hat\alpha_i = \overline{Y}_{i\cdot} - \overline{Y}_{\cdot\cdot} . $$
Chúng thỏa điều kiện phụ, vì $\sum_i n_i\overline{Y}_{i\cdot} = N\overline{Y}_{\cdot\cdot}$. Mỗi $\hat\mu_i$ là không chệch, với phương sai $\frac{\sigma^2}{n_i}$.

::: example ex:anova-lan-estimates (Các ước lượng của Lan)
Sản lượng của Lan tính bằng kg là A: 20, 22, 19, 23, 21; B: 24, 26, 23, 25, 27; C: 22, 20, 24, 21, 23; D: 27, 24, 29, 26, 24. Các trung bình nhóm là 21, 25, 22 và 26, và trung bình chung là 23.5. Các hiệu ứng ước lượng là $\hat\alpha = (-2.5, 1.5, -1.5, 2.5)$, có tổng bằng 0.
:::

::: example ex:anova-unequal-groups (Các nhóm có cỡ khác nhau)
Một giáo viên thử ba phương pháp trên các lớp có 4, 8 và 12 học sinh, với điểm trung bình 60, 66 và 72. Trung bình chung là $\frac{4 \cdot 60 + 8 \cdot 66 + 12 \cdot 72}{24} = 68$, không phải trung bình thường 66 của ba trung bình nhóm. Các hiệu ứng là $\hat\alpha = (-8, -2, 4)$, và $4 \cdot (-8) + 8 \cdot (-2) + 12 \cdot 4 = 0$. Ước lượng của $\mu_1$ kém chính xác nhất, với phương sai $\frac{\sigma^2}{4}$, gấp ba lần phương sai của $\hat\mu_3$.
:::

Các sách khác dùng điều kiện phụ $\sum_i \alpha_i = 0$, khiến $\mu$ là trung bình thường của các $\mu_i$. Với giáo viên, nó cho $\mu = 66$ và các hiệu ứng $(-6, 0, 6)$. Hai điều kiện cho cùng các trung bình nhóm $\mu_i$, và kiểm định $H_0$ dưới đây chỉ phụ thuộc vào các số này. Với các nhóm bằng nhau, hai điều kiện trùng nhau.

## Vì sao không dùng nhiều kiểm định t

Lan có thể so sánh các nhóm theo từng cặp bằng kiểm định $t$ hai mẫu của @prop:hyt-two-sample. Với $k = 4$ có $\binom42 = 6$ cặp. Mỗi kiểm định có mức 0.05, nhưng xác suất để ít nhất một trong sáu kiểm định bác bỏ thì lớn hơn. Xác suất này là [[family-wise-error-rate|tỉ lệ sai lầm theo họ]] của @def:hyt-fwer.

::: pitfall pit:anova-many-t-tests (Nhiều kiểm định t tìm ra những khác biệt không có thật)
Chúng tôi mô phỏng 20000 bộ dữ liệu gồm bốn nhóm 5 đơn vị với các trung bình bằng nhau, và chạy sáu kiểm định $t$ ở mức 0.05 trên mỗi bộ. Ít nhất một kiểm định bác bỏ trong 20.5 phần trăm số bộ dữ liệu. Với mười nhóm và 45 cặp, tỉ lệ này tăng lên 63 phần trăm. Càng nhiều nhóm, ta càng chắc chắn tìm ra một “khác biệt”.
:::

Sáu kiểm định phụ thuộc nhau, vì mỗi trung bình nhóm có mặt trong ba kiểm định, nên tỉ lệ thấp hơn $1 - 0.95^6 = 0.26$. Nó vẫn gấp bốn lần mức danh nghĩa. Phân tích phương sai đặt một câu hỏi cho toàn bộ dữ liệu, bằng một kiểm định có mức đúng bằng $\alpha$. Khi nó bác bỏ, @sec:anova-contrasts cho biết những trung bình nào khác nhau, với sự kiểm soát tỉ lệ sai lầm theo họ.

::: check chk:anova-one-way
1. Một nghiên cứu có 3 nhóm với 4, 6 và 10 đơn vị. Tìm $N$ và số tham số $\mu_1, \mu_2, \mu_3, \sigma^2$ của mô hình.
2. Các trung bình nhóm là 10, 12 và 15. Tìm $\hat\mu$ và các $\hat\alpha_i$ với điều kiện phụ $\sum_i n_i\alpha_i = 0$.
3. Vì sao cần điều kiện phụ?
:::
