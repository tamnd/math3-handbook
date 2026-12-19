---
title: "Nhiều cạnh buộc phải có tam giác"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/03-ogr-many-edges.md
source_hash: "bdb9b062"
translator: agent
reviewed_by: ""
---

Một tam giác trong một đồ thị là một tập ba đỉnh, hai đỉnh bất kỳ trong đó được nối với nhau. Nhiều bài toán Olympic nói rằng một nhóm có đủ nhiều cặp quen biết chứa ba người đôi một quen nhau. Chương 6 đã chứng minh cận cơ bản thuộc loại này bằng phép đếm hai lần (@ex:dbc-mantel). Mục này chứng minh lại nó bằng quy nạp, và sau đó đếm xem các cạnh thừa buộc phải có bao nhiêu tam giác.

## Cận của Mantel bằng quy nạp

::: proposition prop:ogr-triangle (Mantel)
Một đồ thị có $n$ đỉnh không có tam giác thì có nhiều nhất $n^2/4$ cạnh.
:::

::: proof
Ta quy nạp theo $n$, mỗi bước tăng hai. Một đồ thị có một đỉnh có $0 \le 1/4$ cạnh, và một đồ thị có hai đỉnh có nhiều nhất $1 = 4/4$ cạnh. Cho $n \ge 3$, và cho $G$ là một đồ thị có $n$ đỉnh không có tam giác. Nếu $G$ không có cạnh nào, không có gì để chứng minh. Nếu không, lấy một cạnh $uv$.

Không có đỉnh nào được nối với cả $u$ và $v$, vì một đỉnh như vậy sẽ khép một tam giác. Vậy các láng giềng của $u$ và các láng giềng của $v$ là các tập đỉnh rời nhau, và $\deg(u) + \deg(v) \le n$. Số cạnh tại $u$ hoặc tại $v$ là $\deg(u) + \deg(v) - 1 \le n - 1$, vì cạnh $uv$ được đếm hai lần. Bỏ $u$ và $v$. Phần còn lại là một đồ thị có $n - 2$ đỉnh không có tam giác, và theo giả thiết quy nạp nó có nhiều nhất $(n - 2)^2/4$ cạnh. Vậy
$$ e \le \frac{(n - 2)^2}{4} + n - 1 = \frac{n^2 - 4n + 4 + 4n - 4}{4} = \frac{n^2}{4} . $$
:::

::: lean prop:ogr-triangle
:::

Với $n$ chẵn, cận đạt được bởi [[complete-bipartite-graph|đồ thị hai phía đầy đủ]] $K_{n/2, n/2}$. Nó không có tam giác, vì hai phía của nó không có cạnh nào bên trong, và một tam giác cần hai trong ba đỉnh của nó nằm cùng một phía. @fig:ogr-triangle-free cho thấy đồ thị này với $n = 8$, và bước của chứng minh.

::: figure fig:ogr-triangle-free {fig=d11-ogr-triangle-free}
Trái: đồ thị hai phía đầy đủ $K_{4,4}$, với $16 = 8^2/4$ cạnh và không có tam giác. Thêm một cạnh bên trong phía trên (nét đứt) khép một tam giác, được tô màu. Phải: một cạnh $uv$ trong một đồ thị có tám đỉnh không có tam giác. Không có đỉnh nào được nối với cả $u$ và $v$, nên $\deg(u) + \deg(v) \le 8$; ở đây tổng bằng 7.
:::

Mantel chứng minh cận này năm 1907. Với một [[clique|clique]] gồm $r$ đỉnh thay cho một tam giác, các đồ thị cực hạn chia các đỉnh thành $r - 1$ phần gần bằng nhau và nối hai đỉnh bất kỳ thuộc hai phần khác nhau. Đây là định lý Turán, chủ đề của D3 Chương 8, và @exr:ogr-k4-free xét trường hợp $r = 4$.

## Đếm các tam giác

Một đồ thị có $n$ đỉnh với nhiều hơn $n^2/4$ cạnh có một tam giác. Với nhiều cạnh hơn, nó có nhiều tam giác hơn, và chứng minh của @prop:ogr-triangle cho thấy cách đếm chúng. Gọi $t$ là số tam giác.

::: proposition prop:ogr-many-triangles (Tam giác từ cạnh)
Một đồ thị có $n$ đỉnh và $m$ cạnh có ít nhất
$$ t \ge \frac{m (4m - n^2)}{3n} $$ {#eq:ogr-many-triangles}
tam giác.
:::

::: proof
Lấy một cạnh $uv$. Các láng giềng của $u$ và các láng giềng của $v$ nằm trong số $n$ đỉnh. Vậy ít nhất $\deg(u) + \deg(v) - n$ đỉnh là láng giềng của cả hai, và mỗi đỉnh đó tạo một tam giác với $u$ và $v$. Cộng điều này trên $m$ cạnh. Một tam giác có ba cạnh, nên nó được đếm ba lần:
$$ 3t \ge \sum_{uv} \bigl( \deg(u) + \deg(v) \bigr) - mn = \sum_{v} \deg(v)^2 - mn . $$
Bước thứ hai đếm mỗi đỉnh $v$ một lần cho mỗi cạnh trong $\deg(v)$ cạnh của nó, như trong @ex:dbc-mantel. Tổng các bậc bằng $2m$, và trung bình của chúng là $d = 2m/n$. Khi đó
$$ 0 \le \sum_v \bigl( \deg(v) - d \bigr)^2 = \sum_v \deg(v)^2 - 2d \cdot 2m + n d^2 = \sum_v \deg(v)^2 - \frac{4m^2}{n} . $$
Vậy $3t \ge 4m^2/n - mn = m(4m - n^2)/n$.
:::

Với $m \le n^2/4$, cận không nói lên điều gì, phù hợp với $K_{n/2, n/2}$. Trên $n^2/4$, nó tăng nhanh.

::: example ex:ogr-ten-people (Mười người, 26 cặp bạn)
Trong một nhóm 10 người có 26 cặp bạn. Khi đó @eq:ogr-many-triangles cho
$$ t \ge \frac{26 \cdot (104 - 100)}{30} = \frac{104}{30} > 3 , $$
nên có ít nhất bốn bộ ba người trong đó hai người bất kỳ là bạn. Cận $n^2/4 = 25$ chỉ đảm bảo một bộ.
:::

Cận không phải lúc nào cũng chặt, nhưng nó chặt với một số đồ thị. Một [[regular-graph|đồ thị chính quy]] trong đó mỗi cạnh nằm trong đúng $2d - n$ tam giác đạt được cận, vì khi đó cả hai bất đẳng thức của chứng minh đều là đẳng thức. Đồ thị đầy đủ $K_n$ là một ví dụ: $m = \binom{n}{2}$, $d = n - 1$, và cận cho $\binom{n}{3}$, chính là số tam giác của nó. Một phép đếm chặt hơn là chủ đề của @exr:ogr-rademacher.

::: check chk:ogr-many-edges
1. Tìm một đồ thị có 5 đỉnh với 6 cạnh và không có tam giác. Vì sao không có đồ thị nào như vậy có 7 cạnh?
2. Trong chứng minh của @prop:ogr-triangle với $n = 6$, có thể có bao nhiêu cạnh chạm $u$ hoặc $v$?
3. Tính @eq:ogr-many-triangles cho $K_4$ và so sánh với số tam giác của $K_4$.
4. Một đồ thị có 8 đỉnh có 20 cạnh. @prop:ogr-many-triangles đảm bảo bao nhiêu tam giác?
:::
