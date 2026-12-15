---
title: Dữ liệu dưới dạng ma trận
source: content/A1-linear-algebra/14-data-pca/01-data-matrix.md
source_hash: "bef529f9"
translator: agent
reviewed_by: ""
---

Trong chương này, một tập dữ liệu là một bảng. Mỗi hàng mô tả một đối tượng, gọi là một [mẫu]{.idx}, và mỗi cột cho một đại lượng được đo, gọi là một [đặc trưng]{.idx}. Dưới đây là ba hàng của bảng hoa diên vĩ, mỗi hàng là bông hoa đầu tiên của một loài:

| hoa | chiều dài đài hoa | chiều rộng đài hoa | chiều dài cánh hoa | chiều rộng cánh hoa | loài |
| --- | --- | --- | --- | --- | --- |
| 1 | 5.1 | 3.5 | 1.4 | 0.2 | setosa |
| 51 | 7.0 | 3.2 | 4.7 | 1.4 | versicolor |
| 101 | 6.3 | 3.3 | 6.0 | 2.5 | virginica |

Bốn số của một hàng tạo thành một vectơ $\mathbf{x}_i$ trong $\mathbb{R}^4$, tức là một điểm trong không gian bốn chiều. Cả 150 điểm tạo thành một đám điểm, và @fig:pca-opening cho thấy bóng của đám điểm này trên mặt phẳng của hai đặc trưng. Loài là một nhãn, không phải một số, và PCA không dùng đến nó.

Với $N$ mẫu và $d$ đặc trưng, **ma trận dữ liệu** là ma trận $X$ cỡ $N \times d$ có hàng thứ $i$ là $\mathbf{x}_i^{\mathsf T}$. Như vậy phần tử $x_{ij}$ là đặc trưng thứ $j$ của mẫu thứ $i$. Với dữ liệu hoa diên vĩ, $N = 150$ và $d = 4$. Trong các ứng dụng của PCA, $N$ thường lớn hơn $d$ nhiều, nhưng không phải luôn luôn: một tập 100 bức ảnh cỡ $64 \times 64$ điểm ảnh có $N = 100$ và $d = 4096$.

## Quy tâm

[Trung bình]{.idx} của dữ liệu là điểm $\mathbf{m} = (\mathbf{x}_1 + \dots + \mathbf{x}_N)/N$. Thành phần $m_j$ của nó là trung bình của cột $j$. Với dữ liệu hoa diên vĩ,
$$ \mathbf{m} = (5.843,\ 3.057,\ 3.758,\ 1.199) . $$
PCA nghiên cứu cách các điểm phân tán quanh trung bình của chúng, chứ không quan tâm trung bình nằm ở đâu. Vì vậy bước đầu tiên là dời trung bình về gốc tọa độ.

::: definition def:centred-data (Dữ liệu đã quy tâm)
Cho $X$ là một ma trận dữ liệu cỡ $N \times d$ với các hàng $\mathbf{x}_1^{\mathsf T}, \dots, \mathbf{x}_N^{\mathsf T}$ và trung bình $\mathbf{m}$. Ma trận $X_c$ cỡ $N \times d$ có hàng thứ $i$ là $(\mathbf{x}_i - \mathbf{m})^{\mathsf T}$ được gọi là **dữ liệu đã quy tâm**. Viết dưới dạng ma trận,
$$ X_c = X - \mathbf{1}\mathbf{m}^{\mathsf T} , $$ {#eq:pca-centre}
trong đó $\mathbf{1}$ là vectơ trong $\mathbb{R}^N$ có mọi thành phần bằng 1.
:::

::: lean def:centred-data
:::

Mỗi cột của $X_c$ có tổng bằng 0, vì tổng các độ lệch so với trung bình bằng 0. Viết bằng ký hiệu, $\mathbf{1}^{\mathsf T}X_c = \mathbf{0}^{\mathsf T}$.

::: example ex:pca-five-points (Năm điểm)
Trong suốt chương này, ta dùng năm điểm $(1, 2)$, $(3, 4)$, $(4, 5)$, $(5, 8)$, $(7, 6)$ trong mặt phẳng. Trung bình của chúng là $\mathbf{m} = (20/5, 25/5) = (4, 5)$, và
$$ X = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 4 & 5 \\ 5 & 8 \\ 7 & 6 \end{bmatrix}, \qquad X_c = \begin{bmatrix} -3 & -3 \\ -1 & -1 \\ 0 & 0 \\ 1 & 3 \\ 3 & 1 \end{bmatrix} . $$
Mỗi cột của $X_c$ có tổng bằng 0. Điểm thứ ba chính là trung bình, nên nó dời về gốc tọa độ.
:::

@fig:centring cho thấy việc quy tâm dữ liệu hoa diên vĩ trong mặt phẳng của hai đặc trưng. Đám điểm dịch chuyển, nhưng hình dạng của nó không đổi.

::: figure fig:centring {fig=a1-centring width=0.95}
(a) 150 bông hoa với chiều dài cánh hoa và chiều dài đài hoa tính bằng cm, cùng điểm trung bình $(3.758, 5.843)$ của chúng, vẽ bằng một chấm rỗng. (b) Cũng các bông hoa đó sau khi quy tâm: trung bình nằm ở gốc tọa độ, và đám điểm vẫn giữ nguyên hình dạng.
:::

Quy tâm là một phép chiếu. Mỗi cột $\mathbf{c}$ của $X$ bị trừ đi trung bình của nó nhân với $\mathbf{1}$, và trung bình của $\mathbf{c}$ là $(\mathbf{1} \cdot \mathbf{c})/N$. Vậy cột mới là $\mathbf{c} - \frac{\mathbf{1} \cdot \mathbf{c}}{\mathbf{1} \cdot \mathbf{1}}\mathbf{1}$, tức là phần của $\mathbf{c}$ vuông góc với $\mathbf{1}$. Với ma trận chiếu của @prop:orth-projection-matrix,
$$ X_c = \Bigl(I - \tfrac1N\mathbf{1}\mathbf{1}^{\mathsf T}\Bigr)X . $$
Ma trận trong ngoặc là [ma trận quy tâm]{.idx}. Nó chiếu $\mathbb{R}^N$ lên không gian con gồm các vectơ có tổng các thành phần bằng 0, nên quy tâm hai lần cho cùng kết quả như quy tâm một lần.

Trong Go, hàm `Centre` của gói `examples/A1/pca` tính trung bình và dữ liệu đã quy tâm qua hai lượt duyệt các hàng:

```go file=examples/A1/pca/pca.go region=centre
n, d := len(x), len(x[0])
mean = make([]float64, d)
for _, row := range x {
    for j, v := range row {
        mean[j] += v
    }
}
for j := range mean {
    mean[j] /= float64(n)
}
xc = make(Matrix, n)
for i, row := range x {
    xc[i] = make([]float64, d)
    for j, v := range row {
        xc[i][j] = v - mean[j]
    }
}
return mean, xc
```

## Độ phân tán và đơn vị đo

Độ phân tán của một đặc trưng là phương sai của nó. [Phương sai]{.idx} của cột $j$ là
$$ s_j^2 = \frac{1}{N - 1}\sum_{i=1}^{N} (x_{ij} - m_j)^2 = \frac{\lVert \text{cột } j \text{ của } X_c \rVert^2}{N - 1} , $$ {#eq:pca-variance}
và căn bậc hai $s_j$ của nó là [độ lệch chuẩn]{.idx}. Với năm điểm, cả hai cột của $X_c$ có bình phương độ dài $9 + 1 + 0 + 1 + 9 = 20$, nên $s_1^2 = s_2^2 = 20/4 = 5$. Độ lệch chuẩn của bốn đặc trưng hoa diên vĩ là $0.828$, $0.436$, $1.765$ và $0.762$ cm. Chiều dài cánh hoa biến thiên nhiều nhất.

Việc chia cho $N - 1$ thay vì cho $N$ có lý do trong thống kê. Các độ lệch $x_{ij} - m_j$ được đo từ trung bình của chính dữ liệu đó, mà trung bình này gần các điểm dữ liệu hơn một chút so với tâm thật của tổng thể. Chia cho $N - 1$ bù lại điều này, xét về trung bình. Với đại số tuyến tính, hệ số này không quan trọng: nó nhân mọi phương sai với cùng một số và không làm đổi hướng nào.

Phương sai phụ thuộc vào đơn vị đo. Một độ dài tính bằng milimét có độ lớn gấp 10 lần và phương sai gấp 100 lần so với cùng độ dài đó tính bằng centimét. Khi các đặc trưng có đơn vị khác nhau, hoặc có đơn vị với độ lớn khác nhau, ta thường [chuẩn hóa]{.idx} dữ liệu: chia mỗi cột của $X_c$ cho độ lệch chuẩn của nó. Mỗi cột của dữ liệu đã chuẩn hóa có trung bình 0 và phương sai 1, và không có đơn vị. @sec:iris cho thấy lựa chọn này làm kết quả của PCA thay đổi nhiều đến đâu.

::: pitfall pit:pca-units
Kết quả của PCA phụ thuộc vào đơn vị đo của các đặc trưng. Nếu một cột tính bằng gam và một cột khác tính bằng kilôgam, thì cột thứ nhất có phương sai gấp $10^6$ lần cột thứ hai, và PCA sẽ báo rằng đặc trưng thứ nhất quan trọng nhất. Trước khi chạy PCA, hãy xem các đơn vị có so sánh được với nhau không. Nếu không, hãy chuẩn hóa.
:::

::: check chk:pca-data-matrix
1. Quy tâm dữ liệu $(2, 0)$, $(4, 1)$, $(6, 5)$, và kiểm tra rằng mỗi cột của $X_c$ có tổng bằng 0.
2. Tìm phương sai của hai đặc trưng của ba điểm này.
3. Một đặc trưng có phương sai $4\ \text{cm}^2$. Phương sai của nó tính theo milimét là bao nhiêu?
:::
