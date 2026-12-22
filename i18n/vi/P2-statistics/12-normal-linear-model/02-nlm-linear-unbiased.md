---
title: "Các ước lượng tuyến tính không chệch"
source: content/P2-statistics/12-normal-linear-model/02-nlm-linear-unbiased.md
source_hash: "0c88339c"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu là một cách ước lượng $\boldsymbol{\beta}$. Có nhiều cách khác: một đường thẳng qua hai điểm đầu mút, một đường thẳng qua hai trung bình nhóm, một trung vị của các hệ số góc. Để nói rằng bình phương tối thiểu là tốt nhất, trước hết ta phải cố định lớp các đối thủ và thước đo chất lượng. Lớp của mục này là các ước lượng tuyến tính không chệch, và thước đo là phương sai.

## Lớp ước lượng

Trong mục này và mục sau, chỉ hai điều kiện đầu của @def:nlm-normal-linear-model được dùng: $E\boldsymbol{\varepsilon} = \mathbf{0}$ và $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$. Các sai số không cần có phân phối chuẩn. Ta ước lượng một hàm tuyến tính $\theta = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, chẳng hạn một hệ số, hiệu của hai hệ số, hay đáp ứng trung bình $\mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$ tại một hàng mới.

::: definition def:nlm-linear-unbiased (Ước lượng tuyến tính không chệch)
Một ước lượng của $\theta = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ là tuyến tính nếu nó có dạng $\mathbf{c}^{\mathsf T}\mathbf{Y}$ với một vectơ cố định $\mathbf{c} \in \mathbb{R}^n$. Nó là một **ước lượng tuyến tính không chệch** nếu thêm vào đó $E\,\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ với mọi $\boldsymbol{\beta} \in \mathbb{R}^p$.
:::

::: lean def:nlm-linear-unbiased
:::

Kỳ vọng là $E\,\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{c}^{\mathsf T}X\boldsymbol{\beta}$. Nó bằng $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ với mọi $\boldsymbol{\beta}$ khi và chỉ khi hai hàm tuyến tính trùng nhau, tức là
$$ X^{\mathsf T}\mathbf{c} = \mathbf{a} . $$ {#eq:nlm-unbiased}
Phương sai là $\operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \mathbf{c}^{\mathsf T}(\sigma^2 I_n)\mathbf{c} = \sigma^2\lVert \mathbf{c} \rVert^2$. Vậy việc so sánh các ước lượng tuyến tính không chệch là một bài toán hình học: trong các vectơ $\mathbf{c}$ thỏa @eq:nlm-unbiased, hãy tìm vectơ ngắn nhất.

::: definition def:nlm-blue (Ước lượng tuyến tính không chệch tốt nhất)
Một ước lượng tuyến tính không chệch $\mathbf{c}_*^{\mathsf T}\mathbf{Y}$ của $\theta$ là **ước lượng tuyến tính không chệch tốt nhất** nếu $\operatorname{Var}\mathbf{c}_*^{\mathsf T}\mathbf{Y} \le \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y}$ với mọi ước lượng tuyến tính không chệch $\mathbf{c}^{\mathsf T}\mathbf{Y}$ của $\theta$ và mọi giá trị của $\boldsymbol{\beta}$ và $\sigma^2$.
:::

::: lean def:nlm-blue
:::

Tên viết tắt là BLUE. Vì mọi ước lượng trong lớp đều không chệch, phương sai nhỏ nhất cũng là [[mean-squared-error|sai số bình phương trung bình]] nhỏ nhất trong lớp.

::: example ex:nlm-weighted-means (Các trung bình có trọng số của năm số đo)
Lấy $X = \mathbf{1}$, để các $Y_i$ có chung kỳ vọng $\mu$, và $\theta = \mu$. Điều kiện @eq:nlm-unbiased nói $\sum_i c_i = 1$: mọi trung bình có trọng số với các trọng số có tổng bằng 1 đều không chệch. Viết $\mathbf{c} = \frac{1}{n}\mathbf{1} + \mathbf{d}$, trong đó $\sum_i d_i = 0$. Các vectơ $\mathbf{1}$ và $\mathbf{d}$ trực giao, nên
$$ \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\Big(\frac{1}{n} + \lVert \mathbf{d} \rVert^2\Big) . $$
Với $n = 5$, trung bình của cả năm số đo có phương sai $0.2\sigma^2$, trung bình của ba số đo có $\frac{1}{3}\sigma^2$, trung bình của hai số đo có $0.5\sigma^2$, và một số đo có $\sigma^2$. Các trọng số bằng nhau là tốt nhất, và mọi lựa chọn khác phải trả thêm lượng $\sigma^2\lVert\mathbf{d}\rVert^2$.
:::

Bức tranh tương tự đúng với mọi mô hình tuyến tính, và @sec:nlm-gauss-markov chứng minh điều đó. Vectơ $\mathbf{c}$ tốt nhất nằm trong không gian cột của $X$, và mọi $\mathbf{c}$ không chệch khác đều cộng thêm một phần trực giao chỉ làm tăng phương sai.

::: example ex:nlm-slopes (Ba ước lượng của hệ số góc của lò xo)
Với lò xo, với $x_i = i$ cho $i = 1, \dots, 5$, đây là ba ước lượng tuyến tính không chệch của hệ số góc $\beta_1$. Đường thẳng qua hai điểm đầu mút cho $\frac{Y_5 - Y_1}{4}$, với $\mathbf{c} = \frac{1}{4}(-1, 0, 0, 0, 1)$ và phương sai $\frac{2}{16}\sigma^2 = 0.125\sigma^2$. Đường thẳng qua trung bình của hai điểm đầu và trung bình của hai điểm cuối cho $\frac{(Y_4 + Y_5) - (Y_1 + Y_2)}{6}$, với phương sai $\frac{4}{36}\sigma^2 = 0.111\sigma^2$. Bình phương tối thiểu cho $\frac{\sigma^2}{S_{xx}} = 0.1\sigma^2$. Mỗi $\mathbf{c}$ thỏa $\sum_i c_i = 0$ và $\sum_i c_i x_i = 1$, đó là @eq:nlm-unbiased với $\mathbf{a} = (0, 1)$.
:::

## Các hàm ước lượng được

Khi $X$ có hạng $p$, mọi hàm tuyến tính $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ đều có một ước lượng tuyến tính không chệch, chẳng hạn $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$. Một số thiết kế được viết với nhiều hệ số hơn mức dữ liệu có thể tách biệt. Chỉ trong tiểu mục này, cho $X$ có hạng $r < p$.

::: definition def:nlm-estimable (Hàm ước lượng được)
Một hàm tuyến tính $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ là một **hàm ước lượng được** nếu nó có ít nhất một ước lượng tuyến tính không chệch.
:::

::: lean def:nlm-estimable
:::

::: proposition prop:nlm-estimable (Những hàm nào ước lượng được)
Cho $X$ là một ma trận $n \times p$ có hạng bất kỳ.

1. Hàm $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ ước lượng được khi và chỉ khi $\mathbf{a}$ nằm trong [[row-space|không gian hàng]] của $X$.
2. Nếu $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ ước lượng được, thì $\mathbf{a}^{\mathsf T}\mathbf{b}$ nhận cùng một giá trị với mọi nghiệm $\mathbf{b}$ của [[normal-equations|hệ phương trình chuẩn]] $X^{\mathsf T}X\mathbf{b} = X^{\mathsf T}\mathbf{y}$.
:::

::: proof
1. Theo @eq:nlm-unbiased, một $\mathbf{c}$ không chệch tồn tại khi và chỉ khi $\mathbf{a} = X^{\mathsf T}\mathbf{c}$ với một $\mathbf{c}$ nào đó, tức là khi $\mathbf{a}$ là một tổ hợp của các hàng của $X$.
2. Viết $\mathbf{a} = X^{\mathsf T}\mathbf{c}$. Khi đó $\mathbf{a}^{\mathsf T}\mathbf{b} = \mathbf{c}^{\mathsf T}X\mathbf{b}$. Mọi nghiệm $\mathbf{b}$ của hệ phương trình chuẩn cho cùng một vectơ $X\mathbf{b}$, là hình chiếu trực giao của $\mathbf{y}$ lên không gian cột (@prop:lsq-projection). Vậy $\mathbf{a}^{\mathsf T}\mathbf{b}$ không phụ thuộc vào việc chọn $\mathbf{b}$.
:::

::: lean prop:nlm-estimable
:::

::: example ex:nlm-two-groups (Hai nhóm với quá nhiều hệ số)
Hai nhóm quan sát được viết dưới dạng $Y_{ij} = \mu + \alpha_i + \varepsilon_{ij}$, với $i = 1, 2$. Các hàng của $X$ là $(1, 1, 0)$ cho nhóm 1 và $(1, 0, 1)$ cho nhóm 2, nên $p = 3$ và $r = 2$. Các trung bình nhóm $\mu + \alpha_1$ và $\mu + \alpha_2$ ước lượng được, và hiệu của chúng $\alpha_1 - \alpha_2$ cũng vậy, với $\mathbf{a} = (0, 1, -1) = (1, 1, 0) - (1, 0, 1)$. Hàm $\mu$ thì không: $s(1, 1, 0) + t(1, 0, 1) = (1, 0, 0)$ buộc $s = t = 0$ và khi đó $s + t = 1$, mâu thuẫn. Dữ liệu không nói gì về $\mu$ mà không đồng thời nói về $\alpha_1$ và $\alpha_2$.
:::

::: pitfall pit:nlm-not-estimable (Kết quả phần mềm cho các hệ số không ước lượng được)
Một chương trình gặp một thiết kế hạng $r < p$ sẽ biến nó thành hạng đầy đủ theo cách riêng. Một chương trình bỏ cột chỉ thị cuối cùng, một chương trình khác thêm ràng buộc $\sum_i \alpha_i = 0$. Khi đó “ước lượng của $\alpha_1$” được báo cáo thay đổi từ chương trình này sang chương trình khác. Chỉ các hàm ước lượng được, chẳng hạn các hiệu của các trung bình nhóm, mới có cùng ước lượng dưới mọi lựa chọn. Chỉ đọc một hệ số sau khi bạn biết chương trình đã dùng ràng buộc nào.
:::

Từ đây trở đi, $X$ lại có hạng $p$, trừ khi một phát biểu nói khác.

::: check chk:nlm-linear-unbiased
1. $\frac{Y_1 + 2Y_2 + Y_3}{4}$ có phải là một ước lượng tuyến tính không chệch của $\mu$ khi $X = \mathbf{1}$ và $n = 3$ không? Tìm phương sai của nó.
2. Trong @ex:nlm-slopes, kiểm tra rằng $\mathbf{c} = \frac{1}{6}(-1, -1, 0, 1, 1)$ thỏa @eq:nlm-unbiased.
3. Trong @ex:nlm-two-groups, $2\mu + \alpha_1 + \alpha_2$ có ước lượng được không?
:::
