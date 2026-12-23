---
title: "Cây và tập con"
source: content/D12-algorithms/08-dynamic-programming/06-dyp-trees-subsets.md
source_hash: "be32881d"
translator: agent
reviewed_by: ""
---

## Tập độc lập trong cây

Một tập độc lập của một đồ thị là một tập đỉnh không có cạnh nào giữa hai đỉnh của nó (@def:col-clique-independent). Tìm một tập lớn nhất là khó với đồ thị tổng quát: Chương 12 chứng minh rằng bài toán là NP-đầy đủ. Trong một cây, nó mất $O(n)$ bước, vì các cây con là các bài toán con.

Chọn gốc của cây tại một đỉnh $r$, và với mỗi đỉnh $v$ cho $T_v$ là cây con gồm $v$ và các hậu duệ của nó. Một tập độc lập tốt nhất của $T_v$ hoặc chứa $v$ hoặc không, và hai trường hợp cần những điều khác nhau từ các con. Cho $\operatorname{in}(v)$ là kích thước lớn nhất của một tập độc lập của $T_v$ chứa $v$, và $\operatorname{out}(v)$ là kích thước lớn nhất của một tập độc lập không chứa nó.

::: proposition prop:dyp-tree-independent (Tập độc lập của một cây) {lean="none: phát biểu dùng các cây có gốc cùng các cây con của chúng, mà thư viện này chưa phát biểu"}
Với một đỉnh $v$ có các con $u_1, \dots, u_k$,
$$
\operatorname{in}(v) = 1 + \sum_{t=1}^{k} \operatorname{out}(u_t), \qquad \operatorname{out}(v) = \sum_{t=1}^{k} \max\bigl(\operatorname{in}(u_t), \operatorname{out}(u_t)\bigr),
$$
với $\operatorname{in}(v) = 1$ và $\operatorname{out}(v) = 0$ cho một lá. Một tập độc lập lớn nhất của cây có kích thước $\max(\operatorname{in}(r), \operatorname{out}(r))$, và mọi giá trị mất $O(n)$ bước.
:::

::: proof
Các cạnh của $T_v$ là các cạnh từ $v$ tới các con của nó và các cạnh bên trong các cây con $T_{u_t}$. Vậy một tập $I \subseteq T_v$ là độc lập đúng khi mỗi phần $I \cap T_{u_t}$ là độc lập, và, nếu $v \in I$, không con $u_t$ nào nằm trong $I$. Nếu $v \in I$, các phần là các tập độc lập của các $T_{u_t}$ không chứa $u_t$, và chúng có thể được chọn độc lập với nhau. Vậy kích thước lớn nhất là $1 + \sum \operatorname{out}(u_t)$. Nếu $v \notin I$, mỗi phần là một tập độc lập bất kỳ của $T_{u_t}$, có kích thước nhiều nhất $\max(\operatorname{in}(u_t), \operatorname{out}(u_t))$, và các phần tốt nhất gộp lại là độc lập. Một cây có $n$ đỉnh có $n - 1$ cạnh, nên các tổng qua mọi $v$ có tất cả $n - 1$ số hạng.
:::

Các giá trị phải được tính từ các lá trở lên, sao cho các con đứng trước cha của chúng. Hàm Go trước hết liệt kê các đỉnh theo thứ tự của một phép tìm kiếm từ gốc, và sau đó duyệt danh sách theo chiều ngược lại. Để tìm chính tập đó, đi xuống từ gốc: lấy $r$ nếu $\operatorname{in}(r) \ge \operatorname{out}(r)$, và tại mỗi con của một đỉnh trong tập, bỏ qua con đó. Tại mỗi con của một đỉnh không thuộc tập, thực hiện lại cùng phép so sánh.

```go file=examples/D12/dynprog/tree.go region=tree-independent
for k := n - 1; k >= 0; k-- { // children before parents
    v := order[k]
    in[v] = 1
    for _, u := range adj[v] {
        if u != parent[v] {
            in[v] += out[u]
            out[v] += max(in[u], out[u])
        }
    }
}
```

@fig:dyp-tree-independent cho thấy các giá trị cho một cây có 12 đỉnh. Cùng hai giá trị cho mỗi đỉnh vẫn dùng được với các trọng số trên các đỉnh, khi một tổng trọng số thay cho số đếm. Chúng cũng dùng được cho nhiều bài toán khác trên cây, chẳng hạn phủ đỉnh nhỏ nhất và tập trội nhỏ nhất, với thêm một vài giá trị cho mỗi đỉnh (@exr:dyp-path-independent).

::: figure fig:dyp-tree-independent {fig=d12-dyp-tree-independent width=0.85}
Một cây trên 12 đỉnh với cặp $\operatorname{in}(v)/\operatorname{out}(v)$ tại mỗi đỉnh. Tại gốc, cả hai giá trị là 7. Tập độc lập lớn nhất $\{a, e, g, h, i, j, k\}$, tìm được bằng việc đi xuống từ gốc, có màu nhấn.
:::

## Bài toán người du lịch

Trong **bài toán người du lịch**, đầu vào là $n$ thành phố $0, 1, \dots, n - 1$ và một khoảng cách $d(i, j) \ge 0$ cho mỗi cặp có thứ tự. Một lộ trình thăm mỗi thành phố một lần và trở về điểm xuất phát, nên nó là một chu trình Hamilton (@def:hamiltonian-cycle) của đồ thị đầy đủ. Mục tiêu là một lộ trình có tổng độ dài nhỏ nhất. Một lộ trình có thể bắt đầu tại thành phố 0, nên có $(n - 1)!$ lộ trình cần thử, hơn $10^{17}$ với $n = 20$.

Các bài toán con của Bellman và của Held và Karp ghi nhớ tập các thành phố đã thăm và thành phố nơi đường đi đang đứng, nhưng không ghi nhớ thứ tự các lần thăm [@bellman1962; @held1962]. Với một tập $S \subseteq \{1, \dots, n - 1\}$ và một thành phố $j \in S$, cho $C(S, j)$ là độ dài nhỏ nhất của một đường đi bắt đầu tại 0, thăm mỗi thành phố của $S$ một lần, và kết thúc tại $j$.

::: theorem thm:dyp-held-karp (Thuật toán Bellman-Held-Karp) {lean="none: thư viện này chưa phát biểu bài toán người du lịch và bảng của nó theo các tập con"}
$C(\{j\}, j) = d(0, j)$, và với $|S| \ge 2$ và $j \in S$,
$$
C(S, j) = \min_{i \in S \setminus \{j\}} \bigl(C(S \setminus \{j\}, i) + d(i, j)\bigr).
$$
Độ dài nhỏ nhất của một lộ trình là $\min_{j} \bigl(C(\{1, \dots, n-1\}, j) + d(j, 0)\bigr)$. @alg:dyp-held-karp tính nó trong $O(2^n n^2)$ bước và bộ nhớ $O(2^n n)$.
:::

::: proof
Một đường đi từ 0 qua $S$ kết thúc tại $j$, với $|S| \ge 2$, có một thành phố $i \in S \setminus \{j\}$ ngay trước $j$. Phần của nó tới $i$ là một đường đi từ 0 qua $S \setminus \{j\}$ kết thúc tại $i$, và mọi đường đi như vậy có thể được kéo dài bằng cung từ $i$ tới $j$. Vậy độ dài nhỏ nhất là giá trị nhỏ nhất theo $i$ của đường đi tốt nhất tới $i$ cộng $d(i, j)$. Một lộ trình là một đường đi qua toàn bộ $\{1, \dots, n-1\}$ kết thúc tại một $j$ nào đó, theo sau bởi cung từ $j$ trở về 0. Có ít hơn $2^{n-1} n$ cặp $(S, j)$, và mỗi cặp lấy giá trị nhỏ nhất qua ít hơn $n$ thành phố.
:::

::: algorithm alg:dyp-held-karp (Bellman-Held-Karp)
Đầu vào: các khoảng cách $d(i, j)$ với $0 \le i, j < n$, với $n \ge 2$.

1. với $j = 1, \dots, n - 1$: đặt $C(\{j\}, j) = d(0, j)$
2. với $s = 2, \dots, n - 1$, với mỗi $S \subseteq \{1, \dots, n-1\}$ có $|S| = s$, với mỗi $j \in S$:
3. $\quad$ tính $C(S, j)$ theo @thm:dyp-held-karp
4. trả về $\min_j \bigl(C(\{1, \dots, n-1\}, j) + d(j, 0)\bigr)$
:::

Hàm Go lưu một tập dưới dạng một mặt nạ bit, trong đó bit $j - 1$ đại diện cho thành phố $j$. Một tập con của $S$ có mặt nạ nhỏ hơn $S$, nên một vòng lặp qua các mặt nạ theo thứ tự tăng dần tìm được mỗi $C(S \setminus \{j\}, i)$ trước khi nó cần đến.

```go file=examples/D12/dynprog/heldkarp.go region=held-karp
c := make([][]int, full) // c[S][j]: the shortest path from 0 through S that ends at j in S
for s := range c {
    c[s] = make([]int, n)
    for j := range c[s] {
        c[s][j] = inf
    }
}
for j := 1; j < n; j++ {
    c[1<<(j-1)][j] = d[0][j]
}
for s := 1; s < full; s++ { // subsets in increasing order, so subsets come first
    if bits.OnesCount(uint(s)) < 2 {
        continue
    }
    for j := 1; j < n; j++ {
        if s&(1<<(j-1)) == 0 {
            continue
        }
        r := s &^ (1 << (j - 1)) // S without j
        for i := 1; i < n; i++ {
            if r&(1<<(i-1)) != 0 && c[r][i]+d[i][j] < c[s][j] {
                c[s][j] = c[r][i] + d[i][j]
            }
        }
    }
}
```

@fig:dyp-held-karp cho thấy các tập con cho năm thành phố dưới dạng một dàn. Bảng có 32 trạng thái, so với $4! = 24$ lộ trình. Với $n$ nhỏ, các lộ trình ít hơn, nhưng với $n = 20$, bảng có $19 \cdot 2^{18}$, khoảng $5 \cdot 10^6$, trạng thái và mất khoảng $10^8$ bước, so với hơn $10^{17}$ lộ trình. Thời gian $O(2^n n^2)$ vẫn là hàm mũ. Chương 12 cho thấy bài toán người du lịch là NP-khó, và với các khoảng cách tổng quát, chưa biết thuật toán nào chạy trong $O(c^n)$ bước với một hằng số $c < 2$.

::: figure fig:dyp-held-karp {fig=d12-dyp-held-karp width=0.9}
16 tập con của các thành phố $\{1, 2, 3, 4\}$ cho một bài toán với năm thành phố, theo kích thước, với số trạng thái $(S, j)$ của mỗi tập. Chuỗi $\{3\}$, $\{3, 4\}$, $\{2, 3, 4\}$, $\{1, 2, 3, 4\}$, có màu nhấn, mang các giá trị $C = 5, 9, 14, 18$ của lộ trình tốt nhất $0, 3, 4, 2, 1, 0$, có độ dài 21.
:::

::: check chk:dyp-trees-subsets
1. Tìm $\operatorname{in}$ và $\operatorname{out}$ cho một đường đi có năm đỉnh, với gốc tại một đầu.
2. Bảng của @thm:dyp-held-karp có bao nhiêu trạng thái $(S, j)$ với $n$ thành phố?
3. Tại sao trạng thái $(S, j)$ cần thành phố cuối $j$, mà không chỉ tập $S$?
:::
