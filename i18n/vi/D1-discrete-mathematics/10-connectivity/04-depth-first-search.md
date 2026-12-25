---
title: Tìm kiếm theo chiều sâu và cầu
source: content/D1-discrete-mathematics/10-connectivity/04-depth-first-search.md
source_hash: "85b2c14e"
translator: agent
reviewed_by: ""
---

Một người trong mê cung mang theo một cuộn chỉ dùng một chiến lược khác với con sóng của mục trước. Cô ấy cứ đi tiếp chừng nào còn tìm thấy một hành lang chưa dùng tới, và khi bị kẹt, cô ấy lần theo sợi chỉ quay về chỗ gần nhất còn một hành lang mới. Đây là **tìm kiếm theo chiều sâu**. Nó tìm thấy cùng các đỉnh như tìm kiếm theo chiều rộng, nhưng cây của nó có một tính chất mà cây kia không có, và tính chất này tìm ra các cạnh yếu của một đồ thị.

## Phép tìm kiếm

Cách viết ngắn nhất của tìm kiếm theo chiều sâu là một hàm tự gọi chính nó.

::: algorithm alg:dfs (Tìm kiếm theo chiều sâu từ s)
1. gọi $\mathrm{visit}(s)$, trong đó $\mathrm{visit}(u)$ làm như sau:
2. $\quad$ đánh dấu $u$ là đã thấy
3. $\quad$ với mỗi đỉnh kề $v$ của $u$ chưa được thấy:
4. $\quad\quad$ đặt $\mathrm{parent}(v) = u$ và gọi $\mathrm{visit}(v)$
:::

::: lean alg:dfs
:::

```go file=examples/D1/dfs/dfs.go region=dfs
var visit func(u int)
visit = func(u int) {
    seen[u] = true
    order = append(order, u)
    for _, v := range g.Neighbors(u) {
        if !seen[v] {
            parent[v] = u // the edge uv goes into the tree
            visit(v)      // go deeper before the next neighbour of u
        }
    }
}
visit(s)
```

Lời gọi $\mathrm{visit}(v)$ chỉ kết thúc khi mọi đỉnh mà nó có thể đi tới qua các đỉnh chưa thấy trước đó đều đã được thấy. Sau đó vòng lặp tại $u$ tiếp tục với đỉnh kề tiếp theo. Phép tìm kiếm đánh dấu mỗi đỉnh một lần và đọc mỗi danh sách kề một lần, nên thời gian chạy của nó tỉ lệ với $n + m$, như tìm kiếm theo chiều rộng. Nó tìm thấy đúng các đỉnh đi tới được từ $s$, và vì vậy nó cũng tìm ra các thành phần.

Các cạnh cây $v\,\mathrm{parent}(v)$ tạo thành [cây tìm kiếm theo chiều sâu]{.idx}. Ta vẽ cây với $s$ ở trên cùng và mỗi đỉnh nằm dưới đỉnh cha của nó, như trong @fig:dfs-tree. Một đỉnh $a$ là một [tổ tiên]{.idx} của $v$ khi $a$ nằm trên đường đi lên từ $v$ tới $s$ theo các đỉnh cha. Các đỉnh mà $\mathrm{visit}(a)$ đánh dấu là $a$ và các đỉnh nằm dưới nó, tức là các [hậu duệ]{.idx} của nó.

::: figure fig:dfs-tree {fig=d1-dfs-tree width=0.5}
Tìm kiếm theo chiều sâu từ $s$, với các đỉnh kề của mỗi đỉnh được lấy theo thứ tự tăng dần. Các số cho biết thứ tự mà phép tìm kiếm đánh dấu các đỉnh. Các cạnh cây được tô màu. Mỗi cạnh nét đứt nối một đỉnh với một tổ tiên của nó.
:::

::: proposition prop:conn-dfs-ancestor (Không có cạnh chéo)
Cho $T$ là cây của một phép tìm kiếm theo chiều sâu trên một đồ thị liên thông $G$. Với mỗi cạnh $uv$ của $G$, một trong hai đỉnh $u$ và $v$ là tổ tiên của đỉnh kia.
:::

::: proof
Giả sử phép tìm kiếm đánh dấu $u$ trước $v$. Khi $\mathrm{visit}(u)$ bắt đầu, $v$ chưa được thấy. Lời gọi $\mathrm{visit}(u)$ xét đỉnh kề $v$ của nó trước khi kết thúc. Tại thời điểm đó, hoặc $v$ đã được thấy, và khi đó nó đã được đánh dấu trong lúc chạy $\mathrm{visit}(u)$, hoặc nó chưa được thấy, và khi đó $\mathrm{visit}(u)$ gọi $\mathrm{visit}(v)$. Trong cả hai trường hợp $v$ được đánh dấu trong lúc chạy $\mathrm{visit}(u)$, nên $v$ là một hậu duệ của $u$.
:::

::: lean prop:conn-dfs-ancestor
:::

Tìm kiếm theo chiều rộng có tính chất ngược lại: các cạnh không thuộc cây của nó nối các đỉnh trong cùng một lớp hoặc trong hai lớp liền nhau, và không bao giờ nối một đỉnh với một tổ tiên cao hơn từ hai lớp trở lên.

## Cầu

Có những cạnh giữ cho đồ thị gắn kết nhiều hơn những cạnh khác. Trong @fig:components, việc bỏ đi bất kỳ cạnh nào của đường đi ở giữa đều cắt thành phần đó làm hai, nhưng việc bỏ đi một cạnh của chu trình bên trái thì không.

::: definition def:bridge (Cầu)
Một cạnh $e$ của một đồ thị $G$ là một **cầu** khi $G - e$ có nhiều thành phần hơn $G$.
:::

::: lean def:bridge
:::

Theo chứng minh của @prop:conn-edges-components, việc bỏ đi một cạnh làm tăng số thành phần nhiều nhất 1. Vì vậy một cầu $uv$ tách một thành phần thành đúng hai thành phần, một chứa $u$ và một chứa $v$.

::: proposition prop:conn-bridge-cycle (Cầu và chu trình)
Một cạnh $e = uv$ là một cầu khi và chỉ khi không có chu trình nào của $G$ chứa $e$.
:::

::: proof
Giả sử có một chu trình chứa $e$. Phần còn lại của chu trình là một đường đi từ $u$ tới $v$ trong $G - e$. Mỗi hành trình của $G$ dùng $e$ có thể đi theo đường đi này thay vào đó, nên quan hệ đi tới được của $G - e$ trùng với quan hệ đi tới được của $G$, và $e$ không phải là một cầu.

Giả sử $e$ không phải là một cầu. Khi đó $u$ và $v$ nằm trong cùng một thành phần của $G - e$, vì chúng nằm trong cùng một thành phần của $G$ và các thành phần của $G$ vẫn còn nguyên vẹn. Vì vậy $G - e$ có một đường đi $(v, \dots, u)$ từ $v$ tới $u$. Cùng với cạnh $uv$, nó là một chu trình: các đỉnh của nó đôi một khác nhau, và độ dài của nó ít nhất là 3, vì đường đi không dùng $e$ nên có độ dài ít nhất là 2.
:::

::: lean prop:conn-bridge-cycle
:::

Một đồ thị mà mọi bậc đều chẵn thì không có cầu: trong @exr:conn-bridge-even bạn chứng minh điều này bằng cách đếm các bậc lẻ trong hai phần. Một mạng lưới đường sá không có cầu vẫn hoạt động khi bất kỳ một con đường nào bị đóng.

## Tìm các cầu bằng một phép tìm kiếm

Kiểm tra từng cạnh bằng một phép tìm kiếm trên $G - e$ sẽ tìm ra tất cả các cầu, trong thời gian tỉ lệ với $m(n + m)$. Một phép tìm kiếm theo chiều sâu là đủ, theo một ý tưởng của Tarjan [@tarjan1972]. Theo @prop:conn-dfs-ancestor, mọi cạnh không thuộc cây đều đi từ một đỉnh lên một tổ tiên của nó, và nó khép một chu trình với đường đi trên cây giữa hai đỉnh đó. Một [cạnh ngược]{.idx} như vậy đi từ bên dưới $v$ lên bên trên $v$ thì đặt cạnh cây nối $v$ với đỉnh cha của nó lên một chu trình. Ngược lại, giả sử không có cạnh ngược nào leo từ các hậu duệ của $v$ lên một đỉnh bên trên $v$. Khi đó cạnh duy nhất nối các hậu duệ của $v$ với phần còn lại của đồ thị là cạnh cây tới đỉnh cha của $v$, và nó là một cầu.

Vì vậy phép tìm kiếm đánh số các đỉnh theo thứ tự mà nó đánh dấu chúng. Với mỗi $v$, nó tính $\mathrm{low}(v)$, số nhỏ nhất mà các hậu duệ của $v$ đạt tới bằng một cạnh ngược, hoặc số của chính $v$ nếu số này nhỏ hơn. Cạnh cây từ $u$ xuống $v$ là một cầu khi và chỉ khi $\mathrm{low}(v)$ lớn hơn số của $u$. Hàm `Bridges` của `examples/D1/dfs` tính $\mathrm{low}(v)$ khi kết thúc $\mathrm{visit}(v)$, từ các giá trị của các đỉnh con của $v$ và các cạnh ngược tại $v$. Trong @fig:dfs-tree, các cạnh cây từ đỉnh mang số 3 xuống 4 và từ 2 xuống 8 là các cầu.

::: pitfall pit:conn-dfs-deep (Quá nhiều lời gọi lồng nhau)
Phép tìm kiếm đệ quy gọi $\mathrm{visit}$ bên trong $\mathrm{visit}$, một lần cho mỗi đỉnh của đường đi dài nhất từ gốc trong cây. Trên một đường đi có một triệu đỉnh, đó là một triệu lời gọi. Go tự mở rộng ngăn xếp khi cần, nhưng nhiều ngôn ngữ dừng lại và báo lỗi. Một phép tìm kiếm tự giữ ngăn xếp riêng của nó tránh được vấn đề này.
:::

::: check chk:conn-dfs
1. Chạy tìm kiếm theo chiều sâu trên $C_5$ từ một đỉnh. Cạnh nào không thuộc cây, và nó nối những đỉnh nào?
2. Những cạnh nào của $P_n$ là cầu? Những cạnh nào của $C_n$?
3. Trong một đồ thị có $n$ đỉnh, $m$ cạnh và $c$ thành phần, các cây tìm kiếm theo chiều sâu của tất cả các thành phần có tổng cộng bao nhiêu cạnh?
:::
