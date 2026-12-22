---
title: Các đồ thị đặc biệt
source: content/D1-discrete-mathematics/09-graphs/04-special-graphs.md
source_hash: "d72f7891"
translator: agent
reviewed_by: ""
---

Một số đồ thị xuất hiện thường xuyên đến mức chúng có tên riêng. Mục này giới thiệu sáu họ đồ thị và một đồ thị riêng lẻ, được vẽ trong @fig:graph-gallery. Với mỗi đồ thị, ta đếm số đỉnh, số cạnh và tìm các bậc. Chúng là những ví dụ để thử các định lý của các chương sau.

::: figure fig:graph-gallery {fig=d1-graph-gallery width=1.0}
Sáu đồ thị có tên riêng. Đồ thị đầy đủ $K_5$ có tất cả 10 cặp đỉnh làm cạnh. Đồ thị chu trình $C_6$ và đồ thị đường đi $P_4$ là các đỉnh xếp thành vòng và thành hàng. Đồ thị hai phía đầy đủ $K_{3,3}$ nối mỗi đỉnh của phía này với mỗi đỉnh của phía kia. Đồ thị lập phương $Q_3$ có 8 đỉnh và 12 cạnh. Đồ thị Petersen có 10 đỉnh và 15 cạnh.
:::

## Đồ thị đầy đủ, đồ thị đường đi và đồ thị chu trình

::: definition def:graph-complete-path-cycle (Đồ thị đầy đủ, đồ thị đường đi, đồ thị chu trình)
Cho $n \ge 1$.

1. **Đồ thị đầy đủ** $K_n$ có $n$ đỉnh và mọi cặp đỉnh đều là cạnh.
2. **Đồ thị đường đi** $P_n$ có các đỉnh $v_1, \dots, v_n$ và các cạnh $v_1 v_2, v_2 v_3, \dots, v_{n-1} v_n$.
3. Với $n \ge 3$, **đồ thị chu trình** $C_n$ là đồ thị đường đi $P_n$ thêm một cạnh nữa, $v_n v_1$.
:::

::: lean def:graph-complete-path-cycle
:::

Đồ thị $K_n$ có $\binom{n}{2}$ cạnh và là đồ thị $(n - 1)$-chính quy. Đồ thị đường đi $P_n$ có $n - 1$ cạnh; khi $n \ge 3$, hai đỉnh ở hai đầu có bậc 1 và các đỉnh còn lại có bậc 2. Đồ thị chu trình $C_n$ có $n$ cạnh và là đồ thị 2-chính quy. Một đồ thị chu trình cần $n \ge 3$: với hai đỉnh, cạnh $v_2 v_1$ sẽ là cạnh $v_1 v_2$ lặp lại lần thứ hai. Đồ thị có $n$ đỉnh và không có cạnh nào là [đồ thị rỗng]{.idx}.

Một số sách đánh số đồ thị đường đi theo số cạnh và viết $P_n$ cho đồ thị đường đi có $n$ cạnh và $n + 1$ đỉnh. Trong tập sách này, chỉ số luôn là số đỉnh. Độ dài của một đường đi, tức là số cạnh của nó, sẽ được định nghĩa ở Chương 10.

## Đồ thị hai phía

::: definition def:bipartite-graph (Đồ thị hai phía)
Một đồ thị $G = (V, E)$ là **đồ thị hai phía** khi $V$ là hợp của hai tập rời nhau $X$ và $Y$ sao cho mỗi cạnh có một đầu mút thuộc $X$ và một đầu mút thuộc $Y$. Cặp $(X, Y)$ là một [phân hoạch hai phía]{.idx} của $G$, và $X$, $Y$ là các [phía]{.idx} của nó.
:::

::: lean def:bipartite-graph
:::

Không cạnh nào của một đồ thị hai phía có cả hai đầu mút ở cùng một phía. Đồ thị người làm và công việc trong @sec:graphs-as-models là đồ thị hai phía, với những người làm ở một phía và các công việc ở phía kia. Đồ thị đường đi $P_n$ là đồ thị hai phía: đặt các đỉnh có chỉ số lẻ vào $X$ và các đỉnh có chỉ số chẵn vào $Y$. Đồ thị chu trình $C_n$ là đồ thị hai phía khi $n$ chẵn và không phải khi $n$ lẻ. Chương 10 chứng minh quy tắc tổng quát: một đồ thị là đồ thị hai phía khi và chỉ khi nó không có chu trình nào có độ dài lẻ.

::: definition def:graph-complete-bipartite (Đồ thị hai phía đầy đủ)
Với $p, q \ge 1$, **đồ thị hai phía đầy đủ** $K_{p,q}$ có hai phía rời nhau, $X$ gồm $p$ đỉnh và $Y$ gồm $q$ đỉnh, và có tất cả $pq$ cặp $xy$ với $x \in X$ và $y \in Y$ làm cạnh.
:::

::: lean def:graph-complete-bipartite
:::

Các đỉnh của $X$ có bậc $q$ và các đỉnh của $Y$ có bậc $p$. Đồ thị $K_{1,q}$ là một [đồ thị hình sao]{.idx}. Đồ thị $K_{3,3}$ là đồ thị của một câu đố cổ: nối ba ngôi nhà với ba cái giếng, mỗi nhà với mỗi giếng, sao cho không có hai lối đi nào cắt nhau. Chương 13 chứng minh rằng không thể làm được điều này trên mặt phẳng.

::: proposition prop:graph-bipartite-sides (Bậc ở hai phía)
Cho $G$ là một đồ thị hai phía với các phía $X$ và $Y$. Khi đó
$$ \sum_{x \in X} \deg(x) = \sum_{y \in Y} \deg(y) = \lvert E \rvert . $$
Nói riêng, nếu $G$ là đồ thị $k$-chính quy với $k \ge 1$, thì $\lvert X \rvert = \lvert Y \rvert$.
:::

::: proof
Mỗi cạnh có đúng một đầu mút thuộc $X$. Vì vậy các cặp $(x, e)$ với $x \in X$ và $x \in e$ tương ứng một đối một với các cạnh, và số cặp đó là $\lvert E \rvert$; đếm theo đỉnh thì số cặp bằng tổng các bậc trong $X$. Điều tương tự đúng với $Y$. Nếu $G$ là $k$-chính quy, hai tổng lần lượt là $k \lvert X \rvert$ và $k \lvert Y \rvert$, và vì $k \ge 1$ nên ta có thể chia cho $k$.
:::

::: lean prop:graph-bipartite-sides
:::

## Đồ thị siêu lập phương và đồ thị Petersen

::: definition def:graph-hypercube (Đồ thị siêu lập phương)
Với $d \ge 1$, **đồ thị siêu lập phương** $Q_d$ có các đỉnh là $2^d$ từ nhị phân độ dài $d$, và hai từ kề nhau khi chúng khác nhau ở đúng một vị trí.
:::

::: lean def:graph-hypercube
:::

Đồ thị lập phương $Q_3$ trong @fig:graph-gallery có các từ $000, 001, \dots, 111$ ở các đỉnh, mỗi vị trí trong từ ứng với một hướng trong không gian. Mỗi từ có đúng $d$ đỉnh kề, mỗi đỉnh kề ứng với một vị trí mà ta có thể thay đổi, nên $Q_d$ là $d$-chính quy, và theo @thm:handshake nó có $d \, 2^d / 2 = d \, 2^{d-1}$ cạnh. Đồ thị siêu lập phương là đồ thị hai phía: gọi $X$ là tập các từ có một số chẵn chữ số 1 và $Y$ là tập các từ có một số lẻ chữ số 1. Thay đổi một vị trí làm số chữ số 1 thay đổi đúng một đơn vị, nên mỗi cạnh nối $X$ với $Y$. Các máy tính trong một mạng đôi khi được nối với nhau như các đỉnh của $Q_d$, để mỗi máy chỉ có $d$ đường nối và mỗi thông điệp cần nhiều nhất $d$ bước.

::: definition def:graph-petersen (Đồ thị Petersen)
**Đồ thị Petersen** có các đỉnh là các tập con 2 phần tử của $\{1, 2, 3, 4, 5\}$, và hai tập con kề nhau khi chúng rời nhau.
:::

::: lean def:graph-petersen
:::

Có $\binom{5}{2} = 10$ đỉnh. Một tập con 2 phần tử $\{a, b\}$ rời nhau với $\binom{3}{2} = 3$ tập con của ba phần tử còn lại, nên đồ thị này là 3-chính quy, với 15 cạnh. Hình vẽ trong @fig:graph-gallery biểu diễn nó gồm một chu trình ngoài có năm đỉnh, một ngôi sao bên trong có năm đỉnh, và năm nan hoa. Chẳng hạn chu trình ngoài có thể là $12, 34, 51, 23, 45$, mỗi đỉnh rời nhau với đỉnh tiếp theo. Các đỉnh bên trong là $35, 52, 24, 41, 13$, mỗi đỉnh nối với đỉnh bên ngoài rời nhau với nó. Đồ thị Petersen không có tam giác và không có chu trình độ dài 4. Nhiều giả thuyết về đồ thị bị bác bỏ trước tiên trên đồ thị này, và nó xuất hiện ở Chương 10 và Chương 13 như một phản ví dụ.

::: example ex:graph-k4-q3 (Đếm cạnh theo ba cách)
Đồ thị $K_4$ có $\binom{4}{2} = 6$ cạnh. Theo bổ đề bắt tay, nó có $4 \cdot 3 / 2 = 6$ cạnh. Nó cũng là đồ thị của khối tứ diện, với 4 đỉnh và 6 cạnh. Đồ thị $Q_3$ có $3 \cdot 2^2 = 12$ cạnh, là 12 cạnh của một khối lập phương, và $K_{3,3}$ có $3 \cdot 3 = 9$ cạnh.
:::

::: check chk:graph-special
1. Các đồ thị $K_{10}$, $C_{10}$, $P_{10}$ và $K_{4,6}$ có bao nhiêu cạnh?
2. $K_3$ có phải là đồ thị hai phía không? $K_{1,5}$ thì sao? $Q_1$ thì sao?
3. Trong đồ thị Petersen, những đỉnh nào là đỉnh kề của $\{1, 2\}$? Hai đỉnh $\{1, 2\}$ và $\{1, 3\}$ có những đỉnh kề chung nào?
:::
