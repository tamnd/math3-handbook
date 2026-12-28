---
title: "Tính toán với các mã và các cây"
source: content/F13-proof-theory/11-predicativity/09-pdic-computing.md
source_hash: "40429f05"
translator: agent
reviewed_by: ""
---

Với mỗi kích thước có bao nhiêu mã, và các mã đứng theo thứ tự nào? Một chương trình tạo ra mọi danh sách các số hạng và chỉ giữ lại những danh sách là mã. Kết quả là bảng sau.

| kích thước | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| số mã | 1 | 1 | 3 | 9 | 32 | 117 | 463 |

Đây là 14 mã có kích thước nhiều nhất là 3, được sắp xếp bằng @alg:pdic-compare:
$$ \begin{gathered} 0, \; 1, \; 2, \; 3, \; \omega, \; \omega + 1, \; \omega^2, \; \omega^{\omega}, \\ \varepsilon_0, \; \varepsilon_0 + 1, \; \varepsilon_1, \; \varphi_2(0), \; \varphi_{\omega}(0), \; \varphi_{\varepsilon_0}(0) . \end{gathered} $$
Kích thước nói rất ít về vị trí trong thứ tự. Mã cuối cùng có ba ký hiệu $\varphi$, và nó lớn hơn mỗi mã mà mọi chỉ số đều hữu hạn. Các phép thử sắp xếp tất cả 626 mã cho đến kích thước 6 và so sánh lại mỗi cặp với danh sách đã sắp xếp.

Với các cây, câu hỏi chính là $S$ có nhúng được vào $T$ hay không. Thử mọi ánh xạ giữa các nút thì mất quá nhiều thời gian, nhưng @lem:pdic-embedding-children cho một cách nhanh.

::: algorithm alg:pdic-embedding (S có nhúng được vào T không?) {lean="none: Mathlib không có định lý Kruskal"}
Đầu vào: các cây có gốc hữu hạn $S$ và $T$. Đầu ra: “có” hoặc “không”.

1. Đánh số các nút của $S$ và các nút của $T$ sao cho mỗi nút đứng sau các con của nó.
2. Đi qua mọi cặp gồm một nút $x$ của $S$ và một nút $y$ của $T$ theo thứ tự này, và điền $E(x, y)$. Giá trị ấy là *“có”* nếu $E(x, d)$ là “có” với một con $d$ nào đó của $y$, hoặc nếu các con $c$ của $x$ có thể đi đến các con $d$ khác nhau của $y$ mà $E(c, d)$ là “có”. Nếu không thì nó là *“không”*.
3. Trả về $E$ ở hai gốc.
:::

Theo bổ đề, $E(x, y)$ nói cây con tại $x$ có nhúng được vào cây con tại $y$ hay không. Nửa sau của bước 2 là bài toán xếp khách vào các chỗ ngồi, trong đó mỗi vị khách chỉ thích một số chỗ. Ta xếp lần lượt từng người. Nếu một vị khách thấy chỗ đã có người, ta thử chuyển vị khách kia sang một chỗ còn trống, và cứ thế tiếp tục. Hàm `match` làm việc này. Số bước chỉ tăng như một lũy thừa của số nút.

```go file=examples/F13/trees/trees.go region=embeds
// Embeds tells if s embeds in t (alg:pdic-embedding). It fills a table for all
// pairs of nodes x of s and y of t, from the leaves up:
// table[x][y] says if the subtree at x embeds in the subtree at y.
func Embeds(s, t Tree) bool {
    var a, b numbered
    rootS, rootT := a.add(s), b.add(t)
    table := make([][]bool, len(a))
    for x := range a {
        table[x] = make([]bool, len(b))
        for y := range b {
            inChild := slices.ContainsFunc(b[y], func(d int) bool { return table[x][d] })
            table[x][y] = inChild || match(a[x], b[y], table)
        }
    }
    return table[rootS][rootT]
}
```

Chương trình so sánh thuật toán này với định nghĩa của phép nhúng cho mọi cặp cây có nhiều nhất 6 nút. Nó cũng kiểm tra @thm:pdic-kruskal-gamma cho các cây nhỏ. Giữa 85 cây có nhiều nhất 7 nút, có 941 cặp mà cây thứ nhất nhúng được vào cây thứ hai, và không có cặp nào mà số thứ tự của cây thứ nhất lớn hơn số thứ tự của cây thứ hai. Tất cả 46 mã cho đến kích thước 4 đều được tìm lại đúng từ các cây của chúng. Những phép thử như vậy tìm ra các lỗi trong một chương trình hoặc trong một định nghĩa. Chúng không phải là chứng minh.

::: check chk:pdic-computing

1. Những mã nào trong 14 mã là điểm bất động của $\varphi_0$?
2. Vì sao các nút của $S$ *và* các nút của $T$ đều phải được đánh số với các con đứng trước?
3. Tìm hai cây, mỗi cây có bốn nút, mà câu trả lời nhận được là sai nếu mỗi con của $x$ lấy con còn trống đầu tiên của $y$ và không bao giờ chuyển chỗ.
:::
