---
title: Bài tập
source: content/D1-discrete-mathematics/09-graphs/exercises.md
source_hash: "7429a80b"
translator: agent
reviewed_by: ""
---

::: exercise exr:graph-degrees {level=1}
Một đồ thị có các đỉnh $a, b, c, d, e, f$ và các cạnh $ab$, $ac$, $bc$, $bd$, $cd$, $de$, $ef$.

1. Hãy tìm bậc của mỗi đỉnh, dãy bậc, $\delta(G)$ và $\Delta(G)$.
2. Hãy kiểm tra @thm:handshake cho đồ thị này.
3. Những đỉnh nào có bậc lẻ? Hãy kiểm tra rằng số các đỉnh đó là số chẵn.
:::

::: exercise exr:graph-complement-count {level=1}
Một đồ thị $G$ có 8 đỉnh và 11 cạnh, và dãy bậc của nó là $(4, 4, 3, 3, 3, 2, 2, 1)$.

1. $\overline{G}$ có bao nhiêu cạnh?
2. Dãy bậc của $\overline{G}$ là gì?
3. $G$ có thể đẳng cấu với $\overline{G}$ không?
:::

::: exercise exr:graph-special-counts {level=1}
Với mỗi đồ thị sau, hãy cho biết số đỉnh, số cạnh và bậc của mỗi đỉnh: $K_n$, $P_n$, $C_n$, $K_{p,q}$, $Q_d$ và đồ thị Petersen. Những đồ thị nào trong số đó là đồ thị chính quy?
:::

::: exercise exr:graph-iso-small {level=1}
Với mỗi cặp sau, hãy cho biết hai đồ thị có đẳng cấu không. Hãy đưa ra một đẳng cấu hoặc một bất biến khác nhau.

1. $C_4$ và $K_{1,3}$.
2. $C_4$ và $K_{2,2}$.
3. $C_6$ và hai tam giác rời nhau, mỗi tam giác có ba đỉnh riêng.
4. $K_4$ bỏ đi một cạnh, và $C_4$ thêm một đường chéo.
:::

::: exercise exr:graph-adjacency-matrix {level=1}
1. Hãy viết các danh sách kề và bảng kề của $K_{1,3}$, với tâm là đỉnh 1.
2. Một đồ thị trên $\{1, 2, 3, 4, 5\}$ có bảng kề với các hàng $01001$, $10100$, $01010$, $00101$, $10010$. Hãy vẽ nó và gọi tên nó.
:::

::: exercise exr:graph-no-3331 {level=2}
1. Chứng minh rằng không có đồ thị nào có dãy bậc $(3, 3, 3, 1)$.
2. Chứng minh rằng không có đồ thị nào có dãy bậc $(5, 5, 4, 3, 2, 1)$.
3. Có đa đồ thị nào có các bậc $3, 3, 3, 1$ không?
:::

::: exercise exr:graph-labelled-count {level=2}
1. Có bao nhiêu đồ thị trên tập đỉnh $\{1, \dots, n\}$ có đúng $m$ cạnh?
2. Hãy dùng phần 1 để đưa ra một chứng minh thứ hai cho @prop:graph-count-labelled.
3. Có bao nhiêu đồ thị trên $\{1, \dots, 5\}$ có đúng 5 cạnh? Bao nhiêu đồ thị trong số đó là chu trình $C_5$?
:::

::: exercise exr:graph-same-degree {level=2}
Cho $G$ là một đồ thị có $n \ge 2$ đỉnh.

1. Chứng minh rằng $G$ có hai đỉnh cùng bậc. (Gợi ý: các bậc nằm trong $\{0, \dots, n - 1\}$, nhưng 0 và $n - 1$ không thể cùng xuất hiện.)
2. Với mỗi $n \ge 2$, hãy tìm một đồ thị trong đó có đúng hai đỉnh cùng bậc.
:::

::: exercise exr:graph-bipartite-edges {level=2}
1. Chứng minh rằng một đồ thị hai phía có $n$ đỉnh có nhiều nhất $n^2 / 4$ cạnh.
2. Đẳng thức xảy ra với những đồ thị nào?
:::

::: exercise exr:graph-regular-exists {level=2}
Cho $0 \le r \le n - 1$. Chứng minh rằng có một đồ thị $r$-chính quy trên $n$ đỉnh khi và chỉ khi $nr$ là số chẵn. (Gợi ý: đặt các đỉnh quanh một đường tròn và nối mỗi đỉnh với các đỉnh gần nó nhất.)
:::

::: exercise exr:graph-petersen {level=2}
Hãy dùng @def:graph-petersen.

1. Chứng minh rằng đồ thị Petersen có 10 đỉnh, 15 cạnh và là đồ thị 3-chính quy.
2. Chứng minh rằng nó không có tam giác nào.
3. Chứng minh rằng hai đỉnh không kề nhau có đúng một đỉnh kề chung. Từ đó suy ra đồ thị này không có chu trình $C_4$ nào làm đồ thị con.
:::

::: exercise exr:graph-triangle-six {level=3}
Cho $G$ là một đồ thị trên 6 đỉnh.

1. Chứng minh rằng $G$ hoặc $\overline{G}$ chứa một tam giác. (Gợi ý: một đỉnh $v$ có 5 đỉnh kề trong $G$ và $\overline{G}$ gộp lại, nên nó có ít nhất 3 đỉnh kề trong một trong hai đồ thị.)
2. Hãy đưa ra một đồ thị trên 5 đỉnh sao cho cả nó lẫn đồ thị bù của nó đều không chứa tam giác nào.
:::

::: exercise exr:graph-self-complementary {level=3}
Một đồ thị là tự bù khi $G \cong \overline{G}$.

1. Chứng minh rằng một đồ thị tự bù trên $n$ đỉnh có $n(n-1)/4$ cạnh, và suy ra $n \equiv 0$ hoặc $1 \pmod 4$.
2. Hãy tìm một đồ thị tự bù trên 4 đỉnh và một đồ thị tự bù trên 5 đỉnh.
3. Hãy tìm một đồ thị tự bù trên 8 đỉnh. (Gợi ý: thay mỗi đỉnh của $P_4$ bằng hai đỉnh.)
:::

::: exercise exr:graph-hypercube {level=3}
Cho $d \ge 1$.

1. Chứng minh rằng $Q_d$ là đồ thị hai phía, với các từ có số chữ số 1 chẵn nằm ở một phía.
2. Chứng minh rằng hai đỉnh khác nhau của $Q_d$ có 0 hoặc 2 đỉnh kề chung.
3. Hãy đếm số chu trình $C_4$ trong $Q_d$.
:::

::: exercise exr:graph-unlabelled-four {level=3}
1. Hãy vẽ 11 đồ thị trên 4 đỉnh, không kể đẳng cấu, sắp theo số cạnh.
2. Hãy ghép mỗi đồ thị với đồ thị bù của nó. Những đồ thị nào là tự bù?
3. Với mỗi đồ thị trong 11 đồ thị đó, hãy đếm số đồ thị có nhãn trên $\{1, 2, 3, 4\}$ thuộc lớp của nó, và kiểm tra rằng tổng các số đó bằng $2^6$.
:::

::: exercise exr:graph-havel-hakimi-compute {level=3 compute=true}
Một danh sách số nguyên $d_1 \ge \dots \ge d_n \ge 0$ là một dãy bậc ứng viên khi mọi $d_i \le n - 1$.

1. Hãy dùng `IsGraphic` trong `examples/D1/havelhakimi` để đếm số ứng viên khả đồ thị với $n = 1, \dots, 9$.
2. Hãy đếm số ứng viên có tổng chẵn. Với $n = 9$, tỉ lệ ứng viên khả đồ thị trong số đó là bao nhiêu?
3. Hãy kiểm tra bằng tay các kết quả đếm với $n \le 4$, dùng 11 đồ thị của @exr:graph-unlabelled-four.
:::

::: exercise exr:graph-erdos-gallai {level=4}
Cho $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ là các số nguyên có tổng chẵn. Năm 1960, Erdős và Gallai chứng minh rằng danh sách này là khả đồ thị khi và chỉ khi với mọi $k = 1, \dots, n$
$$ \sum_{i=1}^{k} d_i \le k(k-1) + \sum_{i=k+1}^{n} \min(d_i, k) . $$

1. Chứng minh rằng điều kiện này là cần. (Gợi ý: đếm các đầu mút của cạnh tại $k$ đỉnh đầu tiên; một cạnh nằm trong tập đó cho 2, và một cạnh nối tới một đỉnh $i > k$ cho 1.)
2. Chứng minh rằng điều kiện này đúng với $(3, 3, 3, 3)$ và sai với $(4, 4, 4, 1, 1)$, và tìm giá trị $k$ đầu tiên làm nó sai.
3. Chứng minh rằng điều kiện này là đủ. (Gợi ý: quy nạp theo tổng. Trừ 1 ở $d_n$ và ở số hạng cuối cùng trước $d_n$ bằng $d_1$, và chứng minh rằng danh sách mới lại thỏa mãn điều kiện này [@choudum1986].)
:::
