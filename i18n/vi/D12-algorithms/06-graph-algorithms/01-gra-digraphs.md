---
title: "Đồ thị có hướng và cách lưu trữ"
source: content/D12-algorithms/06-graph-algorithms/01-gra-digraphs.md
source_hash: "65c0dc81"
translator: agent
reviewed_by: ""
---

Một con phố một chiều, một liên kết từ một trang web tới một trang khác, và quy tắc một công việc phải chờ một công việc khác đều có một hướng. Một đồ thị có các cạnh mang hướng là một đồ thị có hướng. D3 trình bày đồ thị có hướng một cách sâu sắc. Chương này chỉ cần các từ của định nghĩa tiếp theo.

::: definition def:gra-digraph (Đồ thị có hướng)
Một đồ thị có hướng $G = (V, E)$ là một tập hữu hạn $V$ các đỉnh và một tập $E$ các cặp có thứ tự $(u, v)$ gồm hai đỉnh khác nhau, gọi là các cung. Cung $(u, v)$ rời đuôi $u$ của nó và đi vào đầu $v$ của nó. Khi đó $v$ là một láng giềng ra của $u$, và $u$ là một láng giềng vào của $v$. Bậc ra $d^+(u)$ là số cung rời $u$, và bậc vào $d^-(v)$ là số cung đi vào $v$.

Một hành trình có hướng từ $u$ tới $v$ là một dãy đỉnh $u = v_0, v_1, \dots, v_k = v$ trong đó mỗi $(v_{i-1}, v_i)$ là một cung. Độ dài của nó là $k$, và $k = 0$ được cho phép. Nó là một đường đi có hướng nếu các đỉnh của nó khác nhau, và là một chu trình có hướng nếu $k \ge 2$, $v_k = v_0$ và các đỉnh $v_0, \dots, v_{k-1}$ khác nhau. Đỉnh $v$ tới được từ $u$ nếu có một hành trình có hướng từ $u$ tới $v$.
:::

::: lean def:gra-digraph
:::

Ta viết $n = |V|$ và $m = |E|$, và trong chương này “đường đi” và “chu trình” luôn có nghĩa là đường đi và chu trình có hướng. Mỗi cung rời một đỉnh và đi vào một đỉnh, nên $\sum_u d^+(u) = \sum_v d^-(v) = m$. Hai cung $(u, v)$ và $(v, u)$ là khác nhau, và cả hai có thể cùng có mặt, nên $m \le n(n - 1)$. Một hành trình từ $u$ tới $v$ chứa một đường đi từ $u$ tới $v$: như trong @prop:walk-contains-path, cắt bỏ phần giữa hai lần đi qua cùng một đỉnh cho tới khi không đỉnh nào lặp lại.

## Danh sách cung và bảng

Một chương trình lưu một đồ thị có hướng theo một trong hai cách. Các đỉnh là $0, \dots, n - 1$. Các [[adjacency-list|danh sách kề]] giữ, với mỗi đỉnh $u$, một danh sách $\mathrm{Out}(u)$ các cung rời $u$. Chúng chiếm $O(n + m)$ từ, và một chương trình đi qua các láng giềng ra của $u$ trong $O(1 + d^+(u))$ bước. Bảng $n$ nhân $n$ có phần tử 1 tại hàng $u$ và cột $v$ khi $(u, v)$ là một cung, và 0 trong trường hợp ngược lại. Nó chiếm $n^2$ phần tử, và nó trả lời câu hỏi “$(u, v)$ có phải là một cung không?” trong $O(1)$ bước. Một lần quét các láng giềng ra của $u$ đọc toàn bộ hàng, trong $n$ bước.

Phần lớn các đồ thị trong thực tế có ít cung hơn $n^2$ rất nhiều, nên các thuật toán của chương này dùng các danh sách. Chúng đi qua mỗi danh sách một lần, và thời gian chạy của chúng chứa số hạng $n + m$. Bảng là dạng tự nhiên cho các phương pháp mọi cặp của @sec:gra-all-pairs, vốn dù sao cũng điền một bảng $n^2$ phần tử.

Đồ thị ngược $G^R$ có cùng các đỉnh và có cung $(v, u)$ với mỗi cung $(u, v)$ của $G$. Một lượt đi qua các danh sách của $G$ dựng các danh sách của $G^R$ trong $O(n + m)$ bước. Một đỉnh $v$ tới được $u$ trong $G^R$ đúng khi $u$ tới được $v$ trong $G$, vì một hành trình đảo ngược là một hành trình của đồ thị ngược.

Kiểu Go của chương này giữ các danh sách cung có trọng số. Các trọng số được dùng từ @sec:gra-bellman-ford trở đi, và các lần tìm kiếm bỏ qua chúng.

```go file=examples/D12/graphs/digraph.go region=digraph-type
// Arc is an arc to the vertex To with the weight W.
type Arc struct {
    To int
    W  int
}

// Digraph is a directed graph on the vertices 0, ..., n-1. Out[u] lists the arcs
// that leave u, in the order in which they were added. The algorithms of the
// package do not need loops or parallel arcs, but the type allows them.
type Digraph struct {
    Out [][]Arc
}
```

Các phương thức `N`, `M`, `Reverse` và `InDegrees` cho $n$, $m$, đồ thị ngược và danh sách các bậc vào, mỗi phương thức trong $O(n + m)$ bước.

## Tìm kiếm theo chiều rộng và tính tới được

Tìm kiếm theo chiều rộng (@alg:bfs) không cần thay đổi gì cho một đồ thị có hướng. Dòng 4 đọc là “mỗi láng giềng ra $v$ của $u$” thay vì “mỗi láng giềng”. Chứng minh của @thm:bfs-distance chỉ dùng việc phép tìm kiếm di chuyển dọc theo các cạnh từ $u$ tới $v$, nên nó đúng từng chữ với các cung. Khi phép tìm kiếm từ $s$ dừng, nó đã tìm ra đúng các đỉnh mà $s$ tới được, và $\mathrm{dist}(v)$ là độ dài nhỏ nhất của một đường đi từ $s$ tới $v$. Mỗi đỉnh vào hàng đợi nhiều nhất một lần và mỗi danh sách được đọc nhiều nhất một lần, nên phép tìm kiếm mất $O(n + m)$ bước.

Vậy một lần tìm kiếm trả lời câu hỏi “$s$ tới được những đỉnh nào?” trong thời gian tuyến tính. Câu hỏi “những đỉnh nào tới được $t$?” là một lần tìm kiếm từ $t$ trong đồ thị ngược. Để biết tính tới được của mọi cặp, $n$ lần tìm kiếm mất $O(n(n + m))$ bước. @sec:gra-all-pairs cho một phương pháp với $O(n^3)$ bước, ngắn để viết.

Tính tới được trong một đồ thị có hướng không đối xứng. Trong đồ thị chỉ có một cung $(u, v)$, đỉnh $u$ tới được $v$ nhưng $v$ không tới được $u$. Vậy tính tới được không chia các đỉnh thành các lớp như các thành phần liên thông của D1 (@def:connected-component). @sec:gra-strong tìm các lớp của quan hệ đối xứng “mỗi đỉnh tới được đỉnh kia”.

::: check chk:gra-digraphs
1. Một đồ thị có hướng có các đỉnh $1, 2, 3, 4$ và các cung $(1, 2), (2, 3), (3, 1), (3, 4)$. Cho các bậc vào và bậc ra, và các đỉnh mà 4 tới được.
2. Viết các danh sách của đồ thị ngược.
3. Những đỉnh nào tới được 4? Dùng một lần tìm kiếm.
:::
