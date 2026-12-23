---
title: "Trở lại cây khung nhỏ nhất"
source: content/D12-algorithms/07-greedy/04-grd-mst.md
source_hash: "06d0303d"
translator: agent
reviewed_by: ""
---

## Hai tính chất của lát cắt và chu trình

D1 đã tìm một [[minimum-spanning-tree|cây khung nhỏ nhất]] của một đồ thị có trọng số liên thông $G = (V, E)$ với $n$ đỉnh và $m$ cạnh theo hai cách tham lam. Thuật toán Kruskal (@alg:kruskal) lấy các cạnh từ nhẹ nhất trở lên và giữ mỗi cạnh không khép chu trình nào. Thuật toán Prim (@alg:prim) cho một cây lớn dần từ một đỉnh và thêm cạnh nhẹ nhất rời khỏi cây. Cả hai đều dựa trên tính chất lát cắt (@thm:cut-property). Lấy một tập cạnh nằm trong một cây khung nhỏ nhất và không cắt qua lát cắt của một tập $S$. Khi đó có thể thêm vào tập đó một cạnh nhẹ nhất trong lát cắt. Chứng minh tính chất lát cắt trong D1 là một lập luận trao đổi. Một tính chất thứ hai là ảnh gương của nó. Nó cho biết những cạnh nào không bao giờ cần.

::: proposition prop:grd-cycle-property (Tính chất chu trình) {lean="none: thư viện này chưa có cây khung nhỏ nhất"}
Cho $C$ là một chu trình của $G$, và cho $e$ là một cạnh của $C$ nặng hơn mọi cạnh khác của $C$. Khi đó không cây khung nhỏ nhất nào chứa $e$.
:::

::: proof
Cho $T$ là một cây khung chứa $e = uv$. Bỏ $e$ khỏi $T$ để lại hai cây, với các tập đỉnh $S \ni u$ và $V \setminus S \ni v$. Đường đi $C - e$ đi từ $u$ tới $v$, nên nó có một cạnh $e'$ trong lát cắt của $S$. Khi đó $T - e + e'$ liên thông và có $n - 1$ cạnh, nên nó là một cây khung. Trọng số của nó là $w(T) - w(e) + w(e') < w(T)$. Vậy $T$ không phải là một cây khung nhỏ nhất.
:::

Tính chất chu trình cho một thuật toán tham lam thứ ba, đảo ngược của thuật toán Kruskal: lấy các cạnh từ nặng nhất trở xuống, và bỏ mỗi cạnh mà việc bỏ nó không làm đồ thị mất liên thông. Khi các trọng số khác nhau, hai tính chất này cũng cho thấy cây là duy nhất.

::: proposition prop:grd-mst-unique (Các trọng số khác nhau cho một cây) {lean="none: thư viện này chưa có cây khung nhỏ nhất"}
Nếu các trọng số của các cạnh của $G$ đôi một khác nhau, thì $G$ có đúng một cây khung nhỏ nhất.
:::

::: proof
Cho $T$ và $T'$ là hai cây khung nhỏ nhất khác nhau, và cho $e$ là cạnh nhẹ nhất nằm trong một trong hai cây nhưng không nằm trong cả hai. Giả sử $e \in T \setminus T'$. Khi đó $T' + e$ chứa một chu trình $C$ đi qua $e$. Chu trình $C$ không nằm trong $T$, nên nó có một cạnh $e' \notin T$, và $e' \in T' \setminus T$. Theo cách chọn $e$ và vì các trọng số khác nhau, $w(e') > w(e)$. Vậy $T' + e - e'$ là một cây khung nhẹ hơn $T'$, một mâu thuẫn.
:::

Các trọng số bằng nhau có thể được làm cho khác nhau mà không thay đổi bài toán: so sánh hai cạnh theo trọng số, và theo chỉ số của chúng khi các trọng số bằng nhau. Một cây nhỏ nhất theo thứ tự này là nhỏ nhất theo các trọng số. Hàm Go `lighter` làm việc này.

## Thuật toán Borůvka

Thuật toán cổ nhất cho cây khung nhỏ nhất có từ năm 1926 [@boruvka1926]. O. Borůvka thiết kế nó cho một mạng điện ở Moravia. Nó chạy theo các pha. Trong mỗi pha, mọi thành phần của rừng đã dựng được chọn cạnh đi ra nhẹ nhất của nó, và mọi cạnh này được thêm vào cùng một lúc.

::: algorithm alg:grd-boruvka (Thuật toán Borůvka)
Đầu vào: một đồ thị liên thông trên các đỉnh $1, \dots, n$ với các trọng số khác nhau.

1. đặt $F = \emptyset$, để mỗi đỉnh là một thành phần của $(V, F)$
2. chừng nào $(V, F)$ có nhiều hơn một thành phần:
3. $\quad$ với mỗi thành phần $K$, cho $e_K$ là cạnh nhẹ nhất có một đầu trong $K$ và một đầu ngoài $K$
4. $\quad$ thêm mọi cạnh $e_K$ vào $F$
5. trả về $F$
:::

Hàm Go `Boruvka` giữ các thành phần trong cấu trúc union-find của Chương 5. Một lượt qua các cạnh tìm ra cạnh đi ra nhẹ nhất của mỗi gốc. Sau đó một lời gọi `Union` (@alg:dsu-union) thêm mỗi cạnh, và nó bỏ qua một cạnh mà cả hai thành phần cùng chọn.

```go file=examples/D12/greedy/boruvka.go region=boruvka
for {
    best := make([]int, n) // the lightest edge that leaves each component, or -1
    for i := range best {
        best[i] = -1
    }
    for i, ed := range e {
        r, s := f.Find(ed.U), f.Find(ed.V)
        if r == s {
            continue
        }
        for _, c := range []int{r, s} {
            if best[c] < 0 || lighter(e, i, best[c]) {
                best[c] = i
            }
        }
    }
    added := false
    for c := range n {
        if i := best[c]; i >= 0 && f.Union(e[i].U, e[i].V) { // skip an edge chosen twice
            tree = append(tree, e[i])
            total += e[i].W
            added = true
        }
    }
    if !added {
        break
    }
    phases++
}
```

::: theorem thm:grd-boruvka (Thuật toán Borůvka) {lean="none: chứng minh cần cây khung nhỏ nhất và tính chất lát cắt, mà thư viện này chưa phát biểu"}
Với một đồ thị liên thông có các trọng số khác nhau, @alg:grd-boruvka trả về cây khung nhỏ nhất. Mỗi pha làm số thành phần giảm ít nhất một nửa, nên có nhiều nhất $\lfloor \log_2 n \rfloor$ pha, và thuật toán chạy trong $O(m \log n)$ bước.
:::

::: proof
Cho $T$ là cây khung nhỏ nhất, cây này duy nhất theo @prop:grd-mst-unique. Trong một pha, cạnh $e_K$ là cạnh nhẹ nhất của lát cắt của $K$. Giả sử $F \subseteq T$ lúc bắt đầu pha. Áp dụng @thm:cut-property với tập $F$ và tập $K$, mà lát cắt của nó không chứa cạnh nào của $F$. Ta được một cây khung nhỏ nhất chứa $F \cup \{e_K\}$, và cây này là $T$. Vậy mọi cạnh được thêm trong pha nằm trong $T$. Theo quy nạp, $F \subseteq T$ tại mọi thời điểm. Nói riêng, các cạnh của một pha không cùng nhau khép chu trình nào, và cuối cùng $F$ là một cây khung nằm trong $T$, nên $F = T$.

Trong một pha, mỗi thành phần thêm một cạnh tới một thành phần khác. Vậy mỗi thành phần của rừng mới nối ít nhất hai thành phần cũ, và số thành phần $k$ trở thành nhiều nhất $k / 2$. Sau $j$ pha, còn lại nhiều nhất $n / 2^j$ thành phần. Pha cuối cùng bắt đầu với ít nhất 2 thành phần, nên số pha $p$ thỏa mãn $2 \le n / 2^{p-1}$, và $p \le \log_2 n$. Một pha đọc mỗi cạnh một lần và thực hiện $O(m)$ lời gọi `Find` và `Union`. Với nén đường đi và hợp theo kích thước, các lời gọi này mất $O(m \, \alpha(n))$ bước (@thm:dsu-alpha). Điều này cho $O(m \, \alpha(n) \log n)$ bước. Nếu ta gán lại nhãn cho các đỉnh theo thành phần của chúng sau mỗi pha và dùng một mảng thường, một pha mất $O(n + m)$ bước. Với một đồ thị liên thông, $n \le m + 1$, và cận là $O(m \log n)$.
:::

@fig:grd-boruvka cho thấy một lần chạy trên mười hai đỉnh. Pha thứ nhất thêm tám cạnh và để lại bốn thành phần. Pha thứ hai thêm hai cạnh và pha thứ ba thêm một cạnh.

::: figure fig:grd-boruvka {fig=d12-grd-boruvka width=0.95}
Thuật toán Borůvka trên mười hai đỉnh và 23 cạnh với các trọng số từ 1 tới 23. Pha 1 thêm tám cạnh $1, 2, 3, 4, 5, 6, 7, 13$ và để lại bốn thành phần. Pha 2 thêm các cạnh 9 và 10, và pha 3 thêm cạnh 12. Các cạnh nét đứt không nằm trong cây.
:::

Thuật toán có hai điểm mạnh. Các thành phần chọn cạnh của chúng một cách độc lập, nên một máy tính song song có thể chạy một pha nhanh. Và một pha thu nhỏ đồ thị, điều làm cho các pha Borůvka trở thành một phần của các thuật toán nhanh nhất đã biết. Thuật toán ngẫu nhiên của Karger, Klein và Tarjan chạy trong thời gian kỳ vọng $O(m)$, và nó xen kẽ các pha Borůvka với các mẫu ngẫu nhiên của các cạnh [@karger1995].

::: check chk:grd-mst
1. Trong một đồ thị có các cạnh $ab, bc, ca, cd$ với các trọng số $1, 3, 2, 4$, theo @prop:grd-cycle-property, cạnh nào không nằm trong cây khung nhỏ nhất nào?
2. Chạy @alg:grd-boruvka trên một đường đi $1, 2, 3, 4, 5$ với các trọng số cạnh $2, 1, 4, 3$. Nó mất bao nhiêu pha?
3. Cho một đồ thị có các trọng số bằng nhau và hai cây khung nhỏ nhất.
:::
