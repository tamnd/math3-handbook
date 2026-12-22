---
title: Thuật toán
source: content/D3-graph-theory/04-hamiltonicity/06-ham-algorithms.md
source_hash: "6295a637"
translator: agent
reviewed_by: ""
---

Chưa biết một phép kiểm tra hiệu quả nào cho chu trình Hamilton. Bài toán này là NP-đầy đủ; nó là một trong 21 bài toán của Karp [@karp1972]. D12 Thuật toán và D14 Độ phức tạp tính toán giải thích điều này có nghĩa là gì. Vì vậy các điều kiện đủ của chương này không thể có một chiều đảo dễ kiểm tra, trừ khi P = NP. Mục này đưa ra một thuật toán chính xác nhanh hơn nhiều so với việc tìm kiếm qua mọi thứ tự, và một heuristic nhanh cho các đồ thị dày.

## Quy hoạch động trên các tập con

Một phép tìm kiếm qua mọi thứ tự của các đỉnh mất thời gian tỉ lệ với $n!$. Bellman, và trong cùng năm đó Held và Karp, đưa ra một phương pháp dựa trên các tập hợp [@bellman1962; @held1962]. Cố định một đỉnh $0$. Với một tập $S$ chứa $0$ và một đỉnh $v \in S$, gọi $R(S, v)$ là đúng khi có một đường đi từ $0$ tới $v$ có tập đỉnh đúng bằng $S$.

::: theorem thm:ham-held-karp (Bellman, Held và Karp) {lean="none: a statement about the running time of an algorithm"}
Giá trị $R(\{0\}, 0)$ là đúng, và với $\lvert S \rvert \ge 2$ và $v \in S - \{0\}$,
$$ R(S, v) = \bigvee_{w \in S - \{v\},\ wv \in E} R(S - \{v\}, w) . $$
Đồ thị $G$ với $n \ge 3$ là đồ thị Hamilton khi và chỉ khi $R(V, v)$ đúng với một láng giềng $v$ nào đó của $0$. Phép kiểm tra mất thời gian tỉ lệ với $2^n n^2$.
:::

::: proof
Một đường đi từ $0$ tới $v \ne 0$ với tập đỉnh $S$ gồm một đường đi từ $0$ tới một láng giềng $w$ của $v$ với tập đỉnh $S - \{v\}$, tiếp theo là cạnh $wv$. Điều này cho hệ thức truy hồi. Một chu trình Hamilton qua $0$ là một đường đi từ $0$ tới một láng giềng $v$ của $0$ qua mọi đỉnh, cùng với cạnh $v0$. Có $2^{n-1}$ tập $S$ và nhiều nhất $n$ cách chọn $v$, và mỗi giá trị mất nhiều nhất $n$ bước.
:::

Chương trình tính các giá trị theo chiều tiến. Với mỗi tập $S$ được biểu diễn bằng một mặt nạ bit, nó lưu tập các đầu mút $v$ có $R(S, v)$ đúng dưới dạng một mặt nạ bit thứ hai.

::: algorithm alg:ham-held-karp (Held-Karp)
1. đặt $R(\{0\}) = \{0\}$
2. với các tập $S$ chứa $0$, theo thứ tự tăng dần của các mặt nạ: với mỗi $v \in R(S)$ và mỗi láng giềng $w \notin S$ của $v$, thêm $w$ vào $R(S \cup \{w\})$
3. trả về đúng khi $R(V)$ chứa một láng giềng của $0$
:::

```go file=examples/D3/hamilton/hamilton.go region=heldkarp
reach := make([]uint32, 1<<n)
reach[1] = 1 // the path with the vertex 0 only
// the sets s that contain 0, in increasing order
for s := 1; s < 1<<n; s += 2 {
    for v := 0; v < n; v++ {
        if reach[s]>>v&1 == 0 {
            continue
        }
        for _, w := range g.Neighbors(v) {
            if s>>w&1 == 0 {
                reach[s|1<<w] |= 1 << w
            }
        }
    }
}
all := 1<<n - 1
end := -1
for _, v := range g.Neighbors(0) {
    if reach[all]>>v&1 == 1 {
        end = v // a Hamiltonian path from 0 to a neighbour of 0
    }
}
```

Thứ tự của các mặt nạ là đúng, vì $S \cup \{w\}$ là một số lớn hơn $S$. @fig:ham-held-karp cho thấy bảng cho một đồ thị nhỏ. Sau đó hàm `HeldKarp` đi ngược qua bảng để khôi phục một chu trình. Bài kiểm thử so sánh nó với một phép tìm kiếm quay lui trên các đồ thị ngẫu nhiên có nhiều nhất 11 đỉnh. Cùng hệ thức truy hồi đó với độ dài thay cho giá trị chân lý giải [bài toán người bán hàng]{.idx} trong thời gian tỉ lệ với $2^n n^2$. Với bài toán đó, chưa biết thuật toán nào có thời gian $c^n$ với một hằng số $c < 2$.

::: figure fig:ham-held-karp {fig=d3-ham-held-karp width=0.75}
Bảng $R$ cho chu trình 5 đỉnh $0 1 2 3 4$ với các dây cung $13$ và $24$. Mỗi hàng là một tập $S$ chứa $0$, và một chấm ở cột $v$ nghĩa là $R(S, v)$ đúng. Hàng cuối chứa các láng giềng $1$ và $4$ của $0$, nên đồ thị là đồ thị Hamilton.
:::

## Các phép quay của Pósa

Với các đồ thị dày lớn, một phép tìm kiếm ngẫu nhiên hóa hoạt động tốt. Cho $P = x_0 x_1 \dots x_k$ là một đường đi có đầu mút $v = x_k$. Nếu $v$ có một láng giềng $x_i$ với $i < k - 1$, thì
$$ x_0 \dots x_i \, x_k x_{k-1} \dots x_{i+1} $$
là một đường đi trên cùng các đỉnh với đầu mút mới $x_{i+1}$. Đây là một [phép quay]{.idx}, như trong chứng minh định lý Dirac ở D1 (@fig:dirac-rotation). Pósa dùng các phép quay để chỉ ra rằng các đồ thị ngẫu nhiên có khoảng $c\, n \log n$ cạnh hầu chắc chắn là đồ thị Hamilton [@posa1976].

::: algorithm alg:ham-posa (Heuristic của Pósa)
1. bắt đầu một đường đi tại một đỉnh ngẫu nhiên
2. lặp lại: gọi $v$ là đầu mút của đường đi. Nếu đường đi có đủ $n$ đỉnh và $v$ kề với đỉnh đầu, trả về chu trình
3. chọn một láng giềng ngẫu nhiên $w$ của $v$. Nếu $w$ nằm ngoài đường đi, kéo dài đường đi thêm $w$. Nếu $w$ nằm trên đường đi và không phải là đỉnh đứng trước $v$, quay tại $w$
4. dừng sau một số bước cố định
:::

```go file=examples/D3/hamilton/hamilton.go region=posa
path := []int{rng.IntN(n)}
pos := make([]int, n) // pos[v] is the place of v on the path, or -1
for v := range pos {
    pos[v] = -1
}
pos[path[0]] = 0
for ; steps > 0; steps-- {
    v := path[len(path)-1]
    if len(path) == n && g.HasEdge(v, path[0]) {
        return path // the path closes to a Hamiltonian cycle
    }
    nb := g.Neighbors(v)
    if len(nb) == 0 {
        return nil
    }
    w := nb[rng.IntN(len(nb))]
    switch {
    case pos[w] < 0: // extend the path by w
        pos[w] = len(path)
        path = append(path, w)
    case pos[w] < len(path)-2: // rotate: reverse the part after w
        slices.Reverse(path[pos[w]+1:])
        for i := pos[w] + 1; i < len(path); i++ {
            pos[path[i]] = i
        }
    }
}
return nil
```

Heuristic có thể thất bại, nên một kết quả nil không chứng minh điều gì. Khi nó trả về một chu trình, chu trình đó là đúng, và bài kiểm thử kiểm tra nó. Trên 200 đồ thị ngẫu nhiên với $n$ từ 20 tới 99 và xác suất cạnh $0.3$, bài kiểm thử đòi hỏi ít nhất 190 chu trình trong vòng $100 n^2$ bước. Trên đồ thị Petersen nó phải thất bại, theo @thm:ham-petersen.

Vì sao các phép quay có ích? Cố định đỉnh đầu $x_0$ của một đường đi dài nhất, và gọi $R$ là tập các đầu mút mà các phép quay có thể đạt tới. Bổ đề Pósa phát biểu rằng $\lvert N(R) \rvert \le 2 \lvert R \rvert - 1$ (@exr:ham-posa-lemma). Trong một đồ thị mà mọi tập nhỏ đều có nhiều láng giềng, $R$ phải lớn. Khi đó nhiều khả năng một trong rất nhiều cặp đầu mút là một cạnh, cạnh này khép đường đi thành một chu trình.

::: check chk:ham-algorithms
1. @thm:ham-held-karp dùng bao nhiêu giá trị $R(S, v)$ với $n = 20$? Hãy so sánh với $19!$.
2. Quay đường đi $1 2 3 4 5 6$ tại cạnh $6 3$. Đường đi mới là gì?
3. Vì sao heuristic bỏ qua trường hợp $w$ là đỉnh đứng trước $v$?
:::
