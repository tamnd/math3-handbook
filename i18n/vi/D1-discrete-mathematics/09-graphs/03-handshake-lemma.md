---
title: Bổ đề bắt tay
source: content/D1-discrete-mathematics/09-graphs/03-handshake-lemma.md
source_hash: "1ad71d5f"
translator: agent
reviewed_by: ""
---

Chương 1 đã đếm các cái bắt tay trong một buổi gặp mặt và thấy rằng tổng các số đếm là một số chẵn. Theo ngôn ngữ đồ thị, những người là các đỉnh, các cái bắt tay là các cạnh, và các số đếm là các bậc. Mục này phát biểu kết quả đó cho đồ thị, rút ra các hệ quả của nó, rồi đặt câu hỏi ngược lại: những danh sách số nào là bậc của một đồ thị?

## Tổng các bậc

::: theorem thm:handshake (Bổ đề bắt tay)
Với mọi đồ thị $G = (V, E)$,
$$ \sum_{v \in V} \deg(v) = 2 \lvert E \rvert . $$ {#eq:graph-handshake}
:::

::: proof
Đếm các cặp $(v, e)$ với $v \in V$, $e \in E$ và $v \in e$, như trong @fig:handshake. Với một đỉnh $v$ cố định, có $\deg(v)$ cạnh như thế, nên số cặp bằng tổng các bậc. Với một cạnh $e$ cố định, có 2 đỉnh như thế, là hai đầu mút của nó, nên số cặp bằng $2 \lvert E \rvert$. Hai cách đếm cho cùng kết quả, theo [[double-counting|đếm bằng hai cách]]. Đây chính là chứng minh của @prop:handshake-count với những từ ngữ khác.
:::

::: lean thm:handshake
:::

::: figure fig:handshake {fig=d1-handshake width=0.6}
Mỗi cạnh có hai đầu mút, được đánh dấu bằng các đoạn ngắn tô đậm. Một đỉnh bậc $d$ mang $d$ đầu mút, và số ghi bên mỗi đỉnh là bậc của nó. Tổng các bậc là $2 + 3 + 2 + 2 + 4 + 1 = 14$, gấp đôi số cạnh là 7. Hai đỉnh bậc lẻ được vẽ bằng chấm rỗng.
:::

::: theorem thm:odd-degree-even (Bậc lẻ đi theo cặp)
Trong mọi đồ thị, số đỉnh bậc lẻ là một số chẵn.
:::

::: proof
Tách tổng @eq:graph-handshake thành phần gồm các đỉnh bậc chẵn và phần gồm các đỉnh bậc lẻ. Tổng là số chẵn, và phần ứng với các bậc chẵn là số chẵn, nên phần ứng với các bậc lẻ cũng là số chẵn. Một tổng các số lẻ chỉ chẵn khi nó có một số chẵn số hạng.
:::

::: lean thm:odd-degree-even
:::

Hai kết quả này cho những phép thử nhanh để chỉ ra rằng một đồ thị không tồn tại. Một đồ thị với các bậc $3, 3, 3, 3, 3, 3, 3$ sẽ có $21/2$ cạnh, nên không có đồ thị 3-chính quy nào trên 7 đỉnh. Tổng quát, một đồ thị $k$-chính quy trên $n$ đỉnh có $nk/2$ cạnh, nên $nk$ phải chẵn.

::: corollary cor:graph-average-degree (Bậc trung bình)
Một đồ thị có $n \ge 1$ đỉnh và $m$ cạnh có bậc trung bình là $2m/n$, và $\delta(G) \le 2m/n \le \Delta(G)$.
:::

::: proof
Trung bình của $n$ bậc bằng tổng của chúng chia cho $n$, tức là $2m/n$ theo @thm:handshake. Một giá trị trung bình nằm giữa số nhỏ nhất và số lớn nhất trong các số đó.
:::

::: lean cor:graph-average-degree
:::

::: example ex:graph-polyhedron-faces (Các đỉnh của một khối đa diện)
Một khối đa diện có 12 đỉnh, và tại mỗi đỉnh có 5 cạnh gặp nhau. Đồ thị gồm các đỉnh và các cạnh của nó là đồ thị 5-chính quy trên 12 đỉnh, nên có $12 \cdot 5 / 2 = 30$ cạnh. Đó là khối hai mươi mặt đều. Theo phép đếm trên, không có khối đa diện nào có 7 đỉnh với 3 cạnh tại mỗi đỉnh.
:::

## Dãy bậc

Một danh sách $(d_1, d_2, \dots, d_n)$ các số nguyên với $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ là [khả đồ thị]{.idx} khi nó là dãy bậc của một đồ thị nào đó. Bổ đề bắt tay cho một điều kiện: tổng phải là số chẵn. Điều kiện thứ hai là $d_1 \le n - 1$, vì một đỉnh có nhiều nhất $n - 1$ đỉnh kề. Hai điều kiện này chưa đủ. Danh sách $(3, 3, 1, 1)$ có tổng chẵn và không có số hạng nào lớn hơn 3, nhưng nó không khả đồ thị. Hai đỉnh bậc 3 kề với mọi đỉnh khác, nên mỗi đỉnh trong hai đỉnh cuối có ít nhất 2 đỉnh kề, chứ không phải 1.

Havel năm 1955 và Hakimi năm 1962 đã tìm ra một phép thử luôn cho câu trả lời đúng [@havel1955; @hakimi1962]. Ý tưởng là bỏ đi một đỉnh có bậc lớn nhất và xem các bậc còn lại phải trở thành bao nhiêu.

::: theorem thm:graph-havel-hakimi (Havel-Hakimi)
Cho $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ với $n \ge 2$ và $d_1 \le n - 1$. Gọi $d'$ là danh sách $n - 1$ số nhận được từ $(d_2, \dots, d_n)$ khi ta trừ đi 1 ở mỗi số trong $d_1$ số hạng đầu tiên $d_2, \dots, d_{d_1 + 1}$. Khi đó $d$ là khả đồ thị khi và chỉ khi $d'$ là khả đồ thị.
:::

::: proof
Giả sử $d'$ là khả đồ thị, tức là dãy bậc của một đồ thị $H$ trên các đỉnh $v_2, \dots, v_n$, trong đó $v_i$ có bậc $d_i - 1$ với $2 \le i \le d_1 + 1$ và có bậc $d_i$ với $i > d_1 + 1$. Thêm một đỉnh mới $v_1$ và nối nó với $v_2, \dots, v_{d_1 + 1}$. Đồ thị mới có các bậc $d_1, d_2, \dots, d_n$.

Ngược lại, giả sử $d$ là khả đồ thị. Trong tất cả các đồ thị trên các đỉnh $v_1, \dots, v_n$ với $\deg(v_i) = d_i$ với mọi $i$, chọn một đồ thị $G$ mà trong đó $v_1$ có nhiều đỉnh kề nhất có thể trong tập $S = \{v_2, \dots, v_{d_1 + 1}\}$. Ta chứng minh $N(v_1) = S$. Nếu không, vì $\lvert N(v_1) \rvert = d_1 = \lvert S \rvert$, có một đỉnh $v_i \in S$ không kề với $v_1$, và một đỉnh $v_j \notin S$, $j \ge 2$, kề với $v_1$. Vì $i < j$ nên $d_i \ge d_j$.

Đặt $A = N(v_i) \setminus \{v_j\}$ và $B = N(v_j) \setminus \{v_i\}$. Nếu $v_i v_j$ là một cạnh thì mỗi tập mất một phần tử, còn nếu không thì không tập nào mất phần tử nào. Trong cả hai trường hợp, $\lvert A \rvert - \lvert B \rvert = d_i - d_j \ge 0$. Đỉnh $v_1$ thuộc $B$ và không thuộc $A$. Một tập $A$ có số phần tử không ít hơn $B$ không thể là tập con của $B$ khi $B$ có một phần tử nằm ngoài $A$. Vậy có một đỉnh $w \in A \setminus B$: nó kề với $v_i$, không kề với $v_j$, và khác $v_1$ lẫn $v_j$.

Bây giờ bỏ các cạnh $v_1 v_j$ và $v_i w$, rồi thêm các cạnh $v_1 v_i$ và $v_j w$. Hai cạnh mới trước đó chưa phải là cạnh, nên kết quả là một đồ thị. Mỗi đỉnh $v_1, v_i, v_j, w$ mất một cạnh và được thêm một cạnh, nên mọi bậc giữ nguyên. Nhưng giờ $v_1$ có thêm một đỉnh kề trong $S$. Điều này mâu thuẫn với cách chọn $G$. Vậy $N(v_1) = S$, và $G - v_1$, đồ thị nhận được khi bỏ $v_1$ cùng các cạnh của nó, có dãy bậc $d'$ sau khi sắp xếp.
:::

::: lean thm:graph-havel-hakimi
:::

Định lý này trở thành một thuật toán. Sắp xếp danh sách, bỏ đi số hạng đầu tiên $k$, trừ đi 1 ở $k$ số hạng tiếp theo, rồi lặp lại. Danh sách là khả đồ thị khi ta đi tới một danh sách toàn số 0, và không khả đồ thị khi có một số hạng trở thành số âm hoặc khi $k$ lớn hơn số các số hạng còn lại.

::: algorithm alg:havel-hakimi (Danh sách có khả đồ thị không?)
1. lặp lại:
2. $\quad$ sắp xếp danh sách theo thứ tự giảm dần
3. $\quad$ nếu danh sách rỗng hoặc số hạng đầu tiên bằng 0, dừng: danh sách là khả đồ thị
4. $\quad$ bỏ số hạng đầu tiên $k$; nếu còn lại ít hơn $k$ số hạng, dừng: không khả đồ thị
5. $\quad$ trừ đi 1 ở mỗi số trong $k$ số hạng đầu tiên; nếu có số trở thành số âm, dừng: không khả đồ thị
:::

::: lean alg:havel-hakimi
:::

```go file=examples/D1/havelhakimi/havelhakimi.go region=havel-hakimi
for {
    sort.Sort(sort.Reverse(sort.IntSlice(d))) // the largest degree first
    if len(d) == 0 || d[0] == 0 {
        return true // no degree is left: the graph with no edges
    }
    k := d[0]
    d = d[1:] // take away a vertex of the largest degree k
    if k > len(d) {
        return false // too few other vertices
    }
    for i := 0; i < k; i++ {
        d[i]-- // join it to the k vertices of the next largest degrees
        if d[i] < 0 {
            return false
        }
    }
}
```

::: example ex:graph-hh-run (Hai lần chạy)
Lấy $(3, 3, 2, 2, 2)$. Bỏ 3 và trừ đi 1 ở ba số hạng tiếp theo: $(2, 1, 1, 2)$, sắp xếp lại thành $(2, 2, 1, 1)$. Bỏ 2: $(1, 0, 1)$, sắp xếp lại thành $(1, 1, 0)$. Bỏ 1: $(0, 0)$. Toàn số 0, nên danh sách là khả đồ thị. Giờ lấy $(4, 4, 4, 1, 1)$. Bỏ 4: $(3, 3, 0, 0)$. Bỏ 3: ba số hạng phải giảm đi 1, và hai trong số đó là 0, nên mỗi số trở thành $-1$. Danh sách không khả đồ thị.
:::

Hàm `Realize` trong `examples/D1/havelhakimi` làm theo đúng các bước đó nhưng giữ lại tên của các đỉnh. Mỗi bước thêm các cạnh từ đỉnh bị bỏ đi tới $k$ đỉnh bị giảm 1, nên phần đầu của chứng minh dựng được đồ thị. Các bài kiểm thử so sánh kết quả với danh sách tất cả các đồ thị khi $n \le 6$, và với phép thử Erdős-Gallai của @exr:graph-erdos-gallai khi $n \le 9$.

::: pitfall pit:graph-sort-each-step (Sắp xếp lại ở mỗi bước)
Định lý bỏ đi một đỉnh có bậc lớn nhất và giảm các bậc lớn nhất tiếp theo. Sau một bước, danh sách có thể không còn đúng thứ tự, như $(2, 1, 1, 2)$ ở trên, và phải được sắp xếp lại. Giảm nhầm số hạng có thể biến một danh sách khả đồ thị thành một danh sách không khả đồ thị.
:::

::: check chk:graph-handshake
1. Một đồ thị có các bậc $4, 3, 3, 2, 2, 2$. Đồ thị đó có bao nhiêu cạnh?
2. Có đồ thị nào có 5 đỉnh bậc 3 và một số đỉnh bậc 2 không?
3. Hãy chạy @alg:havel-hakimi trên $(3, 3, 3, 3)$ và trên $(3, 3, 1, 1)$.
:::
