---
title: "Kiểm định F cho một giả thuyết tuyến tính"
source: content/P2-statistics/12-normal-linear-model/07-nlm-f-test.md
source_hash: "7d2a4a2f"
translator: agent
reviewed_by: ""
---

Mọi câu hỏi ở phần mở đầu của chương đều có cùng một dạng: một số tổ hợp tuyến tính của các hệ số bằng không. Mục này viết những câu hỏi như vậy thành một giả thuyết, tìm phân phối chính xác của thống kê $F$ bằng định lý Cochran, và chỉ ra rằng kiểm định $F$ là kiểm định tỉ số hợp lý.

## Các giả thuyết tuyến tính

::: definition def:nlm-linear-hypothesis (Giả thuyết tuyến tính tổng quát)
Trong mô hình tuyến tính chuẩn, gọi $C$ là một ma trận $q \times p$ đã biết có hạng $q$, với $1 \le q \le p$. Giả thuyết $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ là một **giả thuyết tuyến tính tổng quát** với $q$ ràng buộc.
:::

::: lean def:nlm-linear-hypothesis
:::

Ba trường hợp bao quát phần lớn các ứng dụng. Giả thuyết $\beta_j = 0$ có $q = 1$ và $C = \mathbf{e}_j^{\mathsf T}$. Giả thuyết rằng mọi hệ số trừ hệ số chặn đều bằng không có $q = p - 1$. Giả thuyết rằng $k$ trung bình nhóm bằng nhau, $\mu_1 = \mu_2 = \dots = \mu_k$, có $q = k - 1$ ràng buộc $\mu_1 - \mu_i = 0$. Một giả thuyết $C\boldsymbol{\beta} = \mathbf{d}$ với $\mathbf{d} \ne \mathbf{0}$ đưa được về dạng này: chọn $\boldsymbol{\beta}_0$ với $C\boldsymbol{\beta}_0 = \mathbf{d}$ và thay $\mathbf{Y}$ bằng $\mathbf{Y} - X\boldsymbol{\beta}_0$.

Dưới $H_0$, kỳ vọng $X\boldsymbol{\beta}$ nằm trong không gian con $L_0 = \{X\mathbf{b} : C\mathbf{b} = \mathbf{0}\}$ của không gian cột $L$ của $X$. Không gian null của $C$ có số chiều $p - q$, và $X$ là đơn ánh, nên $\dim L_0 = p - q$. Mô hình rút gọn lại là một mô hình tuyến tính, với một ma trận thiết kế có $p - q$ cột sinh ra $L_0$. Gọi $\operatorname{RSS}_0$ là tổng bình phương phần dư của nó, tức giá trị nhỏ nhất của $\lVert\mathbf{y} - X\mathbf{b}\rVert^2$ trên các vectơ $\mathbf{b}$ với $C\mathbf{b} = \mathbf{0}$.

## Định lý

Viết $G = (X^{\mathsf T}X)^{-1}$ và $M = CGC^{\mathsf T}$, một ma trận $q \times q$ xác định dương (@exr:nlm-m-positive).

::: theorem thm:nlm-f-test (Kiểm định F cho một giả thuyết tuyến tính)
Trong mô hình tuyến tính chuẩn, gọi $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ là một giả thuyết tuyến tính tổng quát với $q$ ràng buộc.

1. $\operatorname{RSS}_0 - \operatorname{RSS} = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}(C\hat{\boldsymbol{\beta}})$.
2. Thống kê
$$ F = \frac{(\operatorname{RSS}_0 - \operatorname{RSS})/q}{\operatorname{RSS}/(n - p)} $$ {#eq:nlm-f}
có phân phối $F(q, n - p, \lambda)$, với tham số không trung tâm $\lambda = \frac{1}{\sigma^2}(C\boldsymbol{\beta})^{\mathsf T}M^{-1}(C\boldsymbol{\beta})$.
3. Dưới $H_0$, $\lambda = 0$ và $F \sim F(q, n - p)$. Kiểm định bác bỏ $H_0$ khi $F > F_{q, n-p, \alpha}$ có mức $\alpha$, và lực của nó là $\mathbb{P}(F(q, n - p, \lambda) > F_{q, n-p, \alpha})$.
:::

::: proof
1. Theo @eq:nlm-split, $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 = \operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \mathbf{b})$, nên ta cực tiểu hóa số hạng cuối trên $C\mathbf{b} = \mathbf{0}$. Đặt $\tilde{\boldsymbol{\beta}} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$. Khi đó $C\tilde{\boldsymbol{\beta}} = C\hat{\boldsymbol{\beta}} - MM^{-1}C\hat{\boldsymbol{\beta}} = \mathbf{0}$. Với mọi $\mathbf{b}$ thỏa $C\mathbf{b} = \mathbf{0}$, viết $\hat{\boldsymbol{\beta}} - \mathbf{b} = (\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}}) + (\tilde{\boldsymbol{\beta}} - \mathbf{b})$. Số hạng chéo là
$$ (\tilde{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}G^{-1}GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = \big(C(\tilde{\boldsymbol{\beta}} - \mathbf{b})\big)^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = 0 , $$
nên cực tiểu đạt tại $\mathbf{b} = \tilde{\boldsymbol{\beta}}$, và giá trị của nó là $(\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \tilde{\boldsymbol{\beta}}) = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}CGG^{-1}GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}} = (C\hat{\boldsymbol{\beta}})^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$.
2. Gọi $P_0$ và $H$ là các ma trận chiếu lên $L_0$ và $L$. Khi đó $\operatorname{RSS} = \mathbf{Y}^{\mathsf T}(I - H)\mathbf{Y}$ và $\operatorname{RSS}_0 - \operatorname{RSS} = \mathbf{Y}^{\mathsf T}(H - P_0)\mathbf{Y}$. Phép tách @eq:nlm-three-pieces có các hạng $p - q$, $q$ và $n - p$, có tổng bằng $n$. Theo @eq:nlm-cochran-noncentral, hai dạng chia cho $\sigma^2$ độc lập, $\frac{\operatorname{RSS}}{\sigma^2}$ có phân phối $\chi^2(n - p)$ vì $(I - H)X\boldsymbol{\beta} = \mathbf{0}$, và $\frac{\operatorname{RSS}_0 - \operatorname{RSS}}{\sigma^2} \sim \chi^2(q, \lambda)$ với $\lambda = \frac{1}{\sigma^2}\lVert(H - P_0)X\boldsymbol{\beta}\rVert^2$. Theo @def:nlm-noncentral-chi-squared, $F \sim F(q, n - p, \lambda)$. Cuối cùng, $\lVert(H - P_0)X\boldsymbol{\beta}\rVert^2 = \lVert X\boldsymbol{\beta} - P_0X\boldsymbol{\beta}\rVert^2$ là giá trị của phần 1 cho dữ liệu $\mathbf{y} = X\boldsymbol{\beta}$, dữ liệu này có $\hat{\boldsymbol{\beta}} = \boldsymbol{\beta}$ và $\operatorname{RSS} = 0$. Vậy nó bằng $(C\boldsymbol{\beta})^{\mathsf T}M^{-1}C\boldsymbol{\beta}$.
3. Dưới $H_0$, $C\boldsymbol{\beta} = \mathbf{0}$, nên $\lambda = 0$. Phần còn lại suy ra từ phần 2.
:::

::: lean thm:nlm-f-test
:::

Phần 1 tính kiểm định từ một phép khớp: tử số đo $C\hat{\boldsymbol{\beta}}$ cách $\mathbf{0}$ bao xa, theo mêtric của chính ma trận hiệp phương sai $\sigma^2 M$ của nó. Dạng này là thống kê Wald. Phần 2 cho cùng con số đó dưới dạng hiệu của hai phép khớp. Trong hình vẽ của @fig:nlm-opening, tử số là bình phương cạnh góc vuông $\lVert\hat{\mathbf{y}} - \hat{\mathbf{y}}_0\rVert^2$ và mẫu số đến từ bình phương phần dư $\lVert\mathbf{y} - \hat{\mathbf{y}}\rVert^2$.

## Ba trường hợp đặc biệt

::: corollary cor:nlm-t-test (Một hệ số)
Với $H_0 : \beta_j = 0$, thống kê @eq:nlm-f bằng $T_j^2$, trong đó $T_j = \frac{\hat\beta_j}{\operatorname{se}_j}$ là thống kê $t$ của @thm:ols-normal-inference. Kiểm định $F$ của $H_0$ và kiểm định $t$ hai phía của $H_0$ bác bỏ với cùng những dữ liệu.
:::

::: proof
Với $C = \mathbf{e}_j^{\mathsf T}$, $M = c_{jj}$, phần tử $(j, j)$ của $G$. Phần 1 của @thm:nlm-f-test cho $\operatorname{RSS}_0 - \operatorname{RSS} = \frac{\hat\beta_j^2}{c_{jj}}$, nên $F = \frac{\hat\beta_j^2}{s^2c_{jj}} = T_j^2$. Vì $F_{1, n-p, \alpha} = t_{n-p, \alpha/2}^2$ (@prop:sdist-t-squared-f), các miền bác bỏ trùng nhau.
:::

::: lean cor:nlm-t-test
:::

::: corollary cor:nlm-anova-f (Kiểm định F tổng thể và bố trí một nhân tố)
1. Nếu cột đầu tiên của $X$ là $\mathbf{1}$, kiểm định $\beta_2 = \dots = \beta_p = 0$ có $\operatorname{RSS}_0 = \operatorname{TSS}$ và
$$ F = \frac{(\operatorname{TSS} - \operatorname{RSS})/(p - 1)}{\operatorname{RSS}/(n - p)} = \frac{R^2/(p - 1)}{(1 - R^2)/(n - p)} \sim F(p - 1, n - p) \text{ dưới } H_0 . $$
2. Trong bố trí một nhân tố của @ex:nlm-one-way-cochran, kiểm định các trung bình nhóm bằng nhau dùng
$$ F = \frac{\sum_i n_i(\bar{Y}_i - \bar{Y})^2/(k - 1)}{\sum_{i,j}(Y_{ij} - \bar{Y}_i)^2/(n - k)} \sim F(k - 1, n - k, \lambda) , \qquad \lambda = \frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2 . $$
:::

::: proof
1. Mô hình rút gọn có cột duy nhất $\mathbf{1}$, phép khớp của nó là $\bar y\mathbf{1}$, và tổng bình phương phần dư của nó là $\operatorname{TSS}$. Chia tử số và mẫu số cho $\operatorname{TSS}$ và dùng $R^2 = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}}$.
2. Mô hình rút gọn là $L_0 = \operatorname{span}\{\mathbf{1}\}$ và mô hình đầy đủ là không gian sinh bởi các cột chỉ thị nhóm, nên $p = k$ và $q = k - 1$. Các tổng bình phương và tham số không trung tâm là những đại lượng của @ex:nlm-one-way-cochran.
:::

::: lean cor:nlm-anova-f
:::

Phần 2 là [[f-test|kiểm định F]] của phân tích phương sai trong Chương 11 (@thm:anova-f-null), giờ đây cùng với phân phối của nó dưới mọi giả thuyết đối. @fig:nlm-cochran cho thấy ba phần của nó.

::: example ex:nlm-hooke (Lò xo có tuân theo định luật Hooke không?)
Định luật Hooke nói rằng độ giãn tỉ lệ với tải trọng, nên đường thẳng đi qua gốc tọa độ: $H_0 : \beta_0 = 0$. Phép khớp đầy đủ của @ex:nlm-spring-mle có $\operatorname{RSS} = 1.9$. Mô hình rút gọn $y = \beta_1 x$ có ước lượng $\frac{\sum x_iy_i}{\sum x_i^2} = \frac{69}{55}$ và $\operatorname{RSS}_0 = \sum y_i^2 - \frac{69^2}{55} = 90 - 86.564 = 3.436$. Với $q = 1$ và $n - p = 3$,
$$ F = \frac{3.436 - 1.9}{1.9/3} = 2.426 , $$
và $\sqrt{2.426} = 1.558 = \frac{1.3}{0.835}$ là thống kê $t$ của hệ số chặn, như @cor:nlm-t-test nói. Giá trị p là $\mathbb{P}(F(1, 3) > 2.426) = 0.217$, và $F_{1, 3, 0.05} = 10.13$. Dữ liệu phù hợp với định luật Hooke. Kiểm định tổng thể của $\beta_1 = 0$ cho $F = \frac{(10 - 1.9)/1}{1.9/3} = 12.79$, với giá trị p là $0.037$.
:::

## Lực

Phần 2 của @thm:nlm-f-test cho lực của kiểm định trước khi thu bất kỳ dữ liệu nào, từ thiết kế và một phỏng đoán về $\boldsymbol{\beta}$ và $\sigma$. Hàm `FPower` của `linmodel` tính $\mathbb{P}(F(q, m, \lambda) > F_{q, m, \alpha})$ bằng chuỗi Poisson của @prop:nlm-noncentral-mean.

::: example ex:nlm-power (Lập kế hoạch so sánh ba nhóm)
Một nghiên cứu sẽ so sánh ba cách xử lý, mỗi cách với 5 đối tượng. Những người lập kế hoạch kỳ vọng các trung bình nhóm $0$, $1.5$ và $3$, và độ lệch chuẩn của sai số $\sigma = 2$. Theo @cor:nlm-anova-f, $\lambda = \frac{5(1.5^2 + 0^2 + 1.5^2)}{4} = 5.625$, và kiểm định ở mức $0.05$ bác bỏ khi $F > F_{2, 12, 0.05} = 3.885$. Lực là $\mathbb{P}(F(2, 12, 5.625) > 3.885) = 0.449$. Với 10 đối tượng mỗi nhóm, $\lambda = 11.25$ và lực là $0.817$. Với 20, $\lambda = 22.5$ và lực là $0.990$.
:::

Một kiểm định có lực $0.449$ bỏ lỡ một khác biệt thật thường xuyên hơn là phát hiện ra nó. @fig:nlm-f-power cho thấy lý do: phân phối không trung tâm bị dời sang phải, nhưng phần lớn của nó vẫn nằm dưới giá trị tới hạn.

::: figure fig:nlm-f-power {fig=p2-nlm-f-power width=1}
Mật độ của $F(2, 12)$ và của $F(2, 12, 5.625)$ cho thiết kế của @ex:nlm-power. Miền tô đậm $F > 3.885$ có xác suất $0.05$ dưới phân phối thứ nhất và $0.449$ dưới phân phối thứ hai.
:::

## Kiểm định F là kiểm định tỉ số hợp lý

::: proposition prop:nlm-f-lrt (Kiểm định F là kiểm định tỉ số hợp lý)
Trong mô hình tuyến tính chuẩn, [[likelihood-ratio-test|tỉ số hợp lý]] $\Lambda$ của $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ (@def:hyt-lrt) thỏa
$$ \Lambda = \Big(\frac{\operatorname{RSS}}{\operatorname{RSS}_0}\Big)^{n/2} , \qquad F = \frac{n - p}{q}\big(\Lambda^{-2/n} - 1\big) . $$
Vậy $F$ là một hàm giảm của $\Lambda$, và kiểm định $F$ mức $\alpha$ là kiểm định tỉ số hợp lý mức $\alpha$.
:::

::: proof
Theo @prop:nlm-mle, lôgarit hàm hợp lý lớn nhất của mô hình đầy đủ là $-\frac n2(\ln(2\pi\frac{\operatorname{RSS}}{n}) + 1)$. Mô hình rút gọn là một mô hình tuyến tính chuẩn với thiết kế của $L_0$, nên lôgarit hàm hợp lý lớn nhất của nó là cùng biểu thức đó với $\operatorname{RSS}_0$. Hiệu cho $\ln\Lambda = -\frac n2\ln\frac{\operatorname{RSS}_0}{\operatorname{RSS}}$. Khi đó $\Lambda^{-2/n} = \frac{\operatorname{RSS}_0}{\operatorname{RSS}}$, và $F = \frac{n - p}{q}(\frac{\operatorname{RSS}_0}{\operatorname{RSS}} - 1)$ theo @eq:nlm-f.
:::

::: lean prop:nlm-f-lrt
:::

Chương 6 đã dùng [[wilks-theorem|định lý Wilks]] để cho kiểm định tỉ số hợp lý một phân phối khi bình phương xấp xỉ. Trong mô hình tuyến tính chuẩn, phân phối là chính xác. Với $n$ lớn, $-2\ln\Lambda = n\ln(1 + \frac{qF}{n - p})$ gần với $qF$, và $qF(q, n - p)$ gần với $\chi^2(q)$, nên hai câu trả lời khớp nhau.

## Tính toán

Hàm `FTest` của `linmodel` khớp cả hai mô hình bằng @alg:ols-qr và tính @eq:nlm-f, với giá trị p từ hàm beta không đầy đủ.

Hàm `WaldF` tính cùng thống kê từ một phép khớp theo phần 1 của định lý, với một thừa số Cholesky của $M$ thay cho $M^{-1}$. Các phép kiểm thử kiểm tra rằng hai hàm khớp nhau, rằng $F = T_0^2$ với lò xo, và rằng 4000 giá trị mô phỏng của $F$ dưới $H_0$ tuân theo $F(2, 12)$ trong phạm vi cận Kolmogorov-Smirnov.

::: check chk:nlm-f-test
1. Một mô hình với $n = 30$ và $p = 5$ có $\operatorname{RSS} = 50$, và mô hình bỏ đi hai cột cuối có $\operatorname{RSS}_0 = 62$. Hãy tìm $F$ và các bậc tự do của nó.
2. Vì sao luôn có $\operatorname{RSS}_0 \ge \operatorname{RSS}$?
3. Trong @ex:nlm-power, vì sao nhân đôi cỡ các nhóm thì $\lambda$ cũng nhân đôi?
:::
