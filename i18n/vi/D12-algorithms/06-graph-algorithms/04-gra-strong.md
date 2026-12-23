---
title: "Thành phần liên thông mạnh"
source: content/D12-algorithms/06-graph-algorithms/04-gra-strong.md
source_hash: "5130039e"
translator: agent
reviewed_by: ""
---

Trong ví dụ xuyên suốt của @sec:gra-dfs, các đỉnh $a, b, c$ tới được lẫn nhau, và $d, e, f$ cũng vậy, $g, h$ cũng vậy. Nhưng $d$ không tới được $a$. Ba nhóm này là các thành phần liên thông mạnh của đồ thị. Bên trong một nhóm, mọi đỉnh tới được mọi đỉnh khác, và giữa các nhóm, các cung chỉ đi theo một chiều.

::: definition def:gra-strong-component (Thành phần liên thông mạnh)
Hai đỉnh $u$ và $v$ của một đồ thị có hướng là tới được lẫn nhau, viết là $u \leftrightarrow v$, nếu $u$ tới được $v$ và $v$ tới được $u$. Các thành phần liên thông mạnh của đồ thị là các lớp của quan hệ $\leftrightarrow$. Đồ thị là liên thông mạnh nếu nó chỉ có một thành phần liên thông mạnh.
:::

::: lean def:gra-strong-component
:::

Quan hệ $\leftrightarrow$ là một [[equivalence-relation|quan hệ tương đương]] (@def:equivalence-relation), nên các lớp của nó chia các đỉnh. Nó có tính phản xạ, vì hành trình độ dài 0 đi từ $u$ tới $u$. Nó đối xứng theo định nghĩa. Nó có tính bắc cầu, vì một hành trình từ $u$ tới $v$ tiếp theo bởi một hành trình từ $v$ tới $w$ là một hành trình từ $u$ tới $w$, và điều tương tự đúng cho chiều về. @sec:gra-lean kiểm tra chứng minh này trong Lean. Mỗi đỉnh trên một hành trình từ $u$ tới $v$, trong đó $u \leftrightarrow v$, nằm trong lớp của $u$: nó tới được $v$ và do đó tới được $u$, và $u$ tới được nó.

::: proposition prop:gra-component-graph (Đồ thị thành phần)
Cho $G$ là một đồ thị có hướng. Đồ thị thành phần có một đỉnh cho mỗi thành phần liên thông mạnh của $G$, và một cung $(C, C')$ khi $C \ne C'$ và một cung nào đó của $G$ đi từ $C$ tới $C'$. Nó không chu trình. Trong một lần tìm kiếm theo chiều sâu trên $G$, cho $f(C)$ là thời điểm kết thúc lớn nhất của một đỉnh của $C$. Khi đó mỗi cung $(C, C')$ của đồ thị thành phần có $f(C) > f(C')$.
:::

::: proof
Một chu trình $C_1, \dots, C_k, C_1$ của đồ thị thành phần sẽ cho các hành trình từ mọi đỉnh của $C_1$ tới mọi đỉnh của $C_2$ và quay lại. Khi đó $C_1$ và $C_2$ sẽ là một lớp, điều này sai. Vậy đồ thị thành phần không chu trình.

Cho $(x, y)$ là một cung của $G$ với $x \in C$ và $y \in C'$. Cho $z$ là đỉnh của $C \cup C'$ mà phép tìm kiếm phát hiện đầu tiên. Nếu $z \in C$, thì tại thời điểm $d(z)$ mọi đỉnh của $C$ và $C'$ đều màu trắng. Mỗi đỉnh trong số đó tới được từ $z$ bằng một đường đi bên trong $C$, có thể tiếp theo bởi cung $(x, y)$ và một đường đi bên trong $C'$. Theo @thm:gra-white-path, chúng đều là hậu duệ của $z$, nên $f(z) = f(C)$ lớn hơn mọi thời điểm kết thúc trong $C'$. Nếu $z \in C'$, thì theo cùng lập luận, mọi đỉnh của $C'$ là hậu duệ của $z$, và $f(z) = f(C')$. Không đỉnh nào của $C$ tới được từ $z$, vì nếu không thì $C'$ sẽ tới được $C$ và hai thành phần sẽ là một lớp. Vậy các đỉnh của $C$ không phải là hậu duệ của $z$, và chúng màu trắng tại thời điểm $d(z)$. Theo @lem:gra-parenthesis, các khoảng của chúng bắt đầu sau $f(z)$, nên $f(C) > f(z) = f(C')$.
:::

::: lean prop:gra-component-graph
:::

## Thuật toán của Kosaraju và Sharir

Đỉnh có thời điểm kết thúc lớn nhất nằm trong một thành phần $C$ mà không cung nào từ một thành phần khác đi vào. Trong đồ thị ngược $G^R$, không cung nào rời $C$. Vậy một lần tìm kiếm trên $G^R$ từ đỉnh này tìm ra đúng $C$. **Thuật toán Kosaraju-Sharir** lặp lại bước này.

::: algorithm alg:gra-kosaraju (Thuật toán Kosaraju-Sharir)
Đầu vào: một đồ thị có hướng $G$ với các danh sách láng giềng ra.

1. chạy @alg:gra-dfs-times trên $G$, và liệt kê các đỉnh theo thứ tự giảm dần của thời điểm kết thúc
2. dựng đồ thị ngược $G^R$, và đặt $k = 0$
3. với mỗi đỉnh $u$ trong danh sách này chưa có thành phần:
4. $\quad$ tìm kiếm trên $G^R$ từ $u$, qua các đỉnh chưa có thành phần
5. $\quad$ gán số thành phần $k$ cho mỗi đỉnh tìm được, và đặt $k = k + 1$
:::

```go file=examples/D12/graphs/scc.go region=kosaraju
func (g *Digraph) Kosaraju() (comp []int, k int) {
    order := g.DFS().Order // the first pass: decreasing finish times
    r := g.Reverse()
    comp = make([]int, g.N())
    for v := range comp {
        comp[v] = -1
    }
    var visit func(u int)
    visit = func(u int) {
        comp[u] = k
        for _, a := range r.Out[u] {
            if comp[a.To] < 0 {
                visit(a.To)
            }
        }
    }
    for _, u := range order { // the second pass, on the reverse digraph
        if comp[u] < 0 {
            visit(u)
            k++
        }
    }
    return comp, k
}
```

::: theorem thm:gra-kosaraju-sharir (Kosaraju và Sharir) {lean="none: chứng minh cần các thời điểm kết thúc của một lần tìm kiếm theo chiều sâu, mà thư viện này chưa phát biểu"}
Các lần tìm kiếm ở dòng 4 tìm ra đúng các thành phần liên thông mạnh của $G$. Các số $0, 1, \dots, k - 1$ mà dòng 5 gán là một thứ tự tôpô của đồ thị thành phần: mỗi cung của $G$ giữa hai thành phần đi tới một số lớn hơn. Thuật toán mất $O(n + m)$ bước.
:::

::: proof
Các đồ thị $G$ và $G^R$ có cùng các thành phần liên thông mạnh, vì việc đảo ngược một hành trình biến một hành trình từ $u$ tới $v$ thành một hành trình từ $v$ tới $u$. Ta chứng minh bằng quy nạp theo $j$ rằng lần tìm kiếm thứ $j$ ở dòng 4 tìm ra đúng một thành phần $C_j$, và rằng $f(C_1) > f(C_2) > \dots$.

Giả sử $j - 1$ lần tìm kiếm đầu tiên đã tìm ra $C_1, \dots, C_{j-1}$. Điểm bắt đầu tiếp theo $u$ là đỉnh có thời điểm kết thúc lớn nhất trong số các đỉnh khác. Cho $C$ là thành phần của nó, nên $f(u) = f(C)$, và $f(C)$ là lớn nhất trong số các thành phần còn lại. Lần tìm kiếm trên $G^R$ từ $u$ tìm ra toàn bộ $C$, vì $C$ liên thông mạnh trong $G^R$ và chưa đỉnh nào của nó có số. Giả sử nó rời $C$ dọc theo một cung $(x, y)$ của $G^R$, với $x \in C$ và $y \in C' \ne C$. Khi đó $(y, x)$ là một cung của $G$, và $f(C') > f(C)$ theo @prop:gra-component-graph. Vậy $C'$ không phải là một thành phần còn lại, và nó là một trong $C_1, \dots, C_{j-1}$. Lần tìm kiếm không đi vào các đỉnh của nó. Vậy lần tìm kiếm tìm ra đúng $C_j = C$.

Với một cung của $G$ từ $C_i$ tới $C_j$ với $i \ne j$, @prop:gra-component-graph cho $f(C_i) > f(C_j)$, và do đó $i < j$. Cả hai lần tìm kiếm và việc dựng $G^R$ mất $O(n + m)$ bước.
:::

Trong ví dụ xuyên suốt, lần tìm kiếm thứ nhất cho thứ tự $g, h, a, b, d, e, f, c$ giảm dần của thời điểm kết thúc. Lần tìm kiếm trên $G^R$ từ $g$ tìm ra $\{g, h\}$, lần tiếp theo từ $a$ tìm ra $\{a, b, c\}$, và lần cuối từ $d$ tìm ra $\{d, e, f\}$. @fig:gra-strong-components cho thấy các thành phần và đồ thị thành phần.

::: figure fig:gra-strong-components {fig=d12-gra-strong-components width=0.9}
Bên trái: ví dụ xuyên suốt với ba thành phần liên thông mạnh được tô màu, đánh số 0, 1, 2 theo thứ tự mà thuật toán Kosaraju-Sharir tìm ra chúng. Bên phải: đồ thị thành phần, với các cung $\{g, h\} \to \{d, e, f\}$ và $\{a, b, c\} \to \{d, e, f\}$. Nó không chu trình, và các cung của nó đi tới các số lớn hơn.
:::

## Thuật toán Tarjan

Thuật toán Tarjan [@tarjan1972] tìm các thành phần bằng một lần tìm kiếm. Đỉnh đầu tiên của một thành phần $C$ mà phép tìm kiếm phát hiện là gốc của nó. Theo @thm:gra-white-path, toàn bộ $C$ nằm dưới gốc trong rừng tìm kiếm. Thuật toán giữ một ngăn xếp các đỉnh mà thành phần của chúng chưa được biết. Nó đánh số các đỉnh $1, 2, \dots$ theo thứ tự phát hiện, và nó tính cho mỗi đỉnh $u$ một liên kết thấp $\mathrm{low}(u)$.

::: algorithm alg:gra-tarjan-scc (Thuật toán Tarjan)
Đầu vào: một đồ thị có hướng với các danh sách láng giềng ra.

1. với mỗi đỉnh $u$ chưa có số, gọi $\mathrm{visit}(u)$, trong đó $\mathrm{visit}(u)$ làm như sau:
2. $\quad$ gán cho $u$ số tiếp theo $\mathrm{index}(u)$, đặt $\mathrm{low}(u) = \mathrm{index}(u)$, và đẩy $u$ vào ngăn xếp
3. $\quad$ với mỗi láng giềng ra $v$ của $u$:
4. $\quad\quad$ nếu $v$ chưa có số: gọi $\mathrm{visit}(v)$, và đặt $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{low}(v))$
5. $\quad\quad$ ngược lại, nếu $v$ ở trên ngăn xếp: đặt $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{index}(v))$
6. $\quad$ nếu $\mathrm{low}(u) = \mathrm{index}(u)$: lấy các đỉnh ra khỏi ngăn xếp cho tới $u$, và các đỉnh này tạo thành một thành phần mới
:::

Thuật toán dựa trên một bất biến. Khi $\mathrm{visit}(u)$ kết thúc, xét các đỉnh vẫn còn trên ngăn xếp mà cây con của $u$ tới được bằng các cung cây tiếp theo bởi một cung khác. Khi đó $\mathrm{low}(u)$ là số nhỏ nhất của một đỉnh như vậy, hoặc là $\mathrm{index}(u)$ nếu số này nhỏ hơn. Từ đó suy ra $\mathrm{low}(u) = \mathrm{index}(u)$ đúng khi $u$ là gốc của thành phần của nó, và khi đó các đỉnh nằm trên $u$ trong ngăn xếp tạo thành thành phần của nó. @exr:gra-tarjan-correct yêu cầu chứng minh. Thuật toán mất $O(n + m)$ bước. Nó chỉ tìm ra một thành phần sau mọi thành phần mà thành phần đó tới được, nên nó đánh số các thành phần theo thứ tự ngược của một thứ tự tôpô. Trên ví dụ xuyên suốt, nó tìm ra $\{d, e, f\}$, rồi $\{a, b, c\}$, rồi $\{g, h\}$. Phép kiểm thử của gói Go kiểm tra trên các đồ thị ngẫu nhiên rằng `Kosaraju` và `TarjanSCC` cho cùng các lớp, và rằng đó là các lớp của tính tới được lẫn nhau.

## Hai literal trong mỗi mệnh đề tuyển

Một công thức 2-thỏa được là một hội của các mệnh đề tuyển $(a \lor b)$, trong đó mỗi $a$ và $b$ là một biến $x_i$ hoặc phủ định $\lnot x_i$ của nó. Câu hỏi là có một phép gán đúng và sai cho các biến làm mọi mệnh đề tuyển đúng không. Mệnh đề tuyển $(a \lor b)$ nói: nếu $a$ sai thì $b$ đúng, và nếu $b$ sai thì $a$ đúng. Đồ thị kéo theo có $2n$ literal làm các đỉnh và có hai cung $(\lnot a, b)$ và $(\lnot b, a)$ cho mỗi mệnh đề tuyển. Một đường đi từ $a$ tới $b$ có nghĩa là $a$ đúng buộc $b$ đúng.

Công thức có một phép gán thỏa mãn đúng khi không biến $x_i$ nào nằm trong cùng một thành phần liên thông mạnh với $\lnot x_i$. Nếu điều này đúng, đánh số các thành phần theo một thứ tự tôpô, và đặt $x_i$ đúng khi thành phần của $x_i$ đứng sau thành phần của $\lnot x_i$. Phép gán này thỏa mãn công thức [@aspvall1979]. @exr:gra-two-sat yêu cầu chứng minh. Hàm `TwoSAT` của gói Go làm việc này bằng `Kosaraju`, trong $O(n + m)$ bước với $m$ mệnh đề tuyển. Phép kiểm thử của nó so sánh câu trả lời với một lần duyệt qua cả $2^n$ phép gán. Với ba literal trong một mệnh đề tuyển, bài toán là NP-đầy đủ, như Chương 12 chỉ ra.

::: check chk:gra-strong
1. Tìm các thành phần liên thông mạnh của đồ thị có các cung $(1, 2), (2, 3), (3, 1), (3, 4), (4, 5), (5, 4)$, và vẽ đồ thị thành phần của nó.
2. Thêm cung $(5, 1)$. Còn lại bao nhiêu thành phần?
3. Viết đồ thị kéo theo của $(x_1 \lor x_2) \land (\lnot x_1 \lor x_2)$. $x_2$ có bắt buộc phải đúng không?
:::
