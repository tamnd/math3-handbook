---
title: "Bình phương tối thiểu tổng quát"
source: content/P2-statistics/12-normal-linear-model/04-nlm-gls.md
source_hash: "1cfdcf49"
translator: agent
reviewed_by: ""
---

Định lý Gauss-Markov cần các sai số có phương sai bằng nhau và không tương quan. Nhiều tập dữ liệu vi phạm điều này. Các phép đo một đại lượng lớn thường có độ phân tán lớn hơn các phép đo một đại lượng nhỏ. Các số đo lấy lần lượt theo thời gian thường tương quan với nhau. Trung bình của các nhóm có cỡ khác nhau có phương sai khác nhau. Mục này xét các sai số với một cấu trúc phương sai và tương quan bất kỳ đã biết.

## Mô hình và ước lượng

Gọi $V$ là một ma trận $n \times n$ [[positive-definite|xác định dương]] đã biết, và giả sử
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad E\boldsymbol{\varepsilon} = \mathbf{0} , \qquad \operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V , $$
với $\operatorname{rank} X = p$. Thang đo $\sigma^2$ chưa biết, còn $V$ cố định hình dạng của ma trận hiệp phương sai. Ước lượng bình phương tối thiểu thông thường vẫn không chệch, vì $E\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}X\boldsymbol{\beta} = \boldsymbol{\beta}$. Nhưng ma trận hiệp phương sai của nó bây giờ là
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 (X^{\mathsf T}X)^{-1}X^{\mathsf T}VX(X^{\mathsf T}X)^{-1} , $$ {#eq:nlm-ols-wrong-cov}
chứ không phải $\sigma^2(X^{\mathsf T}X)^{-1}$, và các sai số chuẩn của Chương 10 bị sai.

::: definition def:nlm-gls (Bình phương tối thiểu tổng quát)
Trong mô hình với $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V$, ước lượng **bình phương tối thiểu tổng quát** là vectơ $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ cực tiểu hóa $(\mathbf{y} - X\mathbf{b})^{\mathsf T}V^{-1}(\mathbf{y} - X\mathbf{b})$, cụ thể là
$$ \hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = (X^{\mathsf T}V^{-1}X)^{-1}X^{\mathsf T}V^{-1}\mathbf{Y} . $$ {#eq:nlm-gls}
Khi $V = \operatorname{diag}(v_1, \dots, v_n)$, nó cực tiểu hóa $\sum_i w_i(y_i - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2$ với các trọng số $w_i = \frac{1}{v_i}$, và được gọi là **bình phương tối thiểu có trọng số**.
:::

::: lean def:nlm-gls
:::

Các trọng số của bình phương tối thiểu có trọng số là nghịch đảo của các phương sai. Một số đo có phương sai gấp đôi được tính bằng một nửa. Công thức @eq:nlm-gls suy ra từ định lý tiếp theo, định lý này đưa bài toán về một bài toán thông thường.

## Phép làm trắng

Ma trận $V$ xác định dương, nên nó có một căn bậc hai xác định dương $V^{1/2}$, với $V^{1/2}V^{1/2} = V$ (@thm:spec-square-root). Nghịch đảo $V^{-1/2} = (V^{1/2})^{-1}$ cũng đối xứng. Nhân bên trái mô hình với $V^{-1/2}$:
$$ \mathbf{Y}^* = X^*\boldsymbol{\beta} + \boldsymbol{\varepsilon}^* , \qquad \mathbf{Y}^* = V^{-1/2}\mathbf{Y} , \quad X^* = V^{-1/2}X , \quad \boldsymbol{\varepsilon}^* = V^{-1/2}\boldsymbol{\varepsilon} . $$
Các sai số mới có kỳ vọng $\mathbf{0}$ và ma trận hiệp phương sai $\sigma^2 V^{-1/2}VV^{-1/2} = \sigma^2 I_n$. Bước này được gọi là phép làm trắng, vì các sai số có ma trận hiệp phương sai $\sigma^2 I_n$ được gọi là nhiễu trắng. Mô hình mới thỏa các điều kiện của Chương 10.

::: theorem thm:nlm-aitken (Định lý Aitken)
Giả sử $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ với $\operatorname{rank} X = p$, $E\boldsymbol{\varepsilon} = \mathbf{0}$ và $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 V$, trong đó $V$ đã biết và xác định dương.

1. Với mọi $\mathbf{a} \in \mathbb{R}^p$, $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ là ước lượng tuyến tính không chệch tốt nhất của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$.
2. $\operatorname{Cov}\hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = \sigma^2(X^{\mathsf T}V^{-1}X)^{-1}$.
3. Thống kê $s_V^2 = \frac{1}{n - p}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}_{\mathrm{GLS}})^{\mathsf T}V^{-1}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}_{\mathrm{GLS}})$ không chệch đối với $\sigma^2$.
4. Nếu các sai số có phân phối chuẩn, các kết quả của @thm:ols-normal-inference vẫn đúng với $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$, $s_V^2$ và $(X^{\mathsf T}V^{-1}X)^{-1}$ thay cho $\hat{\boldsymbol{\beta}}$, $s^2$ và $(X^{\mathsf T}X)^{-1}$.
:::

::: proof
Ma trận $X^* = V^{-1/2}X$ có hạng $p$, vì $V^{-1/2}$ khả nghịch. Ước lượng bình phương tối thiểu của nó là
$$ (X^{*\mathsf T}X^*)^{-1}X^{*\mathsf T}\mathbf{Y}^* = (X^{\mathsf T}V^{-1/2}V^{-1/2}X)^{-1}X^{\mathsf T}V^{-1/2}V^{-1/2}\mathbf{Y} = \hat{\boldsymbol{\beta}}_{\mathrm{GLS}} , $$
vì $V^{-1/2}V^{-1/2} = V^{-1}$. Nó cực tiểu hóa $\lVert \mathbf{y}^* - X^*\mathbf{b} \rVert^2 = (\mathbf{y} - X\mathbf{b})^{\mathsf T}V^{-1}(\mathbf{y} - X\mathbf{b})$, điều này chứng minh @eq:nlm-gls.

1. Một ước lượng tuyến tính $\mathbf{c}^{\mathsf T}\mathbf{Y}$ bằng $(V^{1/2}\mathbf{c})^{\mathsf T}\mathbf{Y}^*$, và $\mathbf{c} \mapsto V^{1/2}\mathbf{c}$ là một song ánh của $\mathbb{R}^n$. Vậy các ước lượng tuyến tính không chệch của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ từ $\mathbf{Y}$ và từ $\mathbf{Y}^*$ là cùng những biến ngẫu nhiên. Trong mô hình đã làm trắng, @thm:nlm-gauss-markov áp dụng được.
2. Theo @thm:ols-moments trong mô hình đã làm trắng, ma trận hiệp phương sai là $\sigma^2(X^{*\mathsf T}X^*)^{-1} = \sigma^2(X^{\mathsf T}V^{-1}X)^{-1}$.
3. Thống kê này là tổng bình phương phần dư của mô hình đã làm trắng chia cho $n - p$, nó không chệch theo @prop:ols-rss-expectation.
4. Nếu $\boldsymbol{\varepsilon}$ có phân phối chuẩn thì $\boldsymbol{\varepsilon}^* = V^{-1/2}\boldsymbol{\varepsilon}$ cũng vậy (@thm:sdist-mvn-affine), với ma trận hiệp phương sai $\sigma^2 I_n$. Hãy áp dụng @thm:ols-normal-inference cho mô hình đã làm trắng.
:::

::: lean thm:nlm-aitken
:::

Mọi $L$ khả nghịch với $LL^{\mathsf T} = V$ cũng làm trắng được: $L^{-1}\boldsymbol{\varepsilon}$ có ma trận hiệp phương sai $\sigma^2 L^{-1}VL^{-\mathsf T} = \sigma^2 I_n$, và chứng minh vẫn đúng. Một chương trình dùng [[cholesky-factorization|thừa số Cholesky]] của @thm:cholesky, vốn là ma trận tam giác và rẻ để tính, thay cho căn bậc hai đối xứng.

::: example ex:nlm-spring-wls (Lò xo với độ phân tán tăng theo tải trọng)
Giả sử sai số của số đo lò xo tại tải trọng $x_i$ có phương sai $\sigma^2 x_i$, nên $V = \operatorname{diag}(1, 2, 3, 4, 5)$ và các trọng số là $w_i = \frac{1}{x_i}$. Khi đó
$$ X^{\mathsf T}V^{-1}X = \begin{pmatrix} 2.2833 & 5 \\ 5 & 15 \end{pmatrix} , \qquad X^{\mathsf T}V^{-1}\mathbf{y} = \begin{pmatrix} 7.3667 \\ 20 \end{pmatrix} , $$
và @eq:nlm-gls cho $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}} = (1.135, 0.955)$. Ma trận hiệp phương sai của nó là $\sigma^2\begin{pmatrix} 1.622 & -0.541 \\ -0.541 & 0.247 \end{pmatrix}$. Với cùng $V$, @eq:nlm-ols-wrong-cov cho ma trận hiệp phương sai $\sigma^2\begin{pmatrix} 2.1 & -0.7 \\ -0.7 & 0.3 \end{pmatrix}$ của bình phương tối thiểu thông thường, và hiệu là nửa xác định dương, đúng như định lý nói. Từ dữ liệu, $s_V^2 = 0.191$, và các sai số chuẩn là $0.556$ cho hệ số chặn và $0.217$ cho hệ số góc.
:::

@fig:nlm-gls cho thấy các trọng số làm gì. Các điểm bên phải nhiễu nhiều, và bình phương tối thiểu thông thường để chúng kéo lệch đường thẳng. Bình phương tối thiểu có trọng số chủ yếu nghe theo các điểm ít nhiễu bên trái. Cả hai ước lượng đều không chệch, nhưng hệ số góc có trọng số có độ phân tán nhỏ hơn, đúng như @thm:nlm-aitken dự đoán.

::: figure fig:nlm-gls {fig=p2-nlm-gls width=1}
Bốn mươi điểm mô phỏng với $Y_i = 2 + 0.5x_i + \varepsilon_i$ và $\operatorname{sd}\varepsilon_i = 0.25x_i$, nên độ phân tán tăng theo $x$ (hạt giống 7). Hình (a) cho thấy dữ liệu, đường thẳng thật, đường bình phương tối thiểu thông thường và đường bình phương tối thiểu có trọng số với các trọng số $x_i^{-2}$. Hình (b) cho thấy phân phối mẫu của hai ước lượng hệ số góc qua 2000 tập dữ liệu mô phỏng: cả hai đều có tâm tại $0.5$, và ước lượng có trọng số hẹp hơn.
:::

## Tính toán

::: algorithm alg:nlm-gls (Bình phương tối thiểu tổng quát bằng phép làm trắng)
Đầu vào: một ma trận $n \times p$ $X$ có hạng $p$, $\mathbf{y} \in \mathbb{R}^n$, và một ma trận xác định dương $V$. Đầu ra: $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ và các sai số chuẩn của nó.

1. Tính thừa số Cholesky $L$ của $V$, tam giác dưới với $LL^{\mathsf T} = V$. Nếu một phần tử trụ không dương, hãy dừng: $V$ không xác định dương.
2. Giải $L X^* = X$ theo từng cột, và $L\mathbf{y}^* = \mathbf{y}$, bằng phép thế xuôi.
3. Khớp $\mathbf{y}^*$ theo $X^*$ bằng bình phương tối thiểu thông thường với @alg:ols-qr.
4. Báo cáo các hệ số, $s_V^2$ và các sai số chuẩn của phép khớp đã làm trắng.
:::

Bước 2 không bao giờ lập $V^{-1}$. Đây là bước đó trong `GLS` của gói `linmodel`, hàm này sau đó gọi `regress.Fit` của Chương 10:

```go file=examples/P2/linmodel/linmodel.go region=whiten
    p := len(X[0])
    Xw := make([][]float64, n)
    for i := range Xw {
        Xw[i] = make([]float64, p)
    }
    col := make([]float64, n)
    for j := 0; j < p; j++ { // solve L x* = x for each column x of X
        for i := range col {
            col[i] = X[i][j]
        }
        for i, v := range forward(L, col) {
            Xw[i][j] = v
        }
    }
    yw := forward(L, y) // Cov(L^{-1} Y) = sigma^2 L^{-1} V L^{-T} = sigma^2 I
```

Với bình phương tối thiểu có trọng số, $L = \operatorname{diag}(\sqrt{v_i})$, và bước 2 nhân hàng $i$ của $X$ và $y_i$ với $\sqrt{w_i}$. Hàm `WLS` làm việc này mà không cần bộ giải tổng quát. Một phép kiểm thử kiểm tra rằng `GLS` với $V = I$ cho phép khớp thông thường, và `GLS` với một $V$ chéo cho cùng phép khớp như `WLS`.

::: pitfall pit:nlm-estimated-v (Một V ước lượng không phải là một V đã biết)
Trong thực tế $V$ hiếm khi được biết. Một công thức phổ biến là khớp bình phương tối thiểu thông thường, mô hình hóa các phương sai từ các phần dư, rồi khớp lại với các trọng số ước lượng. Kết quả hữu ích, nhưng @thm:nlm-aitken không áp dụng cho nó: các trọng số phụ thuộc vào dữ liệu, ước lượng không còn tuyến tính, và các sai số chuẩn của nó bỏ qua sai số trong các trọng số. Nếu mô hình phương sai sai, các sai số chuẩn có thể nhỏ hơn nhiều so với thực tế. Các sai số chuẩn sandwich của @sec:nlm-robustness không cần một mô hình cho các phương sai.
:::

Alexander Aitken đưa ra ước lượng @eq:nlm-gls, cùng chứng minh rằng nó tốt nhất, trong một bài báo năm 1936 [@aitken1936].

::: check chk:nlm-gls
1. Ba số đo có các phương sai $\sigma^2$, $4\sigma^2$ và $4\sigma^2$, và cùng kỳ vọng $\mu$. Hãy tìm các trọng số của ước lượng tuyến tính không chệch tốt nhất của $\mu$.
2. Vì sao $\operatorname{Cov}\boldsymbol{\varepsilon}^* = \sigma^2 I_n$ trong mô hình đã làm trắng?
3. Trong @ex:nlm-spring-wls, ước lượng hệ số góc nào có phương sai nhỏ hơn, và nhỏ hơn bao nhiêu lần?
:::
