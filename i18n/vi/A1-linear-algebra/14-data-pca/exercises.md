---
title: Bài tập
source: content/A1-linear-algebra/14-data-pca/exercises.md
source_hash: "c5d0c6d5"
translator: agent
reviewed_by: ""
---

::: exercise exr:pca-covariance-small {level=1}
Xét ba điểm $(1, 1)$, $(2, 3)$, $(3, 2)$.

1. Tìm trung bình, dữ liệu đã quy tâm $X_c$ và ma trận hiệp phương sai $S$.
2. Tìm các hướng chính, phương sai theo các hướng đó và tỉ lệ của hướng thứ nhất.
3. Tìm các vectơ điểm thành phần chính $\mathbf{z}_1$ và $\mathbf{z}_2$, và kiểm tra rằng $\mathbf{z}_1 \cdot \mathbf{z}_2 = 0$.
:::

::: exercise exr:pca-centring {level=1}
Cho $X = \begin{bmatrix} 2 & 10 \\ 4 & 14 \\ 6 & 12 \\ 8 & 16 \end{bmatrix}$.

1. Tìm $\mathbf{m}$ và $X_c$, và kiểm tra rằng mỗi cột của $X_c$ có tổng bằng 0.
2. Viết ra ma trận quy tâm $I - \frac14\mathbf{1}\mathbf{1}^{\mathsf T}$, và kiểm tra rằng nó biến $X$ thành $X_c$ và biến $X_c$ thành chính nó.
3. Tìm phương sai của hai đặc trưng và ma trận hiệp phương sai.
:::

::: exercise exr:pca-two-by-two {level=1}
Với mỗi ma trận hiệp phương sai sau, tìm các hướng chính, phương sai theo các hướng đó và tỉ lệ của hướng thứ nhất.

1. $\begin{bmatrix} 4 & 0 \\ 0 & 9 \end{bmatrix}$
2. $\begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$
3. $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$
:::

::: exercise exr:pca-correlation {level=1}
1. Tìm ma trận các hệ số tương quan của năm điểm ở @ex:pca-five-points.
2. Tìm hệ số tương quan của các điểm $(1, 2)$, $(2, 4)$, $(3, 6)$, và của các điểm $(1, 3)$, $(2, 2)$, $(3, 1)$.
3. Chứng minh rằng hệ số tương quan của hai đặc trưng không đổi khi bạn đo một trong hai đặc trưng bằng milimét thay vì centimét.
:::

::: exercise exr:pca-units {level=1}
Với mỗi $j$, nhân đặc trưng $j$ của một ma trận dữ liệu với số $c_j > 0$, sao cho dữ liệu mới là $XD$ với $D = \operatorname{diag}(c_1, \dots, c_d)$.

1. Chứng minh rằng ma trận hiệp phương sai mới là $DSD$. Các phương sai và các hiệp phương sai thay đổi thế nào?
2. Đo tọa độ thứ nhất của năm điểm bằng mm, giữ tọa độ thứ hai bằng cm: $D = \operatorname{diag}(10, 1)$. Tìm $S$ mới, hướng chính thứ nhất của nó và tỉ lệ của hướng đó.
:::

::: exercise exr:pca-read-shares {level=1}
Ma trận hiệp phương sai của một tập dữ liệu có bốn đặc trưng có các trị riêng $6$, $3$, $0.6$ và $0.4$.

1. Tìm phương sai toàn phần và tỉ lệ của mỗi hướng.
2. Cần giữ bao nhiêu hướng để được 90% phương sai? Để được 95%?
3. Giả sử trị riêng cuối cùng bằng 0 thay vì $0.4$. Điều đó cho biết gì về dữ liệu?
:::

::: exercise exr:pca-plane-cloud {level=2 compute=true}
Xét bốn điểm $(5, 7, 5)$, $(1, 5, 9)$, $(1, -1, -3)$, $(-3, -3, 1)$ trong $\mathbb{R}^3$.

1. Tìm trung bình và $X_c$, và chứng minh rằng $X_c^{\mathsf T}X_c = \begin{bmatrix} 32 & 40 & 16 \\ 40 & 68 & 56 \\ 16 & 56 & 80 \end{bmatrix}$.
2. Chứng minh rằng $(2, -2, 1)$ thuộc không gian null của $X_c$. Mặt phẳng nào chứa bốn điểm này?
3. Kiểm tra rằng $(1, 2, 2)$ và $(2, 1, -2)$ là các vectơ riêng của $X_c^{\mathsf T}X_c$. Hãy cho biết các hướng chính, các phương sai và các điểm thành phần chính.
4. Chạy hàm `PCA` của gói Go trên bốn điểm này, và so sánh.
:::

::: exercise exr:pca-standardized {level=2}
Hai đặc trưng có phương sai 100 và 1, và hiệp phương sai 6.

1. Tìm hệ số tương quan, và ma trận hiệp phương sai của dữ liệu đã chuẩn hóa.
2. Tìm hướng chính thứ nhất và tỉ lệ của nó, cho dữ liệu gốc và cho dữ liệu đã chuẩn hóa.
3. Bạn sẽ báo cáo kết quả nào nếu đặc trưng thứ nhất là một khối lượng tính bằng gam và đặc trưng thứ hai là một độ dài tính bằng mét? Nếu cả hai đều là độ dài tính bằng cm?
:::

::: exercise exr:pca-scores-svd {level=2}
Cho $X_c = U\Sigma W^{\mathsf T}$ là một SVD rút gọn của dữ liệu đã quy tâm.

1. Chứng minh rằng các vectơ điểm thành phần chính $\mathbf{z}_1, \dots, \mathbf{z}_d$ trực giao với nhau, rằng $\lVert \mathbf{z}_k \rVert = \sigma_k$, và rằng tổng các thành phần của mỗi $\mathbf{z}_k$ bằng 0.
2. Với ba điểm của @exr:pca-covariance-small, tìm $\sigma_1$, $\sigma_2$, $\mathbf{u}_1$ và $\mathbf{u}_2$.
:::

::: exercise exr:pca-two-points {level=2}
Cho dữ liệu gồm hai điểm $\mathbf{p} \ne \mathbf{q}$ trong $\mathbb{R}^d$.

1. Tìm $X_c$ và chứng minh rằng $S = \frac12(\mathbf{p} - \mathbf{q})(\mathbf{p} - \mathbf{q})^{\mathsf T}$.
2. Tìm hướng chính có phương sai dương, và phương sai đó.
3. Đường thẳng tốt nhất của @thm:best-subspace và @prop:pca-through-mean là đường thẳng nào?
:::

::: exercise exr:pca-best-line-small {level=2}
Xét bốn điểm $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 3)$.

1. Tìm đường thẳng tốt nhất của PCA và tổng bình phương khoảng cách đến nó.
2. Tìm đường hồi quy của $y$ theo $x$ và tổng bình phương các độ lệch thẳng đứng.
3. Tìm tổng bình phương các độ lệch thẳng đứng đến đường thẳng của PCA, và tổng bình phương các khoảng cách vuông góc đến đường hồi quy.
:::

::: exercise exr:pca-reconstruct {level=2}
Giữ lại một hướng cho năm điểm của @ex:pca-five-points.

1. Thay mỗi điểm đã quy tâm bằng $z_{i1}\mathbf{w}_1$, cộng lại trung bình, và liệt kê năm điểm mới.
2. Tìm tổng bình phương khoảng cách giữa các điểm cũ và các điểm mới, rồi so sánh với @eq:pca-best-sum.
3. Những điểm cũ nào không di chuyển? Vì sao?
:::

::: exercise exr:pca-covariance-psd {level=3 lean=true}
Cho $X$ là một ma trận dữ liệu cỡ $N \times d$ có ma trận hiệp phương sai $S$.

1. Chứng minh rằng $S$ đối xứng và nửa xác định dương.
2. Chứng minh rằng $S$ khả nghịch khi và chỉ khi $\operatorname{rank} X_c = d$, và rằng $S$ suy biến khi $N \le d$.
3. Với $\mathbf{w} \ne \mathbf{0}$, chứng minh rằng $S\mathbf{w} = \mathbf{0}$ khi và chỉ khi mọi điểm đều nằm trong siêu phẳng afin $\{\mathbf{x} : \mathbf{w} \cdot (\mathbf{x} - \mathbf{m}) = 0\}$.
:::

::: exercise exr:pca-trace {level=3 lean=true}
1. Chứng minh rằng phương sai toàn phần thỏa mãn $\operatorname{tr} S = \lVert X_c \rVert_F^2/(N - 1) = \lambda_1 + \dots + \lambda_d$.
2. Cho $Q$ là một ma trận trực giao cỡ $d \times d$. Dữ liệu $XQ$ có các hàng $Q^{\mathsf T}\mathbf{x}_i$: vẫn là các điểm đó, nhưng trong các trục trực chuẩn mới. Chứng minh rằng ma trận hiệp phương sai của nó là $Q^{\mathsf T}SQ$, và phương sai toàn phần của nó là $\operatorname{tr} S$.
:::

::: exercise exr:pca-regression-slopes {level=3}
Cho hai đặc trưng có ma trận hiệp phương sai $S = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ với $b > 0$.

1. Chứng minh rằng hệ số góc $\mu$ của đường thẳng tốt nhất của PCA là nghiệm của $b\mu^2 + (a - c)\mu - b = 0$.
2. Chứng minh rằng $b/a \le \mu \le c/b$: hệ số góc này nằm giữa hệ số góc của đường hồi quy của $y$ theo $x$ và hệ số góc, trong cùng mặt phẳng, của đường hồi quy của $x$ theo $y$.
3. Khi nào ba hệ số góc bằng nhau?
:::

::: exercise exr:pca-uncorrelated {level=3}
Cho $Q = [\mathbf{q}_1 \cdots \mathbf{q}_d]$ là một ma trận trực giao, và giả sử các đặc trưng mới $X_c\mathbf{q}_1, \dots, X_c\mathbf{q}_d$ không tương quan với nhau.

1. Chứng minh rằng mỗi $\mathbf{q}_j$ là một vectơ riêng của $S$.
2. Chứng minh rằng nếu các trị riêng của $S$ phân biệt thì các $\mathbf{q}_j$ là các hướng chính, sai khác dấu và thứ tự.
3. Cho một ví dụ với các trị riêng bằng nhau, trong đó các đặc trưng không tương quan đến từ những trục khác với các trục mà một chương trình trả về.
:::

::: exercise exr:pca-eigenfaces {level=4 compute=true source=turk1991}
Turk và Pentland áp dụng PCA cho ảnh chụp khuôn mặt. Mỗi bức ảnh là một hàng của $X$, với một đặc trưng cho mỗi điểm ảnh, nên $d$ lớn hơn $N$ rất nhiều.

1. Cho $\mathbf{u}$ là một vectơ riêng đơn vị của ma trận $X_cX_c^{\mathsf T}$ cỡ $N \times N$ ứng với trị riêng $\mu > 0$. Chứng minh rằng $\mathbf{w} = X_c^{\mathsf T}\mathbf{u}/\sqrt{\mu}$ là một vectơ riêng đơn vị của $X_c^{\mathsf T}X_c$ ứng với cùng trị riêng đó. Vì sao cách này rẻ hơn khi $d \gg N$?
2. Trong Go, tạo $N = 40$ bức ảnh cỡ $32 \times 32$ điểm ảnh: bức ảnh thứ $i$ là $a_iF + b_iG + E_i$, trong đó $F$ là một hình tròn sáng, $G$ là một thanh nằm ngang, $a_i$ và $b_i$ là các số ngẫu nhiên, và $E_i$ là nhiễu ngẫu nhiên nhỏ. Chạy `PCA`. Có bao nhiêu phương sai nổi trội? Vẽ $\mathbf{w}_1$ và $\mathbf{w}_2$ dưới dạng ảnh.
3. Đọc cách Turk và Pentland nhận dạng một khuôn mặt bằng các điểm thành phần chính theo các hướng đầu tiên, và mô tả phương pháp đó trong một đoạn văn.
:::

::: exercise exr:pca-history {level=4 source=pearson1901}
Đọc bài báo của Pearson [@pearson1901] và các mục đầu của bài báo của Hotelling [@hotelling1933].

1. Pearson tìm đường thẳng tốt nhất và mặt phẳng tốt nhất trong $\mathbb{R}^3$ từ các trục của một ellipsoid. Ma trận nào của chương này cho ellipsoid đó? Dùng @thm:best-subspace để chứng minh rằng mặt phẳng tốt nhất vuông góc với $\mathbf{w}_3$.
2. Hotelling tìm tổ hợp của các biến có phương sai lớn nhất. Dùng @eq:pca-distance để giải thích vì sao hai bài toán có cùng một câu trả lời.
3. Hotelling làm việc với các hệ số tương quan, còn Pearson làm việc với chính các tọa độ. Dùng @sec:iris để giải thích khi nào sự khác biệt này quan trọng.
:::

## Cùng trao đổi

- Giải thích cho một người bạn cùng học, với năm điểm và một hình vẽ, vì sao hướng có phương sai lớn nhất và đường thẳng gần các điểm nhất là một. Sau đó để bạn ấy giải thích vì sao đường hồi quy là một đường thẳng khác.
- Lấy một tập dữ liệu bạn quen thuộc, chẳng hạn điểm các môn học của một lớp. Hãy đoán hướng chính thứ nhất trước khi tính nó. Điểm thành phần chính theo hướng đó sẽ có ý nghĩa gì?
- Thảo luận khi nào bạn chuẩn hóa dữ liệu trước khi chạy PCA và khi nào không. Tìm một ví dụ mà việc chuẩn hóa che mất một điều quan trọng.
- Một dự án nhỏ: thu thập chiều cao và sải tay của mười người, chạy `PCA` bằng Go, và so sánh đường thẳng tốt nhất với đường hồi quy. Bạn sẽ dùng đường thẳng nào để dự đoán sải tay từ chiều cao?
