---
title: Tính toán
source: content/P2-statistics/10-least-squares-regression/09-ols-computing.md
source_hash: "7557c74e"
translator: agent
reviewed_by: ""
---

Công thức $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ gợi ý một chương trình: lập $X^{\mathsf T}X$ và giải hệ phương trình chuẩn. Với một số tập dữ liệu, cách này trả về những con số không có chữ số nào đúng, mà không có cảnh báo nào. Mục này cho thấy vì sao, và thay vào đó tính phép khớp bằng QR Householder, như các chương trình thống kê vẫn làm.

## Hai con đường đến cùng một ước lượng

Con đường thứ nhất lập $X^{\mathsf T}X$ và $X^{\mathsf T}\mathbf{y}$, rồi giải hệ phương trình chuẩn bằng phương pháp Cholesky, vì $X^{\mathsf T}X$ xác định dương. Con đường thứ hai phân tích $X = Q_1R$, trong đó $Q_1$ cỡ $n \times p$ có các cột trực chuẩn và $R$ là ma trận tam giác trên, rồi giải $R\hat{\boldsymbol{\beta}} = Q_1^{\mathsf T}\mathbf{y}$ bằng phép thế ngược (@thm:least-squares-qr). Trong số học chính xác, hai con đường cho cùng một đáp số, vì $R^{\mathsf T}R = X^{\mathsf T}X$.

Trong số học dấu phẩy động, chúng khác nhau. Một bộ giải hệ với ma trận $A$ có thể mất khoảng $\log_{10}\kappa(A)$ chữ số thập phân trong khoảng 16 chữ số của độ chính xác kép, trong đó $\kappa$ là số điều kiện của @def:condition-number. Các giá trị kỳ dị của $X^{\mathsf T}X$ là bình phương các giá trị kỳ dị của $X$, nên
$$ \kappa(X^{\mathsf T}X) = \kappa(X)^2 . $$
Hệ phương trình chuẩn làm số chữ số bị mất tăng gấp đôi ngay từ trước khi bắt đầu giải. Con đường QR làm việc trực tiếp với $X$, và sai số của nó được chi phối bởi $\kappa(X)$ với một phép khớp có phần dư nhỏ.

::: example ex:ols-ill-conditioned (Một đa thức trên một đoạn ngắn)
Lấy 30 điểm $x_i = 10 + \frac{i}{29}$, $i = 0, \dots, 29$, các cột $1, x, x^2, x^3, x^4$, mọi hệ số bằng 1, và $\mathbf{y} = X\boldsymbol{\beta}$ không có nhiễu. Các cột gần song song, vì trên $[10, 11]$, $x^4$ hầu như không khác một tổ hợp của các lũy thừa thấp hơn. Ở đây $\kappa(X) = 3.0 \cdot 10^{10}$ và $\kappa(X^{\mathsf T}X) = 3.1 \cdot 10^{19}$, lớn hơn nghịch đảo $4.5 \cdot 10^{15}$ của độ chính xác máy. Phép thử `TestIllConditioned` của gói giải bài toán theo cả hai cách. QR Householder trả về $\hat{\boldsymbol{\beta}}$ với sai số tương đối $9.6 \cdot 10^{-7}$. Hệ phương trình chuẩn trả về một vectơ với sai số tương đối 45: không chữ số nào đúng. Với bậc 5, $\kappa(X^{\mathsf T}X) = 4.3 \cdot 10^{21}$, và phương pháp Cholesky dừng lại, vì $X^{\mathsf T}X$ tính được không xác định dương.
:::

Các số điều kiện tăng nhanh theo bậc: $\kappa(X)$ bằng $1.6 \cdot 10^5$, $6.8 \cdot 10^7$, $3.0 \cdot 10^{10}$ và $1.3 \cdot 10^{13}$ với các bậc từ 2 đến 5. Phần lớn điều này là do ta tự gây ra. Thay $x$ bằng $t = \frac{x - \bar x}{s_x}$ trước khi lập các lũy thừa, và thiết kế bậc 4 có $\kappa = 14.7$. Các giá trị khớp không đổi, vì các cột sinh ra cùng một không gian.

## QR Householder

Một phép phản xạ Householder $I - 2\frac{\mathbf{v}\mathbf{v}^{\mathsf T}}{\mathbf{v}^{\mathsf T}\mathbf{v}}$ biến một vectơ được chọn thành một bội của $\mathbf{e}_1$ (@def:householder-reflection). Áp dụng lần lượt cho từng cột của $X$, các phép phản xạ như vậy biến $X$ thành ma trận tam giác trên. Mỗi phép phản xạ là trực giao, nên nó giữ nguyên độ dài và không làm tăng số điều kiện. Alston Householder đưa ra phép tam giác hóa này năm 1958 [@householder1958], và năm 1965 Gene Golub dùng nó để giải các bài toán bình phương tối thiểu mà không cần ma trận của hệ phương trình chuẩn [@golub1965b].

::: algorithm alg:ols-qr (Bình phương tối thiểu bằng QR Householder)
Đầu vào: một ma trận $X$ cỡ $n \times p$ với $n \ge p$, và $\mathbf{y} \in \mathbb{R}^n$. Đầu ra: $\hat{\boldsymbol{\beta}}$, hoặc một thông báo rằng các cột phụ thuộc tuyến tính.

1. Chép $X$ vào $R$. Với $k = 1, \dots, p$:
2. Gọi $\mathbf{a}$ là các phần tử $k, \dots, n$ của cột $k$ của $R$. Nếu $\lVert\mathbf{a}\rVert$ nhỏ hơn một ngưỡng dung sai nhỏ nhân với độ lớn của $X$, dừng lại: cột $k$ nằm trong bao tuyến tính của các cột trước nó.
3. Đặt $\alpha = -\operatorname{sign}(a_1)\lVert\mathbf{a}\rVert$ và $\mathbf{v} = \mathbf{a} - \alpha\mathbf{e}_1$. Áp dụng phép phản xạ của $\mathbf{v}$ cho các hàng $k, \dots, n$ của các cột $k, \dots, p$ của $R$, và giữ lại $\mathbf{v}$.
4. Áp dụng lần lượt $p$ phép phản xạ đã lưu cho $\mathbf{y}$, và gọi $\mathbf{c}$ là $p$ phần tử đầu tiên của kết quả.
5. Giải hệ tam giác $R\hat{\boldsymbol{\beta}} = \mathbf{c}$, với khối $p \times p$ phía trên của $R$, bằng phép thế ngược.
:::

Dấu của $\alpha$ ngược với dấu của $a_1$, để $a_1 - \alpha$ là tổng của hai số cùng dấu, và không có chữ số nào bị triệt tiêu. Chương trình không lập $Q_1$ để giải bài toán. Nó giữ các vectơ $\mathbf{v}$ và áp dụng các phép phản xạ cho $\mathbf{y}$. Đây là bước 3 trong `HouseholderQR`:

```go file=examples/P2/regress/regress.go region=householder
norm := colNorm(R, k, k) // the length of the column below row k
if norm <= 1e-13*scale {
    return nil, ErrRank // column k is in the span of the others
}
alpha := -math.Copysign(norm, R[k][k])
v := make([]float64, n-k)
for i := k; i < n; i++ {
    v[i-k] = R[i][k]
}
v[0] -= alpha // v = a - alpha e_1, with no cancellation
vv := dot(v, v)
for j := k; j < p; j++ { // apply H = I - 2 v v^T / (v^T v)
    s := 0.0
    for i := k; i < n; i++ {
        s += v[i-k] * R[i][j]
    }
    s *= 2 / vv
    for i := k; i < n; i++ {
        R[i][j] -= s * v[i-k]
    }
}
```

Biến `scale` là độ dài cột lớn nhất của $X$, và phép kiểm tra ở bước 2 bắt được một thiết kế thiếu hạng, chẳng hạn bẫy biến chỉ thị của @pit:ols-dummy-trap, với lỗi `ErrRank`. Phép phân tích tốn khoảng $2np^2 - \frac23p^3$ phép tính, nhiều nhất là gấp đôi chi phí lập $X^{\mathsf T}X$.

## Các đại lượng chẩn đoán từ phép phân tích

Phép phân tích cho các đại lượng khác của chương mà không cần lập $X^{\mathsf T}X$. Từ $X = Q_1R$ và $Q_1^{\mathsf T}Q_1 = I$,
$$ H = Q_1R(R^{\mathsf T}R)^{-1}R^{\mathsf T}Q_1^{\mathsf T} = Q_1Q_1^{\mathsf T} , \qquad (X^{\mathsf T}X)^{-1} = R^{-1}R^{-\mathsf T} . $$
Vậy giá trị mũ $h_{ii}$ là bình phương độ dài của hàng $i$ của $Q_1$, và các sai số chuẩn chỉ cần nghịch đảo của ma trận tam giác $R$. `Fit` tính theo cách này các hệ số, các phần dư, các giá trị mũ, $s^2$, các sai số chuẩn và các thống kê $t$. Các phương thức của mô hình đã khớp cho các đại lượng chẩn đoán khác, các khoảng cho một hệ số, và các sai số chuẩn tại một hàng mới. `Ridge` giải bài toán ridge như bài toán bình phương tối thiểu của ma trận xếp chồng $\begin{bmatrix} X \\ \sqrt\lambda I \end{bmatrix}$ với đáp ứng $(\mathbf{y}, \mathbf{0})$, cũng bằng QR. Nó phạt mọi cột, nên hãy đưa cho nó các cột đã quy tâm và co giãn, không có hệ số chặn.

::: pitfall pit:ols-raw-powers (Các lũy thừa thô tạo ra một thiết kế tồi)
Các lũy thừa $x, x^2, x^3, \dots$ của một biến ở xa 0 gần song song, như @ex:ols-ill-conditioned cho thấy. Hãy quy tâm và co giãn biến trước, hoặc dùng các đa thức trực giao. Mô hình và các giá trị khớp không thay đổi, nhưng số điều kiện có thể giảm đi nhiều bậc độ lớn.
:::

::: check chk:ols-computing
1. Một thiết kế có $\kappa(X) = 10^6$. Hệ phương trình chuẩn có thể mất khoảng bao nhiêu chữ số? Còn QR thì sao?
2. Vì sao $\kappa(X^{\mathsf T}X) = \kappa(X)^2$? Hãy dùng SVD.
3. Với $X = Q_1R$, chứng minh rằng $\sum_i h_{ii} = p$ từ $Q_1^{\mathsf T}Q_1 = I$.
:::
