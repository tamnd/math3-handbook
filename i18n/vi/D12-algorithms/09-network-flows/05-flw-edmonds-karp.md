---
title: "Thuật toán Edmonds-Karp"
source: content/D12-algorithms/09-network-flows/05-flw-edmonds-karp.md
source_hash: "d49d393b"
translator: agent
reviewed_by: ""
---

Cận của @prop:flw-ford-fulkerson-integer tăng theo giá trị của luồng, và một cách chọn đường đi kém có thể đạt tới cận đó. Trong @fig:flw-slow, luồng cực đại $2C$ cần hai lần tăng luồng, dọc theo $s, a, t$ và $s, b, t$. Các đường đi $s, a, b, t$ và $s, b, a, t$ lần lượt có khả năng thông qua thặng dư 1, vì đường thứ hai hủy đơn vị trên $ab$. Lấy chúng xen kẽ nhau cần $2C$ lần tăng luồng.

::: figure fig:flw-slow {fig=d12-flw-slow width=0.95}
Một mạng mà ở đó một cách chọn đường đi kém thì chậm. Các cung $sa$, $sb$, $at$ và $bt$ có khả năng thông qua $C$, và $ab$ có khả năng thông qua 1. Trái: đường đi $s, a, b, t$. Phải: đường đi $s, b, a, t$, chạy ngược lại dọc theo $ab$. Mỗi đường đi cộng 1 vào giá trị, nên lấy chúng xen kẽ nhau cần $2C$ lần tăng luồng.
:::

Với $C = 10^9$, viết bằng 30 bit, phương pháp thực hiện hai tỷ lần tăng luồng. Vậy thời gian chạy của phương pháp Ford-Fulkerson không bị chặn bởi một đa thức theo kích thước của đầu vào. J. Edmonds và R. M. Karp đề xuất hai quy tắc sửa điều này [@edmonds1972]. Quy tắc thứ nhất lấy một đường đi có khả năng thông qua thặng dư lớn nhất, và @exr:flw-edmonds-karp-paper xét quy tắc này. Quy tắc thứ hai là chủ đề của mục này.

## Đường tăng ngắn nhất

**Thuật toán Edmonds-Karp** là phương pháp Ford-Fulkerson trong đó mỗi đường tăng có ít cung nhất. Tìm kiếm theo chiều rộng tìm được một đường đi như vậy (@alg:bfs, @thm:bfs-distance).

::: algorithm alg:flw-edmonds-karp (Thuật toán Edmonds-Karp)
Đầu vào: một mạng luồng $N$ với đỉnh phát $s$ và đỉnh thu $t$.

1. đặt $f(u, v) = 0$ với mọi cặp
2. lặp:
3. $\quad$ chạy tìm kiếm theo chiều rộng từ $s$ trong $N_f$, và với mỗi đỉnh tới được, ghi lại cung đã tới nó
4. $\quad$ nếu không tới được $t$, trả về $f$
5. $\quad$ đi theo các cung đã ghi ngược từ $t$ về $s$; việc này cho một đường đi ngắn nhất $P$ từ $s$ tới $t$
6. $\quad$ tăng luồng $f$ dọc theo $P$ một lượng bằng khả năng thông qua thặng dư $\delta$ của nó
:::

Hàm Go `ShortestAugment` thực hiện một lượt của vòng lặp. Phép tìm kiếm dừng ngay khi nó tới `t`. Mảng `parent` chứa cung đầu tiên đã tới mỗi đỉnh, và hai lần đi ngược từ `t` tìm $\delta$ và đẩy nó.

```go file=examples/D12/flow/edmondskarp.go region=edmonds-karp
parent := make([]int, g.N()) // the arc by which the search first reached each vertex
for i := range parent {
    parent[i] = -1
}
reached := make([]bool, g.N())
reached[s] = true
queue := []int{s}
for len(queue) > 0 && !reached[t] { // breadth-first search in the residual network
    u := queue[0]
    queue = queue[1:]
    for _, i := range g.Out[u] {
        if a := g.Arcs[i]; a.Cap > a.Flow && !reached[a.To] {
            reached[a.To] = true
            parent[a.To] = i
            queue = append(queue, a.To)
        }
    }
}
if !reached[t] {
    return 0
}
d := math.MaxInt // the residual capacity of the path
for v := t; v != s; v = g.Arcs[parent[v]].From {
    d = min(d, g.residual(parent[v]))
}
for v := t; v != s; v = g.Arcs[parent[v]].From {
    g.push(parent[v], d)
}
return d
```

Trên mạng của @fig:flw-slow, thuật toán lấy các đường đi $s, a, t$ và $s, b, t$, mỗi đường hai cung, và dừng sau hai lần tăng luồng. Phép thử `TestSlowNetwork` kiểm tra điều này với $C = 1000$.

## Các khoảng cách không bao giờ giảm

Cho $d_f(v)$ là khoảng cách từ $s$ tới $v$ trong $N_f$, số cung ít nhất của một đường đi, với $d_f(v) = \infty$ nếu $s$ không tới được $v$. Phép phân tích dựa trên một bổ đề.

::: lemma lem:flw-distances (Các khoảng cách không bao giờ giảm) {lean="none: phát biểu dùng các đường tăng ngắn nhất của thuật toán Edmonds-Karp, mà thư viện này chưa phát biểu"}
Cho $f'$ là luồng sau một lần tăng luồng của @alg:flw-edmonds-karp, từ luồng $f$. Khi đó $d_{f'}(v) \ge d_f(v)$ với mỗi đỉnh $v$.
:::

::: proof
Giả sử điều ngược lại. Trong số các đỉnh $v$ có $d_{f'}(v) < d_f(v)$, chọn một đỉnh có $d_{f'}(v)$ nhỏ nhất. Khi đó $v \ne s$, vì $d_{f'}(s) = d_f(s) = 0$. Cho $u$ là đỉnh đứng trước $v$ trên một đường đi ngắn nhất từ $s$ tới $v$ trong $N_{f'}$. Khi đó $d_{f'}(u) = d_{f'}(v) - 1$, và theo cách chọn $v$, $d_{f'}(u) \ge d_f(u)$. Có hai trường hợp.

Nếu $(u, v)$ là một cung của $N_f$, thì $d_f(v) \le d_f(u) + 1 \le d_{f'}(u) + 1 = d_{f'}(v)$. Điều này mâu thuẫn với cách chọn $v$.

Nếu $(u, v)$ không phải là một cung của $N_f$, thì $c_f(u, v) = 0 < c_{f'}(u, v)$. Theo @prop:flw-augment, khả năng thông qua thặng dư của $(u, v)$ chỉ tăng khi $(v, u)$ nằm trên đường tăng. Đường đi đó là một đường đi ngắn nhất trong $N_f$, nên $d_f(u) = d_f(v) + 1$. Khi đó $d_f(v) = d_f(u) - 1 \le d_{f'}(u) - 1 = d_{f'}(v) - 2$. Điều này lại mâu thuẫn với cách chọn $v$.
:::

@fig:flw-distances theo dõi các khoảng cách trên một mạng có tám đỉnh và mười lăm cung. Năm đường tăng có 1, 2, 2, 3 và 6 cung. Khoảng cách của mỗi đỉnh giữ nguyên hoặc tăng, và sau lần tăng luồng cuối cùng, mọi cung ra khỏi $s$ đều đầy, nên $s$ không tới được đỉnh nào khác.

::: figure fig:flw-distances {fig=d12-flw-distances width=0.95}
Khoảng cách từ $s$ của mỗi đỉnh trong mạng thặng dư, trước mỗi lần tăng luồng của @alg:flw-edmonds-karp và sau lần cuối cùng, trên một mạng có tám đỉnh và mười lăm cung. Khoảng cách của $t$, có màu nhấn, là $1, 2, 2, 3, 6$, và sau đó $t$ không còn tới được. Không đường nào đi xuống. Giá trị của luồng cuối cùng là 8.
:::

## Số lần tăng luồng

Một cung $(u, v)$ của một đường đi $P$ là tới hạn nếu khả năng thông qua thặng dư của nó bằng $\delta$, khả năng thông qua thặng dư của $P$. Mỗi đường tăng có ít nhất một cung tới hạn, và sau lần tăng luồng, các cung tới hạn của nó có khả năng thông qua thặng dư 0, theo @prop:flw-augment. Vậy chúng rời khỏi mạng thặng dư.

::: theorem thm:flw-edmonds-karp (Edmonds và Karp) {lean="none: chứng minh cần các khoảng cách trong mạng thặng dư, mà thư viện này chưa phát biểu"}
Với mọi khả năng thông qua thực, @alg:flw-edmonds-karp dừng sau nhiều nhất $nm$ lần tăng luồng và trả về một luồng cực đại. Nếu mỗi đỉnh nằm trên một cung, nó chạy trong $O(nm^2)$ bước.
:::

::: proof
Mỗi đường tăng dùng các cặp $(u, v)$ sao cho $(u, v)$ hoặc $(v, u)$ là một cung của $N$, và có nhiều nhất $2m$ cặp như vậy. Ta chứng minh rằng mỗi cặp là tới hạn nhiều nhất $n/2$ lần.

Cho $(u, v)$ là tới hạn trong lần tăng luồng từ $f$. Đường đi là một đường đi ngắn nhất, nên $d_f(v) = d_f(u) + 1$. Sau lần tăng luồng này, $(u, v)$ không nằm trong mạng thặng dư. Nó chỉ quay lại khi một lần tăng luồng từ một luồng $g$ về sau dùng $(v, u)$, và khi đó $d_g(u) = d_g(v) + 1$. Theo @lem:flw-distances, $d_g(v) \ge d_f(v)$, nên
$$d_g(u) = d_g(v) + 1 \ge d_f(v) + 1 = d_f(u) + 2.$$
Vậy giữa hai lần $(u, v)$ là tới hạn, khoảng cách của $u$ tăng ít nhất 2. Khi $(u, v)$ là tới hạn, $u$ nằm trên một đường đi từ $s$ tới $t$ và $u \ne t$, nên $0 \le d(u) \le n - 2$. Do đó $(u, v)$ là tới hạn nhiều nhất $(n - 2)/2 + 1 = n/2$ lần.

Mỗi lần tăng luồng có một cặp tới hạn, nên có nhiều nhất $2m \cdot n/2 = nm$ lần tăng luồng. Khi đó vòng lặp dừng, và $N_f$ không có đường đi nào từ $s$ tới $t$. Theo @thm:flw-max-flow-min-cut, luồng là cực đại. Mỗi lượt của vòng lặp là một phép tìm kiếm và một lần đi dọc theo một đường đi, trong $O(n + m) = O(m)$ bước. Tổng cộng là $O(nm^2)$.
:::

Cận cũng đúng với các khả năng thông qua vô tỉ, vì chứng minh không bao giờ dùng số nguyên. Các phép thử kiểm tra cận $nm$ trên 500 mạng ngẫu nhiên, và `TestDistancesGrow` kiểm tra @lem:flw-distances. Trong thực tế, các số đếm nhỏ hơn cận rất nhiều (@exr:flw-random-compute).

## Các thuật toán nhanh hơn

Năm 1970, Y. Dinitz tìm ra một cách dùng các khoảng cách tốt hơn [@dinitz2006]. Cố định các khoảng cách $d$ của mạng thặng dư, và chỉ giữ các cung $(u, v)$ của $N_f$ có $d(v) = d(u) + 1$. Các cung này tạo thành đồ thị phân tầng. Mỗi đường đi ngắn nhất từ $s$ tới $t$ trong $N_f$ là một đường đi của đồ thị phân tầng. Một luồng chặn là một luồng trong đồ thị phân tầng làm đầy ít nhất một cung của mỗi đường đi từ $s$ tới $t$ trong đó.

::: algorithm alg:flw-dinitz (Thuật toán Dinitz)
Đầu vào: một mạng luồng $N$ với đỉnh phát $s$ và đỉnh thu $t$.

1. đặt $f(u, v) = 0$ với mọi cặp
2. chừng nào $N_f$ có một đường đi từ $s$ tới $t$:
3. $\quad$ tính các khoảng cách $d$ từ $s$ trong $N_f$ bằng tìm kiếm theo chiều rộng
4. $\quad$ chừng nào đồ thị phân tầng có một đường đi từ $s$ tới $t$ không có cung nào đầy:
5. $\quad\quad$ tăng luồng $f$ dọc theo một đường đi như vậy một lượng bằng khả năng thông qua thặng dư của nó
6. trả về $f$
:::

Một lượt của vòng lặp ngoài là một pha. Vòng lặp trong dựng một luồng chặn, mỗi lần một đường đi. Phép tìm kiếm của nó không bao giờ quay lại một cung mà nó đã thấy là vô dụng. Trong Go, `next[u]` là cung đầu tiên trong danh sách của `u` còn có thể dẫn tới `t`. Khi một phép tìm kiếm từ `u` dọc theo một cung thất bại, cung đó vô dụng trong phần còn lại của pha, và `next[u]` vượt qua nó.

```go file=examples/D12/flow/dinitz.go region=dinitz
if u == t {
    return limit
}
for ; next[u] < len(g.Out[u]); next[u]++ {
    i := g.Out[u][next[u]]
    a := g.Arcs[i]
    if r := a.Cap - a.Flow; r > 0 && level[a.To] == level[u]+1 { // an arc of the level graph
        if d := g.blocking(a.To, t, min(limit, r), level, next); d > 0 {
            g.push(i, d)
            return d
        }
    }
}
return 0 // no path from u: later searches skip u
```

Mỗi đường đi của một pha làm đầy một cung của đồ thị phân tầng. Một cung như vậy không bao giờ quay lại trong pha, vì không đường đi nào dùng một cung từ một tầng xuống tầng bên dưới. Vậy một pha tìm được nhiều nhất $2m$ đường đi. Mỗi đường đi mất $O(n)$ bước cộng các bước di chuyển các con trỏ `next`, tổng cộng là $O(m)$ cho mỗi pha. Vậy một pha mất $O(nm)$ bước. Sau một pha, mỗi đường đi từ $s$ tới $t$ trong $N_f$ dài hơn trước, nên $d_f(t)$ tăng và có nhiều nhất $n - 1$ pha (@exr:flw-dinitz-paper). Điều này cho tổng cộng $O(n^2 m)$ bước.

Các phương pháp khác hoàn toàn không dùng đường đi. Phương pháp đẩy và gán nhãn lại (push-relabel) của A. V. Goldberg và R. E. Tarjan giữ một tiền luồng, trong đó một đỉnh có thể nhận nhiều hơn lượng nó gửi đi [@goldberg1988]. Nó đẩy lượng dư dọc theo các cung về phía các đỉnh có nhãn thấp hơn, và nâng nhãn của một đỉnh không đẩy được. Dạng đơn giản nhất của nó mất $O(n^2 m)$ bước, và với các cấu trúc dữ liệu tốt là $O(nm \log(n^2/m))$. Năm 2022, L. Chen, R. Kyng, Y. P. Liu, R. Peng, M. Probst Gutenberg và S. Sachdeva tìm ra một thuật toán cho các khả năng thông qua nguyên có kích thước đa thức chạy trong thời gian $m^{1 + o(1)}$ [@chen2022]. Nó dùng các phương pháp từ tối ưu liên tục, và nó cũng tìm được các luồng có chi phí nhỏ nhất.

::: check chk:flw-edmonds-karp
1. Trong @fig:flw-opening, bắt đầu từ luồng không. Đường đi đầu tiên của @alg:flw-edmonds-karp có bao nhiêu cung, và có những đường đi nào với độ dài này?
2. Trong @fig:flw-slow với $C = 5$, thuật toán Dinitz thực hiện bao nhiêu lần tăng luồng, và trong bao nhiêu pha?
3. Chứng minh rằng nhiều nhất $2m$ lần tăng luồng liên tiếp của @alg:flw-edmonds-karp giữ nguyên khoảng cách của $t$.
:::
