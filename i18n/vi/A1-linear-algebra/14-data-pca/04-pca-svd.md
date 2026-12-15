---
title: PCA qua SVD
source: content/A1-linear-algebra/14-data-pca/04-pca-svd.md
source_hash: "350571d1"
translator: agent
reviewed_by: ""
---

Ma trận hiệp phương sai là $S = X_c^{\mathsf T}X_c/(N - 1)$, và Chương 13 đã tìm các vectơ riêng của một ma trận $A^{\mathsf T}A$ trong SVD của $A$. Vậy các hướng chính đến từ SVD của dữ liệu đã quy tâm, và không cần đến $S$.

::: theorem thm:pca-svd (PCA từ SVD)
Cho $X_c$ là dữ liệu đã quy tâm của một ma trận dữ liệu cỡ $N \times d$, với phân tích giá trị kỳ dị $X_c = U\Sigma W^{\mathsf T}$ và các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots$. Khi đó:

1. các cột $\mathbf{w}_1, \dots, \mathbf{w}_d$ của $W$ là các hướng chính của dữ liệu;
2. phương sai theo $\mathbf{w}_k$ là $\lambda_k = \sigma_k^2/(N - 1)$, với $\sigma_k = 0$ khi $k > \min(N, d)$;
3. ma trận các điểm thành phần chính là $Z = X_cW = U\Sigma$, nên các điểm thành phần chính theo hướng $k$ là $\mathbf{z}_k = \sigma_k\mathbf{u}_k$.
:::

::: proof
Vì $U^{\mathsf T}U = I$,
$$ S = \frac{1}{N - 1}W\Sigma^{\mathsf T}U^{\mathsf T}U\Sigma W^{\mathsf T} = W\Bigl(\frac{1}{N - 1}\Sigma^{\mathsf T}\Sigma\Bigr)W^{\mathsf T} . $$
Ma trận trong ngoặc là ma trận đường chéo, với các phần tử $\sigma_k^2/(N - 1)$ theo thứ tự giảm dần, và $W$ trực giao. Vậy đây là một phân tích phổ của $S$, và ta suy ra phần 1 và phần 2. Với phần 3, $X_cW = U\Sigma W^{\mathsf T}W = U\Sigma$, và cột $k$ của $U\Sigma$ là $\sigma_k\mathbf{u}_k$.
:::

::: lean thm:pca-svd
:::

Định lý cũng cho một chặn trên của số hướng có phương sai dương. Hạng của $X_c$ không vượt quá $d$, và không vượt quá $N - 1$, vì $d$ cột của nó nằm trong không gian con của $\mathbb{R}^N$ gồm các vectơ có tổng các thành phần bằng 0. Vậy có nhiều nhất $\min(N - 1, d)$ số $\lambda_k$ dương. Hai điểm có một hướng với phương sai dương, đó là hướng từ điểm này đến điểm kia.

::: example ex:pca-five-svd
Với năm điểm, @ex:pca-five-directions cho $\lambda_1 = 9$ và $\lambda_2 = 1$. Vậy $\sigma_1 = \sqrt{4 \cdot 9} = 6$ và $\sigma_2 = \sqrt{4 \cdot 1} = 2$. Các vectơ kỳ dị trái là các vectơ điểm thành phần chính chia cho các giá trị kỳ dị:
$$ \mathbf{u}_1 = \frac{\mathbf{z}_1}{6} = \frac{1}{3\sqrt2}(-3, -1, 0, 2, 2), \qquad \mathbf{u}_2 = \frac{\mathbf{z}_2}{2} = \frac{1}{\sqrt2}(0, 0, 0, 1, -1) . $$
Cả hai có độ dài 1, và $X_c = 6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + 2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$.
:::

## Thuật toán

::: algorithm alg:pca (Phân tích thành phần chính)
Đầu vào: một ma trận dữ liệu $X$ cỡ $N \times d$ với $N \ge 2$.

1. $\mathbf{m} \leftarrow$ trung bình các hàng của $X$; $X_c \leftarrow X - \mathbf{1}\mathbf{m}^{\mathsf T}$
2. tính SVD rút gọn $X_c = U\Sigma W^{\mathsf T}$
3. $\lambda_k \leftarrow \sigma_k^2/(N - 1)$ với mỗi $k$
4. $Z \leftarrow U\Sigma$, ma trận các điểm thành phần chính
5. trả về $\mathbf{m}$, các hướng $W$, các phương sai $\lambda_k$ và các điểm thành phần chính $Z$
:::

Trong Go, hàm `PCA` làm theo thuật toán này. Nó gọi `Centre` và hàm `SVD` của gói `examples/A1/svd` ở Chương 13; hàm `SVD` tính SVD rút gọn bằng phương pháp Jacobi một phía của @alg:svd-jacobi:

```go file=examples/A1/pca/pca.go region=svd
mean, xc := Centre(x)
u, sigma, w, _ := svd.SVD(xc) // xc = U Σ W^T
n := float64(len(x))
variances := make([]float64, len(sigma))
for k, s := range sigma {
    variances[k] = s * s / (n - 1)
}
```

Sau đó hàm cố định dấu, như @pit:pca-sign mô tả, rồi tính các điểm thành phần chính:

```go file=examples/A1/pca/pca.go region=scores
scores := make(Matrix, len(u))
for i := range u {
    scores[i] = make([]float64, len(sigma))
    for k, s := range sigma {
        scores[i][k] = u[i][k] * s // the row i of U Σ
    }
}
```

Các bài kiểm thử của gói chạy `PCA` trên năm điểm và kiểm tra trung bình $(4, 5)$, các phương sai 9 và 1, hướng $(1, 1)/\sqrt2$ và các điểm thành phần chính của @ex:pca-five-directions.

## Vì sao không dùng ma trận hiệp phương sai

Bạn cũng có thể tính $S$ bằng `Covariance` rồi đưa nó cho một chương trình tính trị riêng, chẳng hạn phương pháp Jacobi của Chương 12. Với dữ liệu cỡ vừa phải, khi các phương sai có độ lớn tương tự nhau, cả hai cách cho cùng các con số. Cách qua SVD tốt hơn trong hai trường hợp.

Trường hợp thứ nhất là độ chính xác. Tỉ số $\lambda_1/\lambda_d$ giữa các trị riêng của $S$ bằng bình phương của tỉ số $\sigma_1/\sigma_d$ giữa các giá trị kỳ dị của $X_c$, như @sec:conditioning đã chỉ ra đối với hệ phương trình chuẩn. Một phương sai cỡ $10^{-16}$ lần phương sai lớn nhất nằm ở mức sai số làm tròn trong các phần tử của $S$, nên một chương trình tính trị riêng áp dụng cho $S$ không trả về được chữ số đúng nào của phương sai đó. @ex:svd-lauchli cho thấy điều này với một ma trận nhỏ. SVD của $X_c$ làm việc với các căn bậc hai, tức là các $\sigma_k$, và tìm được cùng phương sai nhỏ đó với vài chữ số đúng. Các phương sai nhỏ quan trọng khi bạn tìm các đặc trưng phụ thuộc vào nhau: một phương sai gần 0 cho biết có một tổ hợp của các đặc trưng gần như không đổi.

Trường hợp thứ hai là hình dạng của ma trận. Một tập $N = 100$ bức ảnh cỡ $64 \times 64$ điểm ảnh có $d = 4096$ đặc trưng. Khi đó $S$ có khoảng $1.7 \cdot 10^7$ phần tử, và cần khoảng $Nd^2 \approx 1.7 \cdot 10^9$ phép nhân để lập nó. SVD rút gọn của $X_c$ chỉ cần 100 vectơ kỳ dị, và phương pháp Jacobi làm việc trên 100 cột có độ dài 4096. @exr:pca-eigenfaces dùng điều này.

::: check chk:pca-svd
1. Dữ liệu đã quy tâm của 11 mẫu có các giá trị kỳ dị 10, 5 và 0. Tìm phương sai theo các hướng chính và phương sai toàn phần.
2. Một ma trận dữ liệu có $N = 3$ và $d = 5$. Có nhiều nhất bao nhiêu hướng chính có phương sai dương?
3. Trong @ex:pca-five-svd, kiểm tra rằng hàng thứ 4 của $6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + 2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$ là $(1, 3)$.
:::
