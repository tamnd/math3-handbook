---
title: Kỳ vọng và hiệp phương sai của ước lượng
source: content/P2-statistics/10-least-squares-regression/04-ols-moments.md
source_hash: "02f492f0"
translator: agent
reviewed_by: ""
---

Lặp lại thí nghiệm của Lan với cùng các vật nặng, các số đo sẽ thay đổi, nên đường khớp thay đổi. @fig:ols-sampling cho thấy ba mươi phép khớp của một mô hình. Các đường thẳng phân tán quanh đường thẳng thật, ở hai đầu nhiều hơn ở giữa. Mục này tính kỳ vọng và ma trận hiệp phương sai của $\hat{\boldsymbol{\beta}}$, và tìm một ước lượng không chệch của $\sigma^2$.

## Kỳ vọng và hiệp phương sai

Ta dùng hai quy tắc cho một vectơ ngẫu nhiên $\mathbf{Z}$ và một ma trận cố định $A$: $E(A\mathbf{Z}) = A\,E\mathbf{Z}$, và $\operatorname{Cov}(A\mathbf{Z}) = A \operatorname{Cov}(\mathbf{Z}) A^{\mathsf T}$. Cả hai suy ra từ tính tuyến tính của kỳ vọng, áp dụng cho từng phần tử.

::: theorem thm:ols-moments (Kỳ vọng và hiệp phương sai của ước lượng bình phương tối thiểu)
Trong mô hình của @def:ols-linear-model,
$$ E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} , \qquad \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 (X^{\mathsf T}X)^{-1} . $$
Hơn nữa $E\mathbf{e} = \mathbf{0}$ và $\operatorname{Cov}\mathbf{e} = \sigma^2(I - H)$, nên $\operatorname{Var} e_i = \sigma^2(1 - h_{ii})$, trong đó $h_{ii}$ là phần tử $(i, i)$ của $H$.
:::

::: proof
Đặt $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$. Khi đó $AX = I_p$, nên
$$ \hat{\boldsymbol{\beta}} = A(X\boldsymbol{\beta} + \boldsymbol{\varepsilon}) = \boldsymbol{\beta} + A\boldsymbol{\varepsilon} . $$
Do đó $E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta} + A\,E\boldsymbol{\varepsilon} = \boldsymbol{\beta}$, và
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = A(\sigma^2 I)A^{\mathsf T} = \sigma^2 (X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1} = \sigma^2(X^{\mathsf T}X)^{-1} . $$
Với các phần dư, $(I - H)X = 0$ cho $\mathbf{e} = (I - H)\mathbf{Y} = (I - H)\boldsymbol{\varepsilon}$. Vậy $E\mathbf{e} = \mathbf{0}$ và $\operatorname{Cov}\mathbf{e} = \sigma^2(I - H)(I - H)^{\mathsf T} = \sigma^2(I - H)$, theo @prop:ols-hat-properties.
:::

::: lean thm:ols-moments
:::

Vậy $\hat{\boldsymbol{\beta}}$ là một ước lượng không chệch của $\boldsymbol{\beta}$ (@def:pest-bias). Ma trận hiệp phương sai phụ thuộc vào thiết kế qua $(X^{\mathsf T}X)^{-1}$ và vào nhiễu qua $\sigma^2$. Các phần dư không có phương sai bằng nhau: một điểm có $h_{ii}$ lớn có phần dư với phương sai nhỏ. @sec:ols-diagnostics quay lại sự kiện này.

## Một ước lượng không chệch của phương sai

Phương sai $\sigma^2$ là kỳ vọng của $\varepsilon_i^2$. Các sai số không quan sát được, nên ta dùng các phần dư. Bình phương của chúng trung bình nhỏ hơn, vì phép khớp kéo đường thẳng về phía các điểm.

::: proposition prop:ols-rss-expectation (Kỳ vọng của tổng bình phương phần dư)
Trong mô hình của @def:ols-linear-model, $E\operatorname{RSS} = (n - p)\sigma^2$. Vậy
$$ s^2 = \frac{\operatorname{RSS}}{n - p} $$
là một ước lượng không chệch của $\sigma^2$.
:::

::: proof
Theo chứng minh của @thm:ols-moments, $\mathbf{e} = (I - H)\boldsymbol{\varepsilon}$. Vì $I - H$ đối xứng và lũy đẳng, $\operatorname{RSS} = \boldsymbol{\varepsilon}^{\mathsf T}(I - H)\boldsymbol{\varepsilon} = \sum_{i,j} (I - H)_{ij} \varepsilon_i \varepsilon_j$. Ta có $E\varepsilon_i\varepsilon_j = \sigma^2$ khi $i = j$ và bằng 0 trong các trường hợp khác. Vậy
$$ E\operatorname{RSS} = \sigma^2 \sum_i (I - H)_{ii} = \sigma^2 \operatorname{tr}(I - H) = (n - p)\sigma^2 , $$
theo @prop:ols-hat-properties.
:::

::: lean prop:ols-rss-expectation
:::

Số chia $n - p$ đếm số chiều còn lại cho các phần dư sau khi phép khớp dùng $p$ chiều. Với $p = 1$ và $X = \mathbf{1}$, mọi giá trị khớp đều bằng $\bar Y$, và $s^2$ là phương sai mẫu với số chia $n - 1$. Căn bậc hai $s$ ước lượng $\sigma$, và ta gọi nó là sai số chuẩn phần dư. Sai số chuẩn của $\hat\beta_j$ là $\operatorname{se}_j = s\sqrt{c_{jj}}$, trong đó $c_{jj}$ là phần tử $(j, j)$ của $(X^{\mathsf T}X)^{-1}$.

## Hồi quy đơn

Với một đường thẳng, nghịch đảo của $X^{\mathsf T}X$ có dạng tường minh, và các công thức cho thấy thiết kế ảnh hưởng đến các ước lượng ra sao.

::: proposition prop:ols-simple-formulas (Các công thức của hồi quy đơn)
Cho $X$ có các hàng $(1, x_i)$, với $S_{xx} = \sum_i (x_i - \bar x)^2 > 0$. Khi đó
$$ (X^{\mathsf T}X)^{-1} = \begin{bmatrix} \frac1n + \frac{\bar x^2}{S_{xx}} & -\frac{\bar x}{S_{xx}} \\ -\frac{\bar x}{S_{xx}} & \frac{1}{S_{xx}} \end{bmatrix} , \qquad h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}} . $$
Nói riêng $\operatorname{Var}\hat\beta_1 = \frac{\sigma^2}{S_{xx}}$, $\operatorname{Var}\hat\beta_0 = \sigma^2\big(\frac1n + \frac{\bar x^2}{S_{xx}}\big)$ và $\operatorname{Cov}(\hat\beta_0, \hat\beta_1) = -\frac{\sigma^2\bar x}{S_{xx}}$.
:::

::: proof
Ở đây $X^{\mathsf T}X$ có các phần tử $n$, $\sum x_i = n\bar x$ và $\sum x_i^2 = S_{xx} + n\bar x^2$. Định thức của nó là $n(S_{xx} + n\bar x^2) - n^2\bar x^2 = nS_{xx}$, và công thức nghịch đảo của ma trận $2 \times 2$ cho kết quả. Khi đó $h_{ii} = (1, x_i)(X^{\mathsf T}X)^{-1}(1, x_i)^{\mathsf T} = \frac1n + \frac{\bar x^2 - 2x_i\bar x + x_i^2}{S_{xx}}$. Các phương sai suy ra từ @thm:ols-moments.
:::

::: lean prop:ols-simple-formulas
:::

Phương sai của hệ số góc giảm khi $S_{xx}$ tăng. Để đo tốt một hệ số góc, hãy trải các $x_i$ ra xa nhau. Hệ số chặn và hệ số góc tương quan âm khi $\bar x > 0$: một đường thẳng quá dốc phải bắt đầu quá thấp để đi gần điểm trung bình. Nếu ta quy tâm các $x_i$, để $\bar x = 0$, thì hai ước lượng không tương quan.

::: example ex:ols-spring-se (Các sai số chuẩn cho lò xo)
Trong @ex:ols-spring, $n = 5$, $p = 2$, $\operatorname{RSS} = 1.9$, nên $s^2 = \frac{1.9}{3} = 0.6333$ và $s = 0.796$. Với $S_{xx} = 10$ và $\bar x = 3$,
$$ \operatorname{se}(\hat\beta_1) = \sqrt{\frac{0.6333}{10}} = 0.252 , \qquad \operatorname{se}(\hat\beta_0) = \sqrt{0.6333\Big(\frac15 + \frac{9}{10}\Big)} = 0.835 . $$
Hệ số tương quan của hai ước lượng là $\frac{-0.3}{\sqrt{1.1 \cdot 0.1}} = -0.905$. Các giá trị mũ là $h_{ii} = 0.2 + \frac{(x_i - 3)^2}{10} = 0.6, 0.3, 0.2, 0.3, 0.6$.
:::

::: figure fig:ols-sampling {fig=p2-ols-sampling width=0.8}
Ba mươi tập dữ liệu từ mô hình $Y = 1 + 0.5x + \varepsilon$ với $x = 1, \dots, 10$ và $\sigma = 1$. (a) Ba mươi đường khớp và đường thẳng thật. Chúng cắt nhau gần điểm trung bình và tỏa rộng ở hai đầu. (b) Ba mươi cặp $(\hat\beta_0, \hat\beta_1)$ và hình elip chứa một cặp như vậy với xác suất $0.95$. Hệ số tương quan của hai ước lượng là $-0.886$.
:::

::: pitfall pit:ols-moment-conditions (Các công thức cần các điều kiện về sai số)
Kỳ vọng $E\hat{\boldsymbol{\beta}} = \boldsymbol{\beta}$ chỉ cần $E\boldsymbol{\varepsilon} = \mathbf{0}$. Hiệp phương sai $\sigma^2(X^{\mathsf T}X)^{-1}$ còn cần phương sai bằng nhau và không tương quan. Dữ liệu thu thập theo thời gian thường tương quan, và sai số thường tăng theo kỳ vọng. Khi đó ước lượng vẫn không chệch, nhưng các sai số chuẩn của mục này sai, và thường quá nhỏ.
:::

::: check chk:ols-moments
1. Trong mô hình với $X = \mathbf{1}$, $\hat\beta_0$, phương sai của nó và $s^2$ là gì?
2. Minh có thể đo một hệ số góc tại 10 vật nặng trong khoảng từ 0 đến 10 kg. Cách chọn các vật nặng nào làm cho $\operatorname{Var}\hat\beta_1$ nhỏ nhất?
3. Vì sao các đường khớp của @fig:ols-sampling sát nhau nhất gần $x = 5.5$?
:::
