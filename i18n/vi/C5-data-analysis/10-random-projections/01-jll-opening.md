---
title: "Từ một nghìn điểm ảnh xuống ít hơn"
source: content/C5-data-analysis/10-random-projections/01-jll-opening.md
source_hash: "d1c20913"
translator: agent
reviewed_by: ""
---

Chương 1 dùng các chữ số viết tay dưới dạng 64 số đếm, mỗi số cho một khối 4 nhân 4 điểm ảnh. Chương này dùng chính các ảnh bitmap: 1797 hàng gồm 1024 điểm ảnh, mỗi điểm ảnh bằng 0 hoặc 1. Với hai ảnh bitmap $x$ và $y$, bình phương khoảng cách $\lVert x - y \rVert^2$ là số điểm ảnh mà tại đó chúng khác nhau. Trên tất cả 1613706 cặp ảnh bitmap, nó nằm giữa 20 và 492.

k-means ở Chương 7, các đồ thị tương tự của Chương 9 và phân loại theo láng giềng gần nhất ở Chương 5 đều cần tất cả các khoảng cách này. Mỗi khoảng cách tốn 1024 phép nhân. Một phép ánh xạ vào $k$ tọa độ mà giữ được các khoảng cách sẽ làm cho mỗi khoảng cách chỉ tốn $k$.

## Các phép ánh xạ ngẫu nhiên

::: definition def:jll-random-projection (Phép chiếu ngẫu nhiên)
Cho $k$ và $d$ là các số nguyên dương, và cho $G$ là một ma trận $k \times d$ có $kd$ phần tử là các biến ngẫu nhiên chuẩn tắc độc lập. Ánh xạ tuyến tính $f : \mathbb{R}^d \to \mathbb{R}^k$, $f(x) = Gx/\sqrt{k}$, là một **phép chiếu ngẫu nhiên** Gauss. Khi các phần tử của $G$ là các dấu độc lập, $+1$ hoặc $-1$ với xác suất $\frac12$ mỗi giá trị, $f$ là một phép chiếu dấu.
:::

::: lean def:jll-random-projection
:::

Tên gọi này đã cũ và không chính xác: $f$ không phải là một phép chiếu theo nghĩa của A1.

@sec:jll-norm cho thấy mỗi phần tử của $Gx$ có phân phối chuẩn với trung bình 0 và phương sai $\lVert x \rVert^2$. Do đó $\operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$. Vì $f(x) - f(y) = f(x - y)$, $f$ giữ mỗi bình phương khoảng cách theo trung bình. Câu hỏi là một tỉ số, và tỉ số tệ nhất trong nhiều tỉ số, có thể lệch khỏi trung bình bao xa.

::: algorithm alg:jll-gaussian (Phép chiếu ngẫu nhiên Gauss)
1. rút một ma trận $G$ cỡ $k \times d$ có các phần tử chuẩn tắc độc lập
2. với $i = 1, \dots, n$: $z_i \leftarrow G x_i / \sqrt{k}$
3. trả về $z_1, \dots, z_n$
:::

Dòng 2 tốn $nkd$ phép nhân, và sau đó mọi bình phương khoảng cách tốn khoảng $n^2 k / 2$ thay vì $n^2 d / 2$. Hàm `Gaussian` rút $G$ bằng bộ sinh số ngẫu nhiên của Chương 7. Hàm `Project` bỏ đi thừa số $1/\sqrt{k}$.

```go file=examples/C5/sketch/sketch.go region=jll-gaussian
// Gaussian returns a k by d matrix of independent standard normal numbers, drawn row by row.
func Gaussian(r *cluster.Rng, k, d int) [][]float64 {
    G := make([][]float64, k)
    for i := range G {
        G[i] = make([]float64, d)
        for j := range G[i] {
            G[i][j] = r.Normal()
        }
    }
    return G
}

// Project returns the rows of X G^T, the images G x of the points x without the factor 1/sqrt(k).
func Project(X, G [][]float64) [][]float64 {
    Z := make([][]float64, len(X))
    for i, x := range X {
        Z[i] = make([]float64, len(G))
        for r, g := range G {
            s := 0.0
            for j, v := range x {
                s += g[j] * v
            }
            Z[i][r] = s
        }
    }
    return Z
}
```

## Các khoảng cách dịch chuyển bao xa

Với các điểm $x_1, \dots, x_n$ và một ánh xạ $f$, gọi $r_{ij}$ là tỉ số giữa $\lVert f(x_i) - f(x_j) \rVert^2$ và $\lVert x_i - x_j \rVert^2$ khi $x_i \ne x_j$. Độ méo của $f$ là số lớn nhất trong các số $\lvert r_{ij} - 1 \rvert$. Độ méo không quá $\varepsilon$ có nghĩa là
$$ (1 - \varepsilon) \lVert x_i - x_j \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2 \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 \quad \text{for all } i, j . $$ {#eq:jll-keep}

Trong @fig:jll-opening, với $k = 10$, 2000 tỉ số trải từ 0.071 đến 3.201. @fig:jll-distortion dùng tất cả 1613706 cặp và bốn mươi giá trị của $k$.

::: figure fig:jll-distortion {fig=c5-jll-distortion width=1}
Độ méo của các ảnh bitmap trên tất cả 1613706 cặp theo $k$, trên thang lôgarit. Các đường dùng $k$ hàng đầu tiên của một ma trận Gauss (nét liền, hạt giống 10) và của một ma trận dấu (nét gạch chấm, hạt giống 11). Đường cong nét đứt là $\varepsilon$ của @thm:jll-lemma cho $k$ hàng. Đường chấm đánh dấu độ méo 0.5, và đường thẳng đứng đánh dấu $k = 360$.
:::

Tại $k = 10$, độ méo Gauss là 2.729. Tại $k = 360$, mọi tỉ số nằm giữa 0.677 và 1.388, nên độ méo là 0.388, và ma trận dấu cho 0.360. @sec:jll-lemma cho thấy 360 hàng cho độ méo 0.5 với một xác suất dương. Cả hai lần rút đều nằm dưới đường cong nét đứt của bổ đề.

Lần rút Gauss giữ mọi tỉ số giữa 0.5 và 1.5 kể từ $k = 310$, và lần rút dấu kể từ $k = 230$.

## Các thành phần chính so với một phép ánh xạ ngẫu nhiên

Chương 3 cho một ánh xạ khác vào $\mathbb{R}^k$: các điểm thành phần chính trên $k$ hướng chính đầu tiên (@def:eym-scores, @alg:eym-pca). Nó trừ đi trung bình và chiếu trực giao, nên mọi tỉ số đều không quá 1. @fig:jll-pca-vs-random so sánh hai ánh xạ.

::: figure fig:jll-pca-vs-random {fig=c5-jll-pca-vs-random width=1}
Tỉ số nhỏ nhất và tỉ số lớn nhất trên mọi cặp ảnh bitmap theo $k$. Các đường liền dùng các điểm thành phần chính trên $k$ hướng chính đầu tiên, và các đường nét đứt dùng $k$ hàng đầu tiên của ma trận Gauss của @fig:jll-distortion.
:::

Tại $k = 40$, các tỉ số của điểm thành phần chính nằm giữa 0.112 và 0.888, và 40 hướng đầu tiên giữ tỉ lệ 0.748 của phương sai. Ánh xạ Gauss cho các tỉ số giữa 0.295 và 2.425. Tại $k = 360$, điểm thành phần chính cho các tỉ số giữa 0.673 và 0.982, so với 0.677 và 1.388. Như vậy các thành phần chính giữ khoảng cách của các ảnh bitmap tốt hơn.

Ánh xạ ngẫu nhiên được rút trước khi dữ liệu đến, nên một điểm mới dùng cùng $G$. Bảo đảm của nó ở @sec:jll-lemma đúng với mọi tập $n$ điểm trong mọi số chiều. Các ảnh bitmap nằm gần một không gian con có số chiều thấp, điều mà các thành phần chính tìm ra còn ánh xạ ngẫu nhiên thì không tận dụng.

::: check chk:jll-opening
1. Vì sao $\lVert x - y \rVert^2$ là số điểm ảnh mà tại đó hai ảnh bitmap $x$ và $y$ khác nhau?
2. Một ánh xạ tuyến tính giữ bình phương độ dài của mỗi vectơ theo trung bình. Vì sao nó giữ mỗi bình phương khoảng cách theo trung bình?
3. Vì sao mỗi tỉ số của điểm thành phần chính không quá 1, và vì sao việc trừ đi trung bình không làm thay đổi các tỉ số?
:::
