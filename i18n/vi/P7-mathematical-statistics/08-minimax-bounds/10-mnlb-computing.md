---
title: "Tính toán"
source: content/P7-mathematical-statistics/08-minimax-bounds/10-mnlb-computing.md
source_hash: "74569a2c"
translator: agent
reviewed_by: ""
---

Các định lý cho cấp của độ rộng băng tốt nhất, nhưng một chương trình cần một con số. Phương pháp kiểm định chéo lấy số này từ dữ liệu, cả khi ước lượng một mật độ.

::: algorithm alg:mnlb-cross-validation (Kiểm định chéo cho một mật độ)
Đầu vào: dữ liệu $x_1, \ldots, x_n$, một hạch và các độ rộng băng $h_1, \ldots, h_k$. Đầu ra: một trong các độ rộng băng đó.

1. Với mỗi $h$, tính $\int \hat f_h^2 \, dx$. Với hạch chuẩn, tích phân này là $\frac{1}{n^2} \sum_{i, j} \varphi_{2h^2}(x_i - x_j)$, trong đó $\varphi_a$ là mật độ của $N(0, a)$.
2. Gọi $\hat f_{h, -i}$ là ước lượng khi bỏ $x_i$. Tính
$$ \mathrm{CV}(h) = \int \hat f_h^2 \, dx - \frac2n \sum_{i=1}^n \hat f_{h, -i}(x_i) . $$ {#eq:mnlb-cv}
3. Trả về độ rộng băng có $\mathrm{CV}(h)$ nhỏ nhất.
:::

Sai số bình phương tích phân là $\int \hat f_h^2 - 2 \int \hat f_h f + \int f^2$. Số hạng cuối không phụ thuộc vào $h$. Khi cho trước các dữ liệu khác, kỳ vọng của $\hat f_{h, -i}(X_i)$ là $\int \hat f_{h, -i} f$. Mặt khác, kỳ vọng của $\hat f_h(x)$ không phụ thuộc vào $n$, nên $E \int \hat f_{h, -i} f = E \int \hat f_h f$. Do đó, với $f$ và $K$ có bình phương khả tích
$$ E \, \mathrm{CV}(h) = E \int (\hat f_h - f)^2 \, dx - \int f^2 \, dx . $$ {#eq:mnlb-cv-mean}
Tích phân của bình phương là một tổng trên các cặp:

```go file=examples/P7/rates/rates.go region=cv
n := float64(len(x))
square, out := 0.0, 0.0 // sums over the pairs i < j
for i := range x {
    for j := i + 1; j < len(x); j++ {
        u := (x[i] - x[j]) / h
        square += Density(u/math.Sqrt2) / math.Sqrt2
        out += Density(u)
    }
}
integral := (n*Density(0)/math.Sqrt2 + 2*square) / (n * n * h)
return integral - 4*out/(n*(n-1)*h)
```

Phép tính này cần $\frac{n(n-1)}{2}$ bước cho mỗi $h$. Với $n$ lớn, trước hết người ta đếm số dữ liệu trong các ô của một lưới mịn.

## Sai số của kiểm định chéo

Độ rộng băng được chọn phụ thuộc vào dữ liệu, nên @eq:mnlb-cv-mean không cho biết gì về sai số của chính lựa chọn này. Ta mô phỏng sai số đó với $400$ mẫu chuẩn có $n = 100$ và $15$ độ rộng băng từ $0.1$ đến $1.2$.

| Độ rộng băng | Sai số bình phương tích phân trung bình | Sai số chuẩn |
| --- | --- | --- |
| kiểm định chéo | $0.0085$ | $0.0004$ |
| $1.06 \, S \, n^{-1/5}$, với độ lệch chuẩn $S$ của mẫu | $0.0057$ | $0.0002$ |
| giá trị cố định tốt nhất $0.445$ | $0.0053$ | $0.0002$ |

Giá trị chính xác cho dòng cuối là $0.00541$. Các độ rộng băng được chọn có trung bình $0.42$ và độ lệch chuẩn $0.13$. Vậy với dữ liệu chuẩn, quy tắc với $1.06$ tốt hơn. Nhưng quy tắc này dựa sẵn trên hình dạng của phân phối chuẩn, và với một mật độ có hai đỉnh, nó lấy một độ rộng băng quá lớn.

## Hệ số góc

Trên các trục lôgarit, một sai số $c \, n^{-r}$ là một đường thẳng có hệ số góc $-r$. Các sai số chính xác @eq:mnlb-normal-mise tại các độ rộng băng tốt nhất có các hệ số góc $-0.721$, $-0.756$, $-0.774$ và $-0.785$ giữa các giá trị $n = 10^2$, $10^3$, $10^4$, $10^5$ và $10^6$. Các hệ số góc này tiến chậm đến gần $-0.8$.

::: check chk:mnlb-computing
1. Vì sao bước 2 bỏ $x_i$ ra ngoài? Điều gì xảy ra với $\frac1n \sum_i \hat f_h(x_i)$ khi $h \to 0$?
2. Giá trị $\mathrm{CV}(h)$ có thể âm không?
3. Bạn dự đoán hệ số góc nào cho sai số của @thm:mnlb-kernel-upper với $\beta = 1$?
:::
