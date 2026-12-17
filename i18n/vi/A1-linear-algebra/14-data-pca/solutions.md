---
title: Lời giải
source: content/A1-linear-algebra/14-data-pca/solutions.md
source_hash: "373cb927"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pca-data-matrix
1. Trung bình là $(4, 2)$, và các hàng của $X_c$ là $(-2, -2)$, $(0, -1)$, $(2, 3)$. Tổng của hai cột là $-2 + 0 + 2 = 0$ và $-2 - 1 + 3 = 0$.
2. $s_1^2 = (4 + 0 + 4)/2 = 4$ và $s_2^2 = (4 + 1 + 9)/2 = 7$.
3. Một độ dài tính bằng mm bằng 10 lần độ dài đó tính bằng cm, nên phương sai là $100 \cdot 4 = 400\ \text{mm}^2$.
:::

::: answer chk:pca-covariance
1. $X_c^{\mathsf T}X_c = \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix}$, nên $S = \begin{bmatrix} 4 & 5 \\ 5 & 7 \end{bmatrix}$. Hệ số tương quan là $5/(2\sqrt7) \approx 0.945$.
2. Không. Theo @thm:covariance-psd, điều đó đòi hỏi $N \ge d + 1 = 4$.
3. Hệ số tương quan nằm giữa $-1$ và $1$, nên $|s_{12}| \le s_1s_2 = 2 \cdot 3 = 6$. Hiệp phương sai nằm giữa $-6$ và $6$, và cả hai đầu mút đều xảy ra với các điểm nằm trên một đường thẳng.
:::

::: answer chk:pca-principal
1. $\mathbf{w}_1 = (0, 1)$ với phương sai 7, và $\mathbf{w}_2 = (1, 0)$ với phương sai 3. Hướng thứ nhất giải thích được $7/10 = 70\%$.
2. Theo $(1, 0)$, phương sai là $s_1^2 = 5$. Theo $(3, 4)/5$, phương sai là $(5 \cdot 9 + 8 \cdot 12 + 5 \cdot 16)/25 = 221/25 = 8.84$. Cả hai đều nhỏ hơn 9, đúng như @thm:pca-variance khẳng định.
3. $(5 + 3)/10 = 80\%$.
:::

::: answer chk:pca-svd
1. $N - 1 = 10$, nên các phương sai là $100/10 = 10$, $25/10 = 2.5$ và $0$. Phương sai toàn phần là $12.5$.
2. Nhiều nhất là $\min(N - 1, d) = 2$.
3. Hàng thứ 4 của $6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T}$ là $6 \cdot \frac{2}{3\sqrt2} \cdot \frac{1}{\sqrt2}(1, 1) = (2, 2)$, và hàng thứ 4 của $2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$ là $2 \cdot \frac{1}{\sqrt2} \cdot \frac{1}{\sqrt2}(-1, 1) = (-1, 1)$. Tổng là $(1, 3)$.
:::

::: answer chk:pca-best-subspace
1. Ở đây $N - 1 = 20$. Đường thẳng tốt nhất có tổng $20(2 + 0.5) = 50$, và mặt phẳng tốt nhất có tổng $20 \cdot 0.5 = 10$.
2. Các điểm thành phần chính theo $\mathbf{w}_3$ có phương sai 0 và trung bình 0, nên chúng đều bằng 0. Mỗi điểm đã quy tâm là $z_{i1}\mathbf{w}_1 + z_{i2}\mathbf{w}_2$, một điểm của mặt phẳng, và phép chiếu không làm nó di chuyển.
3. Khoảng cách đến đường thẳng đó là $|y_i - 5|$, nên tổng là $9 + 1 + 0 + 9 + 1 = 20$. Tổng này bằng $(N - 1)\,\mathbf{e}_2^{\mathsf T}S\mathbf{e}_2 = 4 \cdot 5$, gấp năm lần tổng nhỏ nhất 4.
:::

::: answer chk:pca-iris
1. $1.7\% + 0.5\% = 2.2\%$, hoặc $(0.0782 + 0.0238)/4.573 \approx 2.2\%$.
2. Tổng các trị riêng bằng vết. Mỗi đặc trưng đã chuẩn hóa có phương sai 1, nên vết của $R$ là $1 + 1 + 1 + 1 = 4$.
3. Trung bình của mười hai điểm là $\mathbf{0}$, vì tổng của các $\cos 30k°$ và tổng của các $\sin 30k°$ trên một vòng tròn đầy đủ đều bằng 0. Các tổng $\sum\cos^2 30k°$ và $\sum\sin^2 30k°$ bằng nhau và có tổng là 12, nên mỗi tổng bằng 6. Tổng $\sum\cos 30k°\sin 30k° = \frac12\sum\sin 60k°$ bằng 0. Vậy $X_c^{\mathsf T}X_c = 6I$ và $S = \frac{6}{11}I$.
:::

## Bài tập

::: solution exr:pca-covariance-small
1. $\mathbf{m} = (2, 2)$. Các hàng của $X_c$ là $(-1, -1)$, $(0, 1)$, $(1, 0)$, nên $X_c^{\mathsf T}X_c = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ và $S = \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix}$.
2. $\mathbf{w}_1 = (1, 1)/\sqrt2$ với phương sai $1.5$, và $\mathbf{w}_2 = (-1, 1)/\sqrt2$ với phương sai $0.5$. Hướng thứ nhất giải thích được $1.5/2 = 75\%$.
3. $\mathbf{z}_1 = X_c\mathbf{w}_1 = (-2, 1, 1)/\sqrt2$ và $\mathbf{z}_2 = (0, 1, -1)/\sqrt2$. Tích vô hướng của chúng là $(0 + 1 - 1)/2 = 0$.
:::

::: solution exr:pca-centring
1. $\mathbf{m} = (5, 13)$, và các hàng của $X_c$ là $(-3, -3)$, $(-1, 1)$, $(1, -1)$, $(3, 3)$. Cả hai cột đều có tổng bằng 0.
2. Ma trận quy tâm có $\frac34$ trên đường chéo và $-\frac14$ ở các vị trí khác. Hàng 1 của tích với $X$ là $\frac34(2, 10) - \frac14(4 + 6 + 8, 14 + 12 + 16) = (1.5 - 4.5, 7.5 - 10.5) = (-3, -3)$, và các hàng khác tính tương tự. Khi áp dụng cho $X_c$, nó trừ đi trung bình các cột, vốn bằng 0, nên không thay đổi gì.
3. Cả hai cột của $X_c$ có bình phương độ dài 20, nên cả hai phương sai đều bằng $20/3$. Hiệp phương sai là $(9 - 1 - 1 + 9)/3 = 16/3$, và $S = \frac13\begin{bmatrix} 20 & 16 \\ 16 & 20 \end{bmatrix}$.
:::

::: solution exr:pca-two-by-two
1. $\mathbf{w}_1 = (0, 1)$ với phương sai 9 và $\mathbf{w}_2 = (1, 0)$ với phương sai 4. Tỉ lệ là $9/13 \approx 69\%$. Phương sai lớn hơn đứng trước, dù nó thuộc về đặc trưng thứ hai.
2. Đa thức đặc trưng là $\lambda^2 - 7\lambda + 6$, có các nghiệm 6 và 1. Khi đó $\mathbf{w}_1 = (2, 1)/\sqrt5$ và $\mathbf{w}_2 = (-1, 2)/\sqrt5$, và tỉ lệ là $6/7 \approx 86\%$.
3. Mọi vectơ đơn vị đều là vectơ riêng ứng với trị riêng 2. Mọi cặp trực chuẩn đều dùng được, và tỉ lệ của hướng thứ nhất là 50%.
:::

::: solution exr:pca-correlation
1. $r_{12} = 4/\sqrt{5 \cdot 5} = 0.8$, nên ma trận là $\begin{bmatrix} 1 & 0.8 \\ 0.8 & 1 \end{bmatrix}$.
2. Với tập thứ nhất, các cột đã quy tâm là $(-1, 0, 1)$ và $(-2, 0, 2)$, và $r = 4/\sqrt{2 \cdot 8} = 1$. Với tập thứ hai, chúng là $(-1, 0, 1)$ và $(1, 0, -1)$, và $r = -1$. Cả hai tập đều nằm trên một đường thẳng.
3. Hiệp phương sai $s_{12}$ và độ lệch chuẩn $s_1$ đều tăng 10 lần, và hai thừa số này triệt tiêu nhau trong $s_{12}/(s_1s_2)$.
:::

::: solution exr:pca-units
1. Dữ liệu đã quy tâm mới là $X_cD$, nên ma trận hiệp phương sai mới là $DX_c^{\mathsf T}X_cD/(N - 1) = DSD$. Phần tử $(j, k)$ của nó là $c_jc_ks_{jk}$: phương sai của đặc trưng $j$ được nhân với $c_j^2$, và hiệp phương sai của $j$ và $k$ được nhân với $c_jc_k$.
2. $DSD = \begin{bmatrix} 500 & 40 \\ 40 & 5 \end{bmatrix}$, với các trị riêng $(505 \pm \sqrt{251425})/2$, xấp xỉ $503.2$ và $1.79$. Hướng thứ nhất xấp xỉ $(0.997, 0.080)$, tạo góc $4.6°$ với trục thứ nhất, và giải thích được $99.6\%$. Phép đổi đơn vị đã làm hướng thứ nhất quay từ $45°$ về gần sát trục thứ nhất.
:::

::: solution exr:pca-read-shares
1. Tổng là $10$, và các tỉ lệ là 60%, 30%, 6% và 4%.
2. Hai hướng cho 90%. Ba hướng cho 96%, nên cần ba hướng để đạt 95%.
3. Trị riêng 0 với vectơ riêng $\mathbf{w}_4$ nghĩa là mọi điểm thành phần chính theo $\mathbf{w}_4$ đều bằng 0: mọi điểm thỏa mãn $\mathbf{w}_4 \cdot (\mathbf{x}_i - \mathbf{m}) = 0$. Dữ liệu nằm trong một siêu phẳng của $\mathbb{R}^4$, và có một tổ hợp của các đặc trưng là hằng số.
:::

::: solution exr:pca-plane-cloud
1. $\mathbf{m} = (1, 2, 3)$, và các hàng của $X_c$ là $(4, 5, 2)$, $(0, 3, 6)$, $(0, -3, -6)$, $(-4, -5, -2)$. Chẳng hạn, phần tử $(1, 2)$ của $X_c^{\mathsf T}X_c$ là $20 + 0 + 0 + 20 = 40$.
2. $X_c(2, -2, 1) = (8 - 10 + 2, 0 - 6 + 6, 0 + 6 - 6, -8 + 10 - 2) = \mathbf{0}$. Vậy $2x - 2y + z$ có cùng một giá trị tại cả bốn điểm, đó là giá trị $2 - 4 + 3 = 1$ tại trung bình. Mặt phẳng là $2x - 2y + z = 1$.
3. $X_c^{\mathsf T}X_c(1, 2, 2) = (144, 288, 288)$ và $X_c^{\mathsf T}X_c(2, 1, -2) = (72, 36, -72)$, nên các trị riêng là 144 và 36, còn trị riêng thứ ba bằng 0. Với $N - 1 = 3$: $\mathbf{w}_1 = (1, 2, 2)/3$ với phương sai 48, $\mathbf{w}_2 = (2, 1, -2)/3$ với phương sai 12, và $\mathbf{w}_3 = (2, -2, 1)/3$ với phương sai 0. Các vectơ điểm thành phần chính là $\mathbf{z}_1 = (6, 6, -6, -6)$, $\mathbf{z}_2 = (3, -3, 3, -3)$ và $\mathbf{z}_3 = \mathbf{0}$.
4. Bài kiểm thử `TestPlaneCloud` của gói làm việc này. Chương trình trả về các phương sai 48, 12 và một số thứ ba cỡ sai số làm tròn, cùng các hướng như trên, sai khác do làm tròn.
:::

::: solution exr:pca-standardized
1. $r = 6/(10 \cdot 1) = 0.6$, và ma trận hiệp phương sai của dữ liệu đã chuẩn hóa là $\begin{bmatrix} 1 & 0.6 \\ 0.6 & 1 \end{bmatrix}$.
2. Dữ liệu gốc: các trị riêng là $(101 \pm \sqrt{9945})/2$, xấp xỉ $100.36$ và $0.64$. Hướng thứ nhất xấp xỉ $(0.998, 0.060)$, gần như chỉ có đặc trưng thứ nhất, với tỉ lệ $99.4\%$. Dữ liệu đã chuẩn hóa: các trị riêng là $1.6$ và $0.4$, hướng thứ nhất là $(1, 1)/\sqrt2$, và tỉ lệ của nó là 80%.
3. Với một khối lượng và một độ dài, các đơn vị không so sánh được với nhau, và kết quả trên dữ liệu gốc chỉ nói rằng gam là một đơn vị nhỏ; hãy báo cáo kết quả trên dữ liệu đã chuẩn hóa. Với hai độ dài tính bằng cm, kết quả trên dữ liệu gốc có ý nghĩa: đặc trưng thứ nhất biến thiên gấp 10 lần, và PCA cho biết điều đó.
:::

::: solution exr:pca-scores-svd
1. $Z = U\Sigma$, nên $\mathbf{z}_k = \sigma_k\mathbf{u}_k$. Các $\mathbf{u}_k$ trực chuẩn, nên các $\mathbf{z}_k$ trực giao với nhau và $\lVert \mathbf{z}_k \rVert = \sigma_k$. Tổng các thành phần là $\mathbf{1}^{\mathsf T}X_c\mathbf{w}_k = 0$, vì $\mathbf{1}^{\mathsf T}X_c = \mathbf{0}^{\mathsf T}$.
2. $\sigma_k^2 = 2\lambda_k$, nên $\sigma_1 = \sqrt3$ và $\sigma_2 = 1$. Khi đó $\mathbf{u}_1 = \mathbf{z}_1/\sqrt3 = (-2, 1, 1)/\sqrt6$ và $\mathbf{u}_2 = \mathbf{z}_2 = (0, 1, -1)/\sqrt2$.
:::

::: solution exr:pca-two-points
1. $\mathbf{m} = (\mathbf{p} + \mathbf{q})/2$, nên các hàng của $X_c$ là $\mathbf{a}^{\mathsf T}$ và $-\mathbf{a}^{\mathsf T}$ với $\mathbf{a} = (\mathbf{p} - \mathbf{q})/2$. Khi đó $X_c^{\mathsf T}X_c = 2\mathbf{a}\mathbf{a}^{\mathsf T}$, và với $N - 1 = 1$, ta có $S = 2\mathbf{a}\mathbf{a}^{\mathsf T} = \frac12(\mathbf{p} - \mathbf{q})(\mathbf{p} - \mathbf{q})^{\mathsf T}$.
2. $S$ có hạng một. Vectơ riêng của nó ứng với trị riêng dương là $\mathbf{w}_1 = (\mathbf{p} - \mathbf{q})/\lVert \mathbf{p} - \mathbf{q} \rVert$, và $S\mathbf{w}_1 = \frac12\lVert \mathbf{p} - \mathbf{q} \rVert^2\mathbf{w}_1$. Phương sai là $\frac12\lVert \mathbf{p} - \mathbf{q} \rVert^2$.
3. Đó là đường thẳng $\mathbf{m} + t\mathbf{w}_1$, tức là đường thẳng đi qua $\mathbf{p}$ và $\mathbf{q}$. Tổng bình phương khoảng cách đến nó bằng 0.
:::

::: solution exr:pca-best-line-small
1. $\mathbf{m} = (1.5, 1.5)$, và các hàng của $X_c$ là $(-1.5, -1.5)$, $(-0.5, 0.5)$, $(0.5, -0.5)$, $(1.5, 1.5)$. Vậy $X_c^{\mathsf T}X_c = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$, với các trị riêng 9 và 1 và $\mathbf{w}_1 = (1, 1)/\sqrt2$. Các phương sai là 3 và $\frac13$. Đường thẳng tốt nhất là $y = x$, và theo @eq:pca-best-sum, tổng bình phương khoảng cách là $(N - 1)\lambda_2 = 3 \cdot \frac13 = 1$.
2. Hệ số góc là $4/5 = 0.8$, nên đường hồi quy là $y = 1.5 + 0.8(x - 1.5) = 0.3 + 0.8x$. Các độ lệch là $-0.3$, $0.9$, $-0.9$, $0.3$, với tổng bình phương $1.8$.
3. Các độ lệch thẳng đứng đến $y = x$ là $0, 1, -1, 0$, với tổng bình phương 2, lớn hơn 1.8. Các khoảng cách vuông góc đến đường hồi quy có tổng bình phương $1.8/1.64 \approx 1.10$, lớn hơn 1.
:::

::: solution exr:pca-reconstruct
1. Các tích $z_{i1}\mathbf{w}_1$ là $(-3, -3)$, $(-1, -1)$, $(0, 0)$, $(2, 2)$, $(2, 2)$. Cộng thêm trung bình, ta được các điểm mới $(1, 2)$, $(3, 4)$, $(4, 5)$, $(6, 7)$, $(6, 7)$.
2. Điểm thứ tư di chuyển từ $(5, 8)$ đến $(6, 7)$ và điểm thứ năm từ $(7, 6)$ đến $(6, 7)$, mỗi điểm với bình phương khoảng cách 2. Tổng là 4, bằng $(N - 1)\lambda_2 = 4 \cdot 1$.
3. Ba điểm đầu không di chuyển. Điểm thành phần chính thứ hai của chúng bằng 0: chúng nằm trên đường thẳng tốt nhất $y = x + 1$.
:::

::: solution exr:pca-covariance-psd
1. Xem @thm:covariance-psd: $S^{\mathsf T} = S$, và $\mathbf{w}^{\mathsf T}S\mathbf{w} = \lVert X_c\mathbf{w} \rVert^2/(N - 1) \ge 0$.
2. Một ma trận nửa xác định dương khả nghịch khi và chỉ khi nó xác định dương, vì cả hai điều đều có nghĩa là 0 không phải là trị riêng. Theo định lý, điều này xảy ra khi không gian null của $X_c$ là $\{\mathbf{0}\}$, tức là khi $\operatorname{rank} X_c = d$. Hạng không vượt quá $N - 1$, vì các cột nằm trong không gian con gồm các vectơ có tổng các thành phần bằng 0. Nếu $N \le d$ thì $\operatorname{rank} X_c \le N - 1 < d$, và $S$ suy biến.
3. Nếu $S\mathbf{w} = \mathbf{0}$ thì $\lVert X_c\mathbf{w} \rVert^2 = (N - 1)\mathbf{w}^{\mathsf T}S\mathbf{w} = 0$, nên $X_c\mathbf{w} = \mathbf{0}$. Các thành phần của vectơ này là $(\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}$, nên mọi điểm đều nằm trong siêu phẳng. Ngược lại, nếu mọi thành phần đó bằng 0 thì $X_c\mathbf{w} = \mathbf{0}$ và $S\mathbf{w} = X_c^{\mathsf T}X_c\mathbf{w}/(N - 1) = \mathbf{0}$.
:::

::: solution exr:pca-trace
1. Phần tử thứ $j$ trên đường chéo của $X_c^{\mathsf T}X_c$ là bình phương độ dài của cột $j$ của $X_c$. Tổng theo $j$ là tổng bình phương của mọi phần tử, tức là $\lVert X_c \rVert_F^2$. Theo Chương 8, vết cũng bằng tổng các trị riêng.
2. Trung bình của các hàng $Q^{\mathsf T}\mathbf{x}_i$ là $Q^{\mathsf T}\mathbf{m}$, nên dữ liệu đã quy tâm là $X_cQ$. Ma trận hiệp phương sai của nó là $Q^{\mathsf T}X_c^{\mathsf T}X_cQ/(N - 1) = Q^{\mathsf T}SQ$. Khi đó $\operatorname{tr}(Q^{\mathsf T}SQ) = \operatorname{tr}(SQQ^{\mathsf T}) = \operatorname{tr} S$, theo $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.
:::

::: solution exr:pca-regression-slopes
1. Hướng $(1, \mu)$ là một vectơ riêng: $a + b\mu = \lambda$ và $b + c\mu = \lambda\mu$. Nhân phương trình thứ nhất với $\mu$ rồi trừ đi phương trình thứ hai: $a\mu + b\mu^2 - b - c\mu = 0$. Hướng thứ nhất có $\lambda = \lambda_1 > a$, vì $\lambda_1 \ge \mathbf{e}_1^{\mathsf T}S\mathbf{e}_1 = a$, và dấu bằng chỉ xảy ra khi $b = 0$. Vậy $\mu = (\lambda_1 - a)/b > 0$, tức là nghiệm dương.
2. Đặt $f(\mu) = b\mu^2 + (a - c)\mu - b$. Khi đó $f(b/a) = b(b^2 - ac)/a^2 \le 0$ và $f(c/b) = (ac - b^2)/b \ge 0$, vì $b^2 \le ac$ theo bất đẳng thức Cauchy-Schwarz. Đồ thị của $f$ là một parabol quay bề lõm lên trên với $f(0) = -b < 0$, nên nghiệm dương của nó nằm giữa $b/a$ và $c/b$.
3. Ba hệ số góc bằng nhau khi và chỉ khi $b^2 = ac$, tức là khi hệ số tương quan bằng 1 và các điểm nằm trên một đường thẳng.
:::

::: solution exr:pca-uncorrelated
1. Ma trận hiệp phương sai của các đặc trưng mới là $Q^{\mathsf T}SQ$. Nếu chúng không tương quan thì đó là một ma trận đường chéo $D$. Khi đó $SQ = QD$, và cột $j$ của đẳng thức này cho $S\mathbf{q}_j = d_j\mathbf{q}_j$.
2. Nếu các trị riêng phân biệt thì mỗi không gian riêng là một đường thẳng, nên mỗi vectơ riêng đơn vị là $\pm\mathbf{w}_k$ với một $k$ nào đó. Các $\mathbf{q}_j$ là $d$ vectơ riêng đơn vị khác nhau, nên chúng là các $\pm\mathbf{w}_k$ theo một thứ tự nào đó.
3. Mười hai điểm trên đường tròn của @fig:pca-fails có $S = \frac{6}{11}I$. Mọi cặp trục trực chuẩn đều cho các đặc trưng không tương quan, chẳng hạn các trục ở góc $30°$ và $120°$, trong khi một chương trình có thể trả về $\mathbf{e}_1$ và $\mathbf{e}_2$.
:::

::: solution exr:pca-eigenfaces
1. $X_c^{\mathsf T}X_c\mathbf{w} = X_c^{\mathsf T}(X_cX_c^{\mathsf T}\mathbf{u})/\sqrt{\mu} = \mu X_c^{\mathsf T}\mathbf{u}/\sqrt{\mu} = \mu\mathbf{w}$, và $\lVert \mathbf{w} \rVert^2 = \mathbf{u}^{\mathsf T}X_cX_c^{\mathsf T}\mathbf{u}/\mu = 1$. Ma trận cỡ $N \times N$ có $N^2$ phần tử thay vì $d^2$, và có $N$ vectơ riêng thay vì $d$. Đây chính là hệ thức $\mathbf{w}_k = X_c^{\mathsf T}\mathbf{u}_k/\sigma_k$ của SVD.
2. Các bức ảnh đã quy tâm gần với các tổ hợp của $F$ và $G$ đã quy tâm, nên có hai phương sai nổi trội và các phương sai còn lại ở mức của nhiễu. Hai hướng đầu tiên, vẽ dưới dạng ảnh, là các tổ hợp của hình tròn và thanh ngang, và bao tuyến tính của chúng gần với bao tuyến tính của hai hình này.
3. Một khuôn mặt được quy tâm rồi thay bằng các điểm thành phần chính của nó theo $k$ hướng đầu tiên, một vectơ ngắn. Một bức ảnh mới được nhận dạng là người có các điểm thành phần chính đã lưu gần nhất; nếu bức ảnh nằm xa bao tuyến tính của các hướng thì nó không phải là một khuôn mặt [@turk1991].
:::

::: solution exr:pca-history
1. Ellipsoid đó là ellipsoid hiệp phương sai $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ của @sec:covariance, hoặc một bội của nó, với tâm tại trung bình; các trục của nó nằm dọc theo $\mathbf{w}_1$, $\mathbf{w}_2$, $\mathbf{w}_3$. Theo @thm:best-subspace với $k = 2$, mặt phẳng tốt nhất đi qua trung bình được sinh bởi $\mathbf{w}_1$ và $\mathbf{w}_2$, nên nó vuông góc với trục ngắn nhất $\mathbf{w}_3$.
2. Theo @eq:pca-distance, với một vectơ đơn vị $\mathbf{w}$, tổng bình phương khoảng cách đến đường thẳng của $\mathbf{w}$ là $\lVert X_c \rVert_F^2 - \lVert X_c\mathbf{w} \rVert^2$. Số hạng thứ nhất không phụ thuộc vào $\mathbf{w}$, nên tổng khoảng cách nhỏ nhất và phương sai lớn nhất $\lVert X_c\mathbf{w} \rVert^2/(N - 1)$ đạt được tại cùng một $\mathbf{w}$.
3. Các hệ số tương quan là các hiệp phương sai của dữ liệu đã chuẩn hóa. Hai câu trả lời khác nhau khi các đặc trưng có đơn vị khác nhau hoặc có phương sai với độ lớn khác nhau, như các kết quả trên dữ liệu hoa diên vĩ gốc và đã chuẩn hóa cho thấy.
:::

## Gợi ý

::: hint exr:pca-covariance-psd
Với phần 3, $\mathbf{w}^{\mathsf T}S\mathbf{w} = 0$ buộc $X_c\mathbf{w} = \mathbf{0}$, và các thành phần của $X_c\mathbf{w}$ là các số $\mathbf{w} \cdot (\mathbf{x}_i - \mathbf{m})$.
:::

::: hint exr:pca-trace
Với phần 2, hãy quy tâm trước: trung bình của các hàng mới là $Q^{\mathsf T}\mathbf{m}$. Sau đó dùng $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.
:::

::: hint exr:pca-regression-slopes
Viết phương trình vectơ riêng $S(1, \mu) = \lambda(1, \mu)$ thành hai phương trình, rồi khử $\lambda$. Với phần 2, tính giá trị của tam thức bậc hai tại $b/a$ và tại $c/b$.
:::

::: hint exr:pca-uncorrelated
Các đặc trưng không tương quan nghĩa là $Q^{\mathsf T}SQ$ là ma trận đường chéo. Nhân bên trái với $Q$.
:::

::: hint exr:pca-eigenfaces
Nhân bên trái hai vế của $X_cX_c^{\mathsf T}\mathbf{u} = \mu\mathbf{u}$ với $X_c^{\mathsf T}$.
:::

::: hint exr:pca-history
So sánh bài toán đường thẳng gần nhất với bài toán phương sai lớn nhất thông qua @eq:pca-distance, lấy tổng trên mọi điểm.
:::
