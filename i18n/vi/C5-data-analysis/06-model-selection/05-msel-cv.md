---
title: "Kiểm định chéo"
source: content/C5-data-analysis/06-model-selection/05-msel-cv.md
source_hash: "b9dd93a5"
translator: agent
reviewed_by: ""
---

Kiểm định chéo để riêng một phần dữ liệu huấn luyện, khớp trên phần còn lại, và đo mô hình khớp trên phần đã để riêng. P2 đã làm điều này với từng hàng một (@def:ols-loocv). Mục này để riêng những phần lớn hơn và mở rộng lối tắt của @thm:ols-loocv-shortcut cho các phép khớp có phạt.

## Kiểm định chéo k phần

::: definition def:msel-kfold (Kiểm định chéo k phần)
Chia các hàng $1, \dots, n$ thành $k$ phần có cỡ gần bằng nhau, và gọi $\kappa(i)$ là phần chứa hàng $i$. Gọi $\hat f^{-j}$ là mô hình khớp trên các hàng nằm ngoài phần $j$. Sai số **kiểm định chéo k phần** là
$$ \operatorname{CV} = \frac{1}{n} \sum_{i=1}^n L\big(y_i, \hat f^{-\kappa(i)}(x_i)\big) . $$ {#eq:msel-kfold}
:::

::: lean def:msel-kfold
:::

Với $k = n$ mỗi phần là một hàng, và CV là sai số bỏ một của P2. Mỗi phép khớp dùng $n(k-1)/k$ hàng, nên CV ước lượng sai số kiểm tra của một mô hình khớp trên ít hàng hơn số hàng ta có. Với $k = 5$ hoặc $k = 10$ độ chệch này nhỏ, và $k$ phép khớp tốn ít hơn $n$ phép khớp.

::: algorithm alg:msel-kfold (Kiểm định chéo k phần)
Đầu vào: dữ liệu, số phần $k$, một hạt giống và một quy tắc khớp.
1. rút một số ngẫu nhiên đều cho mỗi hàng từ bộ sinh với hạt giống đó
2. gán cho hàng có thứ hạng $r$, đếm từ 0, phần $(r \bmod k) + 1$
3. với $j = 1, \dots, k$:
4. | khớp quy tắc trên các hàng nằm ngoài phần $j$
5. | cộng mất mát của mô hình khớp tại mỗi hàng của phần $j$ vào một tổng, và giữ mất mát trung bình $e_j$ của phần đó
6. trả về tổng chia cho $n$, cùng $e_1, \dots, e_k$
:::

Hàm `KFold` của `examples/C5/selection/selection.go` thực hiện các dòng 3 đến 6. Quy tắc khớp của nó nhận các hàng huấn luyện và trả về mất mát tại một hàng để riêng:

```go file=examples/C5/selection/selection.go region=kfold
n := len(fold)
total, errs := 0.0, make([]float64, k)
for j := range k {
    var train, held []int
    for i, f := range fold {
        if f == j {
            held = append(held, i)
        } else {
            train = append(train, i)
        }
    }
    loss := fit(train) // fit on the other folds
    for _, i := range held {
        l := loss(i)
        total += l
        errs[j] += l / float64(len(held))
    }
}
```

Với 50 xe huấn luyện của @sec:msel-opening ta dùng $k = 10$ và hạt giống 6, nên mỗi phần có năm xe (@fig:msel-folds). Phần thứ nhất chứa các xe huấn luyện 2, 6, 17, 30 và 48, đếm theo thứ tự trong tệp.

::: figure fig:msel-folds {fig=c5-msel-folds width=0.85}
Mười phần của kiểm định chéo 10 phần trên 50 xe huấn luyện. Mỗi hàng là một vòng và mỗi cột là một xe, theo thứ tự trong tệp. Năm ô sẫm của một hàng là các xe được để riêng ở vòng đó, và mỗi xe được để riêng đúng một lần.
:::

Sai số kiểm định chéo của các đa thức là 28.0 ở bậc 1 và nhỏ nhất ở bậc 2, bằng 26.6. Sau đó nó tăng, không đều, tới $5.5 \cdot 10^{7}$ ở bậc 12. Vậy kiểm định chéo chọn bậc 2, như tập kiểm tra đã chọn, mà không dùng một xe kiểm tra nào. Tuy vậy, giá trị 26.6 của nó không gần sai số kiểm tra 19.1. 50 xe huấn luyện phân tán quanh đường cong nhiều hơn các xe kiểm tra: ngay cả sai số huấn luyện của bậc 2 cũng là 22.8. Năm xe mỗi phần cho một ước lượng nhiều nhiễu, và @exr:msel-cars-folds lặp lại việc chọn với các hạt giống khác.

## Lối tắt cho bình phương tối thiểu có phạt

Kiểm định chéo bỏ một cần $n$ phép khớp. Với bình phương tối thiểu, một phép khớp là đủ, theo @thm:ols-loocv-shortcut. Điều này cũng đúng cho bình phương tối thiểu với một số hạng phạt bậc hai, bao gồm hồi quy ridge và các spline làm trơn.

Cho $X$ là một ma trận cỡ $n \times p$ với các hàng $x_i^{\mathsf T}$, cho $\Omega$ là một ma trận đối xứng nửa xác định dương cỡ $p \times p$, và cho $\lambda \ge 0$. Phép khớp cực tiểu hóa
$$ Q(b) = \sum_{i=1}^n (y_i - x_i^{\mathsf T} b)^2 + \lambda\, b^{\mathsf T} \Omega b . $$ {#eq:msel-penalized}
Nếu $A = X^{\mathsf T} X + \lambda\Omega$ khả nghịch, điểm cực tiểu là $\hat b = A^{-1} X^{\mathsf T} y$, và $\hat y = S y$ với $S = X A^{-1} X^{\mathsf T}$. Hồi quy ridge có $\Omega = I$, hoặc $I$ với một số 0 ở vị trí của hệ số chặn.

::: theorem thm:msel-smoother-loocv (Lối tắt bỏ một cho số hạng phạt bậc hai)
Cho $A$ khả nghịch, và với mỗi $i$ cho $A_{-i} = A - x_i x_i^{\mathsf T}$ khả nghịch. Gọi $\hat b_{-i}$ là điểm cực tiểu của @eq:msel-penalized khi bỏ số hạng của hàng $i$, và đặt $\hat y_{-i} = x_i^{\mathsf T} \hat b_{-i}$. Khi đó $S_{ii} < 1$ và
$$ y_i - \hat y_{-i} = \frac{y_i - \hat y_i}{1 - S_{ii}} . $$ {#eq:msel-loocv-shortcut}
:::

::: proof
Các ma trận $A$ và $A_{-i}$ nửa xác định dương và khả nghịch, nên chúng xác định dương. Theo bổ đề định thức ma trận, $\det A_{-i} = \det A \,(1 - x_i^{\mathsf T} A^{-1} x_i)$. Cả hai định thức đều dương, nên $S_{ii} = x_i^{\mathsf T} A^{-1} x_i < 1$.

Gọi $Q_{-i}$ là @eq:msel-penalized khi bỏ số hạng của hàng $i$. Ma trận Hessian của nó là $2A_{-i}$, nên $\hat b_{-i}$ là điểm cực tiểu duy nhất của nó. Gọi $z$ là $y$ với $y_i$ được thay bằng $\hat y_{-i}$, và gọi $Q_z$ là @eq:msel-penalized với $z$ thay cho $y$. Với mọi $b$,
$$ Q_z(b) = Q_{-i}(b) + (\hat y_{-i} - x_i^{\mathsf T} b)^2 \ge Q_{-i}(b) \ge Q_{-i}(\hat b_{-i}) = Q_z(\hat b_{-i}) . $$
Vậy $\hat b_{-i}$ cực tiểu hóa $Q_z$, và $\hat b_{-i} = A^{-1} X^{\mathsf T} z$. Khi đó hàng $i$ của $Sz$ là
$$ \hat y_{-i} = \sum_{j \ne i} S_{ij} y_j + S_{ii} \hat y_{-i} = \hat y_i - S_{ii} y_i + S_{ii} \hat y_{-i} . $$
Vậy $\hat y_i - \hat y_{-i} = S_{ii}(y_i - \hat y_{-i})$. Lấy $y_i - \hat y_{-i}$ trừ đi cả hai vế: $y_i - \hat y_i = (1 - S_{ii})(y_i - \hat y_{-i})$. Chia cho $1 - S_{ii} > 0$.
:::

::: lean thm:msel-smoother-loocv
:::

::: algorithm alg:msel-loocv-smoother (Sai số bỏ một của một phép khớp có phạt)
Đầu vào: $X$, $y$, $\Omega$ và $\lambda$ với $A = X^{\mathsf T} X + \lambda\Omega$ khả nghịch.
1. phân tích $A$, và giải $A\hat b = X^{\mathsf T} y$
2. với $i = 1, \dots, n$:
3. | $\hat y_i \leftarrow x_i^{\mathsf T} \hat b$, giải $Aw = x_i$, và $S_{ii} \leftarrow x_i^{\mathsf T} w$
4. | $r_i \leftarrow (y_i - \hat y_i)/(1 - S_{ii})$
5. trả về $\frac{1}{n} \sum_i r_i^2$
:::

Các hàm `FitPenalized` và `LOOShortcut` thực hiện các dòng 1 đến 3 và các dòng 4 và 5. Phép kiểm thử `TestLOOShortcut` khớp hồi quy ridge bậc 10 trên toàn bộ 392 xe, với $\lambda = 1$ và hệ số chặn không bị phạt. 392 phần dư của lối tắt khớp với 392 lần khớp lại tường minh tới sai khác $10^{-9}$.

::: pitfall pit:msel-knn-shortcut (Lối tắt không đúng cho láng giềng gần nhất)
Phép khớp k láng giềng gần nhất tại các điểm thiết kế là một bộ làm trơn tuyến tính. Với các điểm thiết kế phân biệt, hàng $i$ là láng giềng gần nhất của chính nó, nên $S_{ii} = 1/k$. Nhưng phép khớp này không cực tiểu hóa một tiêu chuẩn như @eq:msel-penalized, và các tập láng giềng thay đổi khi bỏ hàng $i$ ra. Khi đó vế phải của @eq:msel-loocv-shortcut là phần dư của trung bình của $k - 1$ hàng khác gần nhất, chứ không phải của $k$ hàng gần nhất (@exr:msel-knn-shortcut).
:::

## Kiểm định chéo tổng quát hóa

Lối tắt cần mọi $S_{ii}$. Kiểm định chéo tổng quát hóa chỉ cần tổng của chúng.

::: definition def:msel-gcv (Kiểm định chéo tổng quát hóa)
Với một bộ làm trơn tuyến tính $\hat y = Sy$ có $\operatorname{tr} S < n$, sai số **kiểm định chéo tổng quát hóa** là
$$ \operatorname{GCV} = \frac{1}{n} \sum_{i=1}^n \Big(\frac{y_i - \hat y_i}{1 - \operatorname{tr}(S)/n}\Big)^2 . $$
:::

::: lean def:msel-gcv
:::

Nó thay mỗi $S_{ii}$ trong @eq:msel-loocv-shortcut bằng trung bình của chúng. Golub, Heath và Wahba đã chỉ ra rằng GCV là sai số bỏ một sau một phép quay dữ liệu làm cho mọi phần tử đường chéo của $S$ bằng nhau [@golub1979] (@exr:msel-gcv-rotation). Với hồi quy ridge, vết bằng $1 + \operatorname{df}(\lambda)$, và SVD cho giá trị này với mọi $\lambda$ cùng một lúc. Khi $\operatorname{tr}(S)/n$ nhỏ, GCV gần với Cp (@exr:msel-gcv-ls).

::: algorithm alg:msel-gcv (Kiểm định chéo tổng quát hóa)
Đầu vào: $y$, các giá trị khớp $\hat y = Sy$ và $\operatorname{tr} S$.
1. $\operatorname{RSS} \leftarrow \sum_i (y_i - \hat y_i)^2$
2. trả về $(\operatorname{RSS}/n) / (1 - \operatorname{tr}(S)/n)^2$
:::

Trên 50 xe huấn luyện, sai số bỏ một nhỏ nhất ở bậc 2, bằng 26.4, và GCV nhỏ nhất ở bậc 2, bằng 25.8. Cả ba ước lượng đều chọn bậc 2.

## Quy tắc một sai số chuẩn

Một sai số kiểm định chéo là trung bình của $k$ sai số theo phần $e_j$, và độ phân tán của chúng cho một sai số chuẩn
$$ \operatorname{se} = \frac{s_e}{\sqrt k} , $$
trong đó $s_e$ là độ lệch chuẩn mẫu của $e_1, \dots, e_k$. Cách này bỏ qua việc các phần dùng chung các hàng huấn luyện, nên nó chỉ là một chỉ dẫn thô. Quy tắc một sai số chuẩn lấy sai số kiểm định chéo nhỏ nhất và sai số chuẩn của nó, rồi chọn mô hình đơn giản nhất có sai số không vượt quá tổng của hai số đó.

Ta chọn trọng số của lasso trên các mẫu rượu vang theo cách này (@fig:msel-cv-curve). Lưới gồm 100 trọng số của Chương 4, từ $\lambda_{\max} = 0.39$ xuống $\lambda_{\max}/1000$. Các phần lấy từ hạt giống 6. Mỗi phần chuẩn hóa các phép đo bằng các trung bình và thang đo của chính các hàng huấn luyện của nó, để các hàng để riêng không tham gia vào phép khớp.

::: figure fig:msel-cv-curve {fig=c5-msel-cv-curve width=0.85}
Sai số kiểm định chéo 10 phần của lasso trên 1199 mẫu rượu vang huấn luyện theo trọng số, trên một thang lôgarit giảm dần sang phải, và cứ bốn trọng số lại có một thanh một sai số chuẩn. Đường chấm chấm nằm ngang là sai số nhỏ nhất cộng sai số chuẩn của nó. Các đường chấm chấm thẳng đứng đánh dấu sai số nhỏ nhất, tại $\lambda = 0.0042$, và lựa chọn của quy tắc một sai số chuẩn, tại $\lambda = 0.045$, nơi đường cong lần đầu gặp đường nằm ngang.
:::

Sai số bằng 0.66 tại $\lambda_{\max}$, nơi mọi hệ số bằng 0. Nó nhỏ nhất tại $\lambda = 0.00422$: bằng 0.422, với sai số chuẩn 0.013 và mười hệ số khác không. Quy tắc một sai số chuẩn chuyển tới $\lambda = 0.0453$, với bảy hệ số khác không: độ axit cố định, độ axit bay hơi, clorua, lưu huỳnh đioxit toàn phần, pH, sulphat và nồng độ cồn. Trên 400 mẫu rượu vang kiểm tra, hai lựa chọn có sai số kiểm tra 0.435 và 0.434. Mô hình đơn giản hơn dự đoán tốt ngang vậy, và lần này tập kiểm tra không tham gia vào việc chọn.

::: check chk:msel-cv
1. Với $n = 1000$ hàng, mỗi phép khớp của kiểm định chéo 10 phần dùng bao nhiêu hàng?
2. Với bình phương tối thiểu có $p$ cột, trung bình của các $S_{ii}$ là bao nhiêu?
3. Vì sao mỗi phần phải chuẩn hóa các phép đo bằng chính các hàng huấn luyện của nó?
:::
