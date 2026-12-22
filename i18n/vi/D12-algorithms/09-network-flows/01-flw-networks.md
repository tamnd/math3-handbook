---
title: "Mạng luồng"
source: content/D12-algorithms/09-network-flows/01-flw-networks.md
source_hash: "fefe0aae"
translator: agent
reviewed_by: ""
---

Một mạng có các địa điểm và các đường nối giữa chúng, và mỗi đường nối chuyển hàng theo một chiều tới một giới hạn. Một địa điểm sản xuất hàng và một địa điểm khác tiêu thụ hàng. Mọi địa điểm khác chuyển tiếp hàng và không giữ lại gì. Hai định nghĩa sau làm điều này trở nên chính xác.

::: definition def:flw-network (Mạng luồng)
Một **mạng luồng** $N = (V, E, c, s, t)$ là một đồ thị có hướng $(V, E)$ (@def:gra-digraph) cùng với một khả năng thông qua $c(u, v) \ge 0$ cho mỗi cung $(u, v) \in E$ và hai đỉnh khác nhau, đỉnh phát $s$ và đỉnh thu $t$. Ta đặt $c(u, v) = 0$ cho mỗi cặp $(u, v)$ không phải là một cung.
:::

::: lean def:flw-network
:::

Ta viết $n = |V|$ và $m = |E|$, như trong Chương 6. Cả hai cung $(u, v)$ và $(v, u)$ có thể cùng có mặt, mỗi cung với khả năng thông qua riêng. Các khả năng thông qua là số thực, và từ @sec:flw-mfmc trở đi chúng thường là số nguyên. Với hai tập $A, B \subseteq V$ và một hàm $g$ trên các cặp đỉnh, ta viết
$$g(A, B) = \sum_{u \in A} \sum_{v \in B} g(u, v).$$
Với một đỉnh, ta viết $g(v, B)$ thay cho $g(\{v\}, B)$.

::: definition def:flw-flow (Luồng)
Một **luồng** trong $N$ là một hàm $f$ trên các cặp đỉnh có hai tính chất sau.

1. Khả năng thông qua: $0 \le f(u, v) \le c(u, v)$ với mọi $u, v$.
2. Bảo toàn: $f(V, v) = f(v, V)$ với mỗi đỉnh $v \ne s, t$.

**Giá trị của luồng** là $|f| = f(s, V) - f(V, s)$, luồng đi ra khỏi $s$ trừ luồng đi vào $s$.
:::

::: lean def:flw-flow
:::

Điều kiện khả năng thông qua cho $f(u, v) = 0$ khi $(u, v)$ không phải là một cung, nên một luồng là một số trên mỗi cung. Điều kiện bảo toàn nói rằng mỗi đỉnh khác $s$ và $t$ chuyển tiếp tất cả những gì nó nhận được. Luồng không, với $f(u, v) = 0$ cho mọi cặp, là một luồng có giá trị 0. Giá trị đếm những gì $s$ gửi đi, sau khi trừ những gì quay trở lại $s$. Phần lớn các mạng của chương này không có cung nào đi vào $s$, và khi đó $|f| = f(s, V)$.

Đỉnh thu nhận được đúng giá trị đó. Để thấy điều này, cộng hiệu giữa luồng ra và luồng vào trên mọi đỉnh. Mỗi cặp $(u, v)$ xuất hiện một lần với dấu cộng, tại $u$, và một lần với dấu trừ, tại $v$:
$$\sum_{v \in V} \bigl( f(v, V) - f(V, v) \bigr) = f(V, V) - f(V, V) = 0.$$
Các số hạng của các đỉnh khác $s$ và $t$ bằng 0, nên $|f| + f(t, V) - f(V, t) = 0$, và $f(V, t) - f(t, V) = |f|$.

Luồng của @fig:flw-opening gửi 6 đơn vị dọc theo $sa$ và 7 dọc theo $sb$, nên giá trị của nó là 13. Tại đỉnh $a$, các cung $sa$ và $ba$ mang tới $6 + 1 = 7$ đơn vị, và các cung $ac$ và $ad$ mang đi $4 + 3 = 7$ đơn vị. Tại $d$, luồng vào là $3 + 6 = 9$ và luồng ra là $3 + 6 = 9$. Các đỉnh khác được kiểm tra theo cùng cách. Luồng đi vào $t$ là $7 + 6 = 13$, đúng bằng giá trị, như phải thế.

## Các mạng đến từ đâu

Nghiên cứu đầu tiên về bài toán đến từ đường sắt. Năm 1955, T. E. Harris và F. S. Ross viết một báo cáo cho Không quân Hoa Kỳ về mạng đường sắt từ Liên Xô tới Đông Âu [@schrijver2002]. Họ muốn biết lượng lớn nhất mà mạng có thể chuyên chở, và tập các tuyến rẻ nhất mà việc mất chúng sẽ cắt đứt giao thông. Đây là hai mặt của định lý của @sec:flw-mfmc. A. Schrijver kể lại câu chuyện của nó.

## Mạng trong Go

Gói Go giữ mạng dưới dạng một danh sách cung, như trong Chương 6, với một thay đổi. Mỗi cung của mạng đi kèm một cung ngược có khả năng thông qua 0, và hai cung được lưu cạnh nhau. Luồng trên cung ngược luôn bằng trừ luồng trên cung. @sec:flw-residual giải thích tại sao các cung ngược có ích.

```go file=examples/D12/flow/network.go region=network
// Arc is an arc of the residual network, with its capacity and its flow.
type Arc struct {
    From, To  int
    Cap, Flow int
}

// Network is a flow network on the vertices 0, ..., n-1. The arcs come in pairs: arc 2k
// is an arc of the network, and arc 2k+1 is its reverse, with capacity 0. A push of d
// along one arc of a pair adds -d to the flow of the other, so the flow of arc 2k+1 is
// always minus the flow of arc 2k. The residual capacity of arc i is Cap - Flow.
type Network struct {
    Arcs []Arc
    Out  [][]int // the indices of the arcs that leave each vertex, reverse arcs included
}
```

Phương thức `AddArc(u, v, c)` thêm cung với số thứ tự $2k$ và cung ngược của nó với số thứ tự $2k + 1$, nên cung cặp đôi của cung $i$ là $i \oplus 1$, chỉ số có bit cuối bị lật. Phương thức `push(i, d)` cộng $d$ vào luồng của cung $i$ và trừ $d$ khỏi luồng của cung cặp đôi của nó. Phương thức `Value(s)` trả về $|f|$, từ các cung rời và đi vào $s$.

::: check chk:flw-networks
1. Trong @fig:flw-opening, kiểm tra điều kiện bảo toàn tại $c$, $e$ và $f$.
2. Đổi luồng trên $sa$ thành 5 và giữ nguyên phần còn lại. Điều kiện nào của @def:flw-flow không thỏa mãn, và ở đâu?
3. Một mạng có $n$ đỉnh và một cung giữa mỗi cặp có thứ tự gồm hai đỉnh khác nhau. $m$ lớn bao nhiêu?
:::
