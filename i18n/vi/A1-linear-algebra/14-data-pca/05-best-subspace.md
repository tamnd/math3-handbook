---
title: Không gian con tốt nhất
source: content/A1-linear-algebra/14-data-pca/05-best-subspace.md
source_hash: "2682da05"
translator: agent
reviewed_by: ""
---

Năm 1901, Karl Pearson đặt một câu hỏi hình học: đường thẳng nào nằm gần nhất với một đám điểm cho trước [@pearson1901]? Ông đo độ gần bằng tổng bình phương các khoảng cách vuông góc từ các điểm đến đường thẳng. Câu hỏi tương tự cũng có nghĩa cho một mặt phẳng, hay cho một không gian con có số chiều $k$ bất kỳ. Câu trả lời là bao tuyến tính của $k$ hướng chính đầu tiên, và chứng minh chính là định lý Eckart-Young của Chương 13.

Xét các điểm đã quy tâm $\mathbf{y}_i = \mathbf{x}_i - \mathbf{m}$, tức là các hàng của $X_c$, và một không gian con $V$ của $\mathbb{R}^d$ có số chiều $k$. Chọn ma trận $Q$ cỡ $d \times k$ có các cột là một cơ sở trực chuẩn của $V$. Theo @prop:orth-projection-formula, hình chiếu của $\mathbf{y}$ lên $V$ là $QQ^{\mathsf T}\mathbf{y}$, và theo @thm:best-approximation, đó là điểm của $V$ gần $\mathbf{y}$ nhất. Theo định lý Pythagore,
$$ \operatorname{dist}(\mathbf{y}, V)^2 = \lVert \mathbf{y} - QQ^{\mathsf T}\mathbf{y} \rVert^2 = \lVert \mathbf{y} \rVert^2 - \lVert Q^{\mathsf T}\mathbf{y} \rVert^2 . $$ {#eq:pca-distance}
Hàng thứ $i$ của ma trận $X_cQQ^{\mathsf T}$ là $(QQ^{\mathsf T}\mathbf{y}_i)^{\mathsf T}$. Vậy tổng bình phương khoảng cách của mọi điểm là một chuẩn Frobenius:
$$ \sum_{i=1}^{N} \operatorname{dist}(\mathbf{y}_i, V)^2 = \lVert X_c - X_cQQ^{\mathsf T} \rVert_F^2 . $$ {#eq:pca-distance-sum}

::: theorem thm:best-subspace (Không gian con tốt nhất)
Cho $X_c$ là dữ liệu đã quy tâm của một ma trận dữ liệu cỡ $N \times d$, với các hướng chính $\mathbf{w}_1, \dots, \mathbf{w}_d$ và các phương sai $\lambda_1 \ge \dots \ge \lambda_d$. Cho $1 \le k \le d$. Trong mọi không gian con $V$ của $\mathbb{R}^d$ có số chiều $k$, tổng bình phương khoảng cách từ các hàng của $X_c$ đến $V$ nhỏ nhất tại $V_k = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$. Tổng nhỏ nhất đó bằng
$$ (N - 1)(\lambda_{k+1} + \dots + \lambda_d) = \sigma_{k+1}^2 + \sigma_{k+2}^2 + \dots . $$ {#eq:pca-best-sum}
:::

::: proof
Viết $X_c = U\Sigma W^{\mathsf T}$ như trong @thm:pca-svd, với hạng $r$. Với mọi $V$ có số chiều $k$, ma trận $B = X_cQQ^{\mathsf T}$ có hạng không quá $k$, vì $QQ^{\mathsf T}$ có hạng $k$. Nếu $k < r$, phần chuẩn Frobenius của @thm:eckart-young cho
$$ \lVert X_c - B \rVert_F^2 \ge \sigma_{k+1}^2 + \dots + \sigma_r^2 . $$
Với $V = V_k$, lấy $Q = W_k = [\mathbf{w}_1 \cdots \mathbf{w}_k]$. Khi đó $X_cW_k = [\sigma_1\mathbf{u}_1 \cdots \sigma_k\mathbf{u}_k]$ theo phần 3 của @thm:pca-svd, nên $B = \sigma_1\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{w}_k^{\mathsf T}$ là SVD cắt cụt của $X_c$, và cận dưới đạt được. Nếu $k \ge r$, ma trận $B$ này chính là $X_c$, và tổng bằng 0, giá trị nhỏ nhất có thể. Theo @eq:pca-distance-sum, tổng bình phương khoảng cách là $\lVert X_c - B \rVert_F^2$, và theo phần 2 của @thm:pca-svd, $\sigma_j^2 = (N - 1)\lambda_j$.
:::

::: lean thm:best-subspace
:::

Chứng minh cho thấy phép chiếu làm gì với dữ liệu. Thay mỗi điểm đã quy tâm bằng hình chiếu của nó lên $V_k$, viết qua $k$ điểm thành phần chính của nó. Kết quả là ma trận $X_cW_kW_k^{\mathsf T}$, xấp xỉ tốt nhất có hạng $k$ của $X_c$. Nó giữ lại phương sai $\lambda_1 + \dots + \lambda_k$, và theo @eq:pca-distance, nó mất đúng phần còn lại. Khoảng cách nhỏ và phương sai giữ lại lớn là cùng một mục tiêu, nhìn từ hai phía.

Định lý xét các không gian con, vốn đi qua gốc tọa độ, và dữ liệu đã quy tâm. Một đường thẳng hay một mặt phẳng ở vị trí tổng quát là một không gian con afin $\mathbf{c} + V$. Kết quả tiếp theo chỉ ra rằng không gian con afin tốt nhất đi qua trung bình, nên việc quy tâm không làm mất gì.

::: proposition prop:pca-through-mean (Không gian con afin tốt nhất đi qua trung bình)
Cho $V$ là một không gian con của $\mathbb{R}^d$ và $\mathbf{c}$ là một điểm. Tổng bình phương khoảng cách từ $\mathbf{x}_1, \dots, \mathbf{x}_N$ đến không gian con afin $\mathbf{c} + V$ không nhỏ hơn tổng bình phương khoảng cách đến $\mathbf{m} + V$, và dấu bằng chỉ xảy ra khi $\mathbf{m}$ thuộc $\mathbf{c} + V$.
:::

::: proof
Gọi $P$ là phép chiếu lên $V^{\perp}$. Khoảng cách từ $\mathbf{x}$ đến $\mathbf{c} + V$ là $\lVert P(\mathbf{x} - \mathbf{c}) \rVert$. Viết $\mathbf{x}_i - \mathbf{c} = (\mathbf{x}_i - \mathbf{m}) + (\mathbf{m} - \mathbf{c})$. Khi đó
$$ \sum_i \lVert P(\mathbf{x}_i - \mathbf{c}) \rVert^2 = \sum_i \lVert P(\mathbf{x}_i - \mathbf{m}) \rVert^2 + 2\Bigl(P\sum_i (\mathbf{x}_i - \mathbf{m})\Bigr) \cdot P(\mathbf{m} - \mathbf{c}) + N\lVert P(\mathbf{m} - \mathbf{c}) \rVert^2 . $$
Số hạng ở giữa bằng 0 vì $\sum_i (\mathbf{x}_i - \mathbf{m}) = \mathbf{0}$. Số hạng cuối không âm, và nó bằng 0 chỉ khi $\mathbf{m} - \mathbf{c}$ thuộc $V$, tức là khi $\mathbf{m}$ thuộc $\mathbf{c} + V$.
:::

::: lean prop:pca-through-mean
:::

Vậy không gian con afin tốt nhất có số chiều $k$ là $\mathbf{m} + V_k$. Với $k = 0$, đó là một điểm duy nhất $\mathbf{m}$: trung bình là điểm gần dữ liệu nhất theo tổng bình phương, như @ex:lsq-mean đã chỉ ra đối với các số.

## Đường thẳng tốt nhất và đường hồi quy

Với năm điểm, đường thẳng tốt nhất là $\mathbf{m} + t\mathbf{w}_1$, tức là đường thẳng $y = x + 1$ đi qua $(4, 5)$ với hệ số góc 1. Theo @eq:pca-best-sum, tổng bình phương khoảng cách đến nó là $(5 - 1)\lambda_2 = 4$. @ex:pca-five-directions xác nhận điều này: các điểm thành phần chính thứ hai là $0, 0, 0, \sqrt2, -\sqrt2$, và tổng bình phương của chúng bằng 4.

Đường hồi quy của Chương 11 là một đường thẳng khác. Theo @eq:lsq-regression-line, hệ số góc của nó là $s_{12}/s_1^2 = 4/5 = 0.8$, và nó cũng đi qua trung bình. Nó làm cho tổng bình phương các độ lệch theo phương thẳng đứng nhỏ nhất: với đường hồi quy, tổng đó bằng 7.2, còn với đường thẳng tốt nhất của PCA, tổng đó bằng 8. Mỗi độ lệch thẳng đứng bằng $\sqrt{1 + 0.8^2}$ lần khoảng cách vuông góc, nên các khoảng cách vuông góc đến đường hồi quy có tổng bình phương $7.2/1.64 \approx 4.39$, lớn hơn 4. Mỗi đường thẳng thắng theo thước đo của riêng nó. @fig:best-line vẽ cả hai đường, cùng với đường hồi quy của $x$ theo $y$, có hệ số góc $5/4$.

::: figure fig:best-line {fig=a1-best-line width=0.95}
(a) Năm điểm và đường thẳng tốt nhất $y = x + 1$ của PCA, cùng các khoảng cách vuông góc; tổng bình phương của chúng bằng 4. (b) Đường hồi quy $y = 0.8x + 1.8$ của $y$ theo $x$, cùng các độ lệch thẳng đứng; tổng bình phương của chúng bằng 7.2. Đường nét đứt là đường hồi quy của $x$ theo $y$, có hệ số góc $1.25$. Cả ba đường thẳng đều đi qua trung bình $(4, 5)$, và đường thẳng của PCA nằm giữa hai đường hồi quy.
:::

Chọn giữa hai đường thẳng là chọn một giả thiết về sai số. Hồi quy giả thiết rằng $x$ được biết chính xác và sai số nằm ở $y$, như @pit:lsq-vertical đã cảnh báo. Nếu đổi vai trò của $x$ và $y$, bạn được một đường thẳng khác. Đường thẳng của PCA đối xử với hai tọa độ như nhau, và nó không đổi khi bạn hoán đổi chúng. Nó là lựa chọn đúng khi cả hai tọa độ đều có sai số cùng cỡ, và khi không tọa độ nào là nguyên nhân của tọa độ kia. Nó là lựa chọn sai khi đơn vị của các tọa độ không so sánh được với nhau, vì một phép đổi đơn vị làm quay đường thẳng (@pit:pca-units). @exr:pca-regression-slopes chỉ ra rằng hệ số góc của PCA luôn nằm giữa hệ số góc của hai đường hồi quy.

::: check chk:pca-best-subspace
1. Một tập dữ liệu gồm 21 mẫu trong $\mathbb{R}^3$ có các phương sai 6, 2 và 0.5 theo các hướng chính của nó. Tìm tổng bình phương khoảng cách từ các điểm đã quy tâm đến đường thẳng tốt nhất và đến mặt phẳng tốt nhất.
2. Giả sử phương sai thứ ba trong câu 1 bằng 0 thay vì 0.5. Chứng minh rằng hình chiếu lên mặt phẳng tốt nhất chính là các điểm đã quy tâm.
3. Với năm điểm, tìm tổng bình phương khoảng cách đến đường thẳng đi qua trung bình theo hướng $(1, 0)$, rồi so sánh với 4.
:::
