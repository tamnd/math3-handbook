---
title: Cộng tuyến và hồi quy ridge
source: content/P2-statistics/10-least-squares-regression/07-ols-ridge.md
source_hash: "dd7244f1"
translator: agent
reviewed_by: ""
---

Khi hai biến hồi quy biến động cùng nhau, dữ liệu không thể tách các tác động của chúng. Phép khớp vẫn tốt, nhưng các hệ số trở nên kém ổn định: một thay đổi nhỏ trong dữ liệu đẩy hệ số này lên và hệ số kia xuống. Mục này đo vấn đề đó và đưa ra một cách khắc phục, một ước lượng chệch có sai số nhỏ hơn.

## Các cột cộng tuyến

Ma trận thiết kế có **đa cộng tuyến** khi các cột của nó gần phụ thuộc tuyến tính. Điều kiện về hạng của @def:ols-linear-model vẫn đúng, nhưng $X^{\mathsf T}X$ gần suy biến, và nghịch đảo của nó, chính là ma trận hiệp phương sai của $\hat{\boldsymbol{\beta}}$ sai khác thừa số $\sigma^2$, có các phần tử lớn. Theo ngôn ngữ của A1, giá trị kỳ dị nhỏ nhất của $X$ nhỏ, và tỉ số giữa giá trị kỳ dị lớn nhất và nhỏ nhất, tức số điều kiện của @def:condition-number, lớn.

@fig:ols-collinear cho thấy hiệu ứng này. Trong cả hai hình con, mô hình là $Y = 1 + x_1 + x_2 + \varepsilon$ với $n = 20$ và $\sigma = 1$, và mỗi điểm là cặp $(\hat\beta_1, \hat\beta_2)$ của một tập dữ liệu mô phỏng. Khi hai cột có hệ số tương quan $0.97$, đám mây điểm là một hình elip dài và hẹp dọc theo đường thẳng $\hat\beta_1 + \hat\beta_2 = 2$. Tổng của hai hệ số được xác định tốt, nhưng từng hệ số riêng lẻ thì không. Phương sai của $\hat\beta_1$ lớn gấp khoảng mười một lần so với khi các cột có hệ số tương quan $0.32$.

::: figure fig:ols-collinear {fig=p2-ols-collinear width=0.8}
Các ước lượng $(\hat\beta_1, \hat\beta_2)$ từ 200 tập dữ liệu mô phỏng, cùng hình elip 95% của phân phối chuẩn của chúng, cho hai thiết kế. (a) Các cột có hệ số tương quan $0.32$. (b) Các cột có hệ số tương quan $0.97$, và hình elip kéo dài dọc theo đường thẳng $\hat\beta_1 + \hat\beta_2 = 2$.
:::

## Sự phóng đại phương sai

Cộng tuyến làm một hệ số tốn kém bao nhiêu? Hồi quy cột $j$ của $X$ theo các cột khác, trong đó có cột hệ số chặn, và gọi $R_j^2$ là $R^2$ của phép khớp đó. Đặt $S_{jj} = \sum_i (x_{ij} - \bar x_j)^2$.

::: proposition prop:ols-vif (Sự phóng đại phương sai)
Trong mô hình của @def:ols-linear-model với một cột hệ số chặn, với mỗi biến hồi quy $j$ khác hệ số chặn,
$$ \operatorname{Var}\hat\beta_j = \frac{\sigma^2}{S_{jj}(1 - R_j^2)} . $$
:::

::: proof
Gọi $X_{-j}$ là $X$ khi bỏ cột $\mathbf{x}_j$, $H_{-j}$ là ma trận mũ của nó, và $\mathbf{u} = (I - H_{-j})\mathbf{x}_j$, phần dư của hồi quy $\mathbf{x}_j$ theo các cột khác. Khi đó $\mathbf{u} \ne \mathbf{0}$, vì $X$ có hạng $p$, và $\mathbf{u}$ nằm trong $C(X)$ và trực giao với $C(X_{-j})$. Viết $X\hat{\boldsymbol{\beta}} = X_{-j}\boldsymbol{\gamma} + \hat\beta_j\mathbf{x}_j$. Vì $\mathbf{e}$ trực giao với $C(X)$, ta có $\mathbf{u}^{\mathsf T}\mathbf{Y} = \mathbf{u}^{\mathsf T}X\hat{\boldsymbol{\beta}} = \hat\beta_j\mathbf{u}^{\mathsf T}\mathbf{x}_j = \hat\beta_j\lVert\mathbf{u}\rVert^2$. Vậy $\hat\beta_j = \frac{\mathbf{u}^{\mathsf T}\mathbf{Y}}{\lVert\mathbf{u}\rVert^2}$, và $\operatorname{Var}\hat\beta_j = \frac{\sigma^2}{\lVert\mathbf{u}\rVert^2}$. Cuối cùng $\lVert\mathbf{u}\rVert^2$ là tổng bình phương phần dư của hồi quy $\mathbf{x}_j$ theo $X_{-j}$, bằng $S_{jj}(1 - R_j^2)$ theo @prop:ols-r2-decomposition.
:::

::: lean prop:ols-vif
:::

Nếu cột $j$ trực giao với các cột khác sau khi quy tâm, thì $R_j^2$ sẽ bằng 0 và phương sai sẽ là $\frac{\sigma^2}{S_{jj}}$, như với một đường thẳng. Thừa số
$$ \operatorname{VIF}_j = \frac{1}{1 - R_j^2} $$
là **hệ số phóng đại phương sai** của biến hồi quy $j$. Giá trị 10 có nghĩa là cộng tuyến nhân phương sai lên 10 lần, và sai số chuẩn lên khoảng $3.2$ lần. Trong @fig:ols-collinear, $R_1^2 = 0.97^2$ ở hình con (b), nên hệ số này vào khoảng 20.

Với dự báo bên trong phạm vi của dữ liệu, cộng tuyến không gây hại. Với từng hệ số riêng lẻ, các hàng mà $x_1$ và $x_2$ không biến động cùng nhau sẽ có ích. Một lựa chọn khác là chấp nhận một độ chệch nhỏ.

## Hồi quy ridge

::: definition def:ols-ridge (Ước lượng ridge)
Cho $\lambda > 0$. Ước lượng **hồi quy ridge** là
$$ \hat{\boldsymbol{\beta}}_\lambda = (X^{\mathsf T}X + \lambda I_p)^{-1}X^{\mathsf T}\mathbf{Y} . $$
Nó là điểm cực tiểu duy nhất của $\lVert\mathbf{Y} - X\mathbf{b}\rVert^2 + \lambda\lVert\mathbf{b}\rVert^2$.
:::

::: lean def:ols-ridge
:::

Ma trận $X^{\mathsf T}X + \lambda I$ xác định dương, nên nó khả nghịch ngay cả khi $X$ có hạng nhỏ hơn. Số hạng phạt $\lambda\lVert\mathbf{b}\rVert^2$ kéo các hệ số về 0. Số hạng phạt phụ thuộc vào đơn vị của các cột, nên trong thực hành ta quy tâm $\mathbf{Y}$ và các cột, co giãn mỗi cột về cùng một độ dài, và không phạt hệ số chặn. Arthur Hoerl và Robert Kennard đề xuất phương pháp này năm 1970 [@hoerl1970].

Phân tích giá trị kỳ dị cho thấy số hạng phạt làm gì. Cho $X = UDV^{\mathsf T}$ với $U$ cỡ $n \times p$ có các cột trực chuẩn $\mathbf{u}_j$, $V$ trực giao với các cột $\mathbf{v}_j$, và $D = \operatorname{diag}(d_1, \dots, d_p)$ với $d_1 \ge \dots \ge d_p > 0$ (@thm:svd).

::: proposition prop:ols-ridge-svd (Hồi quy ridge trong tọa độ kỳ dị)
Với phân tích này,
$$ \hat{\boldsymbol{\beta}} = \sum_{j=1}^p \frac{\mathbf{u}_j^{\mathsf T}\mathbf{Y}}{d_j}\,\mathbf{v}_j , \qquad \hat{\boldsymbol{\beta}}_\lambda = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} \cdot \frac{\mathbf{u}_j^{\mathsf T}\mathbf{Y}}{d_j}\,\mathbf{v}_j . $$
:::

::: proof
Ở đây $X^{\mathsf T}X = VD^2V^{\mathsf T}$ và $X^{\mathsf T}X + \lambda I = V(D^2 + \lambda I)V^{\mathsf T}$, nên $(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}\mathbf{Y} = V(D^2 + \lambda I)^{-1}DU^{\mathsf T}\mathbf{Y}$. Đọc đẳng thức này theo từng cột. Đặt $\lambda = 0$ để có $\hat{\boldsymbol{\beta}}$.
:::

::: lean prop:ols-ridge-svd
:::

Vậy hồi quy ridge nhân thành phần của $\hat{\boldsymbol{\beta}}$ theo $\mathbf{v}_j$ với thừa số $\frac{d_j^2}{d_j^2 + \lambda}$. Thừa số này gần 1 khi $d_j$ lớn và gần 0 khi $d_j$ nhỏ. Các giá trị kỳ dị nhỏ ứng với những hướng mà dữ liệu nói được ít và $\hat{\boldsymbol{\beta}}$ có phương sai lớn, nên hồi quy ridge co mạnh nhất các hướng nhiễu.

## Độ chệch đổi lấy phương sai

Việc co có đáng với độ chệch của nó không? Đo một ước lượng $\mathbf{T}$ của $\boldsymbol{\beta}$ bằng sai số bình phương trung bình toàn phần $E\lVert\mathbf{T} - \boldsymbol{\beta}\rVert^2$, tổng các sai số bình phương trung bình của các phần tử của nó (@def:pest-mse). Với $\hat{\boldsymbol{\beta}}$, đại lượng này bằng $\sigma^2\operatorname{tr}(X^{\mathsf T}X)^{-1} = \sigma^2\sum_j d_j^{-2}$, lớn khi có một $d_j$ nhỏ.

::: theorem thm:ols-ridge-mse (Hồi quy ridge có thể tốt hơn bình phương tối thiểu)
Trong mô hình của @def:ols-linear-model, đặt $\boldsymbol{\theta} = V^{\mathsf T}\boldsymbol{\beta}$. Sai số bình phương trung bình toàn phần của ước lượng ridge là
$$ M(\lambda) = E\lVert\hat{\boldsymbol{\beta}}_\lambda - \boldsymbol{\beta}\rVert^2 = \sum_{j=1}^p \frac{\sigma^2 d_j^2 + \lambda^2\theta_j^2}{(d_j^2 + \lambda)^2} , \qquad \lambda \ge 0 . $$
Tồn tại $\lambda_0 > 0$ sao cho $M(\lambda) < M(0) = E\lVert\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}\rVert^2$ với mọi $0 < \lambda < \lambda_0$.
:::

::: proof
Ma trận $V$ trực giao, nên $\lVert\hat{\boldsymbol{\beta}}_\lambda - \boldsymbol{\beta}\rVert^2 = \sum_j (\mathbf{v}_j^{\mathsf T}\hat{\boldsymbol{\beta}}_\lambda - \theta_j)^2$. Theo @prop:ols-ridge-svd, $\mathbf{v}_j^{\mathsf T}\hat{\boldsymbol{\beta}}_\lambda = \frac{d_j}{d_j^2 + \lambda}\mathbf{u}_j^{\mathsf T}\mathbf{Y}$. Vì $\mathbf{u}_j^{\mathsf T}X\boldsymbol{\beta} = d_j\theta_j$, số $\mathbf{u}_j^{\mathsf T}\mathbf{Y}$ có kỳ vọng $d_j\theta_j$ và phương sai $\sigma^2$. Vậy thành phần $j$ có phương sai $\frac{\sigma^2 d_j^2}{(d_j^2 + \lambda)^2}$ và độ chệch $\frac{d_j^2\theta_j}{d_j^2 + \lambda} - \theta_j = -\frac{\lambda\theta_j}{d_j^2 + \lambda}$. Cộng phương sai với bình phương độ chệch (@thm:pest-bias-variance), rồi lấy tổng theo $j$. Hàm $M$ khả vi trên $[0, \infty)$. Đạo hàm của số hạng phương sai tại $\lambda = 0$ là $-\frac{2\sigma^2}{d_j^4}$, còn đạo hàm của số hạng độ chệch bằng 0, vì nó có thừa số $\lambda^2$. Vậy $M'(0) = -2\sigma^2\sum_j d_j^{-4} < 0$, và $M$ nhỏ hơn $M(0)$ trên một khoảng $(0, \lambda_0)$ nào đó.
:::

::: lean thm:ols-ridge-mse
:::

Định lý nói rằng với mọi $\boldsymbol{\beta}$ và $\sigma^2$, có một ước lượng ridge tốt hơn bình phương tối thiểu, nhưng $\lambda$ tốt nhất phụ thuộc vào chúng. @fig:ols-ridge-path cho thấy một trường hợp với ba biến hồi quy, hai trong số đó có hệ số tương quan $0.97$. Bình phương tối thiểu có sai số bình phương trung bình toàn phần $1.11$, và ước lượng ridge tốt nhất, gần $\lambda = 5$, có $0.10$. Trong thực hành, ta chọn $\lambda$ từ dữ liệu, chẳng hạn bằng kiểm định chéo (@sec:ols-model-choice). Hồi quy ridge không mâu thuẫn với định lý Gauss-Markov ở Chương 12, vì định lý đó chỉ so sánh các ước lượng không chệch.

::: figure fig:ols-ridge-path {fig=p2-ols-ridge-path width=0.8}
Hồi quy ridge cho một thiết kế mô phỏng với ba biến hồi quy đã co giãn, hai trong số đó tương quan mạnh, $\boldsymbol{\beta} = (1, 1, 1)$ và $\sigma = 1$. (a) Các ước lượng ridge của một tập dữ liệu theo $\log_{10}\lambda$. Ở bên trái, chúng là các ước lượng bình phương tối thiểu; khi $\lambda$ tăng, cả ba co về 0. (b) Sai số bình phương trung bình toàn phần chính xác, cùng hai thành phần của nó.
:::

::: pitfall pit:ols-ridge-scale (Hồi quy ridge phụ thuộc vào đơn vị)
Bình phương tối thiểu cho cùng các giá trị khớp dù đo bằng centimét hay mét. Hồi quy ridge thì không: một cột đo bằng mét có hệ số lớn gấp 100 lần so với khi đo bằng centimét, và số hạng phạt đối xử với nó khác đi. Hãy quy tâm và co giãn các cột trước khi khớp, và sau đó báo cáo các hệ số theo đơn vị ban đầu.
:::

::: check chk:ols-ridge
1. Một biến hồi quy có $R_j^2 = 0.9$. Hệ số phóng đại phương sai của nó là bao nhiêu?
2. $\hat{\boldsymbol{\beta}}_\lambda$ bằng gì khi $\lambda \to \infty$? Khi $\lambda \to 0$?
3. Trong tọa độ kỳ dị, một hướng có $d_j = 0.1$ và $\lambda = 1$. Hồi quy ridge nhân thành phần đó của $\hat{\boldsymbol{\beta}}$ với thừa số nào?
:::
