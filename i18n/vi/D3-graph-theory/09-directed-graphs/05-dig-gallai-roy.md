---
title: "Đường đi và tô màu"
source: content/D3-graph-theory/09-directed-graphs/05-dig-gallai-roy.md
source_hash: "f021834b"
translator: agent
reviewed_by: ""
---

Định lý Rédei nói rằng mọi định hướng của $K_n$ có một đường đi có hướng với $n$ đỉnh. Số $n$ là sắc số của $K_n$, và đây không phải là ngẫu nhiên. Với một đồ thị có hướng $D$, cho $\ell(D)$ là độ dài lớn nhất của một đường đi có hướng trong $D$, tính bằng số cung.

## Định lý Gallai-Roy

::: theorem thm:dig-gallai-roy (Định lý Gallai-Roy) {lean="none: the Digraph library of Mathlib has no directed paths; the proof is long"}
Với mọi đồ thị $G$,
$$ \chi(G) = 1 + \min_{D} \ell(D) , $$
trong đó $D$ chạy qua mọi định hướng của $G$. Vậy mọi định hướng của $G$ có một đường đi có hướng với $\chi(G)$ đỉnh, và có một định hướng không có đường đi nào dài hơn.
:::

::: proof
Trước hết ta tìm một định hướng với $\ell(D) \le \chi(G) - 1$. Lấy một cách tô màu đúng của $G$ bằng các màu $1, \dots, k$, trong đó $k = \chi(G)$, và định hướng mỗi cạnh từ màu nhỏ hơn tới màu lớn hơn. Dọc theo một đường đi có hướng các màu tăng dần, nên một đường đi có nhiều nhất $k$ đỉnh.

Bây giờ cho $D$ là một định hướng bất kỳ của $G$. Ta tô màu $G$ bằng $\ell(D) + 1$ màu. Chọn một tập $A$ các cung của $D$ không có chu trình có hướng và lớn nhất có thể. Cho $D_A$ là đồ thị có hướng với các cung trong $A$. Với một đỉnh $v$, cho $c(v)$ là số đỉnh của một đường đi có hướng dài nhất trong $D_A$ kết thúc tại $v$. Một đường đi của $D_A$ là một đường đi của $D$, nên $1 \le c(v) \le \ell(D) + 1$.

Trong $D_A$ mọi hành trình có hướng đều là đường đi, vì một hành trình lặp lại một đỉnh chứa một chu trình có hướng. Cho $uv$ là một cung của $D$, và cho $P$ là một đường đi dài nhất của $D_A$ kết thúc tại $u$. Nếu $uv \in A$, thì $P$ nối thêm $v$ là một hành trình của $D_A$, nên nó là một đường đi, và $c(v) \ge c(u) + 1$. Nếu $uv \notin A$, thì thêm $uv$ vào $A$ sẽ tạo ra một chu trình có hướng, theo cách chọn $A$. Vậy $D_A$ có một đường đi có hướng $Q$ từ $v$ tới $u$. Khi đó một đường đi dài nhất của $D_A$ kết thúc tại $v$, nối tiếp bởi $Q$, là một hành trình, nên nó là một đường đi, và $c(u) \ge c(v) + 1$. Trong cả hai trường hợp $c(u) \ne c(v)$. Vậy $c$ là một cách tô màu đúng với nhiều nhất $\ell(D) + 1$ màu, và $\chi(G) \le \ell(D) + 1$.
:::

B. Roy năm 1967 và T. Gallai năm 1968 đã tìm ra định lý một cách độc lập [@roy1967; @gallai1968]. @fig:dig-gallai-roy cho nửa dễ trên một bánh xe. Với $K_n$, định lý lại cho định lý Rédei.

::: corollary cor:dig-redei-again (Lại định lý Rédei) {lean="none: rests on the Gallai-Roy theorem"}
Mọi giải đấu trên $n$ đỉnh đều có một đường đi Hamilton.
:::

::: proof
Một giải đấu $T$ là một định hướng của $K_n$, và $\chi(K_n) = n$. Theo @thm:dig-gallai-roy, $\ell(T) \ge n - 1$, nên $T$ có một đường đi có hướng với $n$ đỉnh.
:::

::: figure fig:dig-gallai-roy {fig=d3-dig-gallai-roy width=0.5}
Bánh xe $W_5$: một tâm nối với một chu trình 5 đỉnh. Nó có $\chi = 4$. Cách tô màu dùng các màu từ 1 đến 4, được ghi bằng các số, và mỗi cạnh chỉ từ màu nhỏ hơn tới màu lớn hơn. Đường đi nét đậm $1 \to 2 \to 3 \to 4$ là một đường đi có hướng dài nhất, với bốn đỉnh.
:::

Định lý là một công thức minimax, nhưng nó không cho cách nhanh để tính $\chi(G)$, vì giá trị nhỏ nhất chạy qua $2^m$ định hướng. Phép kiểm thử trong `examples/D3/digraph` kiểm tra cả hai nửa trên các đồ thị nhỏ. Nó chạy qua mọi định hướng, tìm $\ell(D)$ cho các định hướng không chu trình bằng `LongestPath`, và so sánh với $\chi(G)$ tính từ đa thức sắc số của Chương 5.

## Định hướng không chu trình

Định hướng sinh ra từ một cách tô màu trong chứng minh là không chu trình. Ngược lại, một định hướng không chu trình $D$ cho cách tô màu $c$ của chứng minh với $A$ là tập mọi cung. Chương 5 đã phát biểu định lý Stanley (@thm:vcol-stanley): số $a(G)$ các định hướng không chu trình của một đồ thị $G$ trên $n$ đỉnh là $(-1)^n P(G, -1)$. Bây giờ ta có thể chứng minh nó. Nhắc lại rằng $G/e$ gộp hai đầu mút của $e$, và giữ lại một cạnh tại chỗ hai cạnh trở thành song song.

::: proposition prop:dig-acyclic-recursion (Định hướng không chu trình bằng xóa và co) {lean="none: needs acyclic orientations and edge contraction, which Mathlib does not have"}
Với mọi cạnh $e$ của một đồ thị $G$, $a(G) = a(G - e) + a(G / e)$.
:::

::: proof
Cho $e = uv$, và cho $O$ là một định hướng không chu trình của $G - e$. Thêm cung $uv$ vào $O$ tạo ra một chu trình có hướng đúng khi $O$ có một đường đi có hướng từ $v$ tới $u$. Thêm $vu$ tạo ra một chu trình đúng khi $O$ có một đường đi từ $u$ tới $v$. Cả hai không thể cùng xảy ra, vì hai đường đi đó cùng nhau sẽ tạo thành một hành trình khép kín trong $O$. Vậy $O$ mở rộng thành một định hướng không chu trình của $G$ theo một hoặc hai cách, và theo hai cách đúng khi $O$ không có đường đi có hướng nào giữa $u$ và $v$ theo chiều nào cả.

Một $O$ như vậy cho một định hướng của $G/e$. Cho $w$ là đỉnh được gộp. Nếu $x$ kề với cả $u$ và $v$, hai cạnh trở thành một cạnh $wx$, và $O$ định hướng chúng giống nhau: nếu không, $O$ có đường đi $u \to x \to v$ hoặc $v \to x \to u$. Định hướng của $G/e$ là không chu trình, vì một chu trình có hướng qua $w$ sẽ đến từ một đường đi có hướng của $O$ giữa $u$ và $v$, hoặc từ một chu trình có hướng của $O$. Ngược lại, một định hướng không chu trình của $G/e$ cho lại $O$. $O$ này không chu trình và không có đường đi có hướng nào giữa $u$ và $v$, vì một chu trình có hướng của $O$ hay một đường đi như vậy trở thành một hành trình khép kín trong $G/e$. Vậy các định hướng $O$ mở rộng được theo hai cách tương ứng với các định hướng không chu trình của $G/e$, và $a(G) = a(G - e) + a(G/e)$.
:::

Bây giờ @thm:vcol-stanley được suy ra bằng quy nạp theo số cạnh. Một đồ thị không có cạnh có một định hướng không chu trình, và $(-1)^n P(\overline{K_n}, -1) = (-1)^n (-1)^n = 1$. Với một cạnh $e$, @eq:vcol-deletion-contraction cho
$$ (-1)^n P(G, -1) = (-1)^n P(G - e, -1) + (-1)^{n-1} P(G/e, -1) , $$
vì $G/e$ có $n - 1$ đỉnh. Theo quy nạp, vế phải là $a(G - e) + a(G/e) = a(G)$. Phép kiểm thử của `examples/D3/digraph` đếm các định hướng không chu trình của các đồ thị nhỏ ngẫu nhiên và so sánh kết quả đếm với đa thức sắc số.

::: check chk:dig-gallai-roy
1. Tìm một định hướng của chu trình 5 đỉnh với $\ell(D) = 2$. Vì sao không định hướng nào có $\ell(D) = 1$?
2. Đếm các định hướng không chu trình của $C_4$ bằng @thm:vcol-stanley, với $P(C_4, k) = (k - 1)^4 + (k - 1)$.
3. Một đồ thị $G$ có một định hướng trong đó mỗi đỉnh là một nguồn hoặc một đích. @thm:dig-gallai-roy nói gì về $G$?
:::
