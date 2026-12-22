---
title: "Nhân và nửa nhân"
source: content/D3-graph-theory/09-directed-graphs/07-dig-kernels.md
source_hash: "d1da09d3"
translator: agent
reviewed_by: ""
---

Chương 7 đã dùng nhân để tô màu đồ thị theo danh sách. Nhắc lại (@def:lcol-kernel) rằng một nhân của một đồ thị có hướng $D$ là một tập độc lập $K$ sao cho mọi đỉnh ngoài $K$ có một cung đi vào $K$. Không phải đồ thị có hướng nào cũng có nhân: chu trình có hướng độ dài 3 không có nhân nào. Mục này tìm nhân trong các đồ thị có hướng không chu trình, và chứng minh rằng một dạng yếu hơn của nhân luôn tồn tại.

## Nhân của đồ thị không chu trình

Một tập $K$ là một nhân khi và chỉ khi mỗi đỉnh $v$ thỏa mãn quy tắc
$$ v \in K \iff \text{không có cung nào đi từ } v \text{ vào } K . $$ {#eq:dig-kernel-rule}
Thật vậy, chiều từ trái sang phải nói rằng $K$ độc lập, và chiều kia nói rằng mỗi đỉnh ngoài $K$ có một cung đi vào $K$.

::: proposition prop:dig-acyclic-kernel (Đồ thị không chu trình có một nhân) {lean="none: the Digraph library of Mathlib has no kernels and no cycles"}
Mọi đồ thị có hướng không chu trình có đúng một nhân.
:::

::: proof
Lấy một thứ tự tôpô $v_1, \dots, v_n$ theo @thm:dig-topological-order, nên mọi cung tại $v_i$ mà rời khỏi $v_i$ đều kết thúc tại một đỉnh đứng sau. Lần lượt quyết định $v_n, v_{n-1}, \dots, v_1$ theo @eq:dig-kernel-rule. Khi tới $v_i$, mọi đầu của các cung rời khỏi $v_i$ đều đã được quyết định, nên quy tắc xác định việc $v_i \in K$ hay không. Tập được dựng theo cách này thỏa mãn quy tắc tại mọi đỉnh, nên nó là một nhân. Mọi nhân thỏa mãn quy tắc, nên nó được dựng theo cùng cách đó, và nhân là duy nhất.
:::

Đặc biệt, mỗi đích nằm trong nhân. Hàm `AcyclicKernel` trong `examples/D3/digraph` đi theo chứng minh này. Năm 1953, M. Richardson đã mở rộng phần tồn tại cho một lớp lớn hơn nhiều [@richardson1953]. Ta phát biểu định lý của ông mà không chứng minh. @exr:dig-richardson-strong chứng minh trường hợp đồ thị mạnh.

::: theorem thm:dig-richardson (Định lý Richardson) {lean="none: Richardson's theorem is not in Mathlib; the proof is long"}
Mọi đồ thị có hướng không có chu trình có hướng độ dài lẻ đều có một nhân.
:::

Chu trình có hướng độ dài 3 cho thấy các chu trình lẻ phải bị loại trừ. Trong một giải đấu, một nhân là một đỉnh duy nhất mà mọi đỉnh khác đều thua, nên phần lớn các giải đấu không có nhân.

## Nửa nhân

Một nhân đòi mỗi đỉnh bên ngoài tới được $K$ sau một bước. Nếu ta cho phép hai bước, mọi đồ thị có hướng có một tập như vậy. V. Chvátal và L. Lovász đã chứng minh điều này trong một bài báo dài một trang [@chvatal1974].

::: definition def:dig-semi-kernel (Nửa nhân)
Một **nửa nhân** của một đồ thị có hướng $D$ là một tập độc lập $S$ sao cho mọi đỉnh ngoài $S$ tới được $S$ theo một đường đi có hướng độ dài nhiều nhất 2.
:::

::: lean def:dig-semi-kernel
:::

Mọi nhân đều là một nửa nhân. Chvátal và Lovász dùng các cung theo chiều ngược lại, với các đường đi từ $S$ tới các đỉnh khác. Hai dạng là cùng một định lý, áp dụng cho $D$ và cho $D$ với mọi cung bị đảo chiều.

::: theorem thm:dig-semi-kernel (Chvátal và Lovász) {lean="none: Mathlib has no semi-kernels; the proof is long"}
Mọi đồ thị có hướng đều có một nửa nhân.
:::

::: proof
Ta quy nạp theo số đỉnh. Đồ thị rỗng có nửa nhân rỗng. Cho $D$ có một đỉnh $x$. Cho $D'$ là $D$ bỏ đi $x$ và mọi đỉnh $u$ có một cung $ux$. Theo giả thiết quy nạp, $D'$ có một nửa nhân $S'$. Có hai trường hợp.

Trường hợp 1: không có cung nào đi từ $x$ vào $S'$. Đặt $S = S' \cup \{x\}$. Không có cung nào đi từ $S'$ tới $x$, vì đuôi của các cung đi vào $x$ không nằm trong $D'$. Vậy $S$ độc lập. Một đỉnh của $D'$ tới được $S'$ sau nhiều nhất hai bước, và một đỉnh bị bỏ $u$ có cung $ux$ đi vào $S$.

Trường hợp 2: có một cung đi từ $x$ tới một đỉnh $y \in S'$. Đặt $S = S'$. Khi đó $x$ tới được $S$ sau một bước, và mỗi đỉnh bị bỏ $u$ tới được nó sau hai bước, theo $u \to x \to y$. Các đỉnh của $D'$ tới được $S'$ như trước.

Trong cả hai trường hợp, $S$ là một nửa nhân của $D$.
:::

Phép quy nạp này là một thuật toán. Lấy đỉnh $x$ nhỏ nhất còn lại, bỏ $x$ và các đuôi của các cung đi vào $x$, rồi lặp lại. Sau đó quyết định các đỉnh đã lấy, đỉnh cuối cùng trước: $x$ vào $S$ trừ khi nó có một cung đi vào $S$. Đây là `SemiKernel` trong `examples/D3/digraph`:

```go file=examples/D3/digraph/digraph.go region=semikernel
gone := make([]bool, n)
var taken []int
for x := range n {
    if gone[x] {
        continue
    }
    taken = append(taken, x)
    gone[x] = true
    for _, u := range into[x] { // the vertices with an arc into x
        gone[u] = true
    }
}
in := make([]bool, n)
for i := len(taken) - 1; i >= 0; i-- {
    x := taken[i]
    // x joins S unless x has an arc into S; no arc of S enters x, since those tails were removed with x
    in[x] = !slices.ContainsFunc(out[x], func(w int) bool { return in[w] })
}
```

Trong một giải đấu, một tập độc lập có một đỉnh. Vậy một nửa nhân là một đỉnh $w$ mà mọi đỉnh khác tới được sau nhiều nhất hai bước. Đảo chiều mọi cung, và $w$ trở thành một đỉnh tới được mọi đỉnh khác sau nhiều nhất hai bước, tức là một vua. Vậy @thm:dig-semi-kernel cho một chứng minh thứ hai rằng mọi giải đấu có một vua, dù nó không nói đỉnh nào.

::: check chk:dig-kernels
1. Tìm nhân của đường đi có hướng $1 \to 2 \to 3 \to 4 \to 5$.
2. Tìm một nửa nhân của chu trình có hướng $1 \to 2 \to 3 \to 1$. Nó có duy nhất không?
3. Vì sao nhân của một đồ thị có hướng không chu trình không rỗng khi đồ thị có một đỉnh?
:::
