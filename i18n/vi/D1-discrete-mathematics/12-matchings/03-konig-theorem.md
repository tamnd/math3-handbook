---
title: Định lý Kőnig
source: content/D1-discrete-mathematics/12-matchings/03-konig-theorem.md
source_hash: "ee03331e"
translator: agent
reviewed_by: ""
---

## Cặp ghép và phủ đỉnh trong đồ thị hai phía

Trong @sec:matchings-covers ta đã thấy rằng $\nu(G) \le \beta(G)$ với mọi đồ thị, và hai số này khác nhau với các chu trình lẻ. Với đồ thị hai phía, chúng bằng nhau. Kőnig chứng minh điều này năm 1931 [@konig1931], và Egerváry đưa ra một dạng có trọng số trong cùng năm đó [@egervary1931].

::: theorem thm:konig (Định lý Kőnig)
Trong một đồ thị hai phía $G$, cỡ lớn nhất của một cặp ghép bằng cỡ nhỏ nhất của một phủ đỉnh: $\nu(G) = \beta(G)$.
:::

::: lean thm:konig
:::

@fig:konig-cover cho thấy cả hai đối tượng với đồ thị của @fig:matching. Chứng minh dưới đây suy ra định lý từ @thm:hall. Cho $X$ và $Y$ là hai phía của $G$, và cho
$$ d = \max_{S \subseteq X} \bigl( \lvert S \rvert - \lvert N(S) \rvert \bigr) , $$
là [độ thiếu hụt]{.idx} lớn nhất của một tập. Tập rỗng cho $0$, nên $d \ge 0$, và điều kiện Hall nói đúng rằng $d = 0$.

::: figure fig:konig-cover {fig=d1-konig-cover width=0.75}
Bên trái: một cặp ghép có bốn cạnh trong đồ thị của @fig:matching. Bên phải: phủ đỉnh $\{x_1, x_3, y_1, y_3\}$, có bốn đỉnh. Theo @prop:match-weak-duality, mỗi đối tượng chứng minh rằng đối tượng kia là tối ưu.
:::

::: proof
Trước hết ta tìm một phủ đỉnh có $\lvert X \rvert - d$ đỉnh. Cho $S_0 \subseteq X$ là một tập có $\lvert S_0 \rvert - \lvert N(S_0) \rvert = d$, và cho $C = (X \setminus S_0) \cup N(S_0)$. Một cạnh $xy$ với $x \in S_0$ có $y \in N(S_0)$, và một cạnh với $x \notin S_0$ có $x \in C$. Vậy $C$ là một phủ đỉnh, và $\lvert C \rvert = \lvert X \rvert - \lvert S_0 \rvert + \lvert N(S_0) \rvert = \lvert X \rvert - d$.

Tiếp theo ta tìm một cặp ghép có $\lvert X \rvert - d$ cạnh. Thêm $d$ đỉnh mới vào $Y$, mỗi đỉnh kề với mọi đỉnh của $X$, và gọi đồ thị mới là $G'$. Một tập khác rỗng $S \subseteq X$ có $\lvert N(S) \rvert + d \ge \lvert S \rvert$ đỉnh kề trong $G'$, theo cách chọn $d$. Vậy theo @thm:hall, $G'$ có một cặp ghép phủ $X$. Nhiều nhất $d$ cạnh của nó kết thúc tại các đỉnh mới. Các cạnh còn lại, ít nhất $\lvert X \rvert - d$ cạnh, tạo thành một cặp ghép của $G$.

Vậy $\beta(G) \le \lvert X \rvert - d \le \nu(G)$. Cùng với $\nu(G) \le \beta(G)$ từ @prop:match-weak-duality, cả ba số đều bằng nhau.
:::

Chứng minh cho một công thức cho cỡ của một cặp ghép lớn nhất, gọi là [dạng thiếu hụt]{.idx} của định lý Hall:
$$ \nu(G) = \lvert X \rvert - \max_{S \subseteq X} \bigl( \lvert S \rvert - \lvert N(S) \rvert \bigr) . $$ {#eq:match-defect}
Trong @fig:hall-violator, tập $S = \{x_2, x_4, x_5\}$ có độ thiếu hụt $3 - 2 = 1$, nên $\nu(G) = 5 - 1 = 4$, và phủ đỉnh của chứng minh là $(X \setminus S) \cup N(S) = \{x_1, x_3, y_1, y_3\}$, chính là phủ đỉnh của @fig:konig-cover.

## Các đường trong một bảng

Kőnig phát biểu định lý cho các bảng gồm số 0 và số 1. Viết một đồ thị hai phía thành một bảng có một hàng cho mỗi đỉnh của $X$ và một cột cho mỗi đỉnh của $Y$, với số 1 ở ô $(x, y)$ khi $xy$ là một cạnh. Một cặp ghép là một tập các số 1 không có hai số nào cùng hàng hay cùng cột. Một phủ đỉnh là một tập các hàng và các cột, gọi chung là các đường, cùng nhau chứa mọi số 1.

::: example ex:match-lines (Số 1 và đường)
Đồ thị của @fig:matching cho bảng
$$ \begin{bmatrix} 1 & 1 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 & 0 \end{bmatrix} . $$
Các số 1 ở các ô $(1, 2)$, $(2, 3)$, $(3, 4)$ và $(4, 1)$ nằm ở các hàng và các cột khác nhau. Các hàng 1 và 3 và các cột 1 và 3 chứa mọi số 1. Theo @thm:konig, không có năm số 1 nào nằm ở các hàng và các cột khác nhau, vì bốn đường là đủ.
:::

Định lý nói: số lớn nhất các số 1 không có hai số nào cùng nằm trên một đường bằng số nhỏ nhất các đường chứa mọi số 1. Đây là định lý đầu tiên trong nhiều định lý mà ở đó một cách xếp lớn nhất bằng một cách phủ nhỏ nhất. Một định lý khác như vậy là định lý về luồng và lát cắt trong mạng, ở một tập sau.

::: pitfall pit:match-konig-bipartite (Định lý Kőnig cần đồ thị hai phía)
Trong tam giác $K_3$, một cặp ghép có một cạnh, nhưng một phủ đỉnh cần hai đỉnh. Chứng minh ở trên không áp dụng được vì tam giác không có hai phía $X$ và $Y$. Với các đồ thị không phải hai phía, @sec:tutte-theorem đưa ra một điều kiện khác.
:::

::: check chk:match-konig
1. Tìm $\nu(K_{m,n})$ và một phủ đỉnh có cùng cỡ.
2. Tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất của đường đi $P_6$.
3. Đồ thị hình lập phương $Q_3$ là đồ thị hai phía và 3-chính quy. Tìm $\nu(Q_3)$ và $\beta(Q_3)$.
:::
