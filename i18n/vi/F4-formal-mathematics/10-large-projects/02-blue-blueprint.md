---
title: "Bản thiết kế"
source: content/F4-formal-mathematics/10-large-projects/02-blue-blueprint.md
source_hash: "f7f6a89c"
translator: agent
reviewed_by: ""
---

Mục 9.1 đã vẽ các phát biểu của một chương thành một đồ thị và chọn một thứ tự cho một tệp. Một dự án của nhiều người cần cùng đồ thị đó, nhưng ở một dạng mà mọi người đều đọc và sửa được, và dạng đó cho thấy ở mỗi thời điểm việc gì đã xong. Dạng này là bản thiết kế.

## Bản thiết kế và đồ thị phụ thuộc

::: definition def:blue-blueprint (Bản thiết kế) {lean="none: a document about a Lean project, not a Lean object"}
Một **bản thiết kế** (blueprint) của một lần hình thức hóa là một văn bản viết bằng ngôn ngữ toán học, chia công việc thành các nút. Mỗi nút là một định nghĩa hoặc một phát biểu có nhãn. Một nút ghi các tên Lean hình thức hóa nó, nhãn của các nút mà phát biểu của nó dùng, và nhãn của các nút mà chứng minh của nó dùng. Một nút có thể mang hai dấu: một dấu khi phát biểu của nó đã có trong Lean, và một dấu khi chứng minh của nó đã có.
:::

Một bản thiết kế là một bài báo có các chứng minh được cắt thành nhiều bổ đề ngắn, nhiều hơn mức một tạp chí sẽ in. Mỗi bổ đề nên đủ nhỏ để một người làm trong vài ngày. Bản thiết kế được viết trước mã Lean, và nó thay đổi trong khi công việc tiến triển.

::: definition def:blue-dependency-graph (Đồ thị phụ thuộc) {lean="none: a graph built from a document, not a Lean object"}
**Đồ thị phụ thuộc** của một bản thiết kế là đồ thị có hướng có các đỉnh là các nút, với một cung từ $u$ tới $v$ khi phát biểu hoặc chứng minh của $v$ dùng $u$. Một bản thiết kế chỉ hợp lệ khi đồ thị phụ thuộc của nó không có chu trình có hướng.
:::

Một chu trình có nghĩa là một nút nào đó được dùng, qua một chuỗi các nút khác, trong chính chứng minh của nó. Nhắc lại từ D3 (@def:dig-topological-order) rằng một đồ thị có hướng không có chu trình thì có một thứ tự tô pô, một thứ tự các đỉnh trong đó mọi cung đều đi về phía trước. Ở đây, một thứ tự như vậy liệt kê mỗi nút sau mọi nút mà nó dùng. Một người có thể làm cả dự án theo thứ tự này, và các tệp của dự án có thể theo nó.

## Các trạng thái của một nút

Trong chương này, một nút ở một trong bốn trạng thái. Nút *đã chứng minh* khi chứng minh của nó đã có trong Lean. Nút *sẵn sàng* khi nó chưa được chứng minh và mọi nút mà nó dùng đều đã được chứng minh, dù phát biểu của nó đã có trong Lean hay chưa. Nút *đã phát biểu* khi nó chưa sẵn sàng, nhưng phát biểu của nó đã có trong Lean. Nếu không, nút *chờ*. @fig:blue-colours cho thấy bốn trạng thái bằng các màu của cuốn sách này.

::: figure fig:blue-colours {fig=f4-blue-colours width=1.0}
Bốn trạng thái của một nút. Xám: nút chờ các nút mà nó dùng. Xanh lam: mọi nút mà nó dùng đều đã được chứng minh, nên công việc trên nó có thể bắt đầu. Viền xanh mòng két: phát biểu của nó đã có trong Lean, nhưng nó chưa sẵn sàng. Tô xanh mòng két: chứng minh của nó đã có trong Lean.
:::

Công cụ `leanblueprint` của Patrick Massot dựng một bản thiết kế từ một tệp LaTeX [@massot2021]. Lệnh `leanblueprint web` của nó tạo một trang web có đồ thị, `leanblueprint pdf` tạo một tệp PDF, và `leanblueprint checkdecls` kiểm tra rằng mỗi tên Lean của bản thiết kế đều tồn tại. Trong tệp LaTeX, một nút là một định lý kèm vài lệnh thêm. Đây là nút của bổ đề Euclid (@thm:euclid-lemma) trong một bản thiết kế của F1.

```latex
\begin{lemma}[Euclid's lemma]\label{thm:euclid-lemma}
  \lean{Nat.Prime.dvd_mul} \leanok \uses{def:prime}
  If a prime $p$ divides $ab$, then $p \mid a$ or $p \mid b$.
\end{lemma}
\begin{proof}
  \leanok \uses{lem:div-coprime-divides}
  If $p \nmid a$, then $p$ and $a$ are coprime. Cancel $a$.
\end{proof}
```

Lệnh `\lean` ghi tên khai báo Lean. Một `\leanok` trong phát biểu nói rằng phát biểu đã có trong Lean, và nếu nó nằm trong chứng minh, nó nói rằng chứng minh đã có. Lệnh `\uses` liệt kê các cung đi vào nút. Đồ thị của `leanblueprint` có nhiều màu hơn đồ thị của ta. Điểm khác chính của nó: nó gọi một chứng minh là sẵn sàng khi các nút mà chứng minh dùng đã *được phát biểu*, chứ không phải đã được chứng minh. Trong Lean bạn có thể dùng một bổ đề mà chứng minh của nó vẫn là `sorry`, nên công việc trên một chứng minh có thể bắt đầu trước khi các bổ đề bên dưới nó xong.

## Tuyến đầu

Các nút sẵn sàng tạo thành tuyến đầu của công việc. Hai nút sẵn sàng không bao giờ dùng nhau, nên hai người có thể làm chúng cùng lúc. Tuyến đầu không bao giờ rỗng khi vẫn còn việc.

::: proposition prop:blue-ready-nodes (Các nút sẵn sàng) {lean="none: a fact about finite graphs; Exercise exr:blue-ready-lean formalizes it"}
Cho $G$ là một đồ thị có hướng hữu hạn không có chu trình, và cho $D$ là một tập các đỉnh, các nút đã xong. Một đỉnh là sẵn sàng khi nó không thuộc $D$ và mọi đỉnh đứng trước nó đều thuộc $D$. Khi đó không có cung nào nối hai đỉnh sẵn sàng. Nếu $D$ không phải toàn bộ tập đỉnh, thì có một đỉnh sẵn sàng.
:::

::: proof
Nếu $u \to v$ là một cung và $v$ sẵn sàng, thì $u \in D$, nên $u$ không sẵn sàng. Với khẳng định thứ hai, bắt đầu ở một đỉnh bất kỳ $v_0 \notin D$. Nếu $v_0$ không sẵn sàng, nó có một đỉnh đứng trước $v_1 \notin D$. Nếu $v_1$ không sẵn sàng, nó có một đỉnh đứng trước $v_2 \notin D$, và cứ thế. Các đỉnh $v_0, v_1, v_2, \dots$ khác nhau, vì một đỉnh lặp lại sẽ khép một chu trình. Đồ thị hữu hạn, nên đường đi dừng ở một đỉnh sẵn sàng.
:::

Vậy một dự án có một bản thiết kế hợp lệ không bao giờ bị kẹt. Mỗi ngày, mỗi người làm có thể nhận một nút sẵn sàng, cho tới khi mọi nút đều xong. Thuật toán sau lập kế hoạch cho công việc này với $k$ người làm khi mỗi nút mất một ngày.

::: algorithm alg:blue-frontier (Lập kế hoạch công việc trên một bản thiết kế)
1. cho một đồ thị phụ thuộc $G$ và một số $k$ người làm
2. tìm một thứ tự tô pô của $G$; nếu không có, báo một chu trình và dừng
3. với mỗi nút $v$, gọi $h(v)$ là số nút trên đường đi dài nhất bắt đầu tại $v$
4. cho $D$ là tập rỗng
5. khi $D$ chưa phải toàn bộ $G$
6. | gọi $F$ là tập các nút sẵn sàng, sắp theo $h$ từ lớn tới nhỏ
7. | những người làm nhận $k$ nút đầu tiên của $F$, và các nút này vào $D$ ở cuối ngày
:::

Chương trình `examples/F4/blueprint` làm việc này bằng Go. Tuyến đầu và một ngày của kế hoạch là các dòng sau.

```go file=examples/F4/blueprint/blueprint.go region=frontier
// Ready returns the frontier: the nodes that are not done and whose uses are all done, in the order of the file.
func Ready(g *Graph, done map[string]bool) []string {
    var front []string
    for _, v := range g.Nodes {
        if done[v] {
            continue
        }
        ok := true
        for _, u := range g.Uses[v] {
            ok = ok && done[u]
        }
        if ok {
            front = append(front, v)
        }
    }
    return front
}

// Simulate gives the work to k workers. Each day each worker takes one node of the frontier and proves it by the
// end of the day. The nodes with the longest chain of nodes above them go first. Simulate returns the nodes of each
// day; it assumes that the graph has no cycle.
func Simulate(g *Graph, k int) [][]string {
    height := Heights(g)
    done := map[string]bool{}
    var days [][]string
    for len(done) < len(g.Nodes) {
        front := Ready(g, done)
        sort.SliceStable(front, func(i, j int) bool { return height[front[i]] > height[front[j]] })
        if len(front) > k {
            front = front[:k]
        }
        for _, v := range front {
            done[v] = true
        }
        days = append(days, front)
    }
    return days
}
```

Một nút có $h$ lớn mở đầu một chuỗi công việc dài, nên nó đi trước. Đường đi dài nhất của $G$ là một cận dưới cho số ngày, dù có bao nhiêu người làm. @fig:blue-frontier cho thấy tuyến đầu trên một bản thiết kế của định lý cơ bản của số học (@thm:fundamental-theorem-arithmetic) với 13 nút của F1 mà chứng minh của nó cần. Đường đi dài nhất của nó có 7 nút. Một người làm cần 13 ngày, hai người cần 8, và ba người cần 7.

::: figure fig:blue-frontier {fig=f4-blue-frontier width=1.0}
Một bản thiết kế của định lý cơ bản của số học từ F1, Chương 7 tới Chương 9, với các cung từ mỗi nút tới các nút dùng nó. Trên: sau hai ngày của hai người làm. Dưới: sau bốn ngày. Đường nét đứt là tuyến đầu: bên trái nó các nút đã được chứng minh, và các nút xanh lam trên nó đã sẵn sàng. Nó dịch sang phải khi công việc tiến triển.
:::

::: check chk:blue-blueprint
1. Trong @fig:blue-frontier, hình trên, những nút nào sẵn sàng?
2. Vì sao một bản thiết kế hợp lệ không thể có chu trình?
3. Một nút của bản thiết kế có thể sẵn sàng theo các màu của `leanblueprint` nhưng chờ theo các trạng thái của chương này không? Hãy cho một ví dụ.
:::
