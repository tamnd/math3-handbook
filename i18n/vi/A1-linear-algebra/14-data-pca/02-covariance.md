---
title: Ma trận hiệp phương sai
source: content/A1-linear-algebra/14-data-pca/02-covariance.md
source_hash: "ef1352c3"
translator: agent
reviewed_by: ""
---

Phương sai trong @eq:pca-variance mô tả một đặc trưng. Hai đặc trưng còn có thể cùng biến thiên: trong dữ liệu hoa diên vĩ, một bông hoa có cánh hoa dài thường có đài hoa dài, như @fig:pca-opening cho thấy. [Hiệp phương sai]{.idx} của hai đặc trưng $j$ và $k$ đo điều này. Nó bằng
$$ s_{jk} = \frac{1}{N - 1}\sum_{i=1}^{N} (x_{ij} - m_j)(x_{ik} - m_k) , $$ {#eq:pca-covariance-entry}
tức là tích vô hướng của cột $j$ và cột $k$ của $X_c$, chia cho $N - 1$. Một số hạng của tổng dương khi mẫu nằm cùng một phía so với cả hai trung bình, và âm khi mẫu nằm ở hai phía khác nhau. Vậy $s_{jk} > 0$ khi hai đặc trưng có xu hướng cùng lớn, và $s_{jk} < 0$ khi đặc trưng này có xu hướng lớn ở chỗ đặc trưng kia nhỏ. Với $j = k$, hiệp phương sai chính là phương sai $s_j^2$.

Mọi tích vô hướng của các cột của $X_c$ là các phần tử của một tích ma trận duy nhất, $X_c^{\mathsf T}X_c$.

::: definition def:sample-covariance (Ma trận hiệp phương sai mẫu)
Cho $X$ là một ma trận dữ liệu cỡ $N \times d$ với $N \ge 2$, và $X_c$ là dữ liệu đã quy tâm của nó. Ta gọi ma trận cỡ $d \times d$ sau đây là **ma trận hiệp phương sai mẫu** của $X$:
$$ S = \frac{1}{N - 1}X_c^{\mathsf T}X_c . $$ {#eq:pca-covariance}
Phần tử $(j, k)$ của nó là hiệp phương sai $s_{jk}$, và các phần tử trên đường chéo của nó là các phương sai $s_1^2, \dots, s_d^2$.
:::

::: lean def:sample-covariance
:::

::: example ex:pca-five-covariance
Với năm điểm của @ex:pca-five-points,
$$ X_c^{\mathsf T}X_c = \begin{bmatrix} -3 & -1 & 0 & 1 & 3 \\ -3 & -1 & 0 & 3 & 1 \end{bmatrix}\begin{bmatrix} -3 & -3 \\ -1 & -1 \\ 0 & 0 \\ 1 & 3 \\ 3 & 1 \end{bmatrix} = \begin{bmatrix} 20 & 16 \\ 16 & 20 \end{bmatrix} , \qquad S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix} . $$
Hiệp phương sai $4$ dương: các điểm đi lên từ trái sang phải.
:::

Với dữ liệu hoa diên vĩ, khi các đặc trưng xếp theo thứ tự chiều dài đài hoa, chiều rộng đài hoa, chiều dài cánh hoa, chiều rộng cánh hoa,
$$ S = \begin{bmatrix} 0.686 & -0.042 & 1.274 & 0.516 \\ -0.042 & 0.190 & -0.330 & -0.122 \\ 1.274 & -0.330 & 3.116 & 1.296 \\ 0.516 & -0.122 & 1.296 & 0.581 \end{bmatrix} . $$ {#eq:pca-iris-covariance}
Chiều dài đài hoa, chiều dài cánh hoa và chiều rộng cánh hoa có hiệp phương sai dương với nhau. Chiều rộng đài hoa có hiệp phương sai âm và nhỏ với ba đặc trưng còn lại.

Hàm `Covariance` tính $S$ từ $X_c$ theo từng phần tử, như trong @eq:pca-covariance-entry:

```go file=examples/A1/pca/pca.go region=covariance
n, d := len(xc), len(xc[0])
s := make(Matrix, d)
for j := range s {
    s[j] = make([]float64, d)
    for k := range s[j] {
        for i := 0; i < n; i++ {
            s[j][k] += xc[i][j] * xc[i][k]
        }
        s[j][k] /= float64(n - 1)
    }
}
return s
```

Hàm này tốn khoảng $Nd^2$ phép nhân. Một nửa số phép nhân đó là thừa, vì $s_{kj} = s_{jk}$; một chương trình nhanh hơn chỉ tính các phần tử với $j \le k$.

## Hệ số tương quan

Giống như phương sai, độ lớn của một hiệp phương sai phụ thuộc vào đơn vị đo. Chia cho hai độ lệch chuẩn để bỏ đơn vị, ta được [hệ số tương quan]{.idx}
$$ r_{jk} = \frac{s_{jk}}{s_js_k} = \frac{\mathbf{c}_j \cdot \mathbf{c}_k}{\lVert \mathbf{c}_j \rVert\,\lVert \mathbf{c}_k \rVert} , $$
trong đó $\mathbf{c}_j$ và $\mathbf{c}_k$ là các cột của $X_c$. Nó là côsin của góc giữa hai cột đã quy tâm trong $\mathbb{R}^N$. Theo bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz), nó nằm giữa $-1$ và $1$. Nó bằng $\pm1$ chỉ khi một cột đã quy tâm là bội của cột kia, tức là khi các điểm $(x_{ij}, x_{ik})$ nằm trên một đường thẳng. Năm điểm có $r_{12} = 4/(\sqrt5\sqrt5) = 0.8$. Các hệ số tương quan của dữ liệu hoa diên vĩ có ở @sec:iris.

Ma trận hiệp phương sai của dữ liệu đã chuẩn hóa là ma trận gồm mọi hệ số tương quan. Các phần tử trên đường chéo của nó đều bằng 1.

## Nửa xác định dương

Ma trận hiệp phương sai đối xứng, vì $(X_c^{\mathsf T}X_c)^{\mathsf T} = X_c^{\mathsf T}X_c$. Nó còn một tính chất nữa, và phần còn lại của chương dựa vào tính chất này.

::: theorem thm:covariance-psd (Ma trận hiệp phương sai nửa xác định dương)
Ma trận hiệp phương sai mẫu $S$ của một ma trận dữ liệu cỡ $N \times d$ là đối xứng và nửa xác định dương. Nó xác định dương khi và chỉ khi các cột của $X_c$ độc lập tuyến tính, và điều này đòi hỏi $N \ge d + 1$.
:::

::: proof
Với mọi $\mathbf{w}$ thuộc $\mathbb{R}^d$,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \frac{1}{N - 1}(X_c\mathbf{w})^{\mathsf T}(X_c\mathbf{w}) = \frac{\lVert X_c\mathbf{w} \rVert^2}{N - 1} \ge 0 . $$
Vậy $S$ nửa xác định dương. Giá trị này bằng 0 khi và chỉ khi $X_c\mathbf{w} = \mathbf{0}$. Do đó $\mathbf{w}^{\mathsf T}S\mathbf{w} > 0$ với mọi $\mathbf{w} \ne \mathbf{0}$ khi và chỉ khi không gian null của $X_c$ là $\{\mathbf{0}\}$, tức là khi và chỉ khi các cột của $X_c$ độc lập tuyến tính. Các cột này nằm trong không gian con của $\mathbb{R}^N$ gồm các vectơ có tổng các thành phần bằng 0, và không gian con đó có số chiều $N - 1$. Vậy muốn có $d$ cột độc lập tuyến tính thì phải có $d \le N - 1$.
:::

::: lean thm:covariance-psd
:::

Định lý này chính là @exr:sym-ata của Chương 12, áp dụng cho ma trận $X_c/\sqrt{N - 1}$. Chứng minh còn cho ta nhiều hơn: số $\lVert X_c\mathbf{w} \rVert^2/(N - 1)$ có ý nghĩa riêng của nó, và @sec:principal-components sẽ dùng ý nghĩa đó.

Một ma trận $S$ xác định dương có một hình ảnh hình học. Theo @cor:principal-axes, tập các $\mathbf{x}$ thỏa mãn $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ là một elip (khi số chiều lớn hơn, là một ellipsoid). Các trục của nó nằm dọc theo các vectơ riêng của $S$, và nửa độ dài của các trục là căn bậc hai của các trị riêng của $S$. Ta gọi nó là [elip hiệp phương sai]{.idx}. @fig:covariance-ellipse vẽ elip này cho năm điểm. @sec:principal-components cho thấy vì sao các trục của nó mô tả độ phân tán của đám điểm.

::: figure fig:covariance-ellipse {fig=a1-covariance-ellipse width=0.6}
Năm điểm đã quy tâm và elip $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ với $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Trục dài của elip nằm dọc theo $(1, 1)$ và có nửa độ dài $\sqrt9 = 3$; trục ngắn nằm dọc theo $(-1, 1)$ và có nửa độ dài $\sqrt1 = 1$.
:::

Tổng các phương sai của mọi đặc trưng được gọi là **phương sai toàn phần**. Nó bằng vết của $S$:
$$ \operatorname{tr} S = s_1^2 + \dots + s_d^2 = \frac{1}{N - 1}\sum_{i,j} (x_{ij} - m_j)^2 = \frac{\lVert X_c \rVert_F^2}{N - 1} . $$ {#eq:pca-total-variance}
Đó là trung bình của bình phương khoảng cách từ các điểm đến trung bình của chúng, với $N - 1$ thay cho $N$. Năm điểm có $\operatorname{tr} S = 10$, và dữ liệu hoa diên vĩ có $\operatorname{tr} S = 4.573$.

::: pitfall pit:pca-n-or-n-minus-one
Các chương trình không thống nhất với nhau về hệ số này. Hàm `numpy.cov` mặc định chia cho $N - 1$, nhưng `numpy.var` chia cho $N$, và nhiều tài liệu về học máy dùng $N$ cho ma trận hiệp phương sai. Các hướng của PCA không đổi. Các phương sai thay đổi theo hệ số $N/(N - 1)$, và điều này đáng kể khi $N$ nhỏ. Hãy kiểm tra hệ số trước khi so sánh các con số từ hai chương trình.
:::

::: check chk:pca-covariance
1. Tìm ma trận hiệp phương sai của ba điểm $(2, 0)$, $(4, 1)$, $(6, 5)$ ở @chk:pca-data-matrix, và hệ số tương quan của chúng.
2. Một tập dữ liệu có $N = 3$ mẫu và $d = 3$ đặc trưng. Ma trận hiệp phương sai của nó có thể xác định dương không?
3. Hai đặc trưng có phương sai 4 và 9. Hiệp phương sai của chúng có thể nhận giá trị lớn nhất và nhỏ nhất là bao nhiêu?
:::
