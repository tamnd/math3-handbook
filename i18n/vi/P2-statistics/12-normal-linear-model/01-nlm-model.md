---
title: "Mô hình tuyến tính chuẩn"
source: content/P2-statistics/12-normal-linear-model/01-nlm-model.md
source_hash: "61dd8cf0"
translator: agent
reviewed_by: ""
---

Chương 10 chỉ dùng sai số có phân phối chuẩn ở cuối, để tìm phân phối của các thống kê $t$. Chương này đưa phân phối chuẩn vào mô hình ngay từ đầu. Khi đó mô hình có một hàm mật độ, nên ta có thể viết hàm hợp lý của nó, và mọi ước lượng và kiểm định của chương đều có phân phối chính xác với mọi cỡ mẫu.

## Mô hình

::: definition def:nlm-normal-linear-model (Mô hình tuyến tính chuẩn)
Cho $X$ là một ma trận $n \times p$ đã biết có hạng $p$, với $p < n$. **Mô hình tuyến tính chuẩn** nói rằng
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}_n(\mathbf{0}, \sigma^2 I_n) , $$
với các tham số chưa biết $\boldsymbol{\beta} \in \mathbb{R}^p$ và $\sigma^2 > 0$. Một cách tương đương, $\mathbf{Y} \sim \mathcal{N}_n(X\boldsymbol{\beta}, \sigma^2 I_n)$.
:::

::: lean def:nlm-normal-linear-model
:::

Đây là [[linear-regression-model|mô hình hồi quy tuyến tính]] của @def:ols-linear-model với sai số có phân phối chuẩn. [[design-matrix|Ma trận thiết kế]] $X$ cố định. Khi các biến hồi quy ngẫu nhiên, như trong một cuộc điều tra, ta làm việc có điều kiện theo các giá trị quan sát được của chúng, và mọi phát biểu của chương đều đúng khi đã biết $X$.

Mô hình nói ba điều về các sai số: chúng có kỳ vọng $\mathbf{0}$, hiệp phương sai $\sigma^2 I_n$, và phân phối chuẩn. Chỉ hai điều đầu là cần cho định lý Gauss và Markov trong @sec:nlm-gauss-markov. Phân phối chuẩn cần cho các phân phối chính xác của @sec:nlm-cochran và @sec:nlm-f-test. @sec:nlm-robustness hỏi điều gì còn lại khi điều kiện thứ ba hoặc thứ hai không thỏa.

Hàm mật độ của $\mathbf{Y}$ tại $\mathbf{y}$ là
$$ f(\mathbf{y}; \boldsymbol{\beta}, \sigma^2) = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\lVert \mathbf{y} - X\boldsymbol{\beta} \rVert^2}{2\sigma^2} \Big) , $$
vì các tọa độ độc lập với phương sai $\sigma^2$. Số mũ chứa tổng bình phương của phương pháp bình phương tối thiểu. Đây là mối liên hệ giữa phân phối chuẩn và bình phương tối thiểu mà Gauss đã dùng năm 1809 [@gauss1809].

## Hợp lý cực đại

Gọi $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ là [[least-squares-estimator|ước lượng bình phương tối thiểu]] và $\operatorname{RSS} = \lVert \mathbf{y} - X\hat{\boldsymbol{\beta}} \rVert^2$. Vectơ phần dư $\mathbf{y} - X\hat{\boldsymbol{\beta}}$ trực giao với các cột của $X$ (@thm:normal-equations). Vậy với mọi $\mathbf{b} \in \mathbb{R}^p$, định lý Pythagore cho
$$ \lVert \mathbf{y} - X\mathbf{b} \rVert^2 = \operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T} X^{\mathsf T}X (\hat{\boldsymbol{\beta}} - \mathbf{b}) . $$ {#eq:nlm-split}
Số hạng thứ hai là một [[quadratic-form|dạng toàn phương]] theo $\hat{\boldsymbol{\beta}} - \mathbf{b}$ với ma trận [[positive-definite|xác định dương]] $X^{\mathsf T}X$. Nó bằng không chỉ tại $\mathbf{b} = \hat{\boldsymbol{\beta}}$. Đẳng thức này được dùng lại trong @sec:nlm-ellipsoids, nơi các tập mức của nó trở thành các ellipsoid.

::: proposition prop:nlm-mle (Hợp lý cực đại trong mô hình tuyến tính chuẩn)
Trong mô hình của @def:nlm-normal-linear-model, giả sử $\operatorname{RSS} > 0$. Các [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] là
$$ \hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y} , \qquad \hat{\sigma}^2 = \frac{\operatorname{RSS}}{n} , $$
và giá trị lớn nhất của lôgarit hàm hợp lý là $-\frac{n}{2}\big(\ln(2\pi\hat{\sigma}^2) + 1\big)$.
:::

::: proof
Lôgarit hàm hợp lý là $\ell(\mathbf{b}, s) = -\frac{n}{2}\ln(2\pi s) - \frac{1}{2s}\lVert \mathbf{y} - X\mathbf{b} \rVert^2$ với $s > 0$. Với mỗi $s$ cố định, @eq:nlm-split cho thấy $\ell$ lớn nhất tại $\mathbf{b} = \hat{\boldsymbol{\beta}}$, điểm này không phụ thuộc vào $s$. Vậy ta cực đại hóa hàm hợp lý profile $\ell(\hat{\boldsymbol{\beta}}, s) = -\frac{n}{2}\ln(2\pi s) - \frac{\operatorname{RSS}}{2s}$, như trong @def:mle-profile. Đạo hàm $-\frac{n}{2s} + \frac{\operatorname{RSS}}{2s^2}$ của nó dương khi $s < \frac{\operatorname{RSS}}{n}$ và âm sau đó. Vậy cực đại đạt tại $s = \frac{\operatorname{RSS}}{n}$, và giá trị tại đó là $-\frac{n}{2}\ln(2\pi\hat{\sigma}^2) - \frac{n}{2}$.
:::

::: lean prop:nlm-mle
:::

Ước lượng của $\boldsymbol{\beta}$ giống như trong Chương 10: với sai số có phân phối chuẩn, bình phương tối thiểu chính là hợp lý cực đại. Ước lượng của $\sigma^2$ không phải là $s^2 = \frac{\operatorname{RSS}}{n - p}$ mà là $\hat{\sigma}^2 = \frac{\operatorname{RSS}}{n}$. Theo @prop:ols-rss-expectation, $E\operatorname{RSS} = (n - p)\sigma^2$, nên
$$ E\hat{\sigma}^2 = \frac{n - p}{n}\sigma^2 . $$
Độ chệch là $-\frac{p}{n}\sigma^2$. Phép khớp dùng $p$ hướng của $\mathbb{R}^n$ để bám theo dữ liệu, và các phần dư nằm trong $n - p$ hướng còn lại, nên chúng nhỏ hơn các sai số.

::: example ex:nlm-spring-mle (Lò xo theo hợp lý cực đại)
Với lò xo của @ex:ols-spring, với các tải trọng $x = 1, \dots, 5$ và các độ dài $y = 2, 3, 5, 4, 6$, bình phương tối thiểu cho $\hat{\boldsymbol{\beta}} = (1.3, 0.9)$ và $\operatorname{RSS} = 1.9$. Vậy $\hat{\sigma}^2 = \frac{1.9}{5} = 0.38$, trong khi $s^2 = \frac{1.9}{3} = 0.633$. Giá trị lớn nhất của lôgarit hàm hợp lý là $-2.5\,(\ln(2\pi \cdot 0.38) + 1) = -4.676$. Với năm điểm và hai hệ số, ước lượng hợp lý cực đại của $\sigma^2$ nhỏ hơn ước lượng không chệch $40$ phần trăm.
:::

## Tính đủ

Khai triển số mũ của hàm mật độ bằng @eq:nlm-split tại $\mathbf{b} = \boldsymbol{\beta}$:
$$ f(\mathbf{y}; \boldsymbol{\beta}, \sigma^2) = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\operatorname{RSS} + (\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})}{2\sigma^2} \Big) . $$
Dữ liệu chỉ tham gia qua $\hat{\boldsymbol{\beta}}$ và $\operatorname{RSS}$. Theo định lý phân tích nhân tử (@thm:pest-factorization), cặp $(\hat{\boldsymbol{\beta}}, \operatorname{RSS})$ là đủ cho $(\boldsymbol{\beta}, \sigma^2)$. Hàm mật độ cũng là một họ mũ hạng đầy đủ theo các thống kê $X^{\mathsf T}\mathbf{y}$ và $\lVert \mathbf{y} \rVert^2$ (@def:pest-exponential-family), nên cặp này là đầy đủ. @sec:nlm-gauss-markov dùng điều này để so sánh bình phương tối thiểu với mọi ước lượng không chệch, không chỉ các ước lượng tuyến tính.

@thm:ols-normal-inference đã cho phân phối của hai thống kê này: $\hat{\boldsymbol{\beta}} \sim \mathcal{N}_p(\boldsymbol{\beta}, \sigma^2(X^{\mathsf T}X)^{-1})$ và $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$, độc lập. Chứng minh dùng một phép chiếu. Kiểm định $F$ cần nhiều phép chiếu cùng lúc, và @sec:nlm-cochran cho công cụ tổng quát.

::: pitfall pit:nlm-mle-variance (Phương sai hợp lý cực đại quá nhỏ khi p/n lớn)
Hệ số chệch $\frac{n - p}{n}$ chỉ gần 1 khi $p$ nhỏ so với $n$. Một mô hình với $n = 20$ quan sát và $p = 10$ hệ số có $E\hat{\sigma}^2 = \frac{\sigma^2}{2}$. Khi đó mọi khoảng xây dựng từ $\hat{\sigma}^2$ đều quá ngắn. Hãy dùng $s^2$ cho các khoảng và các kiểm định. Độ chệch của $\hat{\sigma}^2$ không biến mất khi $p$ tăng theo $n$ với một tỉ lệ cố định.
:::

::: check chk:nlm-model
1. Một mô hình tuyến tính chuẩn có $n = 12$, $p = 4$ và $\operatorname{RSS} = 24$. Tìm $\hat{\sigma}^2$ và $s^2$.
2. Vì sao ước lượng hợp lý cực đại của $\boldsymbol{\beta}$ không phụ thuộc vào $\sigma^2$?
3. Trong @eq:nlm-split, vì sao số hạng chéo $2(\mathbf{y} - X\hat{\boldsymbol{\beta}})^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \mathbf{b})$ bằng không?
:::
