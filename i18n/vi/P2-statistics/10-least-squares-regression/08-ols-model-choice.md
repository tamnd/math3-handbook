---
title: Chọn một mô hình
source: content/P2-statistics/10-least-squares-regression/08-ols-model-choice.md
source_hash: "683b0db7"
translator: agent
reviewed_by: ""
---

Một mô hình lớn hơn luôn khớp dữ liệu đang có tốt hơn. Một đa thức bậc $n - 1$ đi qua cả $n$ điểm và không có phần dư nào. Nhưng mô hình là để dùng cho dữ liệu mới, và một mô hình đi theo nhiễu của dữ liệu cũ sẽ dự báo dữ liệu mới kém. Mục này đo sai số đó mà không cần dữ liệu mới.

## Sai số huấn luyện giảm

Thêm một cột vào $X$ làm không gian cột lớn ra, và hình chiếu lên một không gian lớn hơn gần $\mathbf{Y}$ ít nhất là bằng. Vậy RSS không bao giờ tăng khi thêm một cột (@exr:ols-add-column), và $R^2$ không bao giờ giảm. Bình phương phần dư trung bình $\frac{\operatorname{RSS}}{n}$ được gọi là sai số huấn luyện, và nó là một chỉ dẫn tồi cho kích cỡ của một mô hình.

@fig:ols-overfit cho thấy 15 điểm mô phỏng từ đường cong $\sin(\pi x)$ với nhiễu có độ lệch chuẩn $0.3$, được khớp bằng các đa thức bậc 0 đến 9. Sai số huấn luyện giảm từ $0.48$ ở bậc 0 xuống $0.011$ ở bậc 9. Đa thức bậc 9 uốn theo từng điểm đơn lẻ, và giữa các điểm đó nó dao động xa khỏi đường cong. Việc khớp cả nhiễu theo cách này được gọi là quá khớp.

::: figure fig:ols-overfit {fig=p2-ols-overfit width=0.8}
Mười lăm điểm mô phỏng với $y = \sin(\pi x) + 0.3z$. (a) Các đa thức bình phương tối thiểu bậc 1, 3 và 9. (b) Sai số huấn luyện $\frac{\operatorname{RSS}}{n}$ và sai số bỏ một CV theo bậc. Sai số huấn luyện giảm; CV nhỏ nhất ở bậc 3.
:::

## R bình phương hiệu chỉnh

Một cách hiệu chỉnh là chia mỗi tổng bình phương cho số bậc tự do của nó. **R bình phương hiệu chỉnh** là
$$ \bar R^2 = 1 - \frac{\operatorname{RSS}/(n - p)}{\operatorname{TSS}/(n - 1)} = 1 - (1 - R^2)\frac{n - 1}{n - p} . $$
Tử số là $s^2$, một ước lượng không chệch của $\sigma^2$ khi mô hình đúng, và mẫu số là phương sai mẫu của các $Y_i$. Một cột mới làm tăng $\bar R^2$ chỉ khi nó làm giảm $s^2$. Với dữ liệu của @fig:ols-overfit, $\bar R^2$ bằng $0.744$ ở bậc 1 và $0.937$ ở bậc 3. Nhưng nó đạt $0.948$ ở bậc 8, nên ở đây nó không bảo vệ trước quá khớp. Mức phạt $\frac{n-1}{n-p}$ quá yếu khi một mô hình có thể đi theo từng điểm đơn lẻ.

## Kiểm định chéo bỏ một

Một cách trực tiếp để thử một mô hình trên dữ liệu mới là giữ lại một phần dữ liệu. Bỏ ra một điểm, khớp mô hình với $n - 1$ điểm còn lại, và dự báo điểm đã bỏ ra. Làm như vậy với mọi điểm.

::: definition def:ols-loocv (Kiểm định chéo bỏ một)
Gọi $\hat y_{(i)} = \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)}$ là dự báo của $Y_i$ từ phép khớp không có quan sát $i$. Sai số **kiểm định chéo** bỏ một của mô hình là
$$ \operatorname{CV} = \frac1n\sum_{i=1}^n \big(Y_i - \hat y_{(i)}\big)^2 . $$
:::

::: lean def:ols-loocv
:::

Mỗi sai số dự báo đều trung thực: điểm $i$ không tham gia vào việc dự báo chính nó. Mervyn Stone nghiên cứu kiểm định chéo năm 1974, vừa để chọn một bộ dự báo vừa để đánh giá nó [@stone1974]. Định nghĩa đòi hỏi $n$ lần khớp, nhưng với bình phương tối thiểu, một lần khớp là đủ.

::: theorem thm:ols-loocv-shortcut (Lối tắt cho kiểm định chéo bỏ một)
Nếu mỗi ma trận thiết kế khi bỏ một hàng vẫn có hạng $p$, thì
$$ Y_i - \hat y_{(i)} = \frac{e_i}{1 - h_{ii}} , \qquad \operatorname{CV} = \frac1n\sum_{i=1}^n \Big(\frac{e_i}{1 - h_{ii}}\Big)^2 . $$
:::

::: proof
Công thức thứ nhất là phần thứ hai của @lem:ols-delete-one. Bình phương nó, cộng theo $i$ và chia cho $n$.
:::

::: lean thm:ols-loocv-shortcut
:::

Lối tắt cho thấy kiểm định chéo trừng phạt quá khớp như thế nào. Phần dư $e_i$ nhỏ với một điểm có giá trị mũ lớn, vì phép khớp đi theo điểm đó, và thừa số $\frac{1}{1 - h_{ii}}$ hóa giải điều này. Trong một đa thức bậc cao, các giá trị mũ ở hai đầu tiến gần 1; trong @fig:ols-overfit, giá trị mũ lớn nhất là $0.55$ ở bậc 3 và $0.999$ ở bậc 9.

::: algorithm alg:ols-loocv (Kiểm định chéo bỏ một bằng lối tắt)
Đầu vào: một ma trận thiết kế $X$ có hạng $p$ và một đáp ứng $\mathbf{y}$. Đầu ra: sai số CV.

1. Phân tích $X = Q_1R$ bằng QR Householder (@alg:ols-qr), và giải $R\hat{\boldsymbol{\beta}} = Q_1^{\mathsf T}\mathbf{y}$.
2. Tính các phần dư $e_i = y_i - \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}$ và các giá trị mũ $h_{ii}$, là bình phương độ dài các hàng của $Q_1$.
3. Trả về $\frac1n\sum_i \big(\frac{e_i}{1 - h_{ii}}\big)^2$.
:::

Trong gói `examples/P2/regress`, `Fit` làm hai bước đầu, và phương thức `LOOCV` của mô hình đã khớp làm bước thứ ba:

```go file=examples/P2/regress/regress.go region=loocv
sum := 0.0
for i, e := range m.Resid {
    d := e / (1 - m.Hat[i]) // the error of the fit without point i
    sum += d * d
}
return sum / float64(m.N)
```

Một phép thử của gói kiểm tra nó với `BruteLOOCV`, hàm khớp lại mô hình $n$ lần.

::: example ex:ols-spring-cv (Kiểm định chéo cho lò xo)
Với lò xo, các phần dư là $-0.2, -0.1, 1.0, -0.9, 0.2$ và các giá trị mũ là $0.6, 0.3, 0.2, 0.3, 0.6$. Các sai số dự báo khi bỏ từng điểm là $-0.5, -0.143, 1.25, -1.286, 0.5$, và $\operatorname{CV} = 0.747$. Sai số huấn luyện là $\frac{1.9}{5} = 0.38$, nhỏ bằng khoảng một nửa. Các điểm ở hai đầu có phần dư nhỏ nhưng sai số dự báo lớn, vì đường thẳng đi theo chúng.
:::

Trong @fig:ols-overfit, CV giảm đến giá trị nhỏ nhất $0.045$ ở bậc 3 và tăng lên $0.87$ ở bậc 9. Nó không tăng đều: ở bậc 8 nó bằng $0.107$, một lời nhắc rằng bản thân CV cũng là một ước lượng có nhiễu. Kiểm định chéo cũng chọn $\lambda$ của hồi quy ridge, với ma trận mũ $X(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}$ thay cho $H$.

## Lấy mẫu lại

Khi các sai số không có phân phối chuẩn, lấy mẫu lại ước lượng phân phối của $\hat{\boldsymbol{\beta}}$ từ dữ liệu. Trong bootstrap theo cặp, rút ngẫu nhiên có hoàn lại $n$ hàng của $(X, \mathbf{y})$, khớp lại, và lặp lại nhiều lần; độ phân tán của các hệ số khớp lại ước lượng các sai số chuẩn của chúng. Trong bootstrap phần dư, giữ $X$ cố định và lập các đáp ứng mới $\hat{\mathbf{y}} + \mathbf{e}^*$, trong đó $\mathbf{e}^*$ rút có hoàn lại $n$ phần dư. Phương pháp thứ nhất cho phép các phương sai khác nhau; phương pháp thứ hai cần các phương sai bằng nhau. Chương 9 xét bootstrap trong trường hợp tổng quát.

::: pitfall pit:ols-select-then-test (Các khoảng sau khi chọn mô hình quá ngắn)
Giả sử ta chọn các cột của một mô hình bằng cách nhìn vào dữ liệu. Nếu sau đó ta tính các khoảng của @sec:ols-inference như thể mô hình đã được cố định từ trước, thì các khoảng quá ngắn. Quá trình tìm kiếm đã ưu tiên những cột có hệ số trông lớn do ngẫu nhiên. Hãy báo cáo cách chọn mô hình, hoặc thử nó trên dữ liệu mà việc chọn không dùng đến.
:::

::: check chk:ols-model-choice
1. Một mô hình có $n = 40$, $p = 5$ và $R^2 = 0.60$. Tìm $\bar R^2$.
2. Một điểm có phần dư $0.3$ và giá trị mũ $0.9$. Sai số dự báo của nó khi bỏ nó ra là bao nhiêu?
3. Vì sao CV luôn ít nhất bằng sai số huấn luyện $\frac{\operatorname{RSS}}{n}$?
:::
