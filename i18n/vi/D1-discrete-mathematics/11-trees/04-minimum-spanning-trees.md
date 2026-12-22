---
title: Cây khung nhỏ nhất
source: content/D1-discrete-mathematics/11-trees/04-minimum-spanning-trees.md
source_hash: "eb5b28a6"
translator: agent
reviewed_by: ""
---

Ta trở lại với các thị trấn và dây cáp ở đầu chương. Mỗi dây cáp có thể đặt đều có một giá, và ta muốn có mạng rẻ nhất nối mọi thị trấn. Mục này chỉ ra rằng một lựa chọn tham lam, chọn cạnh rẻ nhất không gây hại, luôn cho mạng rẻ nhất.

## Bài toán

Một [đồ thị có trọng số]{.idx} là một đồ thị $G$ cùng với một số $w(e)$, trọng số của $e$, cho mỗi cạnh $e$. Trọng số của một đồ thị con $H$ là tổng $w(H)$ các trọng số của các cạnh của nó.

::: definition def:minimum-spanning-tree (Cây khung nhỏ nhất)
Một **cây khung nhỏ nhất** của một đồ thị có trọng số liên thông $G$ là một cây khung $T$ của $G$ có trọng số $w(T)$ nhỏ nhất trong mọi cây khung của $G$.
:::

::: lean def:minimum-spanning-tree
:::

Một đồ thị liên thông có hữu hạn cây khung, nên cây khung nhỏ nhất tồn tại. Có thể có nhiều cây khung nhỏ nhất khi có các trọng số bằng nhau. Trọng số có thể âm, và không có điều gì dưới đây cần chúng dương.

Với một tập đỉnh $S$ có $S \ne \emptyset$ và $S \ne V$, [lát cắt]{.idx} của $S$ là tập các cạnh có một đầu trong $S$ và một đầu ngoài $S$. Một cây khung phải chứa một cạnh của mỗi lát cắt: đường đi trong cây từ một đỉnh của $S$ tới một đỉnh ngoài $S$ rời khỏi $S$ tại một cạnh nào đó.

::: theorem thm:cut-property (Tính chất lát cắt)
Cho $G$ là một đồ thị có trọng số liên thông, và cho $F$ là một tập cạnh nằm trong một cây khung nhỏ nhất nào đó. Cho $S$ là một tập đỉnh có $S \ne \emptyset$, $S \ne V$, sao cho không cạnh nào của $F$ nằm trong lát cắt của $S$. Nếu $e$ là một cạnh của lát cắt của $S$ có trọng số nhỏ nhất thì $F \cup \{e\}$ nằm trong một cây khung nhỏ nhất nào đó.
:::

::: proof
Cho $T$ là một cây khung nhỏ nhất chứa $F$. Nếu $e \in T$ thì ta đã xong. Nếu không, cho $e = uv$ với $u \in S$. Theo @prop:tree-exchange, $e$ và đường đi từ $u$ tới $v$ trong $T$ tạo thành một chu trình. Đường đi này bắt đầu trong $S$ và kết thúc ngoài $S$, nên nó có một cạnh $f$ trong lát cắt của $S$. Khi đó $T' = T + e - f$ là một cây khung, và $w(T') = w(T) + w(e) - w(f) \le w(T)$, vì $e$ có trọng số nhỏ nhất trong lát cắt. Vậy $T'$ cũng là một cây khung nhỏ nhất. Nó chứa $e$, và nó chứa $F$, vì $f$ nằm trong lát cắt còn không cạnh nào của $F$ nằm trong đó.
:::

::: lean thm:cut-property
:::

Với $F = \emptyset$, định lý nói rằng một cạnh nhẹ nhất của một lát cắt bất kỳ nằm trong một cây khung nhỏ nhất nào đó. @fig:cut-property cho thấy một lát cắt có cạnh nhẹ nhất nặng hơn nhiều cạnh của đồ thị. Lập luận của chứng minh cho ta nhiều hơn: nếu $e$ là cạnh nhẹ nhất duy nhất của lát cắt thì $w(T') < w(T)$ với mỗi $T$ không chứa $e$, nên mọi cây khung nhỏ nhất đều chứa $e$.

::: figure fig:cut-property {fig=d1-cut-property width=0.5}
Lát cắt của $S = \{c, f\}$ gồm bốn cạnh đậm và tô màu. Cạnh tô màu $ac$ có trọng số 7 là cạnh nhẹ nhất trong số đó, nên nó nằm trong mọi cây khung nhỏ nhất. Sáu cạnh của đồ thị nhẹ hơn 7, nhưng không cạnh nào trong số đó nằm trong lát cắt.
:::

## Thuật toán Kruskal

Thuật toán Kruskal xét các cạnh theo thứ tự trọng số của chúng và lấy một cạnh khi nó không khép một chu trình nào với các cạnh đã lấy trước đó.

::: algorithm alg:kruskal (Thuật toán Kruskal)
1. sắp xếp các cạnh sao cho $w(e_1) \le w(e_2) \le \dots \le w(e_m)$; đặt $F = \emptyset$
2. với $i = 1, \dots, m$:
3. $\quad$ nếu hai đầu của $e_i$ nằm trong hai thành phần liên thông khác nhau của đồ thị $(V, F)$:
4. $\quad\quad$ thêm $e_i$ vào $F$
5. trả về $F$
:::

::: lean alg:kruskal
:::

@fig:kruskal-steps cho thấy một lần chạy. Thuật toán lấy các cạnh có trọng số 1, 2, 3, 4 và 5, loại cạnh 6, vì $b$ và $d$ đã được nối, lấy cạnh 7 và loại mọi cạnh còn lại. Cây có trọng số $1 + 2 + 3 + 4 + 5 + 7 = 22$.

::: figure fig:kruskal-steps {fig=d1-kruskal-steps width=1.0}
Thuật toán Kruskal trong bốn khung hình. Các cạnh được lấy được tô màu, các cạnh bị loại được vẽ nét đứt, và các cạnh chưa được xét có màu xám. Mỗi cạnh bị loại có cả hai đầu nằm trong một cây của rừng đã lấy cho tới lúc đó.
:::

::: theorem thm:kruskal-correct (Thuật toán Kruskal là đúng)
Với một đồ thị có trọng số liên thông $G$, thuật toán Kruskal trả về một cây khung nhỏ nhất.
:::

::: proof
Ta chứng minh rằng sau mỗi bước, $F$ nằm trong một cây khung nhỏ nhất nào đó. Điều này đúng lúc bắt đầu, với $F = \emptyset$. Giả sử nó đúng trước khi thuật toán lấy $e_i = uv$. Cho $S$ là tập đỉnh của thành phần liên thông chứa $u$ trong $(V, F)$. Không cạnh nào của $F$ nằm trong lát cắt của $S$, còn $e_i$ thì nằm trong đó, vì $v \notin S$. Mỗi $e_j$ với $j < i$ hoặc đã được lấy, nên nó nằm trong $F$, hoặc đã bị loại, nên hai đầu của nó nằm trong một thành phần liên thông của rừng vào lúc đó. Các thành phần liên thông chỉ lớn lên, nên hai đầu của một cạnh bị loại vẫn nằm trong một thành phần liên thông, và cạnh đó không nằm trong lát cắt của $S$. Vậy mỗi cạnh của lát cắt là một $e_j$ nào đó với $j \ge i$, và $e_i$ là một cạnh nhẹ nhất trong số đó. Theo @thm:cut-property, $F \cup \{e_i\}$ nằm trong một cây khung nhỏ nhất nào đó.

Khi kết thúc, $F$ nằm trong một cây khung nhỏ nhất $T$. Giả sử $F \ne T$. Khi đó $(V, F)$ là một rừng có ít hơn $n - 1$ cạnh, nên nó có ít nhất hai thành phần liên thông theo @prop:tree-forest-edges. Vì $G$ liên thông nên có một cạnh của $G$ nối hai thành phần trong số đó. Khi thuật toán xét cạnh này, hai đầu của nó nằm trong hai thành phần liên thông khác nhau, nhỏ hơn các thành phần hiện tại, nên thuật toán đã lấy nó. Đây là một mâu thuẫn, nên $F = T$.
:::

::: lean thm:kruskal-correct
:::

## Union-find

Bước 3 của @alg:kruskal hỏi hai đỉnh có nằm trong cùng một thành phần liên thông của rừng đã dựng cho tới lúc đó hay không. Câu trả lời không cần đến từ một phép tìm kiếm. Một cấu trúc [union-find]{.idx} giữ một phân hoạch của $V$ thành các khối với hai phép toán: $\mathrm{Find}(x)$ trả về một tên cho khối chứa $x$, và $\mathrm{Union}(x, y)$ hợp khối chứa $x$ với khối chứa $y$. Bước 3 hỏi $\mathrm{Find}(u) \ne \mathrm{Find}(v)$ hay không, và bước 4 gọi $\mathrm{Union}(u, v)$.

::: algorithm alg:union-find (Union-find với hợp theo cỡ và nén đường đi)
1. mỗi khối là một cây có gốc; mỗi phần tử $x$ lưu $\mathrm{parent}(x)$, và gốc có $\mathrm{parent}(r) = r$
2. $\mathrm{Find}(x)$: đi theo các đỉnh cha từ $x$ tới gốc $r$; sau đó đặt $\mathrm{parent}(y) = r$ với mỗi $y$ trên đường đi; trả về $r$
3. $\mathrm{Union}(x, y)$: tìm các gốc $r$ và $s$; nếu $r \ne s$, treo gốc của cây nhỏ hơn xuống dưới gốc kia
:::

::: lean alg:union-find
:::

Khối chứa $x$ được đặt tên bằng gốc của cây chứa nó. Việc đặt lại các đỉnh cha ở bước 2 là [nén đường đi]{.idx}, được minh họa trong @fig:union-find. Các hàm `Find` và `Union` của `examples/D1/mst` thực hiện các bước này:

```go file=examples/D1/mst/mst.go region=unionfind

// Find returns the root of the tree of x, and hangs each vertex on the way directly below the root.
func (uf *UnionFind) Find(x int) int {
    root := x
    for uf.parent[root] != root {
        root = uf.parent[root]
    }
    for uf.parent[x] != root { // path compression
        next := uf.parent[x]
        uf.parent[x] = root
        x = next
    }
    return root
}

// Union joins the blocks of x and y, and reports whether they were different blocks.
func (uf *UnionFind) Union(x, y int) bool {
    rx, ry := uf.Find(x), uf.Find(y)
    if rx == ry {
        return false
    }
    if uf.size[rx] < uf.size[ry] { // the smaller tree goes below the root of the larger
        rx, ry = ry, rx
    }
    uf.parent[ry] = rx
    uf.size[rx] += uf.size[ry]
    return true
}

```

::: figure fig:union-find {fig=d1-union-find width=0.7}
Một cây của union-find. Bên trái: $\mathrm{Find}(5)$ leo theo đường đi tô màu lên gốc 1. Bên phải: sau lời gọi, các phần tử của đường đi đó trỏ thẳng tới gốc, và một lần $\mathrm{Find}$ sau đó từ bất kỳ phần tử nào trong số đó chỉ mất một bước.
:::

::: proposition prop:tree-union-size (Hợp theo cỡ giữ cho cây thấp)
Với hợp theo cỡ, mỗi cây có chiều cao $h$ có ít nhất $2^h$ phần tử. Vậy $\mathrm{Find}$ đi lên nhiều nhất $\log_2 n$ bước.
:::

::: proof
Ta quy nạp theo số lần hợp, và nén đường đi chỉ làm giảm chiều cao. Lúc bắt đầu, mỗi cây có chiều cao 0 và 1 phần tử. Một lần hợp treo gốc $s$ của cây nhỏ hơn, có cỡ $b$ và chiều cao $h_s$, xuống dưới gốc $r$ của một cây có cỡ $a \ge b$. Chiều cao mới nhiều nhất là số lớn hơn trong hai số $h_r$ và $h_s + 1$. Cây mới có $a + b \ge 2b \ge 2 \cdot 2^{h_s}$ phần tử, và cũng có ít nhất $2^{h_r}$ phần tử. Vậy nó có ít nhất $2^{h}$ phần tử với chiều cao mới $h$ của nó. Một cây có nhiều nhất $n$ phần tử, nên $2^h \le n$.
:::

::: lean prop:tree-union-size
:::

Khi có thêm nén đường đi, Tarjan đã chứng minh rằng $k$ phép toán trên $n$ phần tử mất thời gian tỉ lệ với $k \, \alpha(n)$, trong đó $\alpha$ tăng chậm tới mức $\alpha(n) \le 4$ với mọi $n$ vừa trong một máy tính [@tarjan1975]. Khi đó việc sắp xếp các cạnh tốn nhiều hơn phần còn lại, và thuật toán Kruskal chạy trong thời gian tỉ lệ với $m \log m$. Hàm `Kruskal` của `examples/D1/mst` sắp xếp các cạnh rồi làm như sau:

```go file=examples/D1/mst/mst.go region=kruskal
uf := NewUnionFind(n)
var tree []Edge
total := 0.0
for _, e := range sorted { // the edges by increasing weight
    if uf.Union(e.U, e.V) { // the ends lie in different trees: take e
        tree = append(tree, e)
        total += e.W
    }
}
```

## Thuật toán Prim

Thuật toán Prim cho một cây lớn dần từ một đỉnh xuất phát. Ở mỗi bước nó thêm cạnh nhẹ nhất rời khỏi cây.

::: algorithm alg:prim (Thuật toán Prim)
1. đặt $S = \{s\}$ và $F = \emptyset$
2. chừng nào $S \ne V$:
3. $\quad$ cho $e = uv$ là một cạnh của lát cắt của $S$ có trọng số nhỏ nhất, với $u \in S$
4. $\quad$ thêm $e$ vào $F$ và $v$ vào $S$
5. trả về $F$
:::

::: lean alg:prim
:::

Thuật toán Prim đúng theo cùng lập luận. Trước mỗi bước, $F$ là một cây có tập đỉnh $S$, nên không cạnh nào của $F$ nằm trong lát cắt của $S$, và @thm:cut-property áp dụng được cho cạnh được chọn. Trên đồ thị của @fig:kruskal-steps, xuất phát từ $s = a$, thuật toán lấy $ad$, $de$, $eg$, $ab$, $ac$ và $cf$, cùng một cây nhưng theo thứ tự khác. Một [đống]{.idx} (heap) giữ các cạnh rời khỏi cây và cho ra cạnh nhẹ nhất một cách nhanh chóng. Hàm `Prim` đưa mỗi cạnh vào đống khi đầu thứ nhất của nó gia nhập cây. Nó bỏ qua một cạnh lấy ra từ đống mà có cả hai đầu đã nằm trong cây:

```go file=examples/D1/mst/mst.go region=prim
in := make([]bool, n) // in[v]: v is a vertex of the tree
h := &edgeHeap{}
add := func(v int) {
    in[v] = true
    for _, e := range adj[v] {
        if !in[e.V] {
            heap.Push(h, e)
        }
    }
}
var tree []Edge
total := 0.0
add(0)
for h.Len() > 0 {
    e := heap.Pop(h).(Edge) // the lightest edge in the heap
    if in[e.V] {            // both ends are in the tree by now
        continue
    }
    tree = append(tree, e)
    total += e.W
    add(e.V)
}
```

Mỗi cạnh vào đống nhiều nhất một lần, và mỗi phép toán trên đống mất thời gian tỉ lệ với $\log m$, nên thuật toán Prim cũng chạy trong thời gian tỉ lệ với $m \log m$.

::: pitfall pit:tree-mst-paths (Cây khung nhỏ nhất không cho đường đi ngắn nhất)
Đường đi giữa hai thị trấn trong một cây khung nhỏ nhất có thể dài hơn nhiều so với đường ngắn nhất trong đồ thị. Trong $C_n$ với mọi trọng số bằng 1, một cây khung nhỏ nhất là một đường đi, và hai đỉnh kề nhau ở hai đầu của nó cách nhau $n - 1$ bước trong cây nhưng chỉ 1 bước trong đồ thị. Một cây khung nhỏ nhất làm cực tiểu tổng trọng số, không phải các khoảng cách.
:::

::: check chk:tree-mst
1. Trên đồ thị của @fig:kruskal-steps, những cạnh nào nằm trong mọi cây khung nhỏ nhất? Hãy dùng tính chất lát cắt với một tập $S$ gồm một đỉnh.
2. Chạy thuật toán Prim trên cùng đồ thị đó từ $g$. Thuật toán lấy các cạnh theo thứ tự nào?
3. Chứng minh rằng nếu mọi trọng số đều khác nhau thì cây khung nhỏ nhất là duy nhất.
:::
