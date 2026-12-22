---
title: "Giải đấu và đường đi Hamilton"
source: content/D3-graph-theory/09-directed-graphs/03-dig-tournaments.md
source_hash: "c0a6d29e"
translator: agent
reviewed_by: ""
---

Một giải đấu vòng tròn cho một đồ thị có hướng có đúng một cung giữa hai đỉnh bất kỳ. Những đồ thị này có một lý thuyết phong phú của riêng chúng, và chúng là chủ đề của phần còn lại của nửa đầu chương này.

::: definition def:dig-tournament (Giải đấu)
Một **giải đấu** là một định hướng của một đồ thị đầy đủ $K_n$. [Điểm]{.idx} $s(v)$ của một đỉnh $v$ là bậc ra của nó, số đỉnh mà $v$ thắng.
:::

::: lean def:dig-tournament
:::

Một giải đấu trên $n$ đỉnh có $\binom{n}{2}$ cung, nên theo @prop:dig-degree-sum tổng các điểm bằng $\binom{n}{2}$. Trên một tập cố định gồm $n$ đỉnh có $2^{\binom{n}{2}}$ giải đấu, mỗi giải đấu ứng với một cách chọn các đội thắng.

## Giải đấu bắc cầu

::: definition def:dig-transitive-tournament (Giải đấu bắc cầu)
Một **giải đấu bắc cầu** là một giải đấu trong đó $u \to v$ và $v \to w$ kéo theo $u \to w$, ở đây $u \to v$ nghĩa là $uv$ là một cung.
:::

::: lean def:dig-transitive-tournament
:::

Một thứ tự tuyến tính $v_1, \dots, v_n$ cho một giải đấu bắc cầu: $v_i \to v_j$ khi $i < j$. Mệnh đề tiếp theo nói rằng mọi giải đấu bắc cầu đều sinh ra theo cách này.

::: proposition prop:dig-transitive (Giải đấu bắc cầu) {lean="none: Mathlib has no tournaments, and its Digraph library has no walks or cycles"}
Với một giải đấu $T$ trên $n$ đỉnh, các điều sau là tương đương:

1. $T$ là bắc cầu;
2. $T$ không có chu trình có hướng;
3. các điểm của $T$ là $0, 1, \dots, n - 1$ theo một thứ tự nào đó.
:::

::: proof
Cho $T$ là bắc cầu, và giả sử $v_1, v_2, \dots, v_k, v_1$ là một chu trình có hướng. Tính bắc cầu dọc theo $v_1 \to v_2 \to \dots \to v_k$ cho $v_1 \to v_k$, nhưng $v_k \to v_1$, và chỉ một trong hai cung có mặt. Vậy 1 kéo theo 2.

Cho $T$ không có chu trình có hướng. Theo @thm:dig-topological-order, nó có một thứ tự tôpô $v_1, \dots, v_n$. Mỗi cặp được nối bởi một cung, và mọi cung đều đi về phía trước, nên $v_i$ thắng đúng $n - i$ đỉnh đứng sau nó. Vậy 2 kéo theo 3.

Cho các điểm là $0, \dots, n - 1$. Đỉnh $u$ có điểm $n - 1$ thắng mọi đỉnh khác. Trong $T - u$, mọi đỉnh khác giữ nguyên điểm của mình, nên các điểm của $T - u$ là $0, \dots, n - 2$. Theo quy nạp theo $n$, $T - u$ là bắc cầu, và vì $u$ thắng tất cả, $T$ là bắc cầu. Vậy 3 kéo theo 1.
:::

Vậy, sai khác một đẳng cấu, có đúng một giải đấu bắc cầu trên $n$ đỉnh, và trên một tập cố định gồm $n$ đỉnh có $n!$ giải đấu bắc cầu, mỗi giải ứng với một thứ tự. Một giải đấu là bắc cầu khi và chỉ khi nó không có chu trình có hướng độ dài 3 (@exr:dig-transitive-triangle).

## Đường đi Hamilton

Một [đường đi Hamilton]{.idx} của một đồ thị có hướng là một đường đi có hướng đi qua mọi đỉnh của nó, và một chu trình Hamilton là một chu trình có hướng đi qua mọi đỉnh của nó. Chương 4 đã cho thấy việc tìm chúng trong đồ thị khó đến mức nào. Trong các giải đấu, đường đi như vậy luôn tồn tại. L. Rédei đã chứng minh điều này năm 1934 [@redei1934].

::: theorem thm:dig-redei (Định lý Rédei) {lean="none: Mathlib has no tournaments, and its Digraph library has no paths"}
Mọi giải đấu đều có một đường đi Hamilton.
:::

::: proof
Ta dùng quy nạp theo số đỉnh $n$. Với $n = 1$, đường đi là một đỉnh. Cho $n \ge 2$, lấy một đỉnh $v$, và cho $v_1 \to v_2 \to \dots \to v_{n-1}$ là một đường đi Hamilton của $T - v$. Nếu $v \to v_1$, đặt $v$ lên trước. Nếu $v_{n-1} \to v$, đặt $v$ ở cuối. Ngược lại $v_1 \to v$ và $v \to v_{n-1}$. Cho $i$ là chỉ số nhỏ nhất với $v \to v_i$. Khi đó $i \ge 2$ và $v_{i-1} \to v$, nên
$$ v_1 \to \dots \to v_{i-1} \to v \to v_i \to \dots \to v_{n-1} $$
là một đường đi Hamilton của $T$.
:::

@fig:dig-redei cho thấy bước này. Rédei còn chứng minh nhiều hơn: số đường đi Hamilton của một giải đấu luôn là số lẻ. Một giải đấu bắc cầu có đúng một đường đi như vậy, theo @prop:dig-transitive và @exr:dig-unique-path.

::: figure fig:dig-redei {fig=d3-dig-redei width=0.8}
Bước chèn. Đường đi $v_1 \to \dots \to v_5$ chạy dọc bên dưới. Đỉnh mới $v$ thua $v_1$ và $v_2$ và thắng $v_3$, nên nó được chèn vào giữa $v_2$ và $v_3$. Hai cung tại $v$ mà đường đi mới dùng được vẽ nét đậm.
:::

Chứng minh chỉ cần một vị trí $i$ với $v_{i-1} \to v \to v_i$, và tìm kiếm nhị phân tìm ra một vị trí như vậy rất nhanh. Giữ hai vị trí $lo \le hi$ với tính chất: $v$ thua đỉnh đứng ngay trước $lo$, hoặc $lo$ là điểm đầu, và $v$ thắng đỉnh tại $hi$, hoặc $hi$ là điểm cuối. Kiểm tra đỉnh ở giữa và dời một trong hai vị trí tới nó.

::: algorithm alg:dig-tournament-path (Đường đi Hamilton bằng chèn nhị phân)
Đầu vào: một giải đấu trên các đỉnh $v_1, \dots, v_n$.

1. bắt đầu với đường đi rỗng
2. với $j = 1, \dots, n$: tìm bằng tìm kiếm nhị phân một vị trí trong đường đi mà tại đó $v_j$ thua đỉnh đứng trước và thắng đỉnh đứng sau, và chèn $v_j$ vào đó
:::

Đỉnh $v_j$ cần nhiều nhất $\lceil \log_2 j \rceil$ trận để tìm vị trí của nó. Vậy thuật toán hỏi ai thắng nhiều nhất $n \lceil \log_2 n \rceil$ lần. Trên một giải đấu bắc cầu, nó là sắp xếp chèn nhị phân, và đường đi là thứ tự đã sắp xếp. Vậy nói chung không phương pháp nào có thể hỏi ít hơn $\log_2 n!$ lần (@exr:dig-insertion-count). Trong `examples/D3/digraph`, hàm `TournamentPath` hỏi một hàm `beats`:

```go file=examples/D3/digraph/digraph.go region=insertion
for v := range n {
    // Keep: lo = 0 or path[lo-1] -> v, and hi = len(path) or v -> path[hi].
    lo, hi := 0, len(path)
    for lo < hi {
        mid := (lo + hi) / 2
        if beats(v, path[mid]) {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    path = slices.Insert(path, lo, v) // now path[lo-1] -> v -> path[lo+1]
}
```

## Chu trình Hamilton

Một chu trình Hamilton đi qua mọi đỉnh, nên một giải đấu có chu trình như vậy là mạnh. P. Camion đã chứng minh chiều ngược lại năm 1959 [@camion1959].

::: theorem thm:dig-camion (Định lý Camion) {lean="none: Mathlib has no tournaments, and its Digraph library has no cycles and no strong connectivity"}
Một giải đấu có ít nhất ba đỉnh có một chu trình Hamilton khi và chỉ khi nó là mạnh.
:::

J. W. Moon đã chứng minh một kết quả mạnh hơn năm 1966 [@moon1966]. Một đồ thị có hướng trên $n$ đỉnh là [toàn chu trình theo đỉnh]{.idx} nếu mỗi đỉnh nằm trên một chu trình có hướng của mỗi độ dài $3, 4, \dots, n$.

::: theorem thm:dig-moon (Định lý Moon) {lean="none: Mathlib has no tournaments, and its Digraph library has no cycles and no strong connectivity"}
Mọi giải đấu mạnh có ít nhất ba đỉnh đều là toàn chu trình theo đỉnh.
:::

::: proof
Cho $T$ là một giải đấu mạnh trên $n \ge 3$ đỉnh, và cho $v$ là một đỉnh. Trước hết, $v$ nằm trên một chu trình có hướng độ dài 3. Cho $O$ là tập các đỉnh mà $v$ thắng, và $I$ là tập các đỉnh thắng $v$. Cả hai đều khác rỗng, vì $v$ tới được mọi đỉnh và mọi đỉnh tới được $v$. Không cung nào đi từ $v$ tới $I$. Nếu cũng không có cung nào đi từ $O$ tới $I$, thì $\{v\} \cup O$ sẽ không tới được $I$. Vậy có một $o \in O$ thắng một $i \in I$ nào đó, và $v \to o \to i \to v$ là một chu trình có hướng.

Bây giờ cho $C = v_0 \to v_1 \to \dots \to v_{k-1} \to v_0$ là một chu trình có hướng với $v_0 = v$ và $3 \le k < n$. Ta tìm một chu trình có hướng độ dài $k + 1$ đi qua $v$. Có hai trường hợp.

Trường hợp 1: có một đỉnh $x$ nằm ngoài $C$ thắng một đỉnh của $C$ và thua một đỉnh khác. Đi quanh $C$. Ở đâu đó, cung giữa $x$ và $v_i$ đi vào $x$ và cung giữa $x$ và $v_{i+1}$ đi ra khỏi $x$, với $v_k = v_0$. Khi đó $v_i \to x \to v_{i+1}$, và ta chèn $x$ vào $C$ giữa $v_i$ và $v_{i+1}$. Chu trình mới vẫn chứa $v$.

Trường hợp 2: mỗi đỉnh nằm ngoài $C$ thắng mọi đỉnh của $C$ hoặc thua mọi đỉnh của $C$. Cho $A$ là tập các đỉnh thắng mọi đỉnh của $C$, và $B$ là tập các đỉnh thua mọi đỉnh của $C$. Mọi cung giữa $C$ và $B$ đều đi vào $B$, và $C$ tới được các đỉnh nằm ngoài $C$, nên $B$ khác rỗng. Tương tự, $A$ khác rỗng. Một đường đi từ $B$ tới $C$ phải dùng một cung từ $B$ tới $A$, vì không cung nào đi từ $B$ tới $C$. Vậy có một $b \in B$ thắng một $a \in A$ nào đó. Khi đó
$$ v_0 \to b \to a \to v_2 \to v_3 \to \dots \to v_{k-1} \to v_0 $$
là một chu trình có hướng độ dài $k + 1$ đi qua $v$. Nó bỏ $v_1$ và thêm $a$ và $b$.

Bắt đầu từ chu trình độ dài 3 và áp dụng bước này $n - 3$ lần.
:::

Trường hợp $k = n$ của định lý cho nửa khó của @thm:dig-camion, và @exr:dig-camion-direct yêu cầu một chứng minh trực tiếp. @fig:dig-camion cho một chu trình Hamilton của một giải đấu mạnh. Mọi giải đấu tách thành các thành phần liên thông mạnh, và theo @thm:dig-condensation đồ thị co không có chu trình. Đồ thị co của một giải đấu lại là một giải đấu, nên theo @prop:dig-transitive nó là bắc cầu. Vậy các thành phần liên thông mạnh xếp thành một hàng $T_1, T_2, \dots, T_k$, và mọi đỉnh của $T_i$ thắng mọi đỉnh của $T_j$ với $i < j$. Các chu trình Hamilton của các thành phần, mỗi chu trình được mở tại một cung, nối lại thành một đường đi Hamilton của $T$. Đây là một chứng minh thứ hai của @thm:dig-redei.

::: figure fig:dig-camion {fig=d3-dig-camion width=0.42}
Một giải đấu mạnh trên sáu đỉnh. Các cung nét đậm tạo thành một chu trình Hamilton $0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 0$, và các cung nét mảnh là chín cung còn lại.
:::

::: check chk:dig-tournaments
1. Có bao nhiêu giải đấu trên tập đỉnh $\{1, 2, 3\}$, và bao nhiêu trong số đó là bắc cầu?
2. Chèn đỉnh $v$ vào đường đi $1 \to 2 \to 3 \to 4$ khi $v$ chỉ thắng các đỉnh 1 và 4. Phép chèn nhị phân tìm ra vị trí nào, và chứng minh của @thm:dig-redei tìm ra vị trí nào?
3. Một giải đấu trên hai đỉnh có mạnh không?
:::
