---
title: Đồ thị tới hạn
source: content/D3-graph-theory/05-vertex-coloring/05-vcol-critical.md
source_hash: "c9d017a4"
translator: agent
reviewed_by: ""
---

Hãy xóa các cạnh và các đỉnh khỏi một đồ thị với $\chi(G) = k$ chừng nào sắc số vẫn là $k$. Kết quả có một cấu trúc chặt chẽ, và nhiều chứng minh về tô màu bắt đầu từ nó. G. A. Dirac bắt đầu nghiên cứu các đồ thị này năm 1952 [@dirac1952b].

::: definition def:vcol-critical (Đồ thị tới hạn)
Cho $k \ge 1$. Một đồ thị $G$ là $k$-tới hạn, một **đồ thị tới hạn** với $k$ màu, nếu $\chi(G) = k$ và $\chi(H) < k$ với mọi đồ thị con thực sự $H$ của $G$.
:::

::: lean def:vcol-critical
:::

Đồ thị 1-tới hạn là $K_1$, và đồ thị 2-tới hạn là $K_2$. Một đồ thị 3-tới hạn chứa một chu trình lẻ theo @thm:col-two-colorable, nên nó là một chu trình lẻ. Với $k \ge 4$ chưa có danh sách nào như vậy. Đồ thị $K_k$ là $k$-tới hạn, và @fig:vcol-critical cho thấy ba đồ thị 4-tới hạn.

::: figure fig:vcol-critical {fig=d3-vcol-critical width=1.0}
Ba đồ thị 4-tới hạn: (a) $K_4$, (b) bánh xe $W_5$ và (c) bánh xe $W_7$, mỗi đồ thị với một cách tô bằng bốn màu. Một phép tìm kiếm qua mọi cách tô màu cho thấy mỗi đồ thị có $\chi = 4$ và mỗi đồ thị mất tính chất này khi bỏ đi một cạnh bất kỳ.
:::

Mọi bánh xe lẻ $W_{2r+1}$ đều là 4-tới hạn. Vành của nó là một chu trình lẻ cần ba màu, và tâm thấy cả ba màu đó. Nếu ta bỏ một nan hoa tại một đỉnh $v$ của vành, ta tô vành bằng ba màu sao cho chỉ $v$ có màu 3, rồi cho tâm màu 3. Nếu ta bỏ một cạnh của vành, vành trở thành một đường đi với hai màu, và tâm nhận màu thứ ba.

Một đồ thị $k$-tới hạn là liên thông, vì nếu không thì một thành phần liên thông sẽ cần $k$ màu (@exr:vcol-critical-connected). Mọi đồ thị $G$ với $\chi(G) = k$ đều chứa một đồ thị con $k$-tới hạn: trong các đồ thị con có sắc số $k$, lấy một đồ thị con có tổng số đỉnh và số cạnh ít nhất. Vậy một cận của $\chi$ đúng với các đồ thị tới hạn thì đúng với mọi đồ thị.

## Bậc nhỏ nhất và clique tách

::: theorem thm:vcol-critical-degree (Đồ thị tới hạn có bậc nhỏ nhất lớn)
Mọi đồ thị $k$-tới hạn $G$ đều có $\delta(G) \ge k - 1$.
:::

::: proof
Giả sử một đỉnh $v$ có bậc nhiều nhất $k - 2$. Đồ thị $G - v$ là một đồ thị con thực sự, nên nó có một cách tô màu đúng bằng $k - 1$ màu. Các đỉnh kề của $v$ dùng nhiều nhất $k - 2$ trong số các màu này, nên còn một màu trống cho $v$. Điều này tô $G$ bằng $k - 1$ màu, một điều không thể.
:::

::: lean thm:vcol-critical-degree
:::

Một tập đỉnh $S$ [tách]{.idx} một đồ thị liên thông $G$ nếu $G - S$ không liên thông. Một [clique tách]{.idx} là một tập tách đồng thời là một clique. Một đỉnh cắt là một clique tách cỡ 1.

::: proposition prop:vcol-critical-no-cut (Không có clique tách) {lean="none: Mathlib has no critical graphs; to glue colorings over a clique is long"}
Một đồ thị $k$-tới hạn không có clique tách. Đặc biệt, một đồ thị $k$-tới hạn với $k \ge 3$ là 2-liên thông.
:::

::: proof
Cho $S$ là một clique của một đồ thị $k$-tới hạn $G$ sao cho $G - S$ không liên thông. Chia các thành phần liên thông của $G - S$ thành hai nhóm khác rỗng với các tập đỉnh $A$ và $B$. Cho $G_1 = G[A \cup S]$ và $G_2 = G[B \cup S]$. Mỗi $G_i$ thiếu một đỉnh của $G$, nên nó có một cách tô màu đúng $c_i$ bằng $k - 1$ màu. Các đỉnh của $S$ đôi một kề nhau, nên chúng nhận các màu khác nhau dưới $c_1$ và dưới $c_2$. Đặt lại tên các màu của $c_2$ sao cho $c_2(s) = c_1(s)$ với mọi $s \in S$. Không cạnh nào của $G$ nối $A$ với $B$, nên $c_1$ và $c_2$ gộp lại cho một cách tô màu đúng của $G$ bằng $k - 1$ màu. Điều này không thể xảy ra.

Với khẳng định thứ hai, một đỉnh cắt là một clique tách cỡ 1.
:::

## Độ liên thông cạnh

Một đồ thị $k$-tới hạn cũng khó bị cắt bằng các cạnh [@dirac1952b]. Chứng minh ghép hai cách tô màu qua một lát cắt, và định lý Kőnig ghép cặp các màu của chúng.

::: theorem thm:vcol-dirac-edge-connected (Định lý Dirac về độ liên thông cạnh) {lean="none: needs critical graphs and edge cuts; the proof is long"}
Mọi đồ thị $k$-tới hạn với $k \ge 2$ đều là $(k - 1)$-liên thông cạnh.
:::

::: proof
Cho $G$ là $k$-tới hạn, và giả sử một tập $F$ gồm nhiều nhất $k - 2$ cạnh làm $G$ mất liên thông. Cho $X$ là tập đỉnh của một thành phần liên thông của $G - F$ và $Y = V(G) \setminus X$. Cả hai tập đều khác rỗng, và mọi cạnh giữa $X$ và $Y$ đều nằm trong $F$. Các đồ thị $G[X]$ và $G[Y]$ là các đồ thị con thực sự, nên chúng có các cách tô màu đúng bằng các màu $1, \dots, k - 1$. Cho $X_1, \dots, X_{k-1}$ và $Y_1, \dots, Y_{k-1}$ là các lớp màu của chúng, một số lớp có thể rỗng.

Ta muốn một hoán vị $\pi$ của các màu sao cho không cạnh nào của $F$ nối $X_i$ với $Y_{\pi(i)}$. Khi đó màu $i$ trên $X_i$ và màu $i$ trên $Y_{\pi(i)}$ cho một cách tô màu đúng của $G$ bằng $k - 1$ màu, một mâu thuẫn. Cho $H$ là đồ thị hai phía với các phía $\{X_1, \dots, X_{k-1}\}$ và $\{Y_1, \dots, Y_{k-1}\}$, với $X_i$ kề $Y_j$ khi không cạnh nào của $F$ nối $X_i$ với $Y_j$. Ta cần một cặp ghép hoàn hảo của $H$.

Mỗi cạnh của $F$ loại bỏ nhiều nhất một cặp $(X_i, Y_j)$, nên nhiều nhất $k - 2$ cặp không phải là cạnh của $H$. Giả sử $H$ không có cặp ghép hoàn hảo. Theo định lý Kőnig (@thm:konig), $H$ có một phủ đỉnh với $a$ đỉnh ở phía $X$ và $b$ đỉnh ở phía $Y$, trong đó $a + b \le k - 2$. $k - 1 - a \ge 1$ lớp $X_i$ nằm ngoài phủ và $k - 1 - b \ge 1$ lớp $Y_j$ nằm ngoài phủ không có cạnh nào của $H$ giữa chúng. Vậy có ít nhất
$$ (k - 1 - a)(k - 1 - b) \ge (k - 1 - a) + (k - 1 - b) - 1 = 2k - 3 - (a + b) \ge k - 1 $$
cặp không phải là cạnh của $H$. Ở đây ta đã dùng $st \ge s + t - 1$ với $s, t \ge 1$, tức là $(s - 1)(t - 1) \ge 0$. Điều này mâu thuẫn với cận $k - 2$.
:::

Cận này là chính xác với $K_k$, đồ thị $(k - 1)$-liên thông cạnh nhưng không $k$-liên thông cạnh.

## Cấu trúc của các đồ thị tới hạn

Ta phát biểu thêm hai định lý mà không chứng minh. Định lý thứ nhất nói về các đỉnh có bậc nhỏ nhất $k - 1$. Một [cây Gallai]{.idx} là một đồ thị liên thông trong đó mọi khối đều là một đồ thị đầy đủ hoặc một chu trình lẻ.

::: theorem thm:vcol-gallai-low (Định lý Gallai về các đỉnh bậc thấp) {lean="none: needs Gallai trees and list coloring; the proof is long"}
Cho $G$ là $k$-tới hạn với $k \ge 4$, và cho $L$ là tập các đỉnh bậc $k - 1$. Khi đó mọi thành phần liên thông của $G[L]$ đều là một cây Gallai.
:::

T. Gallai chứng minh điều này năm 1963 [@gallai1963]. Các khối là các khối của định lý Brooks.

Định lý thứ hai dựng mọi đồ thị với $\chi \ge k$. Cho $G_1$ và $G_2$ là hai đồ thị rời nhau, với một cạnh $x_1 y_1$ của $G_1$ và một cạnh $x_2 y_2$ của $G_2$. [Phép nối Hajós]{.idx} của $G_1$ và $G_2$ bỏ hai cạnh đó, nhập $x_1$ và $x_2$ thành một đỉnh, và thêm cạnh $y_1 y_2$. @fig:vcol-hajos cho thấy phép nối hai bản sao của $K_4$.

::: figure fig:vcol-hajos {fig=d3-vcol-hajos width=0.8}
Phép nối Hajós của hai bản sao của $K_4$. (a) Hai bản sao có chung đỉnh $x$, và các cạnh nét đứt $x y_1$ và $x y_2$ bị bỏ đi. (b) Cạnh mới $y_1 y_2$ hoàn tất phép nối. Kết quả là con thoi Moser, với 7 đỉnh và 11 cạnh. Nó là 4-tới hạn.
:::

::: proposition prop:vcol-hajos-join (Phép nối giữ $k$ màu) {lean="none: Mathlib has no Hajós join; the proof is long"}
Nếu $\chi(G_1) \ge k$ và $\chi(G_2) \ge k$, thì phép nối Hajós $G$ của chúng có $\chi(G) \ge k$.
:::

::: proof
Giả sử $G$ có một cách tô màu đúng $c$ bằng $k - 1$ màu, và cho $x$ là đỉnh được nhập. Thu hẹp của $c$ về phần đến từ $G_1$ là một cách tô màu đúng của $G_1 - x_1 y_1$. Nếu $c(x) \ne c(y_1)$, nó sẽ là một cách tô màu đúng của $G_1$ bằng $k - 1$ màu. Vậy $c(x) = c(y_1)$. Tương tự, $c(x) = c(y_2)$. Khi đó $c(y_1) = c(y_2)$, nhưng $y_1 y_2$ là một cạnh.
:::

::: theorem thm:vcol-hajos (Định lý Hajós) {lean="none: Hajós's theorem is not in Mathlib; the proof is long"}
Một đồ thị có sắc số ít nhất $k$ khi và chỉ khi nó chứa một đồ thị con dựng được từ các bản sao của $K_k$ bằng các phép nối Hajós và bằng cách nhập hai đỉnh không kề nhau thành một.
:::

G. Hajós chứng minh điều này năm 1961 [@hajos1961]. Chiều “khi” suy ra từ @prop:vcol-hajos-join, vì nhập hai đỉnh không kề nhau không thể làm giảm $\chi$. Chiều “chỉ khi” là phần khó.

::: check chk:vcol-critical
1. Chỉ ra rằng $C_5$ cùng thêm một đỉnh kề với hai đỉnh liên tiếp của chu trình không phải là 3-tới hạn.
2. Những đồ thị nào vừa 3-tới hạn vừa 3-chính quy?
3. Vì sao con thoi Moser có $\chi = 4$? Hãy dùng @prop:vcol-hajos-join.
:::
