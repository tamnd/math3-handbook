---
title: Suy luận khi sai số có phân phối chuẩn
source: content/P2-statistics/10-least-squares-regression/05-ols-inference.md
source_hash: "21972666"
translator: agent
reviewed_by: ""
---

Một sai số chuẩn cho biết một ước lượng thường cách giá trị thật bao xa. Để biến nó thành một khoảng có độ phủ đã biết, ta cần phân phối của ước lượng, không chỉ phương sai của nó. Khi sai số có phân phối chuẩn, các phân phối này chính xác với mọi $n$. Mục này chứng minh chúng bằng định lý về phép chiếu của Chương 2, và xây dựng ba loại khoảng.

## Phân phối của các ước lượng

::: theorem thm:ols-normal-inference (Suy luận trong mô hình tuyến tính chuẩn)
Giả sử có mô hình của @def:ols-linear-model với sai số phân phối chuẩn, và gọi $c_{jj}$ là phần tử $(j, j)$ của $(X^{\mathsf T}X)^{-1}$. Khi đó

1. $\hat{\boldsymbol{\beta}} \sim \mathcal{N}_p\big(\boldsymbol{\beta}, \sigma^2(X^{\mathsf T}X)^{-1}\big)$;
2. $\frac{(n - p)s^2}{\sigma^2} = \frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$;
3. $\hat{\boldsymbol{\beta}}$ và $s^2$ độc lập;
4. với mỗi $j$, $T_j = \frac{\hat\beta_j - \beta_j}{s\sqrt{c_{jj}}} \sim t(n - p)$.
:::

::: proof
Đặt $\mathbf{Z} = \frac{\boldsymbol{\varepsilon}}{\sigma}$, một vectơ chuẩn tắc của $\mathbb{R}^n$.

1. Ước lượng $\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} + A\boldsymbol{\varepsilon}$, với $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$, là một ảnh afin của một vectơ chuẩn. Theo @thm:sdist-mvn-affine, nó có phân phối chuẩn, với kỳ vọng và hiệp phương sai của @thm:ols-moments.
2. Ma trận mũ là ma trận chiếu lên $C(X)$, một không gian con có số chiều $p$, với $1 \le p < n$. Theo chứng minh của @prop:ols-rss-expectation, $\frac{\operatorname{RSS}}{\sigma^2} = \lVert (I - H)\mathbf{Z} \rVert^2$. Theo @thm:sdist-projection-chi-squared với $P = H$, đại lượng này có phân phối $\chi^2(n - p)$.
3. Vì $X^{\mathsf T}H = X^{\mathsf T}$, ta có $A = AH$, nên $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} = \sigma A H\mathbf{Z}$ là một hàm của $H\mathbf{Z}$. Còn $s^2$ là một hàm của $(I - H)\mathbf{Z}$. Cùng định lý đó nói rằng $H\mathbf{Z}$ và $(I - H)\mathbf{Z}$ độc lập, nên các hàm của chúng độc lập.
4. Theo phần 1, $U = \frac{\hat\beta_j - \beta_j}{\sigma\sqrt{c_{jj}}} \sim \mathcal{N}(0, 1)$. Đặt $V = \frac{(n - p)s^2}{\sigma^2}$. Khi đó $T_j = \frac{U}{\sqrt{V/(n - p)}}$, với $U$ và $V$ độc lập theo phần 3, và $V \sim \chi^2(n - p)$ theo phần 2. Đây là phân phối $t$ của @def:sdist-t.
:::

::: lean thm:ols-normal-inference
:::

Phần 4 là dạng hồi quy của trung bình chuẩn hóa Student của một mẫu chuẩn (@cor:sdist-t-normal-sample). Tham số chưa biết $\sigma$ bị triệt tiêu, với cái giá là các đuôi nặng hơn của $t(n - p)$.

## Khoảng tin cậy và kiểm định cho một hệ số

Gọi $t_{k, \alpha/2}$ là điểm có $P(T > t_{k, \alpha/2}) = \frac\alpha2$ với $T \sim t(k)$. Phần 4 cho $P\big(|T_j| \le t_{n-p, \alpha/2}\big) = 1 - \alpha$, và giải theo $\beta_j$ ta được [[confidence-interval|khoảng tin cậy]]
$$ \hat\beta_j \pm t_{n-p, \alpha/2} \, \operatorname{se}_j , \qquad \operatorname{se}_j = s\sqrt{c_{jj}} , $$ {#eq:ols-coef-interval}
khoảng này phủ $\beta_j$ với xác suất $1 - \alpha$.

Để kiểm định xem biến hồi quy $j$ có tác động nào không, khi đã có các biến khác, so sánh $t_j = \frac{\hat\beta_j}{\operatorname{se}_j}$ với $t_{n-p, \alpha/2}$. [[null-hypothesis|Giả thuyết]] $\beta_j = 0$ bị bác bỏ ở [[significance-level|mức]] $\alpha$ khi và chỉ khi 0 nằm ngoài @eq:ols-coef-interval. Các chương trình hồi quy in ra $t_j$ và [[p-value|giá trị p]] $2P(T > |t_j|)$, với $T \sim t(n - p)$, bên cạnh mỗi hệ số. Chương 5 và Chương 6 xét các khoảng tin cậy và các kiểm định trong trường hợp tổng quát.

::: example ex:ols-spring-interval (Lò xo có tuyến tính qua gốc tọa độ không?)
Với lò xo, $n - p = 3$ và $t_{3, 0.025} = 3.182$. Với các sai số chuẩn của @ex:ols-spring-se, khoảng 95% cho hệ số góc là $0.9 \pm 3.182 \cdot 0.252 = [0.10, 1.70]$, và cho hệ số chặn là $1.3 \pm 3.182 \cdot 0.835 = [-1.36, 3.96]$. Khoảng cho hệ số chặn chứa 0, nên năm số đo phù hợp với định luật Hooke. Khoảng cho hệ số góc rộng: năm số đo là ít.
:::

## Đáp ứng trung bình và một đáp ứng mới

Tại một hàng mới $\mathbf{x}_0$, mô hình cho đáp ứng trung bình $\mu_0 = \mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$, và một quan sát mới $Y_0 = \mu_0 + \varepsilon_0$. Cả hai đều được ước lượng bằng $\hat y_0 = \mathbf{x}_0^{\mathsf T}\hat{\boldsymbol{\beta}}$, nhưng cái thứ hai cần một khoảng rộng hơn. Đặt $q_0 = \mathbf{x}_0^{\mathsf T}(X^{\mathsf T}X)^{-1}\mathbf{x}_0$.

::: proposition prop:ols-mean-response (Một khoảng cho đáp ứng trung bình)
Trong mô hình với sai số phân phối chuẩn, $\hat y_0 \sim \mathcal{N}(\mu_0, \sigma^2 q_0)$, và
$$ \frac{\hat y_0 - \mu_0}{s\sqrt{q_0}} \sim t(n - p) . $$
Vậy $\hat y_0 \pm t_{n-p, \alpha/2} \, s\sqrt{q_0}$ phủ $\mu_0$ với xác suất $1 - \alpha$.
:::

::: proof
Số $\hat y_0 = \mathbf{x}_0^{\mathsf T}\hat{\boldsymbol{\beta}}$ là một hàm tuyến tính của một vectơ chuẩn, với kỳ vọng $\mathbf{x}_0^{\mathsf T}\boldsymbol{\beta}$ và phương sai $\sigma^2\mathbf{x}_0^{\mathsf T}(X^{\mathsf T}X)^{-1}\mathbf{x}_0$, theo @thm:sdist-mvn-affine. Nó độc lập với $s^2$, và lập luận của phần 4 của @thm:ols-normal-inference áp dụng được.
:::

::: lean prop:ols-mean-response
:::

::: proposition prop:ols-prediction-interval (Một khoảng cho một đáp ứng mới)
Cho $Y_0 = \mathbf{x}_0^{\mathsf T}\boldsymbol{\beta} + \varepsilon_0$, trong đó $\varepsilon_0 \sim \mathcal{N}(0, \sigma^2)$ độc lập với $\boldsymbol{\varepsilon}$. Khi đó
$$ \frac{Y_0 - \hat y_0}{s\sqrt{1 + q_0}} \sim t(n - p) , $$
và $\hat y_0 \pm t_{n-p, \alpha/2} \, s\sqrt{1 + q_0}$ phủ $Y_0$ với xác suất $1 - \alpha$.
:::

::: proof
Hiệu $Y_0 - \hat y_0 = \varepsilon_0 - (\hat y_0 - \mu_0)$ là tổng của hai biến chuẩn độc lập có kỳ vọng 0, nên nó có phân phối chuẩn với phương sai $\sigma^2 + \sigma^2 q_0$. Nó độc lập với $s^2$, vì cả $\varepsilon_0$ lẫn $\hat{\boldsymbol{\beta}}$ đều độc lập với $s^2$. Chia cho $\sigma\sqrt{1 + q_0}$ và lập luận như trước.
:::

::: lean prop:ols-prediction-interval
:::

Khoảng cho một đáp ứng mới là một [[prediction-interval|khoảng dự báo]]. Số hạng 1 thêm vào là phương sai của sai số mới. Khi $n$ tăng, $q_0$ tiến về 0, nên khoảng cho kỳ vọng co lại thành một điểm, nhưng khoảng dự báo vẫn rộng ít nhất bằng $\pm t_{n-p, \alpha/2} s$. Với một đường thẳng, $q_0 = \frac1n + \frac{(x_0 - \bar x)^2}{S_{xx}}$, theo @prop:ols-simple-formulas: cả hai khoảng đều hẹp nhất tại $\bar x$.

::: example ex:ols-anscombe-bands (Các dải cho tập dữ liệu thứ nhất của Anscombe)
Tập dữ liệu thứ nhất của Anscombe có $n = 11$, $\bar x = 9$, $S_{xx} = 110$, đường thẳng $\hat y = 3.0001 + 0.5001x$ và $s = 1.2366$. Tại $x_0 = 10$, $\hat y_0 = 8.001$ và $q_0 = \frac{1}{11} + \frac{1}{110} = 0.1$. Với $t_{9, 0.025} = 2.262$, khoảng 95% cho đáp ứng trung bình là $8.001 \pm 2.262 \cdot 1.2366\sqrt{0.1} = 8.001 \pm 0.885$, và khoảng dự báo là $8.001 \pm 2.262 \cdot 1.2366\sqrt{1.1} = 8.001 \pm 2.934$. Hệ số góc có sai số chuẩn $0.118$ và khoảng $[0.233, 0.767]$.
:::

@fig:ols-bands vẽ hai khoảng này với mọi $x_0$. Dải bên trong nói về đường thẳng, còn dải bên ngoài nói về các điểm.

::: figure fig:ols-bands {fig=p2-ols-bands width=0.8}
Tập dữ liệu thứ nhất của Anscombe với đường bình phương tối thiểu, dải 95% cho đáp ứng trung bình (bên trong) và dải 95% cho một đáp ứng mới (bên ngoài). Cả hai dải đều hẹp nhất tại $\bar x = 9$. Cả mười một điểm đều nằm trong dải bên ngoài.
:::

::: pitfall pit:ols-extrapolation (Các khoảng không bảo vệ trước một mô hình sai)
Các khoảng giả thiết rằng mô hình đúng tại $\mathbf{x}_0$. Ở xa ngoài phạm vi của dữ liệu, kỳ vọng thật có thể hoàn toàn không phải là một đường thẳng, và không công thức nào cho thấy được điều này. Công thức của $q_0$ làm các dải rộng ra khi $x_0$ đi xa $\bar x$, nhưng nó chỉ đo nhiễu trong $\hat{\boldsymbol{\beta}}$, không đo sai số của mô hình.
:::

::: pitfall pit:ols-normality (Khoảng dự báo cần sai số có phân phối chuẩn)
Với $n$ lớn, định lý giới hạn trung tâm làm cho $\hat{\boldsymbol{\beta}}$ gần chuẩn ngay cả khi các sai số không chuẩn, và các khoảng @eq:ols-coef-interval vẫn gần đúng. Khoảng dự báo không có sự bảo vệ như vậy, vì nó chứa một sai số đơn lẻ $\varepsilon_0$. Khi sai số lệch, hai đuôi của nó có xác suất sai với mọi $n$.
:::

::: check chk:ols-inference
1. Một hồi quy với $n = 25$ và $p = 3$ cho $\hat\beta_2 = 1.8$ và $\operatorname{se}_2 = 0.6$. Tìm $t_2$ và số bậc tự do.
2. Vì sao khoảng dự báo luôn rộng hơn khoảng cho đáp ứng trung bình?
3. Trong @thm:ols-normal-inference, phần nào cần $p < n$?
:::
