---
title: "Khoảng cách và độ tương đồng"
source: content/C5-data-analysis/01-data-as-matrices/04-dmx-distances.md
source_hash: "c9e1331f"
translator: agent
reviewed_by: ""
---

Nhiều phương pháp trong tập này hỏi hai đối tượng gần nhau đến đâu. Phép phân cụm xếp các đối tượng gần nhau vào một nhóm, một bộ phân loại láng giềng gần nhất chép nhãn của đối tượng gần nhất, còn phép co giãn đa chiều vẽ các đối tượng sao cho khoảng cách trên giấy khớp với những khoảng cách đã cho. Mỗi phương pháp này cần một khoảng cách giữa các hàng của $X$, và việc chọn khoảng cách là một phần của mô hình.

## Ba khoảng cách

Cho $x$ và $y$ là hai hàng của $X$, viết thành các vectơ trong $\mathbb{R}^p$. Khoảng cách Euclid là [[euclidean-norm|chuẩn Euclid]] $\lVert x - y \rVert_2$, còn khoảng cách Manhattan là $\lVert x - y \rVert_1 = \sum_j \lvert x_j - y_j \rvert$. Với $x$ và $y$ khác không, **độ tương đồng cosin** là
$$ \cos(x, y) = \frac{x^{\mathsf T} y}{\lVert x \rVert_2 \lVert y \rVert_2} . $$
Nó là cosin của góc giữa hai vectơ, nên nó nằm trong $[-1, 1]$ và không đổi khi ta nhân $x$ hoặc $y$ với một số dương. Dữ liệu văn bản, nơi mỗi hàng đếm các từ của một tài liệu, thường dùng nó, vì một tài liệu dài và một tài liệu ngắn về cùng một chủ đề chỉ theo cùng một hướng.

Hai con chim cánh cụt đầu tiên của tệp là $x = (39.1, 18.7, 181, 3750)$ và $y = (39.5, 17.4, 186, 3800)$. Khoảng cách Euclid của chúng là 50.27 và khoảng cách Manhattan là 56.7, và trong cả hai, 50 g khối lượng đóng góp gần như toàn bộ. Độ tương đồng cosin của chúng là $0.9999997$, vì cả hai vectơ đều chỉ gần như dọc theo trục khối lượng, như mọi con chim cánh cụt khác. Sau khi chuẩn hóa, khoảng cách Euclid là 0.754, và cả bốn số đo đều đóng góp. Như trong @sec:dmx-scaling, một khoảng cách trên các cột thô đo cột có các con số lớn nhất.

## Khoảng cách Mahalanobis

Phép chuẩn hóa chia mỗi cột cho độ phân tán của nó, nhưng bỏ qua các tương quan. Hai cột tương quan với nhau đo một phần cùng một thứ, và một khoảng cách cộng cả hai lại sẽ đếm phần đó hai lần. Cách sửa dùng toàn bộ ma trận hiệp phương sai.

::: definition def:dmx-mahalanobis (Khoảng cách Mahalanobis)
Cho $S \in \mathbb{R}^{p \times p}$ đối xứng và xác định dương. **Khoảng cách Mahalanobis** của $x, y \in \mathbb{R}^p$ ứng với $S$ là
$$ d_M(x, y) = \sqrt{(x - y)^{\mathsf T} S^{-1} (x - y)} . $$
Khi $S$ là ma trận hiệp phương sai mẫu của $X$, ta gọi $d_M$ là khoảng cách Mahalanobis của dữ liệu.
:::

Nếu $S$ là hiệp phương sai mẫu và ta chỉ giữ lại đường chéo $D_s^2$ của nó, thì $d_M$ là khoảng cách Euclid của dữ liệu chuẩn hóa. Nếu $S = I$, nó là khoảng cách Euclid. Tập các điểm $x$ với $d_M(x, \bar{x}) = r$ là một ellipsoid quanh trung bình, với các trục dọc theo các vectơ riêng của $S$ và các bán trục $r \sqrt{\lambda_k}$. Với dữ liệu từ một [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]] có hiệp phương sai $S$, các ellipsoid này là các đường mức của hàm mật độ (@prop:sdist-mvn-density).

221 lần phun của mạch nước phun Old Faithful có thời lượng đo được cho một ma trận $221 \times 2$ gồm thời gian chờ trước một lần phun và thời lượng của lần phun đó, cả hai đều tính bằng phút. Trung bình là $\bar{x} = (72.16, 3.49)$, và
$$ S = \begin{bmatrix} 211.51 & -12.19 \\ -12.19 & 1.489 \end{bmatrix} , \qquad r_{12} = -0.687 . $$
Một lần phun dài có xu hướng đi sau một lần chờ ngắn. @fig:dmx-mahalanobis vẽ dữ liệu theo điểm z, với các đường tròn khoảng cách Euclid 1 và 2 và các đường elip khoảng cách Mahalanobis 1 và 2 quanh trung bình.

::: figure fig:dmx-mahalanobis {fig=c5-dmx-mahalanobis width=0.85}
221 lần phun đo được của Old Faithful theo điểm z của thời gian chờ và thời lượng. Các đường tròn nét đứt có khoảng cách Euclid 1 và 2 tới trung bình, còn các đường elip có khoảng cách Mahalanobis 1 và 2. Hai điểm A và B có cùng khoảng cách Euclid 2 tới trung bình. A đi ngược với tương quan và có khoảng cách Mahalanobis 3.57, còn B đi thuận theo nó và có 1.54.
:::

Theo điểm z, hai điểm $A = (\sqrt 2, \sqrt 2)$ và $B = (\sqrt 2, -\sqrt 2)$ đều nằm ở khoảng cách Euclid 2 tới trung bình. Một lần chờ dài theo sau là một lần phun dài là điều bất thường trong dữ liệu này, còn một lần chờ dài theo sau là một lần phun ngắn thì phổ biến. Khoảng cách Mahalanobis nhìn thấy điều đó: $d_M(A, \bar{x}) = 3.57$ và $d_M(B, \bar{x}) = 1.54$. Lần phun xa trung bình nhất theo $d_M$ là một lần chờ 94 phút theo sau là thời lượng 4.42 phút, tại $d_M = 2.89$.

Trong 221 lần phun, 47 lần nằm trong khoảng cách Mahalanobis 1 tới trung bình và 205 lần trong khoảng cách 2. Với dữ liệu chuẩn trong mặt phẳng, tỷ lệ nằm trong khoảng cách $r$ là $1 - e^{-r^2/2}$, cho 39 và 86 phần trăm. Dữ liệu có 21 và 93 phần trăm. Các lần phun tạo thành hai cụm, và ít lần nằm gần trung bình, ở giữa hai cụm. Chương 8 khớp một hỗn hợp của hai luật chuẩn với dữ liệu này.

Khoảng cách Mahalanobis không phụ thuộc vào đơn vị hay vào bất kỳ phép đổi biến tuyến tính khả nghịch nào khác.

::: theorem thm:dmx-mahalanobis-invariance (Tính bất biến afin của khoảng cách Mahalanobis)
Cho $X \in \mathbb{R}^{n \times p}$ có ma trận hiệp phương sai mẫu $S_X$ xác định dương. Cho $A \in \mathbb{R}^{p \times p}$ khả nghịch, cho $b \in \mathbb{R}^p$, và cho $Y$ có các hàng $y_i = A x_i + b$. Khi đó $S_Y = A S_X A^{\mathsf T}$ xác định dương, và với mọi $x, x' \in \mathbb{R}^p$
$$ d_{M,Y}(A x + b, A x' + b) = d_{M,X}(x, x') . $$
:::

::: proof
Trung bình của $Y$ là $A \bar{x} + b$, nên $y_i - \bar{y} = A (x_i - \bar{x})$ và
$$ S_Y = \frac{1}{n - 1} \sum_i A (x_i - \bar{x})(x_i - \bar{x})^{\mathsf T} A^{\mathsf T} = A S_X A^{\mathsf T} . $$
Với $v \ne 0$ ta có $v^{\mathsf T} S_Y v = (A^{\mathsf T} v)^{\mathsf T} S_X (A^{\mathsf T} v) > 0$, vì $A^{\mathsf T} v \ne 0$. Vậy $S_Y$ xác định dương và khả nghịch, với $S_Y^{-1} = A^{-\mathsf T} S_X^{-1} A^{-1}$. Đặt $u = x - x'$. Hiệu của hai ảnh là $A u$, và
$$ (A u)^{\mathsf T} S_Y^{-1} (A u) = u^{\mathsf T} A^{\mathsf T} A^{-\mathsf T} S_X^{-1} A^{-1} A u = u^{\mathsf T} S_X^{-1} u . $$
Lấy căn bậc hai.
:::

Định lý bao hàm phép đổi đơn vị, khi $A$ là ma trận đường chéo, và cả các phép quay và các phép trộn biến. Khoảng cách Euclid chỉ bất biến dưới các $A$ trực giao, còn khoảng cách của dữ liệu chuẩn hóa chỉ bất biến dưới các $A$ đường chéo và các phép hoán vị.

## Phép làm trắng

Một [[cholesky-factorization|phân tích Cholesky]] $S = L L^{\mathsf T}$ biến khoảng cách Mahalanobis thành một khoảng cách Euclid (@thm:cholesky).

::: proposition prop:dmx-whitening (Phép làm trắng)
Cho $X$ có trung bình $\bar{x}$ và ma trận hiệp phương sai mẫu xác định dương $S = L L^{\mathsf T}$, với $L$ tam giác dưới. Đặt $w_i = L^{-1}(x_i - \bar{x})$, và cho $W$ có các hàng $w_i^{\mathsf T}$. Khi đó $W$ có trung bình 0 và hiệp phương sai mẫu $I$, và
$$ d_M(x_i, x_j) = \lVert w_i - w_j \rVert_2 \quad \text{for all } i, j . $$
Với mỗi ma trận trực giao $Q$, các hàng $Q w_i$ có cùng hai tính chất đó.
:::

Ánh xạ từ $X$ sang $W$ được gọi là **phép làm trắng**, vì kết quả có hiệp phương sai của nhiễu trắng. Chứng minh là một trường hợp của @thm:dmx-mahalanobis-invariance với $A = L^{-1}$, và @exr:dmx-whitening yêu cầu bạn viết nó ra. Với Old Faithful,
$$ L = \begin{bmatrix} 14.543 & 0 \\ -0.838 & 0.887 \end{bmatrix} . $$
Tọa độ đã làm trắng thứ nhất là điểm z của thời gian chờ. Tọa độ thứ hai là phần còn lại của thời lượng sau khi bỏ đi phần mà thời gian chờ dự đoán được, được co giãn về phương sai 1. @fig:dmx-whitening cho thấy dữ liệu trước và sau.

::: figure fig:dmx-whitening {fig=c5-dmx-whitening width=0.85}
Bên trái, các lần phun đo được của Old Faithful tính bằng phút, với đường elip khoảng cách Mahalanobis 2. Bên phải, cũng các lần phun đó sau khi làm trắng bằng nhân tử Cholesky của $S$. Đường elip trở thành đường tròn bán kính 2, và hiệp phương sai mẫu trở thành ma trận đơn vị.
:::

Phép làm trắng không duy nhất, vì mọi $Q w_i$ cũng dùng được. Lựa chọn $Q = I$ với nhân tử Cholesky có chi phí thấp. Phép làm trắng PCA dùng $S = V \Lambda V^{\mathsf T}$ và ánh xạ $x_i - \bar{x}$ tới $\Lambda^{-1/2} V^{\mathsf T}(x_i - \bar{x})$, cho ra các điểm thành phần chính được co giãn về phương sai 1.

::: algorithm alg:dmx-mahalanobis (Khoảng cách Mahalanobis bằng Cholesky)
**Đầu vào:** một ma trận đối xứng xác định dương $S \in \mathbb{R}^{p \times p}$ và các điểm $x, y \in \mathbb{R}^p$.

1. Phân tích $S = L L^{\mathsf T}$ bằng Cholesky. Nếu có một phần tử trụ không dương thì dừng: $S$ không xác định dương.
2. Giải $L u = x - y$ bằng phép thế xuôi.
3. Trả về $\lVert u \rVert_2$.

**Đầu ra:** $d_M(x, y)$. Phép phân tích tốn $O(p^3)$ một lần, và sau đó mỗi khoảng cách tốn $O(p^2)$.
:::

Thuật toán không bao giờ lập $S^{-1}$. Vì $u^{\mathsf T} u = (x - y)^{\mathsf T} L^{-\mathsf T} L^{-1} (x - y) = (x - y)^{\mathsf T} S^{-1} (x - y)$, chuẩn của $u$ chính là khoảng cách.

```go file=examples/C5/describe/describe.go region=mahalanobis
d := make([]float64, len(x))
for j := range x {
    d[j] = x[j] - y[j]
}
z := forward(L, d) // L z = x - y, so z^T z = (x - y)^T S^-1 (x - y)
s := 0.0
for _, v := range z {
    s += v * v
}
return math.Sqrt(s)
```

Các phép kiểm thử của gói kiểm tra định lý trên Old Faithful. Chúng ánh xạ dữ liệu bằng một ma trận khả nghịch cố định đổi thời gian chờ sang giờ và trộn hai cột, so sánh các khoảng cách trước và sau, và kiểm tra rằng dữ liệu đã làm trắng có hiệp phương sai $I$.

## Ma trận Gram và ma trận khoảng cách

Một số phương pháp chỉ dùng các tích trong hoặc các khoảng cách giữa các đối tượng, và không bao giờ dùng tọa độ.

::: definition def:dmx-gram (Ma trận Gram và ma trận các bình phương khoảng cách)
Cho $X \in \mathbb{R}^{n \times p}$ có các hàng $x_1^{\mathsf T}, \ldots, x_n^{\mathsf T}$. Ma trận Gram của các hàng là $G = X X^{\mathsf T} \in \mathbb{R}^{n \times n}$, với $g_{ij} = x_i^{\mathsf T} x_j$. Ma trận các bình phương khoảng cách là $D \in \mathbb{R}^{n \times n}$ với $d_{ij} = \lVert x_i - x_j \rVert_2^2$. Tổng quát hơn, một ma trận đối xứng có các phần tử không âm và đường chéo bằng không là một **ma trận bất tương đồng**.
:::

Ma trận Gram nửa xác định dương, vì $v^{\mathsf T} G v = \lVert X^{\mathsf T} v \rVert_2^2 \ge 0$. Một ma trận bất tương đồng có thể đến từ bất cứ đâu: thời gian đi lại giữa các thành phố, hay số bước giữa các thành viên của một câu lạc bộ trong một đồ thị tình bạn. Chương 3 hỏi khi nào một ma trận như vậy chứa các bình phương khoảng cách của những điểm nào đó.

::: theorem thm:dmx-gram-distance (Khoảng cách từ ma trận Gram)
Cho $G = X X^{\mathsf T}$, cho $g \in \mathbb{R}^n$ là đường chéo của $G$, và cho $D$ là ma trận các bình phương khoảng cách của các hàng của $X$. Khi đó
$$ D = g \mathbf{1}^{\mathsf T} + \mathbf{1} g^{\mathsf T} - 2 G . $$ {#eq:dmx-gram-distance}
:::

::: proof
Khai triển bình phương: $d_{ij} = (x_i - x_j)^{\mathsf T}(x_i - x_j) = x_i^{\mathsf T} x_i + x_j^{\mathsf T} x_j - 2 x_i^{\mathsf T} x_j = g_i + g_j - 2 g_{ij}$. Ma trận $g \mathbf{1}^{\mathsf T}$ có phần tử $g_i$ ở hàng $i$ và cột $j$, còn $\mathbf{1} g^{\mathsf T}$ có phần tử $g_j$.
:::

Phương trình có thể đọc theo chiều ngược lại. Đặt $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$, ma trận quy tâm một vectơ. Khi đó $-\frac12 J D J = X_c X_c^{\mathsf T}$, ma trận Gram của các hàng đã quy tâm (@exr:dmx-gram-distance). Vậy các khoảng cách xác định các tích trong của các điểm đã quy tâm, và do đó xác định các điểm sai khác một ánh xạ trực giao (một phép quay hoặc một phép phản xạ) và một phép tịnh tiến.

::: algorithm alg:dmx-gram-distance (Các bình phương khoảng cách qua ma trận Gram)
**Đầu vào:** một ma trận $X \in \mathbb{R}^{n \times p}$.

1. Tính $G = X X^{\mathsf T}$, các phần tử với $j \le i$, và chép chúng sang phía bên kia đường chéo.
2. Đặt $d_{ij} = g_{ii} + g_{jj} - 2 g_{ij}$ với mọi $i, j$.
3. Đặt $d_{ii} = 0$.

**Đầu ra:** ma trận $D$. Chi phí là $O(n^2 p)$, và bước 1 là một phép nhân ma trận.
:::

```go file=examples/C5/describe/describe.go region=gram
n := len(X)
G := make([][]float64, n)
for i := range G {
    G[i] = make([]float64, n)
    for j := 0; j <= i; j++ {
        for k := range X[i] {
            G[i][j] += X[i][k] * X[j][k]
        }
        G[j][i] = G[i][j]
    }
}
D := make([][]float64, n)
for i := range D {
    D[i] = make([]float64, n)
    for j := range D[i] {
        D[i][j] = G[i][i] + G[j][j] - 2*G[i][j]
    }
    D[i][i] = 0 // exact on the diagonal
}
```

Tích $X X^{\mathsf T}$ chạy nhanh trên các máy hiện đại, nên các thư viện tính khoảng cách theo cách này. Cái giá phải trả là sự triệt tiêu. Nếu các điểm nằm xa gốc tọa độ, thì $g_{ii}$, $g_{jj}$ và $2 g_{ij}$ lớn, còn hiệu của chúng nhỏ. Quy tâm $X$ trước sẽ loại bỏ phần lớn sự mất mát này. Trên dữ liệu hoa diên vĩ, các phép kiểm thử so sánh kết quả với các tổng trực tiếp $\sum_k (x_{ik} - x_{jk})^2$, và hiệu lớn nhất là $5.5 \times 10^{-14}$.

## Một ma trận bất tương đồng không có điểm nào

Lấy hình sao có một tâm và ba lá, và cho độ bất tương đồng của hai đỉnh là số cạnh trên đường đi giữa chúng. Tâm ở khoảng cách 1 tới mỗi lá, còn hai lá ở khoảng cách 2. Đây là một mêtric, nhưng không có bốn điểm nào trong bất kỳ không gian Euclid nào có các khoảng cách này. @exr:dmx-star chứng minh điều đó bằng bất đẳng thức tam giác. Một phép thử khác dùng các bình phương: với ma trận $D$ của các bình phương độ dài đường đi, ma trận $-\frac12 J D J$ có các trị riêng $2$, $2$, $0$ và $-\frac14$. Một ma trận Gram không có trị riêng âm, nên $D$ không phải là ma trận các bình phương khoảng cách của những điểm nào. Định lý Schoenberg nói rằng phép thử này là chính xác (@exr:dmx-schoenberg). Chương 3 chứng minh nó và dùng nó để vẽ 20 thành phố từ các khoảng cách giữa chúng.

::: check chk:dmx-distances
1. Hãy tìm khoảng cách Euclid, khoảng cách Manhattan và độ tương đồng cosin của $x = (1, 2, 2)$ và $y = (2, 0, 1)$.
2. Với $S = \operatorname{diag}(4, 9)$, $d_M((2, 3), (0, 0))$ bằng bao nhiêu?
3. Ba điểm có $g = (1, 1, 2)$ và $g_{12} = 0$. $d_{12}$ bằng bao nhiêu?
:::
