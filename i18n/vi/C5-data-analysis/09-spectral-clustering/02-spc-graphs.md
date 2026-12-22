---
title: "Đồ thị tương tự"
source: content/C5-data-analysis/09-spectral-clustering/02-spc-graphs.md
source_hash: "66a9cec7"
translator: agent
reviewed_by: ""
---

Phân cụm phổ làm việc trên một đồ thị. Khi dữ liệu là các điểm $x_1, \dots, x_n$ trong $\mathbb{R}^p$, bước đầu tiên là dựng một đồ thị có các cạnh nối những điểm giống nhau. Mục này trình bày ba đồ thị thông dụng và các đại lượng mà các mục sau cần.

## Trọng số, bậc và thể tích

::: definition def:spc-similarity-graph (Đồ thị tương tự)
Một **đồ thị tương tự** trên tập đỉnh $V = \{1, \dots, n\}$ là một ma trận đối xứng $W = (w_{ij})$ với $w_{ij} \ge 0$ và $w_{ii} = 0$. Các đỉnh $i$ và $j$ được nối bởi một cạnh có trọng số $w_{ij}$ khi $w_{ij} > 0$. Bậc của $i$ là $d_i = \sum_j w_{ij}$, và $D = \operatorname{diag}(d_1, \dots, d_n)$. Với các tập $A, B \subseteq V$,
$$ w(A, B) = \sum_{i \in A} \sum_{j \in B} w_{ij}, \qquad \operatorname{vol} A = \sum_{i \in A} d_i = w(A, V) . $$
:::

::: lean def:spc-similarity-graph
:::

Một đồ thị không có trọng số là trường hợp $w_{ij} \in \{0, 1\}$, và khi đó $W$ là ma trận kề và $d_i$ là số láng giềng. Thể tích đo kích thước của một tập bằng các cạnh của nó, không phải bằng các đỉnh của nó. $\operatorname{vol} V = \sum_i d_i$ bằng hai lần tổng trọng số của các cạnh, và $w(A, A)$ đếm mỗi cạnh nằm trong $A$ hai lần. Với phần bù $\bar A = V \setminus A$, ta có $\operatorname{vol} A = w(A, A) + w(A, \bar A)$. Trọng số $w(A, \bar A)$ là lát cắt giữa $A$ và $\bar A$. Ta giả sử $d_i > 0$ với mọi $i$, vì một đỉnh không có cạnh nào thì không có chỗ trong nhóm nào cả.

Chương này dùng ba cách để biến khoảng cách thành trọng số. Mỗi cách cần một thang đo, và không có quy tắc nào cố định thang đo đó.

1. Đồ thị $\varepsilon$-lân cận nối $i$ và $j$ với trọng số 1 khi $\lVert x_i - x_j \rVert \le \varepsilon$.
2. Đồ thị $k$ láng giềng gần nhất nối $i$ và $j$ với trọng số 1 khi $j$ nằm trong $k$ điểm gần $i$ nhất, hoặc $i$ nằm trong $k$ điểm gần $j$ nhất. Đồ thị $k$ láng giềng gần nhất tương hỗ đòi hỏi cả hai.
3. Đồ thị Gauss nối mọi cặp, với $w_{ij} = \exp(-\lVert x_i - x_j \rVert^2 / (2 \sigma^2))$.

Quy tắc "hoặc" làm cho đồ thị $k$ láng giềng gần nhất đối xứng, vì quan hệ "$j$ nằm trong $k$ điểm gần $i$ nhất" thì không đối xứng. Trong đồ thị đó, mỗi đỉnh có bậc ít nhất $k$, nên không có đỉnh nào bị cô lập. Đồ thị Gauss có $n(n - 1)/2$ cạnh, nhưng trọng số của các cặp ở xa thì rất nhỏ. Khoảng cách Euclid là lựa chọn thông thường, sau khi chuẩn hóa các biến khi đơn vị của chúng khác nhau (@sec:dmx-scaling).

::: algorithm alg:spc-graph (Đồ thị k láng giềng gần nhất)
1. với $i = 1, \dots, n$: $N_i \leftarrow$ $k$ chỉ số $j \ne i$ có $\lVert x_i - x_j \rVert$ nhỏ nhất, khi hòa thì chọn chỉ số nhỏ hơn
2. với mỗi $i$ và mỗi $j \in N_i$:
3. | nếu đồ thị là tương hỗ và $i \notin N_j$: bỏ qua $j$
4. | $w_{ij} \leftarrow 1$, $w_{ji} \leftarrow 1$
5. trả về $W$
:::

Dòng 1 tốn $O(n^2 p)$ phép toán cho các khoảng cách và $O(n^2 \log n)$ cho các phép sắp xếp. Một cây k-d tìm các láng giềng nhanh hơn khi số chiều thấp, nhưng các chữ số có $p = 64$, khi đó cây giúp được rất ít. Hàm `KNN` của gói `spectral` lưu đồ thị dưới dạng các danh sách láng giềng, nên các bước sau tốn $O(nk)$ cho mỗi phép nhân với $W$.

```go file=examples/C5/spectral/graph.go region=spc-graph
nb := Nearest(X, k) // the k nearest of each point, ties to the smaller index
set := make([]map[int]bool, len(X))
for i := range set {
    set[i] = map[int]bool{}
}
for i := range nb {
    for _, j := range nb[i] {
        if mutual && !contains(nb[j], i) {
            continue
        }
        set[i][j], set[j][i] = true, true
    }
}
```

## Ba đồ thị trên cùng các điểm

@fig:spc-graphs vẽ ba đồ thị trên 60 điểm mô phỏng. Các điểm nằm gần hai nửa đường tròn lồng vào nhau, hai hình trăng khuyết: 30 điểm tại $(\cos t, \sin t)$ và 30 điểm tại $(1 - \cos t, 0.5 - \sin t)$, với $t$ phân phối đều trên $[0, \pi)$. Sau đó mỗi tọa độ được cộng thêm nhiễu chuẩn có độ lệch chuẩn 0.08. Hạt giống là 20261901.

::: figure fig:spc-graphs {fig=c5-spc-graphs width=0.95}
Ba đồ thị tương tự trên cùng 60 điểm mô phỏng, 30 điểm trên mỗi hình trăng khuyết (hạt giống 20261901). Trái: đồ thị $\varepsilon$-lân cận với $\varepsilon = 0.3$ có 134 cạnh và 4 thành phần liên thông. Giữa: đồ thị 5 láng giềng gần nhất có 175 cạnh, và 2 thành phần liên thông của nó là hai hình trăng khuyết. Phải: đồ thị Gauss với $\sigma = 0.1$, với 137 cạnh có trọng số trên 0.01, cạnh có trọng số càng lớn thì vẽ càng đậm. Bậc lớn nhất của nó là 4.2270.
:::

Đồ thị $\varepsilon$ có một bán kính chung cho mọi điểm, còn mật độ của các hình trăng khuyết thì thay đổi. Với $\varepsilon = 0.2$, nó có 81 cạnh và 16 thành phần liên thông, 6 trong số đó là các điểm cô lập. Với $\varepsilon = 0.4$, nó có 180 cạnh và vẫn còn 3 thành phần liên thông. Đồ thị $k$ láng giềng gần nhất thích ứng với mật độ. Với $k = 3$, nó có 109 cạnh và 4 thành phần liên thông, với $k = 5$, 2 thành phần liên thông của nó là hai hình trăng khuyết, và với $k = 8$, nó liên thông với 275 cạnh. Đồ thị tương hỗ thưa hơn: với $k = 5$, nó có 125 cạnh và 5 thành phần liên thông.

Một đồ thị có các thành phần liên thông là các nhóm thật là trường hợp lý tưởng của @sec:spc-algorithm. Một đồ thị cắt một nhóm thành nhiều mảnh thì tệ hơn một đồ thị liên thông có vài cạnh giữa các nhóm. Phổ coi mỗi mảnh là một nhóm riêng (@thm:laplacian-components). Vì vậy ta chọn thang đo đủ lớn để mỗi nhóm liên thông, và phần còn lại của chương làm cho cụm từ "vài cạnh ở giữa" trở nên chính xác.

## Các vành và các chữ số

Hai vành của @fig:kmc-rings có 150 điểm mô phỏng mỗi vành, trên các đường tròn bán kính 1 và 3 với nhiễu có độ lệch chuẩn 0.1. Đồ thị 10 láng giềng gần nhất của chúng có 1674 cạnh và hai thành phần liên thông, là hai vành. Không có cạnh nào nối hai vành: hai điểm thuộc hai vành khác nhau cách nhau ít nhất 1.4506, trong khi láng giềng gần thứ mười của mỗi điểm cách điểm đó không quá 1.0872.

Tập dữ liệu chữ số viết tay gồm 1797 ảnh, mỗi ảnh là một lưới 8 nhân 8 mức xám từ 0 đến 16, nên $p = 64$ [@alpaydin1998]. Mười chữ số có từ 174 đến 183 ảnh mỗi chữ số. Đồ thị 10 láng giềng gần nhất trên các mức xám thô có 12339 cạnh và liên thông. Vì vậy không có thành phần liên thông nào cho ra các lớp, và phổ phải tìm các nhóm được nối với nhau bởi các cạnh. @sec:spc-algorithm phân cụm đồ thị này.

::: check chk:spc-graphs
1. Chứng minh rằng $\sum_i d_i = \operatorname{vol} V = 2 \sum_{i < j} w_{ij}$.
2. Vì sao mỗi đỉnh của đồ thị $k$ láng giềng gần nhất có bậc ít nhất $k$, trong khi một đỉnh của đồ thị tương hỗ có thể có bậc 0?
3. Với đồ thị Gauss, điều gì xảy ra với $W$ khi $\sigma \to 0$ và khi $\sigma \to \infty$?
:::
