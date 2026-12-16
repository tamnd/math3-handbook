---
title: Lời giải
source: content/P2-statistics/10-least-squares-regression/solutions.md
source_hash: "19c75470"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ols-line
1. $\bar x = 1$, $\bar y = 2$, $S_{xx} = 2$ và $S_{xy} = 1$, nên hệ số góc là $0.5$, hệ số chặn là $2 - 0.5 = 1.5$, và đường thẳng là $y = 1.5 + 0.5x$.
2. Người con trai được dự báo cao hơn trung bình của các con trai $0.5 \cdot 14 = 7$ cm.
3. Hệ số chặn là $\bar y - \hat\beta_1\bar x$, nên đường thẳng nhận giá trị $\bar y$ tại $\bar x$.
:::

::: answer chk:ols-model
1. Các hàng là $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ và $(1, 2, 4)$. Hạng bằng 3, vì ba giá trị $x$ phân biệt xác định một hàm bậc hai.
2. Các giá trị khớp là các trung bình nhóm: 5, 5, 5, 8, 8, 8.
3. Mô hình thứ nhất thì không, vì nó không tuyến tính theo $\beta_1$. Mô hình thứ hai thì có, với biến hồi quy $e^{x_i}$.
:::

::: answer chk:ols-estimator
1. $X^{\mathsf T}X = \begin{bmatrix} 5 & 15 \\ 15 & 55 \end{bmatrix}$ và $X^{\mathsf T}\mathbf{y} = (20, 69)$. Ma trận nghịch đảo là $\frac{1}{50}\begin{bmatrix} 55 & -15 \\ -15 & 5 \end{bmatrix}$, và $\hat{\boldsymbol{\beta}} = \frac{1}{50}(1100 - 1035, -300 + 345) = (1.3, 0.9)$.
2. $(I - H)^2 = I - 2H + H^2 = I - H$, vì $H^2 = H$.
3. $\operatorname{tr} H = 4$, nên giá trị mũ trung bình là $\frac{4}{20} = 0.2$.
:::

::: answer chk:ols-moments
1. $\hat\beta_0 = \bar Y$, với phương sai $\frac{\sigma^2}{n}$, và $s^2$ là phương sai mẫu.
2. Năm lần treo tải ở 0 kg và năm lần ở 10 kg, cách này làm $S_{xx} = 250$ lớn nhất. Thiết kế này không thể kiểm tra rằng đáp ứng là tuyến tính ở khoảng giữa.
3. Giá trị khớp tại $x$ có phương sai $\sigma^2\big(\frac1n + \frac{(x - \bar x)^2}{S_{xx}}\big)$, nhỏ nhất tại $\bar x = 5.5$.
:::

::: answer chk:ols-inference
1. $t_2 = \frac{1.8}{0.6} = 3$, với $25 - 3 = 22$ bậc tự do.
2. Phương sai $\sigma^2(1 + q_0)$ của nó cộng phương sai của sai số mới vào phương sai $\sigma^2q_0$ của giá trị khớp.
3. Các phần 2 và 4 dùng $s^2 = \frac{\operatorname{RSS}}{n - p}$. Khi $p = n$, phép khớp đi qua mọi điểm, $\operatorname{RSS} = 0$, và không còn gì để ước lượng $\sigma^2$.
:::

::: answer chk:ols-diagnostics
1. $\frac{2p}{n} = 0.2$, và $0.45 > 0.2$, nên có.
2. $D_i = \frac{4}{2} \cdot \frac{0.5}{0.5} = 2$.
3. Với một đường thẳng, $R^2 = r^2$, và hệ số tương quan đối xứng theo $x$ và $y$.
:::

::: answer chk:ols-ridge
1. $\frac{1}{1 - 0.9} = 10$.
2. Nó tiến tới $\mathbf{0}$ khi $\lambda \to \infty$, và tới $\hat{\boldsymbol{\beta}}$ khi $\lambda \to 0$.
3. Theo hệ số $\frac{d_j^2}{d_j^2 + \lambda} = \frac{0.01}{1.01} \approx 0.0099$: thành phần đó gần như biến mất.
:::

::: answer chk:ols-model-choice
1. $\bar R^2 = 1 - 0.40 \cdot \frac{39}{35} = 0.554$.
2. $\frac{0.3}{1 - 0.9} = 3$.
3. Mỗi số hạng $\frac{e_i^2}{(1 - h_{ii})^2}$ ít nhất bằng $e_i^2$, vì $0 \le h_{ii} < 1$.
:::

::: answer chk:ols-computing
1. Khoảng 12 trong 16 chữ số với hệ phương trình chuẩn, vì $\kappa(X^{\mathsf T}X) = 10^{12}$, và khoảng 6 với QR.
2. $X^{\mathsf T}X = VD^2V^{\mathsf T}$, nên các giá trị kỳ dị của nó là các $d_j^2$, và tỉ số giữa giá trị lớn nhất và nhỏ nhất bị bình phương.
3. $\sum_i h_{ii}$ là tổng bình phương các phần tử của $Q_1$, tức là $\operatorname{tr}(Q_1^{\mathsf T}Q_1) = \operatorname{tr} I_p = p$.
:::

## Bài tập

::: solution exr:ols-five-points
1. $\bar x = 2$, $\bar y = 5$, $S_{xx} = 10$ và $S_{xy} = 17$, nên $\hat\beta_1 = 1.7$, $\hat\beta_0 = 5 - 3.4 = 1.6$, và đường thẳng là $y = 1.6 + 1.7x$.
2. Các giá trị khớp là $1.6, 3.3, 5.0, 6.7, 8.4$, và các phần dư là $0.4, -0.3, 0, -0.7, 0.6$. Tổng của chúng bằng 0, và $\sum_i x_ie_i = 0 - 0.3 + 0 - 2.1 + 2.4 = 0$.
3. $\operatorname{RSS} = 0.16 + 0.09 + 0 + 0.49 + 0.36 = 1.10$ và $s^2 = \frac{1.10}{3} = 0.367$.
:::

::: solution exr:ols-design
1. Các hàng là $(1, 0, 0)$ hai lần, $(1, 1, 0)$ hai lần và $(1, 0, 1)$ hai lần. Hạng bằng 3.
2. Các hàng là $(1, 1, 0, 0)$, $(1, 0, 1, 0)$ và $(1, 0, 0, 1)$, mỗi hàng hai lần. Ba biến chỉ thị cộng lại bằng cột thứ nhất, nên hạng bằng 3, không phải 4.
3. Một cột $(1, 2, 3, 4, 5, 6)$, có hạng 1.

Mô hình 2 rơi vào bẫy biến chỉ thị của @pit:ols-dummy-trap, và không có ước lượng duy nhất.
:::

::: solution exr:ols-r-squared
1. $\operatorname{TSS} = 9 + 4 + 0 + 1 + 16 = 30$ và $R^2 = 1 - \frac{1.1}{30} = 0.963$. Ngoài ra $r = \frac{17}{\sqrt{10 \cdot 30}} = 0.981$ và $r^2 = 0.963$.
2. $\bar R^2 = 1 - \frac{1.1/3}{30/4} = 0.951$.
3. $R^2 = 1 - \frac{0.457}{30} = 0.985$ và $\bar R^2 = 1 - \frac{0.457/2}{30/4} = 0.970$. Thước đo thứ hai cũng tăng, nên nó ưa đường cong hơn. Với năm điểm, đây là một bằng chứng yếu.
:::

::: solution exr:ols-hat-projection
1. $(X^{\mathsf T}X)^{-1}$ đối xứng, nên $H^{\mathsf T} = H$. $H^2 = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H$, và $HX = X$ theo cùng cách. $\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T}X)^{-1}X^{\mathsf T}X\big) = \operatorname{tr} I_p = p$.
2. $(I - H)^{\mathsf T} = I - H$, $(I - H)^2 = I - 2H + H^2 = I - H$, và $\operatorname{tr}(I - H) = n - p$.
3. $X^{\mathsf T}\mathbf{e} = X^{\mathsf T}(I - H)\mathbf{Y} = (X - HX)^{\mathsf T}\mathbf{Y} = \mathbf{0}$. Khi có một cột hệ số chặn, tổng các phần dư bằng 0.
:::

::: solution exr:ols-covariance
1. $\operatorname{Cov}(\hat{\boldsymbol{\beta}}, \mathbf{e}) = (X^{\mathsf T}X)^{-1}X^{\mathsf T}(\sigma^2I)(I - H) = \sigma^2(X^{\mathsf T}X)^{-1}(X - HX)^{\mathsf T} = 0$.
2. Với một đường thẳng, $(X^{\mathsf T}X)^{-1} = \frac{1}{nS_{xx}}\begin{bmatrix} \sum x_i^2 & -\sum x_i \\ -\sum x_i & n \end{bmatrix}$, và phần tử $(1, 2)$ nhân với $\sigma^2$ bằng $-\frac{\bar x\sigma^2}{S_{xx}}$.
3. Đúng khi $\bar x = 0$. Trong @fig:ols-sampling, $\bar x = 5.5 > 0$: các đường thẳng xoay quanh một điểm gần $x = 5.5$, nên một đường dốc hơn cắt trục $x = 0$ ở vị trí thấp hơn.
:::

::: solution exr:ols-rss-mean
1. $\mathbf{Y}^{\mathsf T}A\mathbf{Y} = \operatorname{tr}(A\mathbf{Y}\mathbf{Y}^{\mathsf T})$ và $E\,\mathbf{Y}\mathbf{Y}^{\mathsf T} = \Sigma + \boldsymbol{\mu}\boldsymbol{\mu}^{\mathsf T}$.
2. Lấy $A = I - H$, $\Sigma = \sigma^2I$ và $\boldsymbol{\mu} = X\boldsymbol{\beta}$. Khi đó $\operatorname{tr}(A\Sigma) = (n - p)\sigma^2$ và $(I - H)X\boldsymbol{\beta} = \mathbf{0}$.
3. Không. Hàm căn bậc hai lõm ngặt, nên $E s < \sqrt{E s^2} = \sigma$ trừ khi $s$ là hằng số.
:::

::: solution exr:ols-slope-interval
1. $s = \sqrt{0.367} = 0.606$ và $\operatorname{se}_1 = \frac{s}{\sqrt{S_{xx}}} = \frac{0.606}{\sqrt{10}} = 0.192$.
2. $1.7 \pm 3.182 \cdot 0.192 = 1.7 \pm 0.61$, tức $[1.09, 2.31]$.
3. $t = \frac{1.7 - 2}{0.192} = -1.57$, và $|t| < 3.182$. Giá trị 2 nằm trong khoảng, nên nó phù hợp với dữ liệu.
:::

::: solution exr:ols-line-hat-values
1. Với ma trận nghịch đảo của @exr:ols-covariance, $h_{ii} = \frac{\sum_j x_j^2 - 2x_i\sum_j x_j + nx_i^2}{nS_{xx}}$. Thay $\sum_j x_j^2 = S_{xx} + n\bar x^2$ để có công thức.
2. $h_{ii} = 0.2 + \frac{(x_i - 2)^2}{10}$ cho $0.6, 0.3, 0.2, 0.3, 0.6$, với tổng bằng 2.
3. $C(X)$ chứa $\mathbf{1}$, nên $H - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$ là phép chiếu trực giao lên phần của $C(X)$ trực giao với $\mathbf{1}$. Các phần tử đường chéo $h_{ii} - \frac1n$ của nó là các bình phương độ dài, nên chúng ít nhất bằng 0.
:::

::: hint exr:ols-compute
1. Hãy chờ đợi một sai số tương đối khoảng $10^{-6}$ từ `Fit` và lớn hơn 1 từ `NormalEquations`, như trong @ex:ols-ill-conditioned.
2. Cả hai phương pháp cho khoảng 14 chữ số đúng, vì $\kappa = 14.7$.
3. Hai cột CV khớp nhau đến sai số làm tròn. Trong các lần chạy của chúng tôi, bậc 3 thường có CV nhỏ nhất, chứ không phải bậc thật 4: trên $[10, 11]$, một đa thức bậc ba xấp xỉ $x^4$ với sai lệch không quá $0.008$, nhỏ hơn nhiều so với nhiễu.
:::

::: solution exr:ols-delete-one-sm
1. Nhân $A - \mathbf{x}\mathbf{x}^{\mathsf T}$ với vế phải, và dùng sự kiện $\mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}$ là một số.
2. Đặt $h = \mathbf{x}_i^{\mathsf T}A^{-1}\mathbf{x}_i$, và dùng $X^{\mathsf T}\mathbf{Y} = A\hat{\boldsymbol{\beta}}$. Tích bằng $\hat{\boldsymbol{\beta}} - A^{-1}\mathbf{x}_iY_i + \frac{A^{-1}\mathbf{x}_i(\hat Y_i - hY_i)}{1 - h} = \hat{\boldsymbol{\beta}} - \frac{A^{-1}\mathbf{x}_i(Y_i - \hat Y_i)}{1 - h}$.
3. Nhân với $\mathbf{x}_i^{\mathsf T}$: $Y_i - \hat y_{(i)} = e_i + \frac{h_{ii}e_i}{1 - h_{ii}} = \frac{e_i}{1 - h_{ii}}$. Bình phương, cộng lại và chia cho $n$.
:::

::: solution exr:ols-inference-rotation
1. $\mathbf{W} \sim \mathcal{N}_n(Q^{\mathsf T}X\boldsymbol{\beta}, \sigma^2Q^{\mathsf T}Q) = \mathcal{N}_n(Q^{\mathsf T}X\boldsymbol{\beta}, \sigma^2I)$ theo @thm:sdist-mvn-affine. Vì $Q_1^{\mathsf T}X = R$ và $Q_2^{\mathsf T}X = 0$, các trung bình là $R\boldsymbol{\beta}$ rồi đến $n - p$ số 0.
2. $X^{\mathsf T}X = R^{\mathsf T}R$ và $X^{\mathsf T}\mathbf{Y} = R^{\mathsf T}Q_1^{\mathsf T}\mathbf{Y}$. Ngoài ra $H = Q_1Q_1^{\mathsf T}$, nên $I - H = Q_2Q_2^{\mathsf T}$, và $\lVert(I - H)\mathbf{Y}\rVert = \lVert Q_2^{\mathsf T}\mathbf{Y}\rVert$.
3. $\hat{\boldsymbol{\beta}}$ phụ thuộc vào $p$ phần tử đầu của $\mathbf{W}$ còn $\operatorname{RSS}$ phụ thuộc vào $n - p$ phần tử cuối, và chúng độc lập. $\frac{\operatorname{RSS}}{\sigma^2}$ là tổng bình phương của $n - p$ biến chuẩn tắc.
:::

::: solution exr:ols-indicator-t
1. Đặt $n = n_1 + n_2$. $X^{\mathsf T}X = \begin{bmatrix} n & n_2 \\ n_2 & n_2 \end{bmatrix}$ và $X^{\mathsf T}\mathbf{y} = (\sum_i y_i, \sum_{\text{nhóm 2}} y_i)$. Giải hệ cho kết quả.
2. Các giá trị khớp là các trung bình nhóm, nên $\operatorname{RSS} = (n_1 - 1)s_1^2 + (n_2 - 1)s_2^2$, với $n - 2$ bậc tự do.
3. Phần tử $(2, 2)$ của $(X^{\mathsf T}X)^{-1}$ là $\frac{n}{n_1n_2} = \frac{1}{n_1} + \frac{1}{n_2}$. Trong @ex:ols-indicator, $s = 1$ và $t_1 = \frac{3}{\sqrt{2/3}} = 3.67$.
:::

::: solution exr:ols-ridge-svd
1. Thiết kế xếp chồng có ma trận Gram $X^{\mathsf T}X + \lambda I$ và tích với đáp ứng bằng $X^{\mathsf T}\mathbf{Y}$.
2. $S_\lambda = UD(D^2 + \lambda I)^{-1}DU^{\mathsf T}$, và $\operatorname{tr}(UMU^{\mathsf T}) = \operatorname{tr} M$. Các giới hạn là $p$ và 0: vết đếm số tham số hiệu dụng.
:::

::: solution exr:ols-add-column
1. Mọi $X_1\mathbf{b}$ đều bằng $X_2(\mathbf{b}, 0)$, nên cực tiểu trên tập lớn hơn không lớn hơn.
2. Đặt $\tilde{\mathbf{z}} = (I - H_1)\mathbf{z} \ne \mathbf{0}$. Khi đó $C(X_2)$ là $C(X_1)$ cộng với đường thẳng của $\tilde{\mathbf{z}}$, trực giao với nó, và $\operatorname{RSS}_2 = \operatorname{RSS}_1 - \frac{(\mathbf{e}_1^{\mathsf T}\tilde{\mathbf{z}})^2}{\lVert\tilde{\mathbf{z}}\rVert^2}$.
3. $R^2 = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}}$ không giảm. $\bar R^2$ có thể giảm, vì thừa số $\frac{n - 1}{n - p}$ tăng theo $p$.
:::

::: solution exr:ols-legendre
1. $\sum_i(y_i - \mu)^2$ có đạo hàm $-2\sum_i(y_i - \mu)$, bằng 0 tại $\bar y$.
2. Gradient theo $\mathbf{c}$ là $-2\sum_i(\mathbf{p}_i - \mathbf{c})$, bằng $\mathbf{0}$ tại trung bình của các điểm.
3. $\ell(\boldsymbol{\beta}, \sigma^2) = -\frac n2\log(2\pi\sigma^2) - \frac{\lVert\mathbf{y} - X\boldsymbol{\beta}\rVert^2}{2\sigma^2}$. Với mỗi $\sigma^2$, nó lớn nhất tại $\hat{\boldsymbol{\beta}}$. Khi đó $\hat\sigma^2 = \frac{\operatorname{RSS}}{n} = \frac{n - p}{n}s^2$, một ước lượng chệch về phía thấp.
:::

::: solution exr:ols-galton
1. Gọi $P$ là chiều cao trung bình của cha mẹ và $C$ là chiều cao của con. $\operatorname{Var} P = \frac{\sigma^2}{2}$ và $\operatorname{Cov}(C, P) = \rho\sigma^2$, nên hệ số góc là $2\rho$, và $\rho = \frac13$ cho $\frac23$.
2. $\frac{\operatorname{Cov}(C, P)}{\operatorname{Var} C} = \rho = \frac13$.
3. $\frac{\rho\sigma^2}{\sigma \cdot \sigma/\sqrt2} = \sqrt2\rho \approx 0.47$, lớn hơn $\rho$: trung bình của hai người cha mẹ dự báo tốt hơn một người.
:::

::: solution exr:ols-cook
1. Theo phần 1 của @thm:ols-normal-inference và @thm:sdist-projection-chi-squared, $\frac{1}{\sigma^2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) \sim \chi^2(p)$. Theo các phần 2 và 3, nó độc lập với $\frac{(n - p)s^2}{\sigma^2} \sim \chi^2(n - p)$. Tỉ số của chúng, nhân với $\frac{n - p}{p}$, có phân phối $F(p, n - p)$.
2. $D_i$ là vế trái của bất đẳng thức tại $\mathbf{b} = \hat{\boldsymbol{\beta}}_{(i)}$, chia cho $ps^2$.
3. Không có điểm nào: $D_i$ lớn nhất là $0.39 < 0.881$.
:::
