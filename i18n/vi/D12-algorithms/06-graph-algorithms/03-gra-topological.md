---
title: "Sắp xếp tôpô"
source: content/D12-algorithms/06-graph-algorithms/03-gra-topological.md
source_hash: "aca6f3b9"
translator: agent
reviewed_by: ""
---

Các công việc của một dự án, các môn học của một chương trình học và các ô của một bảng tính phụ thuộc vào nhau. Một cung $(u, v)$ nói rằng $u$ phải đứng trước $v$. Một kế hoạch phải liệt kê các đỉnh sao cho mọi cung đi về phía trước. Điều này làm được đúng khi đồ thị không có chu trình.

::: definition def:gra-topological (Đồ thị không chu trình và thứ tự tôpô)
Một đồ thị có hướng là không chu trình nếu nó không có chu trình có hướng nào. Một thứ tự tôpô của một đồ thị có hướng là một danh sách $v_1, v_2, \dots, v_n$ gồm mọi đỉnh của nó, mỗi đỉnh một lần, sao cho mọi cung $(v_i, v_j)$ có $i < j$.
:::

::: lean def:gra-topological
:::

D3 nghiên cứu các đồ thị không chu trình và các thứ tự của chúng. Ở đây ta tìm một thứ tự thật nhanh. Nếu đồ thị có một chu trình $w_0, w_1, \dots, w_k = w_0$, không thứ tự nào tồn tại: vị trí của $w_0, w_1, \dots, w_k$ trong danh sách sẽ tăng thực sự, nhưng đỉnh cuối là đỉnh đầu. Chiều ngược lại cũng đúng, và tìm kiếm theo chiều sâu chứng minh nó.

::: theorem thm:gra-topological-sort (Sắp xếp tôpô theo thời điểm kết thúc) {lean="none: thư viện này chỉ có việc thứ tự topo tồn tại đúng khi đồ thị không có chu trình, chưa có thứ tự theo thời điểm kết thúc"}
Một đồ thị có hướng có một thứ tự tôpô đúng khi nó không chu trình. Trong một lần tìm kiếm theo chiều sâu trên một đồ thị không chu trình, mọi cung $(u, v)$ có $f(v) < f(u)$. Vậy các đỉnh theo thứ tự giảm dần của thời điểm kết thúc tạo thành một thứ tự tôpô, và nó được tìm ra trong $O(n + m)$ bước.
:::

::: proof
Ta đã chỉ ra ở trên rằng một đồ thị có chu trình không có thứ tự tôpô. Cho đồ thị không chu trình và cho $(u, v)$ là một cung. Theo @prop:gra-back-arc, phép tìm kiếm không tìm thấy cung ngược nào, nên cung là một cung cây, một cung xuôi hoặc một cung chéo. Với một cung cây hoặc cung xuôi, $v$ là một hậu duệ của $u$, và $f(v) < f(u)$ theo @lem:gra-parenthesis. Với một cung chéo, $f(v) < d(u) < f(u)$, như ta đã chỉ ra trong @sec:gra-dfs. Vậy theo thứ tự giảm dần của thời điểm kết thúc, $u$ đứng trước $v$.
:::

Phương pháp này là một **thuật toán sắp xếp tôpô**: nó tính các thời điểm kết thúc bằng một lần tìm kiếm và liệt kê các đỉnh khi chúng kết thúc, theo thứ tự ngược lại. Phương thức `TopoSort` của gói Go trả về `Order` của @alg:gra-dfs-times, hoặc báo một chu trình.

## Thuật toán Kahn

Một phương pháp thứ hai xóa các đỉnh từng đỉnh một. Một nguồn là một đỉnh có bậc vào 0. Một nguồn có thể đứng đầu trong một thứ tự tôpô, vì không cung nào đi vào nó. Sau khi xóa nó, phần còn lại của đồ thị vẫn không chu trình, và phương pháp lặp lại.

::: algorithm alg:gra-kahn (Thuật toán Kahn)
Đầu vào: một đồ thị có hướng với các danh sách láng giềng ra.

1. tính bậc vào $\mathrm{in}(v)$ của mỗi đỉnh, và đưa mỗi $v$ có $\mathrm{in}(v) = 0$ vào một hàng đợi $Q$
2. chừng nào $Q$ không rỗng:
3. $\quad$ lấy $u$ từ đầu $Q$ và nối nó vào cuối danh sách đầu ra
4. $\quad$ với mỗi láng giềng ra $v$ của $u$: đặt $\mathrm{in}(v) = \mathrm{in}(v) - 1$, và nếu $\mathrm{in}(v) = 0$, đưa $v$ vào cuối $Q$
5. nếu đầu ra có $n$ đỉnh, trả về nó; ngược lại báo một chu trình
:::

```go file=examples/D12/graphs/dfs.go region=kahn
func (g *Digraph) Kahn() ([]int, bool) {
    in := g.InDegrees()
    var queue, order []int
    for v, d := range in {
        if d == 0 {
            queue = append(queue, v)
        }
    }
    for len(queue) > 0 {
        u := queue[0]
        queue = queue[1:]
        order = append(order, u) // remove the source u
        for _, a := range g.Out[u] {
            in[a.To]--
            if in[a.To] == 0 {
                queue = append(queue, a.To)
            }
        }
    }
    return order, len(order) == g.N()
}
```

::: proposition prop:gra-kahn (Thuật toán Kahn là đúng) {lean="none: thư viện này có thứ tự tôpô, nhưng không có thuật toán Kahn"}
@alg:gra-kahn chạy trong $O(n + m)$ bước. Nếu đồ thị không chu trình, nó xuất ra cả $n$ đỉnh theo một thứ tự tôpô. Nếu đồ thị có một chu trình, không đỉnh nào của chu trình được xuất ra, và thuật toán báo một chu trình.
:::

::: proof
Gọi các đỉnh chưa được xuất ra là phần còn lại. Vòng lặp giữ một bất biến: $\mathrm{in}(v)$ là số cung đi vào $v$ từ các đỉnh của phần còn lại, và $Q$ chứa các đỉnh của phần còn lại có $\mathrm{in}(v) = 0$. Dòng 4 giữ bất biến khi $u$ rời phần còn lại.

Một đồ thị không chu trình có ít nhất một đỉnh thì có một nguồn. Để thấy điều này, bắt đầu tại một đỉnh bất kỳ và lùi lại dọc theo một cung đi vào nó, chừng nào còn một cung như vậy. Các đỉnh của hành trình lùi này khác nhau, vì một đỉnh lặp lại sẽ khép một chu trình. Vậy hành trình dừng sau nhiều nhất $n - 1$ bước, tại một nguồn. Chừng nào phần còn lại chưa rỗng, nó là một đồ thị không chu trình, nên nó có một nguồn và $Q$ không rỗng. Vậy vòng lặp xuất ra cả $n$ đỉnh. Khi $v$ được xuất ra, $\mathrm{in}(v) = 0$, nên mọi láng giềng vào của $v$ đã được xuất ra trước $v$, và mọi cung đi về phía trước trong đầu ra.

Cho $C$ là một chu trình. Mỗi đỉnh của $C$ có một láng giềng vào trên $C$, và giữ $\mathrm{in}(v) \ge 1$ cho tới khi láng giềng vào đó được xuất ra. Vậy đỉnh đầu tiên của $C$ được xuất ra không thể tồn tại, và không đỉnh nào của $C$ được xuất ra. Mỗi đỉnh vào $Q$ nhiều nhất một lần, và mỗi danh sách được đọc một lần, điều này cho $O(n + m)$ bước.
:::

@fig:gra-kahn cho thấy một lần chạy trên sáu đỉnh. Lúc bắt đầu, $a$ là nguồn duy nhất. Việc xóa nó làm $b$ và $d$ thành các nguồn, và hàng đợi cho thứ tự $a, b, d, c, e, f$.

::: figure fig:gra-kahn {fig=d12-gra-kahn width=0.95}
Thuật toán Kahn trên các cung $ab, ad, bc, dc, de, cf, ef$. Mỗi ô hình cho thấy đồ thị còn lại, với các nguồn được tô đậm và các bậc vào bên cạnh các đỉnh. Các đỉnh đã bị xóa màu xám và đầu ra cho tới lúc đó được viết bên dưới. Đầu ra cuối cùng là $a, b, d, c, e, f$.
:::

Hàng đợi có thể được thay bằng một ngăn xếp hoặc một đống. Mỗi lựa chọn cho một thứ tự tôpô nào đó. Một đống các nguồn với khóa là tên của chúng cho thứ tự nhỏ nhất theo thứ tự từ điển của các danh sách, với $O(\log n)$ bước thêm cho mỗi đỉnh. Trong @fig:gra-opening, hàng đợi cho thứ tự $1, 2, 3, 4, 10, 5, \dots$, và đống cho $1, 2, \dots, 12$.

## Đường đi trong đồ thị không chu trình

Nhiều câu hỏi về đường đi là dễ trên một đồ thị không chu trình, vì một thứ tự tôpô cho phép một chương trình xử lý mỗi đỉnh sau mọi láng giềng vào của nó. Đây là một quy hoạch động, và Chương 8 phát triển phương pháp này một cách tổng quát.

::: algorithm alg:gra-dag-paths (Đường đi từ s trong một đồ thị không chu trình)
Đầu vào: một đồ thị không chu trình với các trọng số $w(u, v)$, một thứ tự tôpô, và một đỉnh $s$.

1. đặt $N(s) = 1$, $S(s) = L(s) = 0$, và $N(v) = 0$, $S(v) = \infty$, $L(v) = -\infty$ với $v \ne s$
2. với mỗi đỉnh $u$ theo thứ tự tôpô có $N(u) > 0$:
3. $\quad$ với mỗi cung $(u, v)$: cộng $N(u)$ vào $N(v)$, đặt $S(v) = \min(S(v), S(u) + w(u, v))$ và $L(v) = \max(L(v), L(u) + w(u, v))$
4. trả về $N$, $S$ và $L$
:::

Khi vòng lặp tới $v$, mọi láng giềng vào của $v$ đã được xử lý, vì chúng đứng trước trong thứ tự. Bằng quy nạp dọc theo thứ tự, khi đó $N(v)$ là số đường đi từ $s$ tới $v$, và $S(v)$ và $L(v)$ là trọng số nhỏ nhất và lớn nhất của một đường đi như vậy. Mỗi đường đi tới $v$ kết thúc bằng một cung $(u, v)$ sau một đường đi tới $u$, và mỗi đường đi như vậy được đếm một lần. Thuật toán mất $O(n + m)$ bước, và các trọng số có thể âm.

Trong @fig:gra-opening, với trọng số 1 trên mỗi cung, $L(12) = 6$ từ $s = 1$: dây dài nhất có sáu cung. Trong một đồ thị có chu trình, bài toán khác hẳn, vì một đường đi không được lặp lại đỉnh. Một đường đi gồm $n - 1$ cung là một đường đi qua mọi đỉnh, và Chương 11 xét câu hỏi một đường đi như vậy có tồn tại không.

::: check chk:gra-topological
1. Cho hai thứ tự tôpô của đồ thị có các cung $ab, ac, bd, cd$. Có bao nhiêu thứ tự như vậy?
2. Chạy @alg:gra-kahn trên các cung $ab, bc, ca, cd$. Những đỉnh nào được xuất ra?
3. Đếm các đường đi từ $a$ tới $f$ trong đồ thị của @fig:gra-kahn.
:::
