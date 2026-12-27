---
title: "Xếp các lát cắt"
source: content/C7-combinatorial-optimization/03-paths-trees/03-spst-cut-packing.md
source_hash: "9c627743"
translator: agent
reviewed_by: ""
---

Một nhóm cảnh sát chặn đường quanh A. Trong mỗi tối của 15 tối tới, họ vẽ một đường cong khép kín có A ở trong và G ở ngoài, rồi kiểm tra mọi chiếc xe đi qua nó. Mỗi đường đi từ A đến G đều cắt mỗi đường cong. Nếu con đường AC bị nhiều nhất 6 trong 15 đường cong cắt, AB bị nhiều nhất 5, và cứ thế, thì một đường đi có độ dài $\ell$ gặp nhiều nhất $\ell$ đường cong. Vậy mỗi đường đi dài ít nhất 15 km. Ta có tìm được 15 đường cong như vậy không?

## Các tầng theo khoảng cách

Lấy lại các khoảng cách từ A, và với $i = 1, \dots, 15$, vẽ tập $U_i$ gồm các thị trấn ở khoảng cách nhỏ hơn $i$.

| $i$ | 1 đến 5 | 6 | 7 đến 9 | 10, 11 | 12 đến 15 |
| --- | --- | --- | --- | --- | --- |
| $U_i$ | A | A, B, H | A, B, C, H | A, B, C, E, H | tất cả trừ G |
| số lần | 5 | 1 | 3 | 2 | 4 |

Con đường AC đi ra khỏi $U_1, \dots, U_6$ và không đi ra khỏi tập nào khác. Như vậy là sáu lần, và AC dài 6 km. Con đường FG chỉ đi ra khỏi bốn tập cuối, và nó dài 6 km. Không con đường nào bị dùng nhiều lần hơn độ dài của nó cho phép. Vậy 15 lát cắt xếp vừa vào các độ dài, và điều này lại chứng minh rằng không đường đi nào ngắn hơn 15 km. @fig:spst-cuts vẽ năm tập khác nhau.

::: figure fig:spst-cuts {fig=c7-spst-cuts width=0.7}
Các lát cắt của bảng, vẽ trên bản đồ. Mỗi đường cong khép kín có A ở trong và G ở ngoài, và con số trên đường cong cho biết nó được dùng bao nhiêu lần. Đường đi đậm A, C, D, G cắt mỗi đường cong đúng một lần: AC cắt các đường cong mang số 5 và 1, CD cắt các đường cong mang số 3 và 2, và DG cắt đường cong mang số 4.
:::

Với một tập đỉnh $U$ của một đồ thị có hướng, cho $\delta^+(U)$ là tập các cung đi ra khỏi $U$, tức là $\delta^+(U) = \{(v, w) \in A : v \in U, \ w \notin U\}$. Cho $\delta^-(U) = \delta^+(V \setminus U)$ là tập các cung đi vào $U$. Với $s \in U$ và $t \notin U$, tập $\delta^+(U)$ là một *lát cắt $s$-$t$*. Ta nói rằng $k$ lát cắt, được phép lặp lại, *xếp vừa vào* các chi phí $c$ nếu mỗi cung $a$ nằm trong nhiều nhất $c(a)$ lát cắt trong số đó.

::: theorem thm:spst-cut-packing (Đường đi và phép xếp các lát cắt) {lean="none: Mathlib không có lát cắt của đồ thị có hướng có chi phí; được các phép thử Go kiểm tra"}
Cho các chi phí của $D$ là số nguyên không âm, và cho $t \ne s$ tới được từ $s$. Khi đó chi phí nhỏ nhất của một đường đi từ $s$ đến $t$ bằng số lớn nhất các lát cắt $s$-$t$ xếp vừa vào $c$. Các lát cắt $\delta^+(U_i)$ với
$$ U_i = \{ v \in V : \delta(s, v) < i \}, \quad i = 1, \dots, \delta(s, t) , $$ {#eq:spst-layers}
đạt số lớn nhất này.
:::

::: proof
Cho $k$ lát cắt xếp vừa vào $c$, và cho $P$ là một đường đi từ $s$ đến $t$. Với mỗi lát cắt, $P$ xuất phát ở trong $U$ và kết thúc ở ngoài. Vậy $P$ có một cung nằm trong lát cắt đó. Ta đếm các cặp gồm một lát cắt và một cung của $P$ nằm trong nó. Có ít nhất $k$ cặp, và nhiều nhất $\sum_{a \in P} c(a) = c(P)$ cặp. Vậy $k \le c(P)$.

Bây giờ cho $k = \delta(s, t)$, và lấy các tập @eq:spst-layers. Với $1 \le i \le k$, ta có $s \in U_i$, vì $\delta(s, s) = 0 < i$, và $t \notin U_i$. Một cung $a = (v, w)$ đi ra khỏi $U_i$ khi và chỉ khi $\delta(s, v) < i \le \delta(s, w)$. Số các $i$ như vậy với $i \le k$ là
$$ \max \bigl( 0, \ \min(\delta(s, w), k) - \min(\delta(s, v), k) \bigr) . $$
Nếu $\delta(s, v) \ge k$, số này bằng 0. Nếu không, $v$ tới được, và $\delta(s, w) \le \delta(s, v) + c(a)$, nên số này nhiều nhất bằng $c(a)$. Do đó $k$ lát cắt này xếp vừa vào $c$.
:::

Các tập lồng nhau, $U_1 \subseteq U_2 \subseteq \dots \subseteq U_k$. Vậy có nhiều nhất $n - 1$ tập khác nhau. Một cung có chi phí 0 không nằm trong lát cắt nào của một phép xếp. Còn một cung *đi vào* một tập $U_i$ thì không được tính, nên một con đường một chiều từ $t$ quay về $s$ không có ảnh hưởng gì, dù nó ngắn đến đâu.

Định lý này có dạng của định lý Menger với các vai trò đổi chỗ cho nhau. Trong @thm:flw-menger-arcs, lát cắt nhỏ và các đường đi được xếp. Ở đây, đường đi ngắn và các lát cắt được xếp.

## Bài toán quy hoạch tuyến tính thứ ba

Các lát cắt là nghiệm đối ngẫu của một bài toán có nhiều ràng buộc:
$$ \min cx \quad \text{với ràng buộc} \quad x \ge 0, \quad x(\delta^+(U)) \ge 1 \ \text{ với mỗi } U \text{ có } s \in U, \ t \notin U . $$ {#eq:spst-cut-program}
Theo @prop:pldy-duality, một nghiệm đối ngẫu cho mỗi tập một trọng số $y_U \ge 0$, sao cho với mỗi cung $a$, các trọng số của những lát cắt chứa nó có tổng nhiều nhất bằng $c(a)$. Hàm mục tiêu là $\sum_U y_U$. Vậy @thm:spst-cut-packing nói rằng với các chi phí nguyên không âm, cả hai bài toán có nghiệm tối ưu nguyên, và một trong các nghiệm ấy là một đường đi. Với các chi phí thực không âm, ta lấy các giá trị khác nhau $0 = d_0 < d_1 < \dots < d_r = \delta(s, t)$ trong các số $\min(\delta(s, v), \delta(s, t))$. Tập $\{v : \delta(s, v) < d_j\}$ nhận trọng số $d_j - d_{j-1}$, và phép đếm trong chứng minh trở thành một tổng các độ dài. Nếu $t$ không tới được, thì tập tất cả các đỉnh tới được có một lát cắt rỗng. Lát cắt rỗng xếp vừa bao nhiêu lần cũng được, và bài toán @eq:spst-cut-program không có nghiệm chấp nhận được.

Hãy so sánh điều này với các thế của @def:spst-potential. Nếu thế chấp nhận được $\pi$ có các giá trị nguyên và $\pi(s) = 0$, thì các tập $\{v : \pi(v) < i\}$ với $i = 1, \dots, \pi(t)$ là những lát cắt như vậy. Vậy một thế là một phép xếp ở dạng nén: $n$ con số thay cho đến $\delta(s, t)$ tập. Với các chi phí có thể âm, chỉ còn lại thế.

::: check chk:spst-cut-packing
1. Trên bản đồ, hãy tìm 9 lát cắt giữa A và E xếp vừa vào các độ dài.
2. Mọi độ dài giảm một nửa. Bây giờ bao nhiêu lát cắt giữa A và G xếp vừa? Tổng lớn nhất của các trọng số thực là bao nhiêu?
3. Bạn được những lát cắt nào từ thế có các giá trị $0, 3, 6, 11, 7, 9, 15, 3$ từ A đến H? Mỗi lát cắt xuất hiện bao nhiêu lần?
:::
