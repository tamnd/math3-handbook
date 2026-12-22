---
title: Đồ thị trong máy tính
source: content/D1-discrete-mathematics/09-graphs/07-adjacency.md
source_hash: "f739b1d6"
translator: agent
reviewed_by: ""
---

Các thuật toán của năm chương tiếp theo đọc một đồ thị, xem các đỉnh kề của một đỉnh, và hỏi hai đỉnh có kề nhau không. Mục này đưa ra hai cách lưu một đồ thị và so sánh chi phí của chúng. Sau đó mục này đưa ra kiểu đồ thị mà các chương trình của Chương 9 đến Chương 14 dùng chung.

## Danh sách và bảng

Ta đánh số các đỉnh là $0, 1, \dots, n - 1$, như một chương trình vẫn làm. Cách thứ nhất để lưu đồ thị là giữ, với mỗi đỉnh, danh sách các đỉnh kề của nó.

::: definition def:adjacency-list (Danh sách kề)
**Danh sách kề** của một đỉnh $v$ là một danh sách các đỉnh kề của $v$ theo một thứ tự nào đó. Một đồ thị được lưu bằng các danh sách kề khi mỗi đỉnh có một danh sách như thế.
:::

::: lean def:adjacency-list
:::

Mỗi cạnh $uv$ xuất hiện hai lần, một lần trong danh sách của $u$ và một lần trong danh sách của $v$. Theo @thm:handshake, các danh sách gộp lại có $\sum_v \deg v = 2m$ phần tử. Cách thứ hai là một bảng có $n$ hàng và $n$ cột, với số 1 ở hàng $u$, cột $v$ khi $uv$ là một cạnh và số 0 khi không phải. Ta gọi nó là [bảng kề]{.idx}. Bảng này đối xứng, vì $uv$ và $vu$ là cùng một cạnh, và đường chéo của nó toàn số 0, vì không có khuyên. Tổng của hàng $v$ là $\deg v$. @fig:adjacency vẽ cả hai cách cho đồ thị của @ex:graph-small.

::: figure fig:adjacency {fig=d1-adjacency width=1.0}
Trái: đồ thị có các đỉnh từ 1 đến 5 và các cạnh $12$, $13$, $23$, $34$, $45$. Giữa: các danh sách kề của nó. Phải: bảng kề của nó, với một ô tô màu cho mỗi số 1. Các tổng hàng $2, 2, 3, 2, 1$ là các bậc và cũng là độ dài của các danh sách.
:::

Hai cách này tốn lượng bộ nhớ và thời gian khác nhau. Bảng dưới đây đếm số bước cho một đồ thị có $n$ đỉnh và $m$ cạnh.

| Công việc | Danh sách kề | Bảng kề |
|---|---|---|
| bộ nhớ | $n + 2m$ | $n^2$ |
| $uv$ có là cạnh không? | tối đa $\deg u$ bước | 1 bước |
| liệt kê các đỉnh kề của $v$ | $\deg v$ bước | $n$ bước |
| duyệt mọi cạnh | $n + 2m$ bước | $n^2$ bước |

Các đồ thị ta gặp trong thực tế thường [thưa]{.idx}: $m$ nhỏ hơn $n^2$ rất nhiều. Bản đồ đường sá của một quốc gia có một triệu giao lộ có khoảng hai hoặc ba triệu con đường, vì mỗi giao lộ chỉ có ít đường gặp nhau. Các danh sách của nó chứa vài triệu phần tử, còn bảng của nó sẽ chứa $10^{12}$ ô. Các thuật toán của Chương 10 đến Chương 12 thăm mỗi đỉnh và mỗi cạnh một số lần cố định, nên với danh sách kề, chúng chạy trong thời gian tỉ lệ với $n + m$. Bảng kề tốt hơn cho một đồ thị [dày]{.idx}, với $m$ gần $\binom{n}{2}$, và cho một chương trình hỏi nhiều câu hỏi “$uv$ có là cạnh không?”.

## Kiểu đồ thị

Các chương trình của Chương 9 đến Chương 14 dùng chung một kiểu đồ thị, trong `examples/D1/graphs`. Nó lưu các danh sách kề và số cạnh. Hàm `AddEdge` từ chối một khuyên, một cạnh đã có, và một đỉnh không tồn tại, nên một `Graph` luôn là một đồ thị đơn.

```go file=examples/D1/graphs/graphs.go region=type
// Graph is a simple graph: no loops and no multiple edges.
type Graph struct {
    adj [][]int // adj[v] lists the neighbours of v
    m   int     // the number of edges
}

// New returns the graph with the vertices 0, ..., n-1 and no edges.
func New(n int) *Graph {
    return &Graph{adj: make([][]int, n)}
}

// AddEdge adds the edge {u, v}. It refuses a loop, an edge that is already
// there and a vertex that does not exist, so the graph stays simple.
func (g *Graph) AddEdge(u, v int) error {
    switch {
    case u < 0 || v < 0 || u >= len(g.adj) || v >= len(g.adj):
        return fmt.Errorf("edge %d %d: no such vertex", u, v)
    case u == v:
        return fmt.Errorf("edge %d %d: a loop", u, v)
    case g.HasEdge(u, v):
        return fmt.Errorf("edge %d %d: already there", u, v)
    }
    g.adj[u] = append(g.adj[u], v) // the edge goes in both lists
    g.adj[v] = append(g.adj[v], u)
    g.m++
    return nil
}

```

Phép kiểm tra một cạnh đã có hay chưa tốn tối đa $\deg u$ bước, đủ nhanh cho các đồ thị của cuốn sách này. Một đồ thị được đọc từ một tệp văn bản theo một định dạng đơn giản. Dòng đầu tiên cho $n$, và mỗi dòng sau đó cho một cạnh dưới dạng hai số. Một dòng bắt đầu bằng `#` là một chú thích. Đường đi $0, 1, 2$ là tệp có ba dòng `3`, `0 1` và `1 2`.

::: algorithm alg:graph-type (Đọc một đồ thị)
1. đọc dòng đầu tiên không rỗng và không phải chú thích; dòng đó cho $n$
2. tạo $n$ danh sách kề rỗng
3. với mỗi dòng sau đó không rỗng và không phải chú thích:
4. $\quad$ đọc hai số $u$ và $v$
5. $\quad$ nếu $u$ hoặc $v$ không thuộc $\{0, \dots, n - 1\}$, hoặc $u = v$, hoặc $uv$ đã là một cạnh, thì dừng và báo lỗi
6. $\quad$ thêm $v$ vào danh sách của $u$ và thêm $u$ vào danh sách của $v$
:::

::: lean alg:graph-type
:::

Hàm `Read` làm theo các bước này. Gói này cũng dựng các đồ thị của @sec:special-graphs, đồ thị bù, các đồ thị con cảm sinh và bảng kề, còn hàm `String` ghi một đồ thị ra theo định dạng văn bản.

::: pitfall pit:graph-zero-based (Số hiệu đỉnh bắt đầu từ 0)
Phần văn bản của cuốn sách này đặt tên các đỉnh là $1, \dots, n$, còn các chương trình đặt tên chúng là $0, \dots, n - 1$. Khi bạn gõ một đồ thị trong sách vào một tệp, hãy trừ 1 ở mỗi tên. Một tệp dùng tên $n$ sẽ gặp lỗi “no such vertex”.
:::

::: check chk:graph-adjacency
1. Hãy viết các danh sách kề và bảng kề của chu trình $C_4$ với các đỉnh $1, 2, 3, 4$ theo thứ tự đó.
2. Một đồ thị có 1000 đỉnh và 3000 cạnh. Các danh sách kề của nó gộp lại chứa bao nhiêu phần tử, và bảng kề của nó có bao nhiêu ô?
3. Làm thế nào để đọc ra số cạnh từ bảng kề?
:::

## Lũy thừa của bảng kề {#sec:graph-walks-link link=A1}

Mục này dùng ma trận từ A1. Bảng kề của một đồ thị chính là [[adjacency-matrix]] $A$ của nó, và [[matrix-product]] của $A$ với chính nó đếm được những điều trong đồ thị. Phần tử $(u, v)$ của $A^2$ là
$$ (A^2)_{uv} = \sum_{w} a_{uw} a_{wv} , $$
và số hạng ứng với $w$ bằng 1 khi $w$ kề với cả $u$ và $v$, bằng 0 trong trường hợp còn lại. Vậy $(A^2)_{uv}$ là số đỉnh kề chung của $u$ và $v$. Khi $u = v$, nó là số đỉnh kề của $v$, tức là $\deg v$.

Tổng quát hơn, một [hành trình]{.idx} độ dài $k$ là một danh sách các đỉnh $v_0, v_1, \dots, v_k$ trong đó hai đỉnh đứng liền nhau trong danh sách luôn kề nhau. A1 chứng minh rằng $(A^k)_{uv}$ là số hành trình độ dài $k$ từ $u$ đến $v$, và Chương 10 nghiên cứu hành trình mà không dùng ma trận. Một hành trình độ dài 3 từ $v$ trở về $v$ là một tam giác đi qua $v$, đi theo một trong hai chiều của nó. Vậy $(A^3)_{vv}$ bằng hai lần số tam giác tại $v$. Mỗi tam giác có ba đỉnh, nên tổng các phần tử trên đường chéo của $A^3$ bằng $6$ lần số tam giác. Với đồ thị của @fig:adjacency,
$$ A^2 = \begin{bmatrix} 2 & 1 & 1 & 1 & 0 \\ 1 & 2 & 1 & 1 & 0 \\ 1 & 1 & 3 & 0 & 1 \\ 1 & 1 & 0 & 2 & 0 \\ 0 & 0 & 1 & 0 & 1 \end{bmatrix} , $$
với các bậc trên đường chéo. Đường chéo của $A^3$ là $(2, 2, 2, 0, 0)$, có tổng bằng $6$, ứng với một tam giác $\{1, 2, 3\}$.
