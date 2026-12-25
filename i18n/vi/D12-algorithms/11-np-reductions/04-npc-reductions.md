---
title: "Phép quy dẫn thời gian đa thức"
source: content/D12-algorithms/11-np-reductions/04-npc-reductions.md
source_hash: "623d2aa1"
translator: agent
reviewed_by: ""
---

## Phép quy dẫn

Một phép quy dẫn giải một bài toán bằng một thuật toán cho một bài toán khác. Chương 9 quy bài toán cặp ghép hai phía về luồng cực đại. Chương này dùng dạng quy dẫn đơn giản nhất: một phép dịch các thể hiện giữ nguyên câu trả lời.

::: definition def:npc-reduction (Phép quy dẫn thời gian đa thức)
Một **phép quy dẫn thời gian đa thức** từ một bài toán quyết định $A$ tới một bài toán quyết định $B$ là một hàm $f: \{0, 1\}^* \to \{0, 1\}^*$ mà một máy tính được trong thời gian đa thức, sao cho với mọi $x$
$$
x \in A \iff f(x) \in B .
$$
Nếu có một hàm như vậy, viết $A \le_p B$.
:::

::: lean def:npc-reduction
:::

@fig:npc-reduction vẽ định nghĩa này. Để chứng minh rằng $f$ là một phép quy dẫn, cần chỉ ra ba điều: $f$ mất thời gian đa thức; một thể hiện có đi tới một thể hiện có; và một thể hiện không đi tới một thể hiện không. Điều cuối thường được chỉ ra ở dạng phản đảo: nếu $f(x) \in B$, thì $x \in A$. Phép quy dẫn không cần biết liệu $x \in A$ hay không. Nó chỉ dựng $f(x)$.

::: figure fig:npc-reduction {fig=d12-npc-reduction width=0.85}
Một phép quy dẫn $f$ từ $A$ tới $B$. Nó gửi mỗi thể hiện có của $A$ tới một thể hiện có của $B$, được tô bóng, và mỗi thể hiện không tới một thể hiện không. Nó không cần là đơn ánh hay toàn ánh.
:::

$A \le_p B$ nói rằng $A$ không khó hơn $B$, sai khác một đa thức. Hai quy tắc dưới đây làm điều này chính xác.

::: theorem thm:npc-reduction-transitive (Các phép quy dẫn hợp thành được) {lean="none: chứng minh hợp thành hai máy, mà Mathlib không có phép hợp thành các máy với nhiều ngăn xếp"}
Nếu $A \le_p B$ và $B \le_p C$, thì $A \le_p C$.
:::

::: proof
Cho $f$ và $g$ là các phép quy dẫn, được tính trong nhiều nhất $p(n)$ và $q(n)$ bước trên các đầu vào độ dài $n$, với các đa thức $p$ và $q$ có hệ số không âm. Một máy viết nhiều nhất một ký hiệu trong mỗi bước, nên $|f(x)| \le |x| + p(|x|)$. Tính $g(f(x))$ bằng cách chạy máy thứ nhất rồi máy thứ hai. Việc này mất nhiều nhất $p(n) + q(n + p(n))$ bước, một đa thức theo $n = |x|$. Và $x \in A \iff f(x) \in B \iff g(f(x)) \in C$.
:::

::: proposition prop:npc-p-closed (P và NP đóng dưới phép quy dẫn) {lean="none: chứng minh hợp thành hai máy, mà Mathlib không có phép hợp thành các máy với nhiều ngăn xếp"}
Cho $A \le_p B$. Nếu $B \in \mathrm{P}$, thì $A \in \mathrm{P}$. Nếu $B \in \mathrm{NP}$, thì $A \in \mathrm{NP}$.
:::

::: proof
Cho $f$ là phép quy dẫn. Nếu một máy quyết định $B$ trong thời gian đa thức, thì việc tính $f(x)$ rồi chạy máy đó trên nó quyết định $A$, với cận thời gian của chứng minh của @thm:npc-reduction-transitive. Nếu $V$ và $p$ tạo thành một bộ kiểm chứng cho $B$, cho $V'(x, y) = V(f(x), y)$, với đa thức $p'(n) = p(n + r(n))$, trong đó $r$ chặn thời gian của $f$ và cả hai đa thức có hệ số không âm. Khi đó $x \in A$ khi và chỉ khi $f(x) \in B$, khi và chỉ khi có một $y$ với $|y| \le p(|f(x)|) \le p'(|x|)$ có $V(f(x), y) = 1$.
:::

Vậy nếu $A \le_p B$ và $A$ không thuộc P, thì $B$ không thuộc P. Các phép quy dẫn chuyển độ khó theo chiều xuôi và thuật toán theo chiều ngược.

## Tập độc lập, clique và phủ đỉnh

Các phép quy dẫn đầu tiên đến từ D1. Một tập $S$ các đỉnh là độc lập trong $G$ khi không có hai đỉnh nào của nó kề nhau. Trong đồ thị bù $\overline G$, hai đỉnh phân biệt kề nhau khi và chỉ khi chúng không kề nhau trong $G$ (@def:complement-graph). Vậy $S$ độc lập trong $G$ khi và chỉ khi $S$ là một clique của $\overline G$.

::: proposition prop:npc-independent-clique (Tập độc lập và clique)
Ánh xạ $(G, k) \mapsto (\overline G, k)$ là một phép quy dẫn thời gian đa thức từ INDEPENDENT-SET tới CLIQUE, và cũng từ CLIQUE tới INDEPENDENT-SET.
:::

::: proof
$G$ có một tập độc lập gồm $k$ đỉnh khi và chỉ khi $\overline G$ có một clique gồm $k$ đỉnh, theo nhận xét ở trên. Đồ thị bù của đồ thị bù là $G$, nên điều tương tự đúng khi đổi vai trò. Việc lật các phần tử ngoài đường chéo của ma trận kề mất $O(n^2)$ bước.
:::

::: lean prop:npc-independent-clique
:::

@fig:npc-complement cho thấy một ví dụ. Hàm Go chỉ có một dòng.

::: figure fig:npc-complement {fig=d12-npc-complement width=0.8}
Trái: một đồ thị $G$, chu trình 6 đỉnh với một dây cung, và tập độc lập $\{0, 2, 4\}$. Phải: đồ thị bù $\overline G$, trong đó cùng tập này là một tam giác. Cả hai đều lớn nhất trong loại của chúng, có kích thước 3.
:::

```go file=examples/D12/np/reduce.go region=reduce-independent-clique
return g.Complement(), k
```

Một [[vertex-cover|phủ đỉnh]] của $G$ là một tập $C$ các đỉnh gặp mọi cạnh (@def:vertex-cover). Cho VERTEX-COVER là tập các cặp $(G, k)$ sao cho $G$ có một phủ đỉnh gồm nhiều nhất $k$ đỉnh.

::: proposition prop:npc-cover-independent (Phủ đỉnh và tập độc lập)
Một tập $S$ các đỉnh của $G$ là độc lập khi và chỉ khi $V \setminus S$ là một phủ đỉnh. Vậy $(G, k) \mapsto (G, n - k)$ là một phép quy dẫn thời gian đa thức từ INDEPENDENT-SET tới VERTEX-COVER, và theo chiều ngược lại, trong đó $n$ là số đỉnh.
:::

::: proof
$S$ là độc lập khi và chỉ khi không cạnh nào có cả hai đầu trong $S$, tức là mọi cạnh có một đầu trong $V \setminus S$. Vậy $G$ có một tập độc lập gồm $k$ đỉnh khi và chỉ khi nó có một phủ đỉnh gồm $n - k$ đỉnh. Một phủ có ít đỉnh hơn có thể làm lớn hơn bằng cách thêm đỉnh, nên “nhiều nhất $n - k$” cho cùng câu trả lời. Ánh xạ tính $n - k$ và sao chép $G$.
:::

::: lean prop:npc-cover-independent
:::

Các phép thử kiểm tra cả hai mệnh đề trên mọi đồ thị có nhiều nhất 6 đỉnh, bằng một phép tìm kiếm qua mọi tập con.

## Đường đi và chu trình Hamilton

Một đường đi Hamilton của $G$ là một đường đi qua mỗi đỉnh một lần. Cho HAM-PATH là tập các đồ thị có một đường đi như vậy. Một đường đi là một chu trình bỏ đi cạnh khép kín của nó, nên một đỉnh mới có thể khép nó lại.

::: proposition prop:npc-path-cycle (Đường đi và chu trình Hamilton) {lean="none: chứng minh biến một đường đi Hamilton thành một chu trình qua đỉnh mới và ngược lại, và chứng minh này dài"}
Với một đồ thị $G$ có $n \ge 2$ đỉnh, cho $G^+$ là $G$ cùng với một đỉnh mới $z$ nối với mọi đỉnh của $G$. Khi đó $G$ có một đường đi Hamilton khi và chỉ khi $G^+$ có một chu trình Hamilton. Vậy HAM-PATH $\le_p$ HAM-CYCLE.
:::

::: proof
Nếu $v_1, \dots, v_n$ là một đường đi Hamilton của $G$, thì $z, v_1, \dots, v_n, z$ là một chu trình Hamilton của $G^+$, vì $z$ kề với $v_1$ và với $v_n$. Nó có $n + 1 \ge 3$ đỉnh. Ngược lại, một chu trình Hamilton của $G^+$ đi qua $z$ một lần, dưới dạng $\dots, v_1, z, v_n, \dots$. Bỏ $z$ và hai cạnh của nó. Phần còn lại là một đường đi qua mọi đỉnh của $G$, chỉ với các cạnh của $G$.

Với phép quy dẫn, cho $f(G) = G^+$ khi $n \ge 2$. Một đồ thị có nhiều nhất một đỉnh có một đường đi Hamilton, đường đi rỗng hoặc đỉnh duy nhất, và $f$ gửi nó tới một thể hiện có cố định, tam giác. Việc dựng $G^+$ mất $O(n^2)$ bước.
:::

```go file=examples/D12/np/reduce.go region=reduce-path-cycle
n := len(g)
h := NewGraph(n+1, nil)
for u := 0; u < n; u++ {
    copy(h[u], g[u])
    h[u][n], h[n][u] = true, true // the new vertex n sees every vertex
}
return h
```

@fig:npc-path-cycle cho thấy cách dựng. Một phép quy dẫn theo chiều kia, từ chu trình về đường đi, cũng tồn tại, và nó cần cẩn thận hơn. Chương 12 chứng minh rằng cả hai bài toán là NP-đầy đủ, và khi đó mỗi bài toán quy dẫn được về bài toán kia theo @thm:npc-complete-in-p.

::: figure fig:npc-path-cycle {fig=d12-npc-path-cycle width=0.7}
Một đồ thị $G$ trên các đỉnh 0 tới 4, với đường đi Hamilton 0, 1, 2, 3, 4 có màu nhấn. Đỉnh 0 có một đỉnh kề, nên $G$ không có chu trình Hamilton. Đỉnh mới $z$ được nối với mọi đỉnh bằng các cạnh nét đứt, và các cạnh $z0$ và $z4$ khép đường đi thành một chu trình Hamilton của $G^+$.
:::

::: check chk:npc-reductions
1. Phép quy dẫn của @prop:npc-independent-clique cho ra gì với đồ thị đầy đủ $K_4$ và $k = 2$? Câu trả lời có phải là có không?
2. Một đồ thị có 10 đỉnh, và tập độc lập lớn nhất của nó có 4 đỉnh. Kích thước của phủ đỉnh nhỏ nhất của nó là bao nhiêu?
3. Vì sao @prop:npc-path-cycle thất bại với một đồ thị có một đỉnh nếu không có trường hợp đặc biệt?
:::
