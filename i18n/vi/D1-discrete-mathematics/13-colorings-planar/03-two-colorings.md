---
title: Hai màu và chu trình lẻ
source: content/D1-discrete-mathematics/13-colorings-planar/03-two-colorings.md
source_hash: "bbac777b"
translator: agent
reviewed_by: ""
---

Những đồ thị nào tô được bằng hai màu? Dọc theo một đường đi trong một đồ thị đã tô 2 màu các màu xen kẽ nhau, nên một lần đi vòng quanh một chu trình trở lại đúng màu ban đầu chỉ khi chu trình có số bước chẵn.

## Chu trình

::: proposition prop:odd-cycle-chromatic (Sắc số của một chu trình)
Cho $n \ge 3$. Chu trình $C_n$ có $\chi(C_n) = 2$ khi $n$ chẵn, và $\chi(C_n) = 3$ khi $n$ lẻ.
:::

::: proof
Đánh số các đỉnh $0, 1, \dots, n - 1$ theo vòng, sao cho các cạnh là $\{i, i + 1\}$ với $0 \le i \le n - 2$ và $\{n - 1, 0\}$. Chu trình có một cạnh, nên $\chi(C_n) \ge 2$.

Cho $n$ chẵn. Cho đỉnh $i$ màu 1 khi $i$ chẵn và màu 2 khi $i$ lẻ. Hai đầu mút của một cạnh $\{i, i + 1\}$ có tính chẵn lẻ khác nhau, và hai đầu mút của $\{n - 1, 0\}$ cũng vậy, vì $n - 1$ lẻ. Vậy đây là một cách tô 2 màu.

Cho $n$ lẻ, và giả sử $c$ là một cách tô 2 màu. Hai đỉnh kề $i$ và $i + 1$ có màu khác nhau, nên $c(i + 1) = 3 - c(i)$. Bằng quy nạp theo $i$, $c(i) = c(0)$ với $i$ chẵn và $c(i) = 3 - c(0)$ với $i$ lẻ. Khi đó $n - 1$ chẵn, nên $c(n - 1) = c(0)$, nhưng $n - 1$ và $0$ kề nhau. Mâu thuẫn này cho thấy $\chi(C_n) \ge 3$. Ba màu là đủ: tô đường đi $0, 1, \dots, n - 2$ lần lượt bằng 1 và 2, và cho đỉnh $n - 1$ màu 3.
:::

::: lean prop:odd-cycle-chromatic
:::

@fig:odd-cycle-colors cho thấy hai trường hợp.

::: figure fig:odd-cycle-colors {fig=d1-odd-cycle-colors width=0.95}
(a) Chu trình $C_6$ với các màu 1 và 2 xen kẽ. (b) Chu trình $C_5$ được tô 1, 2, 1, 2 từ trên xuống, theo chiều kim đồng hồ: đỉnh thứ năm có một đỉnh kề mang mỗi màu, và không còn màu nào cho nó. (c) Chu trình $C_5$ với ba màu.
:::

Trong Lean với Mathlib, `SimpleGraph.chromaticNumber_cycleGraph_of_odd` cho trường hợp lẻ của @prop:odd-cycle-chromatic, và @exr:col-lean-cycle yêu cầu bạn dùng nó.

## Đồ thị hai phía

Nếu một đồ thị là hai phía (@def:bipartite-graph) với hai phía $A$ và $B$, thì tô $A$ bằng màu 1 và $B$ bằng màu 2 cho một cách tô 2 màu. Ngược lại, hai lớp màu của một cách tô 2 màu là hai phía như vậy. Vậy một đồ thị tô được bằng 2 màu khi và chỉ khi nó là hai phía.

::: theorem thm:col-two-colorable (Đồ thị tô được bằng hai màu)
Với một đồ thị $G$ các điều sau là tương đương:

1. $G$ tô được bằng 2 màu;
2. $G$ là hai phía;
3. $G$ không có chu trình nào có độ dài lẻ.
:::

::: proof
Ta đã chứng minh ở trên rằng 1 và 2 tương đương. Việc 2 và 3 tương đương là @thm:bipartite-odd-cycle. Với chiều từ 1 sang 3 cũng có một chứng minh trực tiếp: nếu $G$ có một chu trình lẻ $C$, một cách tô 2 màu của $G$ khi thu hẹp sẽ cho một cách tô 2 màu của $C$, điều mà @prop:odd-cycle-chromatic loại trừ.
:::

::: lean thm:col-two-colorable
:::

Chứng minh của @thm:bipartite-odd-cycle trong Chương 10 cũng cho một thuật toán. Trong mỗi thành phần liên thông, chọn một đỉnh $s$ và tô một đỉnh màu 1 nếu khoảng cách từ nó tới $s$ chẵn và màu 2 nếu khoảng cách lẻ. Nếu có một cạnh nối hai đỉnh cùng màu, đồ thị có một chu trình lẻ và không tô được bằng 2 màu. Hàm `TwoColor` của `examples/D1/coloring` làm việc này bằng tìm kiếm theo chiều rộng.

::: example ex:col-bipartite-examples (Đồ thị có hai màu)
1. Mỗi cây có ít nhất hai đỉnh có sắc số 2, vì một cây không có chu trình nào.
2. Đồ thị lập phương $Q_3$, với tám từ độ dài 3 trên $\{0, 1\}$ làm đỉnh và một cạnh giữa hai từ khác nhau ở một vị trí, là đồ thị hai phía. Tô một từ theo tính chẵn lẻ của số chữ số 1 của nó: một bước làm số này thay đổi một đơn vị.
3. Đồ thị Petersen chứa một chu trình độ dài 5, nên nó không phải là hai phía. Sắc số của nó là 3; @exr:col-small-graphs yêu cầu bạn tìm một cách tô 3 màu.
:::

::: corollary cor:col-three-odd-cycle (Ba màu và chu trình lẻ)
Nếu $\chi(G) \ge 3$ thì $G$ chứa một chu trình có độ dài lẻ.
:::

::: lean cor:col-three-odd-cycle
:::

::: pitfall pit:col-no-triangle (Không có tam giác không có nghĩa là hai màu)
Một đồ thị không có tam giác vẫn có thể cần ba màu: chu trình $C_5$ không có tam giác và $\chi(C_5) = 3$. Để chứng minh một đồ thị không tô được bằng 2 màu, hãy tìm một chu trình lẻ bất kỳ, không chỉ tìm tam giác.
:::

::: check chk:col-bipartite
1. Chu trình $C_{100}$ có tô được bằng 2 màu không? Còn $C_{101}$?
2. Một đồ thị được vẽ như một hình vuông cùng cả hai đường chéo. Sắc số của nó là bao nhiêu?
3. Chạy phương pháp theo khoảng cách trên bánh xe $W_5$ với $s$ là tâm. Cạnh nào cho thấy $W_5$ không phải là hai phía?
:::
