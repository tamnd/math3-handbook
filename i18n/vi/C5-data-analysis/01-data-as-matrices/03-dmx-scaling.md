---
title: "Quy tâm, co giãn và tương quan"
source: content/C5-data-analysis/01-data-as-matrices/03-dmx-scaling.md
source_hash: "39c7fc1e"
translator: agent
reviewed_by: ""
---

Bốn cột của dữ liệu chim cánh cụt có các đơn vị khác nhau. Một cái mỏ dài vài centimét, một cái vây dài khoảng 20 centimét, còn khối lượng cơ thể là vài kilôgam được ghi bằng gam. Trong @sec:dmx-opening, phương sai của khối lượng là 643131 g², còn phương sai của độ sâu mỏ là 3.90 mm². Không thể so sánh những con số này, và một phương pháp cộng chúng lại, như phép phân tích thành phần chính, sẽ cho một kết quả phụ thuộc vào đơn vị.

## Dữ liệu chuẩn hóa

Gọi $s_j = \sqrt{s_{jj}}$ là [[standard-deviation|độ lệch chuẩn]] của cột $j$, và đặt $D_s = \operatorname{diag}(s_1, \ldots, s_p)$.

::: definition def:dmx-standardized (Dữ liệu chuẩn hóa)
Cho $X \in \mathbb{R}^{n \times p}$ có trung bình $\bar{x}$ và các độ lệch chuẩn cột $s_1, \ldots, s_p$, tất cả đều dương. **Dữ liệu chuẩn hóa** là ma trận
$$ Z = X_c D_s^{-1} , \qquad z_{ij} = \frac{x_{ij} - \bar{x}_j}{s_j} . $$
Phần tử $z_{ij}$ là điểm z của đối tượng $i$ theo biến $j$.
:::

Mỗi cột của $Z$ có trung bình 0 và phương sai 1, và không có đơn vị. Một điểm z bằng 2 nói rằng đối tượng nằm cao hơn trung bình của cột nó 2 độ lệch chuẩn. Con chim cánh cụt đầu tiên của tệp có vây dài 181 mm và khối lượng 3750 g, nên các điểm z của nó là $(181 - 200.92)/14.06 = -1.42$ và $(3750 - 4201.75)/801.95 = -0.56$.

::: definition def:dmx-correlation-matrix (Ma trận tương quan mẫu)
Cho $S$ là ma trận hiệp phương sai mẫu của $X$, với đường chéo dương. **Ma trận tương quan mẫu** của $X$ là
$$ R = D_s^{-1} S D_s^{-1} , \qquad r_{jk} = \frac{s_{jk}}{s_j s_k} . $$
:::

Phần tử $r_{jk}$ của nó là phiên bản mẫu của [[correlation|hệ số tương quan]] trong P1, và nó nằm trong $[-1, 1]$ theo bất đẳng thức Cauchy-Schwarz áp dụng cho các cột của $X_c$. Đường chéo của $R$ toàn là số 1. Với dữ liệu chim cánh cụt, các cột theo thứ tự chiều dài mỏ, độ sâu mỏ, chiều dài vây và khối lượng cơ thể,
$$ R = \begin{bmatrix} 1 & -0.235 & 0.656 & 0.595 \\ -0.235 & 1 & -0.584 & -0.472 \\ 0.656 & -0.584 & 1 & 0.871 \\ 0.595 & -0.472 & 0.871 & 1 \end{bmatrix} . $$
Cặp mạnh nhất là vây và khối lượng, với $r_{34} = 0.871$.

::: proposition prop:dmx-correlation-scaling (Tương quan không nhìn thấy đơn vị)
Cho $X \in \mathbb{R}^{n \times p}$ có các độ lệch chuẩn cột dương.

1. Ma trận hiệp phương sai mẫu của $Z$ là ma trận tương quan mẫu $R$ của $X$.
2. Cho $A$ là một ma trận đường chéo có đường chéo dương, cho $c \in \mathbb{R}^p$, và đặt $Y = XA + \mathbf{1} c^{\mathsf T}$. Khi đó $S_Y = A S_X A$ và $R_Y = R_X$.
:::

::: proof
Các cột của $Z$ có trung bình 0, nên $Z$ chính là ma trận đã quy tâm của nó. Hiệp phương sai của nó là
$$ \frac{1}{n - 1} Z^{\mathsf T} Z = D_s^{-1} \Big( \frac{1}{n - 1} X_c^{\mathsf T} X_c \Big) D_s^{-1} = D_s^{-1} S D_s^{-1} = R . $$
Với phần thứ hai, trung bình của $Y$ là $A \bar{x} + c$, nên $Y_c = Y - \mathbf{1}(A\bar{x} + c)^{\mathsf T} = X_c A$, vì $A$ đối xứng. Khi đó $S_Y = \frac{1}{n - 1} A X_c^{\mathsf T} X_c A = A S_X A$. Đường chéo của $S_Y$ là $a_j^2 s_{jj}$, nên các độ lệch chuẩn của $Y$ là $a_j s_j$ và $D_{s,Y} = A D_s$. Các ma trận đường chéo giao hoán với nhau, nên
$$ R_Y = (A D_s)^{-1} A S_X A (A D_s)^{-1} = D_s^{-1} A^{-1} A S_X A A^{-1} D_s^{-1} = R_X . $$
:::

Mệnh đề cần $A$ dương. Một $a_j$ âm đổi dấu hàng và cột $j$ của $R$, còn một ma trận $A$ không phải đường chéo thì trộn các biến với nhau. @exr:dmx-rescaled-copy xem xét chuyện dấu.

## Co giãn làm thay đổi các thành phần chính

Hiệp phương sai thì nhìn thấy đơn vị, và mọi thứ dựng từ các vectơ riêng của nó cũng vậy. A1 đã cảnh báo điều này (@pit:pca-units). Dữ liệu chim cánh cụt cho thấy hiệu ứng lớn đến mức nào. @fig:dmx-scaling vẽ [[principal-direction|hướng chính]] thứ nhất của dữ liệu thô và của dữ liệu chuẩn hóa.

::: figure fig:dmx-scaling {fig=c5-dmx-scaling width=0.85}
Bốn thành phần của hướng chính thứ nhất của dữ liệu chim cánh cụt. Bên trái, từ hiệp phương sai của dữ liệu thô, nơi khối lượng cơ thể tính bằng gam chiếm 99.99 phần trăm phương sai. Bên phải, từ hiệp phương sai của dữ liệu chuẩn hóa, tức ma trận tương quan, nơi cả bốn số đo đều góp phần và thành phần thứ nhất có 68.84 phần trăm phương sai.
:::

Với dữ liệu thô, hướng thứ nhất là $(0.0040, -0.0012, 0.0153, 0.9999)$. Nó gần như là trục khối lượng, và trị riêng của nó bằng 99.99 phần trăm vết của $S$. PCA trên dữ liệu thô báo rằng các con chim cánh cụt khác nhau về khối lượng và không gì khác. Nếu thay vào đó ghi khối lượng bằng kilôgam, hướng thứ nhất trở thành $(0.265, -0.078, 0.960, 0.048)$, với 91.97 phần trăm phương sai. Bây giờ chiều dài vây áp đảo, vì phương sai 197.7 mm² của nó là số lớn nhất trong $S$ mới.

Dữ liệu chuẩn hóa có hiệp phương sai $R$. Các trị riêng của nó là 2.7538, 0.7725, 0.3652 và 0.1085, và tổng của chúng bằng 4. Các tỷ phần là 68.84, 19.31, 9.13 và 2.71 phần trăm. Hướng thứ nhất là $(0.455, -0.400, 0.576, 0.548)$: một con chim lớn có mỏ dài, vây dài, khối lượng cao, và mỏ nông. Câu trả lời này không đổi nếu ta đo bằng inch hay pound, theo @prop:dmx-correlation-scaling.

Chuẩn hóa là một lựa chọn chứ không phải một quy tắc. Nếu mọi cột có chung một đơn vị và độ phân tán của chúng mang ý nghĩa, như 64 cường độ điểm ảnh của một ảnh chữ số, thì việc co giãn một cột có phương sai nhỏ lên phương sai 1 sẽ khuếch đại nhiễu. Trong 1797 ảnh chữ số, điểm ảnh 56 ở một góc bằng 0 trong mọi ảnh trừ một ảnh. Chuẩn hóa nó sẽ cho vết lấm duy nhất này cùng trọng số với một điểm ảnh nằm trên các nét chữ, còn ba điểm ảnh khác bằng 0 trong mọi ảnh, nên thuật toán dưới đây dừng lại ở chúng.

## Thuật toán chuẩn hóa

::: algorithm alg:dmx-standardize (Chuẩn hóa các cột)
**Đầu vào:** một ma trận $X \in \mathbb{R}^{n \times p}$ với $n \ge 2$.

1. Với mỗi cột $j$, tính trung bình $\bar{x}_j$.
2. Với mỗi cột $j$, tính $s_j$ là căn bậc hai của $\frac{1}{n - 1} \sum_i (x_{ij} - \bar{x}_j)^2$. Nếu $s_j = 0$ thì dừng: cột là hằng.
3. Trả về $z_{ij} = (x_{ij} - \bar{x}_j)/s_j$, cùng với $\bar{x}$ và $s$.

**Đầu ra:** $Z$, $\bar{x}$ và $s$. Chi phí là $O(np)$.
:::

Hàm Go tính các độ lệch so với trung bình trong một lượt thứ hai. Nó không dùng công thức một lượt $\sum x^2 - n \bar{x}^2$, công thức này mất chữ số khi trung bình lớn so với độ phân tán.

```go file=examples/C5/describe/describe.go region=standardize
n, p := len(X), len(X[0])
m = Mean(X)
s = make([]float64, p)
for _, x := range X {
    for j := range x {
        s[j] += (x[j] - m[j]) * (x[j] - m[j])
    }
}
for j := range s {
    s[j] = math.Sqrt(s[j] / float64(n-1)) // the sample standard deviation
    if s[j] == 0 {
        return nil, nil, nil, errors.New("describe: a constant column")
    }
}
Z = make([][]float64, n)
for i, x := range X {
    Z[i] = make([]float64, p)
    for j := range x {
        Z[i][j] = (x[j] - m[j]) / s[j]
    }
}
```

Chương trình giữ lại $\bar{x}$ và $s$, vì một đối tượng mới phải được co giãn bằng các số của dữ liệu huấn luyện chứ không phải bằng các số của chính nó.

## Co giãn vững

Trung bình và độ lệch chuẩn dịch chuyển chỉ vì một giá trị sai. Giả sử khối lượng của con chim cánh cụt đầu tiên bị gõ thành 37500 g thay vì 3750 g. Độ lệch chuẩn của khối lượng tăng từ 802 g lên 1971 g, và hệ số tương quan giữa vây và khối lượng giảm từ 0.871 xuống 0.283. Một lỗi gõ trong 342 hàng che khuất quan hệ mạnh nhất trong dữ liệu.

[[median-absolute-deviation|Độ lệch tuyệt đối trung vị]] của P2 (@def:desc-mad) chống lại những giá trị như vậy. Phép co giãn vững thay trung bình bằng trung vị $m_j$ của cột $j$ và thay độ lệch chuẩn bằng $1.4826 \cdot \operatorname{MAD}_j$:
$$ z_{ij} = \frac{x_{ij} - m_j}{1.4826 \cdot \operatorname{MAD}_j} . $$
Hệ số này làm cho $1.4826 \cdot \operatorname{MAD}$ ước lượng $\sigma$ với dữ liệu chuẩn. Với dữ liệu chim cánh cụt, các trung vị là 44.45 mm, 17.3 mm, 197 mm và 4050 g, còn các MAD là 4.75 mm, 1.5 mm, 11 mm và 600 g. Khối lượng được co giãn theo $1.4826 \cdot 600 = 889.6$ g, gần với độ lệch chuẩn 802 g. Sau lỗi gõ, trung vị và MAD của khối lượng hoàn toàn không đổi. Giá trị sai nhận điểm z vững bằng 37.6, so với điểm z thông thường bằng 16.8, nên nó dễ tìm hơn.

::: check chk:dmx-scaling
1. Một cột có trung bình 10 và độ lệch chuẩn 4. Các điểm z của các giá trị 2 và 16 là bao nhiêu?
2. Vì sao vết của ma trận tương quan bằng $p$?
3. Ta đo vây bằng centimét thay vì milimét. Trong $S$, $R$ và hướng chính thứ nhất của $S$, cái nào thay đổi?
:::
