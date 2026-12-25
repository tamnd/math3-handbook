---
title: "Nhắc lại đồ thị có hướng"
source: content/D3-graph-theory/09-directed-graphs/01-dig-basics.md
source_hash: "b8e2059d"
translator: agent
reviewed_by: ""
---

Chương 1 đã định nghĩa một đồ thị có hướng $D$ bằng các đỉnh và các cung của nó (@def:kcon-directed-graph). Một cung $uv$ đi từ đuôi $u$ tới đầu $v$ của nó, và $D$ có thể có cả hai cung $uv$ và $vu$. Bậc ra $\deg^{+}(v)$ đếm các cung rời khỏi $v$, và bậc vào $\deg^{-}(v)$ đếm các cung đi vào $v$. Mục này bổ sung hành trình và chu trình, và sắp thứ tự các đỉnh của một đồ thị có hướng không có chu trình có hướng.

## Hành trình, đường đi và chu trình

Một [hành trình có hướng]{.idx} từ $v_0$ tới $v_k$ là một dãy đỉnh $v_0, v_1, \dots, v_k$ trong đó mỗi $v_{i-1}v_i$ là một cung. Độ dài của nó là $k$, số cung. Nó là một đường đi có hướng khi các đỉnh của nó khác nhau. Nó là một [chu trình có hướng]{.idx} khi $k \ge 2$, $v_k = v_0$ và các đỉnh $v_0, \dots, v_{k-1}$ khác nhau. Vậy hai cung $uv$ và $vu$ tạo thành một chu trình có hướng độ dài 2. Ta nói $u$ [tới được]{.idx} $v$ khi $D$ có một đường đi có hướng từ $u$ tới $v$. Mỗi đỉnh tới được chính nó.

Một hành trình có hướng từ $u$ tới $v$ chứa một đường đi có hướng từ $u$ tới $v$: cắt bỏ phần nằm giữa hai lần đi qua cùng một đỉnh, và lặp lại. Tương tự, một hành trình có hướng khép kín có độ dài dương chứa một chu trình có hướng.

Bổ đề bắt tay của Chương 1 (@eq:kcon-directed-handshake) có một dạng cục bộ. Với một tập đỉnh $X$, cho $a^{+}(X)$ là số cung có đuôi trong $X$ và đầu ngoài $X$. Cho $a^{-}(X)$ là số cung có đầu trong $X$ và đuôi ngoài $X$.

::: proposition prop:dig-degree-sum (Tổng các bậc)
Cho $D$ là một đồ thị có hướng có $m$ cung. Khi đó $\sum_{v} \deg^{+}(v) = \sum_{v} \deg^{-}(v) = m$. Hơn nữa, với mọi tập đỉnh $X$,
$$ \sum_{v \in X} \bigl(\deg^{+}(v) - \deg^{-}(v)\bigr) = a^{+}(X) - a^{-}(X) . $$ {#eq:dig-degree-sum}
:::

::: proof
Mỗi cung thêm 1 vào bậc ra của đuôi và 1 vào bậc vào của đầu của nó, nên cả hai tổng đều bằng $m$. Trong @eq:dig-degree-sum, một cung có cả hai đầu mút trong $X$ thêm $1 - 1 = 0$ vào vế trái. Một cung rời khỏi $X$ thêm 1, một cung đi vào $X$ thêm $-1$, và một cung không có đầu mút nào trong $X$ không thêm gì.
:::

::: lean prop:dig-degree-sum
:::

## Đồ thị có hướng không chu trình

::: definition def:dig-topological-order (Đồ thị có hướng không chu trình và thứ tự tôpô)
Một **đồ thị có hướng không chu trình** là một đồ thị có hướng không có chu trình có hướng. Một **thứ tự tôpô** của một đồ thị có hướng $D$ là một thứ tự $v_1, v_2, \dots, v_n$ của các đỉnh sao cho mọi cung đều đi về phía trước: với mỗi cung $v_i v_j$ ta có $i < j$.
:::

::: lean def:dig-topological-order
:::

Một [nguồn]{.idx} là một đỉnh có bậc vào 0, và một [đích]{.idx} là một đỉnh có bậc ra 0. Trong một thứ tự tôpô, đỉnh đầu tiên là một nguồn và đỉnh cuối cùng là một đích.

::: theorem thm:dig-topological-order (Thứ tự tôpô) {lean="none: thư viện này chỉ có việc đồ thị có thứ tự tôpô là không có chu trình, chưa có chiều ngược lại"}
Một đồ thị có hướng có một thứ tự tôpô khi và chỉ khi nó không có chu trình có hướng.
:::

::: proof
Cho $v_1, \dots, v_n$ là một thứ tự tôpô. Dọc theo một chu trình có hướng, chỉ số của đỉnh tăng sau mỗi cung, nên nó không thể quay về điểm xuất phát. Vậy $D$ không có chu trình có hướng.

Ngược lại, cho $D$ không có chu trình có hướng và có $n \ge 1$ đỉnh. Trước hết, $D$ có một nguồn. Lấy một đường đi có hướng dài nhất $P$, với đỉnh đầu tiên $u$. Một cung $wu$ với $w$ nằm trên $P$ khép một chu trình có hướng, và một cung $wu$ với $w$ nằm ngoài $P$ cho một đường đi dài hơn. Vậy không cung nào đi vào $u$. Bây giờ dùng quy nạp theo $n$. Đặt nguồn $u$ lên đầu. Đồ thị $D - u$ không có chu trình có hướng, nên theo quy nạp nó có một thứ tự tôpô, và ta đặt thứ tự đó sau $u$. Mọi cung tại $u$ đều rời khỏi $u$, nên chúng đi về phía trước.
:::

Chứng minh này là một thuật toán. Nó bỏ một nguồn lặp đi lặp lại, và nó thất bại đúng khi đồ thị có một chu trình có hướng. A. B. Kahn đưa ra nó năm 1962 cho mạng lưới công việc của các dự án lớn [@kahn1962].

::: algorithm alg:dig-topological (Thứ tự tôpô bằng các nguồn)
Đầu vào: một đồ thị có hướng $D$.

1. tính $\deg^{-}(v)$ với mọi đỉnh $v$, và cho $R$ là tập các nguồn
2. khi $R$ còn khác rỗng: lấy một đỉnh $v$ ra khỏi $R$ và đặt $v$ tiếp theo trong thứ tự. Với mỗi cung $vw$, giảm $\deg^{-}(w)$ đi 1 và thêm $w$ vào $R$ nếu nó trở thành 0
3. nếu thứ tự có đủ $n$ đỉnh, trả về nó; ngược lại $D$ có một chu trình có hướng
:::

Mỗi cung được xét một lần, nên thuật toán chạy trong thời gian tỉ lệ với $n + m$. Trong `examples/D3/digraph`, hàm `Topological` giữ $R$ dưới dạng một ngăn xếp:

```go file=examples/D3/digraph/digraph.go region=topological
indeg := make([]int, n)
for _, heads := range out {
    for _, w := range heads {
        indeg[w]++
    }
}
var ready []int // the vertices that no arc enters from the vertices not yet in the order
for v := range n {
    if indeg[v] == 0 {
        ready = append(ready, v)
    }
}
for len(ready) > 0 {
    v := ready[len(ready)-1]
    ready = ready[:len(ready)-1]
    order = append(order, v)
    for _, w := range out[v] { // remove v and its arcs
        indeg[w]--
        if indeg[w] == 0 {
            ready = append(ready, w)
        }
    }
}
```

Đồ thị có hướng không chu trình mô tả các quan hệ phụ thuộc. Trong một khóa học, các đỉnh là các chủ đề, và một cung $uv$ nói rằng chủ đề $v$ dùng chủ đề $u$. Một thứ tự tôpô là một thứ tự để dạy chúng. Một thư viện các chứng minh hình thức, như trong F4, có cùng cấu trúc: mỗi bổ đề trỏ tới các kết quả dùng nó, và một bộ kiểm tra chứng minh đọc các bổ đề theo một thứ tự tôpô. @fig:dig-topological vẽ một đồ thị có hướng không chu trình theo từng tầng. Tầng của một đỉnh là số đỉnh của một đường đi có hướng dài nhất kết thúc tại nó, nên mọi cung đều đi tới một tầng cao hơn.

::: figure fig:dig-topological {fig=d3-dig-topological width=0.75}
Một đồ thị có hướng không chu trình trên tám đỉnh, được vẽ thành bốn tầng từ trái sang phải. Mọi cung đều đi tới một tầng sau, nên mọi thứ tự liệt kê lần lượt các tầng đều là một thứ tự tôpô. Các số bên dưới các đỉnh cho một thứ tự như vậy.
:::

Nói chung một đồ thị có hướng không chu trình có nhiều thứ tự tôpô. Nó có đúng một thứ tự khi và chỉ khi nó có một đường đi có hướng đi qua mọi đỉnh (@exr:dig-topological-count).

::: check chk:dig-basics
1. Các đỉnh là $1, \dots, 4$ và các cung là $12$, $13$, $24$ và $34$. Liệt kê mọi thứ tự tôpô.
2. Dùng @eq:dig-degree-sum để chứng minh rằng trong một đồ thị có hướng mà mọi đỉnh có $\deg^{+}(v) = \deg^{-}(v)$, số cung rời khỏi mỗi tập $X$ bằng số cung đi vào nó.
3. Vì sao một đồ thị có hướng không chu trình có ít nhất một đỉnh thì có một đích?
:::
