---
title: "Thứ tự và định hướng"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/05-zsl-orientations.md
source_hash: "d4d3839a"
translator: agent
reviewed_by: ""
---

Các miền của một sắp xếp của một đồ thị có một ý nghĩa trong đồ thị. Ở đây một đồ thị có thể có khuyên và cạnh song song. Cho $G$ là một đồ thị như vậy với tập đỉnh $[n]$. Sắp xếp $\mathcal{A}_G$ của nó gồm các siêu phẳng $x_i = x_j$ ứng với các cạnh $ij$ có $i \neq j$. Một khuyên không cho siêu phẳng nào, và các cạnh song song cho một siêu phẳng. Nếu $G$ không có khuyên, thì $\mathcal{A}_G = \mathcal{A}_{G_s}$, trong đó đồ thị đơn $G_s$ nối $i$ và $j$ khi $G$ có một cạnh $ij$. Các cách tô màu đúng của $G$ và của $G_s$ là như nhau, nên theo @eq:har-graphical, ta có $P(G, t) = P(G_s, t) = \chi(\mathcal{A}_G, t)$.

Một *định hướng* của $G$ cho mỗi cạnh một trong hai hướng của nó, và nó là *không chu trình* nếu nó không có chu trình có hướng nào. Một khuyên là một chu trình có hướng độ dài $1$, nên một đồ thị có khuyên không có định hướng không chu trình nào. Hai cạnh song song có hướng ngược nhau tạo thành một chu trình có hướng độ dài $2$.

::: proposition prop:zsl-orientations (Miền và định hướng không chu trình) {lean="none: Mathlib has `SimpleGraph` and `Digraph` but no acyclic orientations and no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $G$ là một đồ thị không có khuyên, với tập đỉnh $[n]$. Với một miền $C$ của $\mathcal{A}_G$, gọi $o_C$ là định hướng cho mỗi cạnh $ij$ hướng từ $i$ tới $j$ khi $x_i < x_j$ trên $C$. Khi đó $C \mapsto o_C$ là một song ánh từ tập các miền của $\mathcal{A}_G$ lên tập các định hướng không chu trình của $G$. Vậy với mọi đồ thị $G$ có $n$ đỉnh, số định hướng không chu trình của $G$ bằng $(-1)^n P(G, -1)$.
:::

::: proof
Dấu của $x_j - x_i$ là như nhau tại mọi điểm của $C$, nên $o_C$ được định nghĩa tốt. Các cạnh song song nhận cùng một hướng. Một chu trình có hướng $i_1 \to i_2 \to \dots \to i_k \to i_1$ của $o_C$ sẽ cho $x_{i_1} < x_{i_2} < \dots < x_{i_k} < x_{i_1}$ tại một điểm của $C$. Vậy $o_C$ là không chu trình. Định hướng $o_C$ cho biết vectơ dấu của $C$, nên các miền khác nhau cho các định hướng khác nhau.

Cho $o$ là một định hướng không chu trình. Bắt đầu tại một đỉnh và đi theo các mũi tên. Không đỉnh nào xuất hiện hai lần, nên đường đi dừng tại một *đỉnh hút*, tức là một đỉnh không có mũi tên nào đi ra. Gọi một đỉnh hút là $j_n$, bỏ nó đi, rồi tìm một đỉnh hút $j_{n-1}$ của phần còn lại, và cứ thế tiếp tục. Ta được một thứ tự $j_1, \dots, j_n$ của $[n]$, trong đó mỗi cạnh đi từ một đỉnh đứng trước tới một đỉnh đứng sau. Đặt $x_{j_k} = k$. Khi đó $x$ không nằm trên siêu phẳng nào của $\mathcal{A}_G$, và miền $C$ chứa nó có $o_C = o$. Điều này chứng minh song ánh.

Nếu $G$ không có khuyên, thì @thm:zsl-zaslavsky và $\chi(\mathcal{A}_G, t) = P(G, t)$ cho $R(\mathcal{A}_G) = (-1)^n P(G, -1)$. Nếu $G$ có một khuyên, thì $P(G, t) = 0$, và $G$ không có định hướng không chu trình nào.
:::

Với các đồ thị đơn, đây là một kết quả của Stanley trong D3 (@thm:vcol-stanley). Chứng minh ở đây không dùng kết quả đó. Các bài giảng của Stanley cho biết chứng minh này là của C. Greene và T. Zaslavsky (1983), và chứng minh của chính Stanley năm 1973 dùng phép xóa và phép co [@stanley2007, Corollary 2.3; @stanley1973]. @fig:zsl-orientations cho thấy tam giác. Trong $8$ định hướng của nó có $2$ chu trình có hướng, và $6$ định hướng còn lại tương ứng với $6$ miền của $\mathcal{B}_3$.

::: figure fig:zsl-orientations {fig=d13-zsl-orientations width=0.75}
Sáu miền của sắp xếp bện $\mathcal{B}_3$, được vẽ trong mặt phẳng $x_1 + x_2 + x_3 = 0$. Mỗi miền chứa một bản sao của tam giác, với các đỉnh được đặt như trong hình chú thích bên phải. Một mũi tên đi từ $i$ tới $j$ khi $x_i < x_j$ trong miền đó.
:::

## Sắp xếp bện

Một định hướng không chu trình của $K_n$ là một thứ tự tuyến tính của $[n]$: thứ tự $j_1, \dots, j_n$ trong chứng minh là thứ tự duy nhất phù hợp với các mũi tên. Vậy các miền của $\mathcal{B}_n$ là $n!$ tập
$$ C_w = \{ x \in \mathbb{R}^n : x_{w(1)} < x_{w(2)} < \dots < x_{w(n)} \} , $$
mỗi tập ứng với một hoán vị $w$ của $[n]$. Với $n = 4$, ta được $24$ miền, và $(-1)^4 P(K_4, -1) = (-1)(-2)(-3)(-4) = 24$.

Hai miền là *kề nhau* nếu các vectơ dấu của chúng khác nhau tại chính xác một siêu phẳng, gọi là *tường* giữa chúng. Trong $\mathcal{B}_n$, hai miền $C_w$ và $C_{w'}$ khác nhau tại siêu phẳng $x_i = x_j$ khi hai thứ tự $w$ và $w'$ xếp $i$ và $j$ theo hai thứ tự khác nhau. Nếu đây là cặp duy nhất như vậy, thì $i$ và $j$ là hai phần tử kề nhau trong $w$. Thật vậy, một phần tử $k$ nằm giữa chúng sẽ giữ nguyên vị trí của nó so với $i$ và so với $j$, nên nó sẽ buộc $i$ và $j$ giữ thứ tự cũ. Vậy các tường của $C_w$ là các phép đổi chỗ hai phần tử kề nhau trong $w$, và mỗi miền có $n - 1$ tường. Các thứ tự của $[n]$ là các mở rộng tuyến tính của tập sắp thứ tự trên $[n]$ không có quan hệ nào. Vậy theo @prop:lnx-swaps, một đường đi ngắn nhất qua các tường từ $C_w$ tới $C_{w'}$ chỉ cắt các siêu phẳng tách hai miền đó, và cắt mỗi siêu phẳng như vậy một lần. Các phép thử của `examples/D13/regions` đếm $n! \, (n - 1)/2$ cặp miền kề nhau với $n \le 4$. Chúng cũng so sánh các miền với các định hướng không chu trình cho $60$ đồ thị ngẫu nhiên có cạnh song song.

::: check chk:zsl-orientations

1. Liệt kê các định hướng không chu trình của đường đi $1 - 2 - 3$, và cho chúng tương ứng với các miền của $\mathcal{A}_G$.
2. Một đồ thị có hai đỉnh được nối bởi ba cạnh song song. Nó có bao nhiêu định hướng không chu trình, và $(-1)^2 P(G, -1)$ bằng bao nhiêu?
:::
