---
title: "Mọi cặp đỉnh"
source: content/D12-algorithms/06-graph-algorithms/06-gra-all-pairs.md
source_hash: "fbf6b7e0"
translator: agent
reviewed_by: ""
---

Một bảng khoảng cách giữa mọi cặp thị trấn, hay mọi quan hệ tới được của một chương trình, đòi hỏi $\delta(u, v)$ cho cả $n^2$ cặp. Thuật toán Bellman-Ford chạy từ mỗi đỉnh mất $O(n^2(n + m))$ bước, tức là $O(n^4)$ với một đồ thị dày. Mục này đưa ra hai cách tốt hơn.

## Thuật toán Floyd-Warshall

Đánh số các đỉnh là $1, \dots, n$. Các đỉnh trong của một đường đi là các đỉnh của nó khác hai đầu mút. Cho $D^{(k)}(i, j)$ là trọng số nhỏ nhất của một đường đi từ $i$ tới $j$ có mọi đỉnh trong nằm trong $\{1, \dots, k\}$. Với $k = 0$ thì không có đỉnh trong nào, nên $D^{(0)}(i, j)$ bằng $0$ khi $i = j$, bằng $w(i, j)$ với một cung, và bằng $\infty$ trong các trường hợp còn lại. Một đường đi tốt nhất có các đỉnh trong thuộc $\{1, \dots, k\}$ hoặc tránh $k$, hoặc đi qua $k$ một lần và tách ở đó thành hai đường đi có các đỉnh trong thuộc $\{1, \dots, k - 1\}$. Vậy
$$
D^{(k)}(i, j) = \min\bigl(D^{(k-1)}(i, j), \; D^{(k-1)}(i, k) + D^{(k-1)}(k, j)\bigr),
$$
khi không có chu trình âm. Với $k = n$ thì mọi đỉnh đều được phép, và $D^{(n)}(i, j) = \delta(i, j)$. **Thuật toán Floyd-Warshall** tính các bảng $D^{(1)}, \dots, D^{(n)}$ trong một bảng duy nhất mà nó cập nhật tại chỗ.

::: algorithm alg:gra-floyd-warshall (Thuật toán Floyd-Warshall)
Đầu vào: một đồ thị có hướng trên các đỉnh $1, \dots, n$ có trọng số.

1. đặt $D(i, i) = 0$, $D(i, j) = w(i, j)$ với mỗi cung $(i, j)$, và $D(i, j) = \infty$ với các cặp còn lại
2. với $k = 1, \dots, n$:
3. $\quad$ với mỗi cặp $i, j$: nếu $D(i, k) + D(k, j) < D(i, j)$, đặt $D(i, j) = D(i, k) + D(k, j)$
4. nếu có $D(i, i) < 0$, báo một chu trình âm; ngược lại trả về $D$
:::

```go file=examples/D12/graphs/shortest.go region=floyd-warshall
func (g *Digraph) FloydWarshall() ([][]int, bool) {
    n := g.N()
    d := make([][]int, n)
    for i := range n {
        d[i] = make([]int, n)
        for j := range n {
            d[i][j] = Inf
        }
        d[i][i] = 0
        for _, a := range g.Out[i] {
            d[i][a.To] = min(d[i][a.To], a.W)
        }
    }
    for k := range n { // now allow k as an inner vertex
        for i := range n {
            for j := range n {
                if d[i][k] < Inf && d[k][j] < Inf && d[i][k]+d[k][j] < d[i][j] {
                    d[i][j] = d[i][k] + d[k][j]
                }
            }
        }
    }
    for i := range n {
        if d[i][i] < 0 {
            return d, false
        }
    }
    return d, true
}
```

::: theorem thm:gra-floyd-warshall (Thuật toán Floyd-Warshall là đúng) {lean="none: thư viện này chưa phát biểu thuật toán Floyd-Warshall"}
@alg:gra-floyd-warshall mất $O(n^3)$ bước. Nếu đồ thị không có chu trình âm, nó trả về $D(i, j) = \delta(i, j)$ với mọi cặp. Nếu đồ thị có một chu trình âm, thì lúc kết thúc có $D(i, i) < 0$ nào đó, và thuật toán báo chu trình đó.
:::

::: proof
Mỗi ô hữu hạn luôn là trọng số của một hành trình từ $i$ tới $j$. Điều này đúng lúc bắt đầu, và dòng 3 nối một hành trình từ $i$ tới $k$ với một hành trình từ $k$ tới $j$. Các ô chỉ giảm xuống.

Ta chứng minh bằng quy nạp theo $k$: sau vòng $k$, $D(x, y) \le w(Q)$ với mọi đường đi hay chu trình $Q$ từ $x$ tới $y$ có các đỉnh trong nằm trong $\{1, \dots, k\}$. Với $k = 0$, một $Q$ như vậy là một đỉnh đơn hay một cung đơn, và dòng 1 bao gồm nó. Cho $k \ge 1$. Nếu $k$ không phải là một đỉnh trong của $Q$, khẳng định đã đúng sau vòng $k - 1$, và các ô chỉ giảm xuống. Ngược lại, $Q$ đi qua $k$ một lần và tách ở đó thành một đường đi $Q_1$ từ $x$ tới $k$ và một đường đi $Q_2$ từ $k$ tới $y$, có các đỉnh trong thuộc $\{1, \dots, k - 1\}$. Khi vòng $k$ xử lý cặp $x, y$, ta có $D(x, k) \le w(Q_1)$ và $D(k, y) \le w(Q_2)$, nên sau dòng 3, $D(x, y) \le w(Q_1) + w(Q_2) = w(Q)$.

Giả sử không có chu trình âm. Nếu $\delta(i, j)$ hữu hạn, nó là trọng số của một đường đi, nên lúc kết thúc $D(i, j) \le \delta(i, j)$. Mỗi ô là trọng số của một hành trình, nên $D(i, j) \ge \delta(i, j)$, và chúng bằng nhau. Nếu $j$ không tới được từ $i$, thì $D(i, j)$ giữ nguyên bằng $\infty$. Mỗi $D(i, i)$ là trọng số của một hành trình đóng, trọng số này ít nhất là 0, nên không chu trình nào được báo. Bây giờ cho $C$ là một chu trình âm, cho $k$ là đỉnh lớn nhất của nó, và cho $i$ là một đỉnh khác của $C$. Đọc $C$ như một chu trình từ $i$ tới $i$ có các đỉnh trong thuộc $\{1, \dots, k\}$. Sau vòng $k$, $D(i, i) \le w(C) < 0$. Ba vòng lặp lồng nhau, mỗi vòng $n$ lần, cho $O(n^3)$ bước.
:::

@fig:gra-floyd-warshall cho thấy năm bảng của một đồ thị có bốn đỉnh và cung âm $13$ có trọng số $-2$. Ở vòng 3, đường đi $1, 3, 2$ có trọng số $1$ thay cho cung $12$ có trọng số 6, và ở vòng 4, đỉnh 2 tới được 1 và 3 qua 4.

::: figure fig:gra-floyd-warshall {fig=d12-gra-floyd-warshall width=0.95}
Đồ thị có các cung $12, 13, 23, 24, 32, 41$ với các trọng số $6, -2, 5, 2, 3, 0$, và các bảng $D^{(0)}, \dots, D^{(4)}$ của thuật toán Floyd-Warshall. Vòng $k$ có thể dùng đỉnh $k$ bên trong các đường đi. Các ô mà vòng $k$ làm giảm được tô bóng. Bảng $D^{(4)}$ chứa mọi $\delta(i, j)$, và đường chéo của nó bằng 0.
:::

Cùng các vòng lặp đó trả lời câu hỏi tới được. **Bao đóng bắc cầu của đồ thị** $G$ là đồ thị có hướng $G^*$ trên cùng các đỉnh, có cung $(i, j)$ mỗi khi $j$ tới được từ $i$, kể cả khi $i = j$. Thuật toán Warshall [@warshall1962] chạy các vòng lặp của @alg:gra-floyd-warshall với các giá trị lôgic đúng và sai. Nó bắt đầu với $T(i, j)$ đúng khi $i = j$ hoặc $(i, j)$ là một cung, và dòng 3 trở thành $T(i, j) = T(i, j) \lor (T(i, k) \land T(k, j))$. Nó mất $O(n^3)$ bước, hay $O(n^3 / \ell)$ khi mỗi hàng là một vectơ bit trong các từ $\ell$ bit. Phương thức `Closure` của gói Go làm việc này, và phép thử của nó so sánh nó với tìm kiếm theo chiều rộng.

## Phép đổi trọng số của Johnson

Với một đồ thị có ít cung, $n$ lần chạy thuật toán Dijkstra với một đống mất $O(n m \log n)$ bước, ít hơn $n^3$ nhiều khi $m$ gần $n$. Nhưng thuật toán Dijkstra cần các trọng số $w \ge 0$. **Phép đổi trọng số của Johnson** [@johnson1977] làm mọi trọng số trở thành không âm mà không thay đổi các đường đi ngắn nhất.

::: proposition prop:gra-johnson (Phép đổi trọng số)
Cho $h$ là một hàm bất kỳ từ các đỉnh vào các số thực, và đặt $w_h(u, v) = w(u, v) + h(u) - h(v)$. Khi đó mỗi hành trình $p$ từ $u$ tới $v$ có $w_h(p) = w(p) + h(u) - h(v)$. Vậy hai trọng số có cùng các đường đi ngắn nhất và cùng các chu trình âm. Bây giờ thêm một đỉnh mới $q$ có một cung trọng số 0 tới mỗi đỉnh, và cho $h(v) = \delta(q, v)$. Nếu $G$ không có chu trình âm, thì $w_h(u, v) \ge 0$ với mọi cung.
:::

::: proof
Trong tổng của $w_h$ dọc theo $p = (u = v_0, \dots, v_k = v)$, mỗi $h(v_i)$ bên trong xuất hiện một lần với dấu $+$ và một lần với dấu $-$. Chỉ còn lại $h(v_0) - h(v_k)$. Mọi hành trình từ $u$ tới $v$ thay đổi cùng một lượng, nên thứ tự theo trọng số của chúng không đổi, và một hành trình đóng giữ nguyên trọng số. Đỉnh mới không có cung nào đi vào, nên nó không nằm trên chu trình nào, và $h(v)$ hữu hạn: $q$ tới được mọi đỉnh. Một hành trình ngắn nhất tới $u$ tiếp theo bởi cung $(u, v)$ là một hành trình tới $v$, nên $\delta(q, v) \le \delta(q, u) + w(u, v)$. Đây chính là $w_h(u, v) \ge 0$.
:::

::: lean prop:gra-johnson
:::

::: algorithm alg:gra-johnson (Thuật toán Johnson)
Đầu vào: một đồ thị có hướng có trọng số.

1. thêm một đỉnh $q$ và các cung $(q, v)$ có trọng số 0, và chạy @alg:gra-bellman-ford từ $q$; nếu nó báo một chu trình âm, báo chu trình đó và dừng
2. đặt $h(v) = \delta(q, v)$ và $w_h(u, v) = w(u, v) + h(u) - h(v)$ với mỗi cung của $G$
3. với mỗi đỉnh $u$: chạy thuật toán Dijkstra từ $u$ với các trọng số $w_h$, và đặt $\delta(u, v) = D(v) - h(u) + h(v)$
:::

```go file=examples/D12/graphs/shortest.go region=johnson
func (g *Digraph) Johnson() ([][]int, bool) {
    n := g.N()
    q := New(n + 1) // g with a new vertex n and the arcs (n, v) of weight 0
    for u := range n {
        q.Out[u] = g.Out[u]
        q.AddArc(n, u, 0)
    }
    h, _, ok := q.BellmanFord(n)
    if !ok {
        return nil, false
    }
    r := New(n) // the same arcs with the weights w(u, v) + h(u) - h(v) >= 0
    for u := range n {
        for _, a := range g.Out[u] {
            r.AddArc(u, a.To, a.W+h[u]-h[a.To])
        }
    }
    d := make([][]int, n)
    for u := range n {
        d[u] = r.Dijkstra(u)
        for v := range n {
            if d[u][v] < Inf {
                d[u][v] += h[v] - h[u] // undo the reweighting
            }
        }
    }
    return d, true
}
```

Dòng 1 mất $O(n(n + m))$ bước và dòng 3 mất $n$ lần chạy, mỗi lần $O((n + m) \log n)$ bước với đống của @prop:dst-heap-ops. Tổng cộng, thuật toán Johnson mất $O(n(n + m) \log n)$ bước. Một đống Fibonacci [@fredman1987] đưa con số này xuống $O(n^2 \log n + nm)$. Phép thử của gói Go kiểm tra trên các đồ thị ngẫu nhiên, một số có chu trình âm, rằng Bellman-Ford từ mỗi đỉnh, Floyd-Warshall và Johnson cho cùng các bảng và cùng các kết luận.

::: check chk:gra-all-pairs
1. Trong @fig:gra-floyd-warshall, đường đi nào cho $\delta(2, 1) = 2$?
2. Tính $h$ và $w_h$ cho các cung $ab$ có trọng số $-1$, $bc$ có trọng số $-2$, $ac$ có trọng số 4.
3. Khi nào $n$ lần chạy Dijkstra nhanh hơn Floyd-Warshall?
:::
