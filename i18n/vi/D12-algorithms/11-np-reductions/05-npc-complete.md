---
title: "Bài toán NP-khó và NP-đầy đủ"
source: content/D12-algorithms/11-np-reductions/05-npc-complete.md
source_hash: "70823207"
translator: agent
reviewed_by: ""
---

## Các bài toán khó nhất trong NP

Một bài toán mà mọi bài toán trong NP đều quy dẫn được về nó thì ít nhất cũng khó như tất cả các bài toán đó.

::: definition def:npc-complete (NP-khó và NP-đầy đủ)
Một bài toán quyết định $B$ là **NP-khó** nếu $A \le_p B$ với mọi $A \in \mathrm{NP}$. Nó là **NP-đầy đủ** nếu nó là NP-khó và $B \in \mathrm{NP}$.
:::

::: lean def:npc-complete
:::

Một bài toán NP-khó không nhất thiết thuộc NP. Bài toán dừng, tập các máy cùng các đầu vào mà trên đó chúng dừng, là NP-khó và hoàn toàn không quyết định được (@exr:npc-halting). Từ này cũng được dùng cho các bài toán không phải bài toán quyết định: một bài toán tối ưu là NP-khó nếu lời giải của nó quyết định được một bài toán NP-khó với lượng công việc thêm đa thức. Theo nghĩa này, bài toán người du lịch của Chương 8 là NP-khó.

::: theorem thm:npc-complete-in-p (Một bài toán NP-đầy đủ trong P) {lean="none: thư viện này chỉ có phần 3, chưa có khẳng định rằng P bằng NP khi một bài toán NP-đầy đủ thuộc P"}
Cho $B$ là NP-đầy đủ.

1. Nếu $B \in \mathrm{P}$, thì $\mathrm{P} = \mathrm{NP}$.
2. Nếu $B \le_p C$ và $C \in \mathrm{NP}$, thì $C$ là NP-đầy đủ.
3. Hai bài toán NP-đầy đủ bất kỳ quy dẫn được về nhau.
:::

::: proof
1. Cho $A \in \mathrm{NP}$. Khi đó $A \le_p B$, và $B \in \mathrm{P}$, nên $A \in \mathrm{P}$ theo @prop:npc-p-closed. Do đó $\mathrm{NP} \subseteq \mathrm{P}$, và @thm:npc-p-in-np cho bao hàm kia.
2. Với $A \in \mathrm{NP}$, $A \le_p B$ và $B \le_p C$ cho $A \le_p C$ theo @thm:npc-reduction-transitive. Vậy $C$ là NP-khó, và nó thuộc NP.
3. Mỗi bài toán trong hai bài toán thuộc NP, và bài toán kia là NP-khó.
:::

Vậy các bài toán NP-đầy đủ cùng đứng vững hoặc cùng sụp đổ. Nếu một trong số chúng có một thuật toán thời gian đa thức, thì mọi bài toán trong NP đều có. Nếu một trong số chúng không có, thì không bài toán nào trong số chúng có. Sau nhiều thập kỷ nỗ lực, không thuật toán nào như vậy được biết, và đây là ý nghĩa thực tế của một chứng minh NP-đầy đủ: nó là bằng chứng mạnh rằng sẽ không tìm được thuật toán chính xác nhanh nào.

## Một chứng minh NP-đầy đủ diễn ra thế nào

Phần 2 của @thm:npc-complete-in-p cho phương pháp. Để chỉ ra rằng một bài toán $C$ là NP-đầy đủ:

1. Chỉ ra rằng $C \in \mathrm{NP}$, bằng một chứng chỉ và một bộ kiểm chứng.
2. Chọn một bài toán $B$ đã biết là NP-đầy đủ.
3. Đưa ra một hàm $f$ từ các thể hiện của $B$ tới các thể hiện của $C$, và chỉ ra rằng một máy tính nó trong thời gian đa thức.
4. Chỉ ra rằng một thể hiện có $x$ của $B$ cho một thể hiện có $f(x)$ của $C$.
5. Chỉ ra rằng một thể hiện có $f(x)$ của $C$ đến từ một thể hiện có $x$ của $B$.

Chiều là quan trọng. Bài toán đã biết $B$ quy dẫn về bài toán mới $C$, không phải theo chiều ngược lại. Một phép quy dẫn từ $C$ tới $B$ chỉ chứng minh rằng $C$ không khó hơn $B$. Phương pháp này cần một bài toán NP-đầy đủ đầu tiên, phải được chứng minh là NP-đầy đủ từ định nghĩa. S. A. Cook làm điều này cho tính thỏa được của các công thức Boole năm 1971 [@cook1971], và L. A. Levin tìm ra cùng kết quả một cách độc lập ở Liên Xô, công bố năm 1973 [@levin1973]. Sau đó R. M. Karp chứng minh 21 bài toán là NP-đầy đủ bằng các chuỗi phép quy dẫn năm 1972 [@karp1972], trong đó có CLIQUE, VERTEX-COVER, HAM-CYCLE và một dạng của SUBSET-SUM. Chương 12 đi theo con đường này.

Theo @prop:npc-independent-clique và @prop:npc-cover-independent, CLIQUE, INDEPENDENT-SET và VERTEX-COVER tương đương dưới phép quy dẫn, và cả ba đều thuộc NP. Một khi một trong số chúng là NP-đầy đủ, thì hai bài toán kia cũng vậy.

## Tìm kiếm quy về quyết định

Một bài toán quyết định chỉ hỏi liệu một clique có tồn tại không. Một thuật toán trả lời có hoặc không cũng có thể tìm ra clique, với thêm một vài câu hỏi.

::: algorithm alg:npc-search-clique (Tìm một clique bằng một thủ tục quyết định)
Đầu vào: một đồ thị $G$ với các đỉnh $1, \dots, n$, một số $k \ge 2$ và một thủ tục $D(H, k)$ quyết định liệu $H$ có một clique gồm $k$ đỉnh không.

1. nếu $D(G, k)$ sai: trả về “không có”
2. đặt $H = G$
3. với $v = 1, \dots, n$:
4. $\quad$ cho $H'$ là $H$ với mọi cạnh tại $v$ bị xóa
5. $\quad$ nếu $D(H', k)$ đúng: đặt $H = H'$
6. trả về các đỉnh có một cạnh trong $H$
:::

```go file=examples/D12/np/reduce.go region=search-clique
if !decide(g, k) {
    return nil
}
h := NewGraph(len(g), nil)
for u := range g {
    copy(h[u], g[u])
}
for v := range h { // try to delete v: remove all its edges
    row := append([]bool(nil), h[v]...)
    for u := range h {
        h[v][u], h[u][v] = false, false
    }
    if !decide(h, k) { // v is needed: put its edges back
        for u := range h {
            h[v][u], h[u][v] = row[u], row[u]
        }
    }
}
var c []int // the vertices that still have an edge form a k-clique
for v := range h {
    for u := range h {
        if h[v][u] {
            c = append(c, v)
            break
        }
    }
}
return c
```

::: theorem thm:npc-search-decision (Tìm kiếm quy về quyết định với clique) {lean="none: phát biểu đếm số lời gọi tới một thủ tục quyết định, mà thư viện này chưa có mô hình cho các lời gọi như vậy"}
@alg:npc-search-clique gọi $D$ nhiều nhất $n + 1$ lần. Nếu $G$ có một clique gồm $k$ đỉnh, nó trả về một clique như vậy. Vậy nếu CLIQUE thuộc P, một clique gồm $k$ đỉnh có thể được tìm trong thời gian đa thức.
:::

::: proof
Các lần gọi gồm một lần ở dòng 1 và một lần với mỗi $v$. Giả sử $G$ có một clique gồm $k$ đỉnh. Vòng lặp giữ bất biến rằng $H$ có một clique như vậy, vì $H$ chỉ đổi thành một $H'$ mà $D$ đã trả lời có. Cho $H_{\text{cuối}}$ là đồ thị cuối cùng và $K$ là một clique gồm $k$ đỉnh trong nó.

Cho $v$ là một đỉnh có một cạnh trong $H_{\text{cuối}}$, và cho $H_v$ là đồ thị tại lần thử $v$. Các cạnh tại $v$ còn lại, nên $D(H_v', k)$ đã sai: mọi clique gồm $k$ đỉnh của $H_v$ đều chứa $v$. Vòng lặp chỉ xóa cạnh, nên $H_{\text{cuối}} \subseteq H_v$, và $K$ là một clique của $H_v$. Do đó $v \in K$. Ngược lại, mỗi đỉnh của $K$ có một cạnh trong $K$, vì $k \ge 2$. Vậy các đỉnh có một cạnh trong $H_{\text{cuối}}$ chính là các đỉnh của $K$.

Nếu $D$ chạy trong thời gian đa thức, thì cả thuật toán cũng vậy, vì nó gọi $n + 1$ lần trên các đồ thị cùng kích thước, và mỗi lần xóa mất $O(n)$ bước.
:::

@fig:npc-search cho thấy lần chạy. Cùng ý tưởng này dùng được cho các bài toán khác của chương: cố định từng phần của chứng chỉ một, và hỏi liệu phần còn lại có thể vẫn được hoàn thành không. @exr:npc-search-ham áp dụng nó cho chu trình Hamilton. Do đó, với các bài toán NP-đầy đủ, tìm kiếm và quyết định khó như nhau, sai khác một đa thức.

::: figure fig:npc-search {fig=d12-npc-search width=1.0}
@alg:npc-search-clique trên một đồ thị có các tam giác 012 và 345, với $k = 3$. Mỗi ô cho thấy đồ thị sau lần thử đỉnh có màu nhấn, với các cạnh bị xóa vẽ chấm chấm. Xóa 0, 1 hoặc 2 vẫn để lại một tam giác, nên các cạnh của chúng bị bỏ. Xóa 3, 4 hoặc 5 sẽ không để lại tam giác nào, nên chúng được giữ lại. Ô cuối cùng cho thấy clique 345.
:::

::: check chk:npc-complete
1. Một bài toán $C$ thỏa mãn $C \le_p \text{CLIQUE}$. Điều này cho thấy gì về $C$?
2. Trong @fig:npc-search, những lần gọi $D$ nào trả lời không? Thuật toán trả về gì với $k = 2$ trên cùng đồ thị?
3. Thay đổi @alg:npc-search-clique sao cho nó tìm một clique lớn nhất, với $O(n)$ lần gọi $D$ sau khi đã biết kích thước.
:::
