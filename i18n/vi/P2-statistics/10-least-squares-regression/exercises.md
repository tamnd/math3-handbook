---
title: Bài tập
source: content/P2-statistics/10-least-squares-regression/exercises.md
source_hash: "7132293a"
translator: agent
reviewed_by: ""
---

::: exercise exr:ols-five-points {level=1}
Sara đo chiều dài $y$ của một chồi cây, tính bằng cm, vào các ngày $x = 0, 1, 2, 3, 4$, và nhận được $y = 2, 3, 5, 6, 9$.

1. Tìm đường bình phương tối thiểu.
2. Tìm các giá trị khớp và các phần dư. Kiểm tra rằng tổng các phần dư bằng 0 và $\sum_i x_i e_i = 0$.
3. Tìm $\operatorname{RSS}$ và $s^2$.
:::

::: exercise exr:ols-design {level=1}
Viết ma trận thiết kế của mỗi mô hình, với hai quan sát cho mỗi loại, và tìm hạng của nó.

1. Ba nhóm $A$, $B$, $C$, với một hệ số chặn và các biến chỉ thị cho $B$ và $C$.
2. Cũng các nhóm đó, với một hệ số chặn và các biến chỉ thị cho cả ba nhóm.
3. Một đường thẳng đi qua gốc tọa độ, $Y_i = \beta x_i + \varepsilon_i$, với $x = 1, 2, 3, 4, 5, 6$.

Mô hình nào không có ước lượng bình phương tối thiểu duy nhất?
:::

::: exercise exr:ols-r-squared {level=1}
Dùng dữ liệu của @exr:ols-five-points.

1. Tìm $\operatorname{TSS}$ và $R^2$, và kiểm tra rằng $R^2 = r^2$.
2. Tìm $\bar R^2$.
3. Sara thêm cột $x^2$, và $\operatorname{RSS}$ giảm xuống $0.457$. Tìm $R^2$ và $\bar R^2$ mới. Theo thước đo thứ hai, cột mới có giúp ích không?
:::

::: exercise exr:ols-hat-projection {level=2}
Cho $X$ là ma trận $n \times p$ có hạng $p$, và $H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$.

1. Chứng tỏ rằng $H^{\mathsf T} = H$, $H^2 = H$, $HX = X$ và $\operatorname{tr} H = p$.
2. Chứng tỏ rằng $I - H$ có hai tính chất đầu tiên đó, và $\operatorname{tr}(I - H) = n - p$.
3. Chứng tỏ rằng $X^{\mathsf T}\mathbf{e} = \mathbf{0}$. Điều này nói lên gì khi $X$ có một cột hệ số chặn?
:::

::: exercise exr:ols-covariance {level=2}
Giả sử mô hình của @def:ols-linear-model.

1. Chứng tỏ rằng $\operatorname{Cov}(\hat{\boldsymbol{\beta}}, \mathbf{e}) = 0$.
2. Với một đường thẳng, chứng tỏ rằng $\operatorname{Cov}(\hat\beta_0, \hat\beta_1) = -\frac{\bar x \sigma^2}{S_{xx}}$.
3. Khi nào $\hat\beta_0$ và $\hat\beta_1$ không tương quan? Giải thích lý do bằng @fig:ols-sampling.
:::

::: exercise exr:ols-rss-mean {level=2}
1. Chứng tỏ rằng $E\big(\mathbf{Y}^{\mathsf T}A\mathbf{Y}\big) = \operatorname{tr}(A\Sigma) + \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu}$ với một ma trận cố định $A$, khi $\mathbf{Y}$ có trung bình $\boldsymbol{\mu}$ và hiệp phương sai $\Sigma$.
2. Suy ra rằng $E \operatorname{RSS} = (n - p)\sigma^2$, không cần giả thiết phân phối chuẩn.
3. $s$ có phải là một ước lượng không chệch của $\sigma$ không? Dùng bất đẳng thức Jensen.
:::

::: exercise exr:ols-slope-interval {level=2}
Dùng dữ liệu của @exr:ols-five-points với mô hình tuyến tính có sai số phân phối chuẩn.

1. Tìm sai số chuẩn của $\hat\beta_1$.
2. Tìm một khoảng tin cậy 95% cho $\beta_1$, với $t_{3, 0.025} = 3.182$.
3. Mức tăng trưởng 2 cm mỗi ngày có phù hợp với dữ liệu không? Tính thống kê $t$ cho $\beta_1 = 2$.
:::

::: exercise exr:ols-line-hat-values {level=2}
1. Với một đường thẳng có hệ số chặn, chứng tỏ rằng $h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}}$.
2. Tìm các giá trị mũ của thiết kế $x = 0, 1, 2, 3, 4$, và kiểm tra rằng tổng của chúng bằng 2.
3. Chứng tỏ rằng $h_{ii} \ge \frac1n$ với mọi thiết kế có một cột hệ số chặn.
:::

::: exercise exr:ols-compute {level=2 compute=true}
Dùng gói `examples/P2/regress`.

1. Dựng thiết kế của @ex:ols-ill-conditioned bằng `Poly`, đặt $\mathbf{y} = X\mathbf{1}$, và so sánh các ước lượng của `Fit` và `NormalEquations` với giá trị thật $\mathbf{1}$.
2. Lặp lại với các lũy thừa của $t = \frac{x - \bar x}{s_x}$ thay cho các lũy thừa của $x$, và $\mathbf{y} = X_t\mathbf{1}$ với thiết kế mới $X_t$.
3. Thêm nhiễu phân phối chuẩn với $\sigma = 0.1$ và một hạt giống cố định, và so sánh `LOOCV` với `BruteLOOCV` cho các bậc từ 1 đến 6. Bậc nào có CV nhỏ nhất?
:::

::: exercise exr:ols-delete-one-sm {level=3}
Bài tập này chứng minh @lem:ols-delete-one theo một cách thứ hai. Đặt $A = X^{\mathsf T}X$.

1. Chứng minh công thức Sherman-Morrison: nếu $A$ khả nghịch và $1 - \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x} \ne 0$, thì $(A - \mathbf{x}\mathbf{x}^{\mathsf T})^{-1} = A^{-1} + \frac{A^{-1}\mathbf{x}\mathbf{x}^{\mathsf T}A^{-1}}{1 - \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
2. Dùng $\hat{\boldsymbol{\beta}}_{(i)} = (A - \mathbf{x}_i\mathbf{x}_i^{\mathsf T})^{-1}(X^{\mathsf T}\mathbf{Y} - \mathbf{x}_iY_i)$ để có công thức thứ nhất của bổ đề.
3. Suy ra @thm:ols-loocv-shortcut.
:::

::: exercise exr:ols-inference-rotation {level=3}
Bài tập này chứng minh @thm:ols-normal-inference bằng một phép quay. Cho $X = Q_1R$, và bổ sung $Q_1$ thành một ma trận trực giao $Q = [Q_1 \ Q_2]$. Giả sử các sai số có phân phối chuẩn, và đặt $\mathbf{W} = Q^{\mathsf T}\mathbf{Y}$.

1. Chứng tỏ rằng các phần tử của $\mathbf{W}$ độc lập và có phân phối chuẩn với phương sai $\sigma^2$, và tìm các trung bình của chúng.
2. Chứng tỏ rằng $\hat{\boldsymbol{\beta}} = R^{-1}Q_1^{\mathsf T}\mathbf{Y}$ và $\operatorname{RSS} = \lVert Q_2^{\mathsf T}\mathbf{Y}\rVert^2$.
3. Suy ra các phần 1 đến 3 của định lý.
:::

::: exercise exr:ols-indicator-t {level=3}
Lấy hai nhóm có cỡ $n_1$ và $n_2$, cột hệ số chặn và biến chỉ thị của nhóm 2.

1. Chứng tỏ rằng $\hat\beta_0 = \bar y_1$ và $\hat\beta_1 = \bar y_2 - \bar y_1$.
2. Chứng tỏ rằng $s^2$ là phương sai gộp $\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}$.
3. Chứng tỏ rằng $t_1$ là thống kê $t$ hai mẫu $\frac{\bar y_2 - \bar y_1}{s\sqrt{1/n_1 + 1/n_2}}$. Kiểm tra với @ex:ols-indicator.
:::

::: exercise exr:ols-ridge-svd {level=3}
Cho $X = UDV^{\mathsf T}$ là một SVD rút gọn với $d_1 \ge \dots \ge d_p > 0$.

1. Chứng tỏ rằng $\hat{\boldsymbol{\beta}}_\lambda$ là ước lượng bình phương tối thiểu với thiết kế $\begin{bmatrix} X \\ \sqrt\lambda I \end{bmatrix}$ và đáp ứng $(\mathbf{Y}, \mathbf{0})$.
2. Các giá trị khớp của ridge là $S_\lambda\mathbf{Y}$ với $S_\lambda = X(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}$. Chứng tỏ rằng $\operatorname{tr} S_\lambda = \sum_j \frac{d_j^2}{d_j^2 + \lambda}$, và tìm các giới hạn của nó khi $\lambda \to 0$ và $\lambda \to \infty$.
:::

::: exercise exr:ols-add-column {level=3}
Cho $X_1$ là một ma trận thiết kế, và $X_2 = [X_1 \ \mathbf{z}]$ là một ma trận thiết kế có thêm một cột.

1. Chứng tỏ rằng $\operatorname{RSS}_2 \le \operatorname{RSS}_1$, từ định nghĩa của bình phương tối thiểu.
2. Chứng tỏ rằng đẳng thức xảy ra khi và chỉ khi vectơ phần dư của $X_1$ trực giao với phần của $\mathbf{z}$ trực giao với $C(X_1)$.
3. Suy ra rằng $R^2$ không bao giờ giảm khi thêm một cột. $\bar R^2$ có thể giảm không?
:::

::: exercise exr:ols-legendre {level=4 source=legendre1805}
Năm 1805, Adrien-Marie Legendre công bố phương pháp bình phương tối thiểu trong một phụ lục của một cuốn sách về quỹ đạo của sao chổi [@legendre1805]. Ông nhận xét rằng trung bình cộng và trọng tâm là những trường hợp riêng. Năm 1809, Carl Friedrich Gauss đưa ra một lý do xác suất cho phương pháp này, và nói rằng ông đã dùng nó từ năm 1795 [@gauss1809; @stigler1981].

1. Chứng tỏ rằng ước lượng bình phương tối thiểu của $\mu$ từ $y_i = \mu + \varepsilon_i$ là $\bar y$.
2. Chứng tỏ rằng điểm $\mathbf{c}$ cực tiểu hóa $\sum_i \lVert\mathbf{p}_i - \mathbf{c}\rVert^2$ với các điểm $\mathbf{p}_1, \dots, \mathbf{p}_n$ của $\mathbb{R}^3$ là trọng tâm của chúng.
3. Chứng tỏ rằng dưới mô hình tuyến tính có sai số phân phối chuẩn, ước lượng hợp lý cực đại của $\boldsymbol{\beta}$ (@def:mle-mle) chính là ước lượng bình phương tối thiểu. Tìm MLE của $\sigma^2$, và so sánh nó với $s^2$.
:::

::: exercise exr:ols-galton {level=4 source=galton1886}
Galton nhận thấy rằng “the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage”, tức độ lệch chiều cao của con cái trung bình bằng hai phần ba độ lệch chiều cao trung bình của cha mẹ [@galton1886]. Chiều cao trung bình của cha mẹ là trung bình chiều cao của hai người. Giả sử cha, mẹ và con có cùng độ lệch chuẩn $\sigma$, cha và mẹ độc lập, và con có hệ số tương quan $\rho$ với mỗi người.

1. Chứng tỏ rằng hệ số góc của hồi quy chiều cao con theo chiều cao trung bình của cha mẹ là $2\rho$. Giá trị $\rho$ nào cho hai phần ba của Galton?
2. Tìm hệ số góc của hồi quy chiều cao trung bình của cha mẹ theo chiều cao con.
3. Tìm hệ số tương quan giữa chiều cao con và chiều cao trung bình của cha mẹ. Nó có lớn hơn $\rho$ không?
:::

::: exercise exr:ols-cook {level=4 source=cook1977}
R. Dennis Cook xây dựng thước đo của ông dựa trên các ellipsoid tin cậy cho $\boldsymbol{\beta}$ [@cook1977]. Giả sử mô hình tuyến tính có sai số phân phối chuẩn.

1. Chứng tỏ rằng $\{\mathbf{b} : (\mathbf{b} - \hat{\boldsymbol{\beta}})^{\mathsf T}X^{\mathsf T}X(\mathbf{b} - \hat{\boldsymbol{\beta}}) \le p s^2 F_{p, n-p, \alpha}\}$ là một tập tin cậy mức $1 - \alpha$, trong đó $P(F > F_{p, n-p, \alpha}) = \alpha$ với $F \sim F(p, n - p)$. Dùng @thm:ols-normal-inference.
2. Chứng tỏ rằng $\hat{\boldsymbol{\beta}}_{(i)}$ nằm trên biên của ellipsoid mức $1 - \alpha$ đúng khi $D_i = F_{p, n-p, \alpha}$.
3. Với chiếc lò xo, $F_{2, 3, 0.5} = 0.881$. Những điểm nào đẩy $\hat{\boldsymbol{\beta}}$ ra ngoài ellipsoid 50%?
:::

## Cùng trao đổi

- Trẻ ngủ nhiều hơn thì đạt điểm cao hơn. Bạn sẽ thêm những cột nào trước khi tin rằng giấc ngủ có ích?
- Hồi quy ridge từ bỏ tính không chệch để đổi lấy một sai số bình phương trung bình nhỏ hơn. Khi nào bạn chấp nhận một ước lượng chệch, và khi nào thì không?
- Một đồng nghiệp chọn bậc của một đa thức bằng kiểm định chéo rồi báo cáo các khoảng tin cậy của phép khớp được chọn. Hãy giải thích @pit:ols-select-then-test cho người đó, và đề xuất một kế hoạch tốt hơn.
