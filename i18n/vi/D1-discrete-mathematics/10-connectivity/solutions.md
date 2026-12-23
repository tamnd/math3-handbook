---
title: Lời giải
source: content/D1-discrete-mathematics/10-connectivity/solutions.md
source_hash: "065b916f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:conn-walks
1. Có: sáu cạnh của nó đều có trong đồ thị và sáu đỉnh đầu tiên của nó khác nhau, nên nó là một chu trình độ dài 6. Danh sách $(2, 3, 4, 5, 2, 1)$ dùng năm cạnh khác nhau, nên nó là một đường đi không lặp cạnh, nhưng nó đi qua 2 hai lần, nên nó không phải là một đường đi.
2. Đỉnh 6 ở các vị trí 0 và 4. Phép cắt để lại $(6, 5, 4)$, một đường đi.
3. $(1, 2, 3, 1, 2, 3, 1)$ đi quanh tam giác hai lần. Nó có độ dài 6, nó không phải là một chu trình, và tam giác nằm trong nó.
:::

::: answer chk:conn-components
1. Các thành phần liên thông có các tập đỉnh $\{1, 2, 3\}$, $\{4, 5\}$, $\{6, 7\}$ và $\{8\}$, nên có 4 thành phần.
2. Ít nhất là $20 - 15 = 5$ theo @prop:conn-edges-components. Năm là có thể: đường đi $P_{16}$ có 15 cạnh, và thêm 4 đỉnh cô lập thì được 20 đỉnh.
3. Cho $G$ là một đồ thị không liên thông, và $u$, $v$ là hai đỉnh. Nếu chúng nằm trong hai thành phần liên thông khác nhau của $G$, thì $uv$ là một cạnh của $\overline{G}$. Nếu chúng nằm trong cùng một thành phần, lấy một đỉnh $w$ trong một thành phần khác. Khi đó $uw$ và $wv$ là các cạnh của $\overline{G}$. Vậy $\overline{G}$ liên thông, với đường kính nhiều nhất là 2.
:::

::: answer chk:conn-bfs
1. Từ một đỉnh: 1 đỉnh ở khoảng cách 0, 3 đỉnh ở khoảng cách 1 và 6 đỉnh ở khoảng cách 2. Theo cách mô tả của Chương 9 bằng các tập con 2 phần tử của $\{1, \dots, 5\}$, hai tập con có chung một phần tử thì gộp lại có ba phần tử, và hai phần tử còn lại tạo thành một đỉnh kề chung. Vậy mọi khoảng cách đều nhiều nhất là 2, và đường kính là 2.
2. Hàng đợi lần lượt là $(0)$, $(5, 1)$, $(1, 4)$, $(4, 2)$, $(2, 3)$, $(3)$. Các khoảng cách không đổi, nhưng đường đi tới 3 theo các đỉnh cha bây giờ là $(0, 5, 4, 3)$.
3. Một ngăn xếp đi theo một lối đi xa hết mức có thể, và nó có thể gán cho một đỉnh độ dài của một lối đi dài. Trong $C_5$ với các đỉnh $0, \dots, 4$ theo thứ tự, từ 0 ngăn xếp lấy 4 trước, rồi 3, và 3 tìm ra 2 với giá trị 3, nhưng $d(0, 2) = 2$.
:::

::: answer chk:conn-dfs
1. Đánh số các đỉnh $1, \dots, 5$ theo thứ tự và bắt đầu tại 1. Phép tìm kiếm đi qua $1, 2, 3, 4, 5$, và cây là một đường đi. Cạnh $51$ không nằm trong cây, và nó nối 5 với gốc 1, một tổ tiên của 5.
2. Cả $n - 1$ cạnh của $P_n$ đều là cầu, vì $P_n$ không có chu trình. Không cạnh nào của $C_n$ là cầu.
3. Mỗi đỉnh, trừ gốc của thành phần liên thông chứa nó, có một cạnh của cây nối tới đỉnh cha của nó, nên có $n - c$ cạnh của cây.
:::

::: answer chk:conn-euler
1. $K_n$ với $n$ lẻ, vì khi đó mọi bậc $n - 1$ đều chẵn. $K_{p,q}$ khi $p$ và $q$ đều chẵn, vì các bậc là $q$ và $p$.
2. Không: cả 10 đỉnh của đồ thị Petersen đều có bậc lẻ 3. Có: $Q_4$ liên thông và là đồ thị 4-chính quy.
3. Hai. Một đường đi không lặp cạnh có hai đầu mút, và mỗi đỉnh bậc lẻ phải là một đầu mút, nên một đường đi không lặp cạnh là không đủ. Thêm hai cạnh mới ghép bốn đỉnh bậc lẻ thành hai cặp. Đồ thị nhận được có một chu trình Euler, và khi bỏ hai cạnh mới, chu trình này tách thành hai đường đi không lặp cạnh.
:::

::: answer chk:conn-hamilton
1. $K_{3,3}$ là đồ thị Hamilton: với hai phía $\{a_1, a_2, a_3\}$ và $\{b_1, b_2, b_3\}$, lấy $(a_1, b_1, a_2, b_2, a_3, b_3, a_1)$. $K_{3,4}$ thì không: nó là đồ thị hai phía có 7 đỉnh.
2. Không: $Q_3$ có $n = 8$ và $\delta = 3 < 4$. Dù vậy nó vẫn là đồ thị Hamilton: $000, 001, 011, 010, 110, 111, 101, 100$ là một chu trình.
3. $\delta \ge 5 = n/2$, nên đồ thị có một chu trình Hamilton theo @thm:dirac. Bỏ một cạnh của chu trình đó để được một đường đi Hamilton.
:::

::: answer chk:conn-bipartite
1. Có, với hai phía $\{1, 3, 5\}$ và $\{2, 4, 6\}$. Cả bảy cạnh đều nối hai phía.
2. Không. Khi bỏ cạnh $34$, tam giác $1, 2, 3$ vẫn còn đó.
3. Theo đúng một cách. Mỗi hành trình đổi phía sau mỗi bước, nên phía của mỗi đỉnh được xác định bởi phía của một đỉnh $s$ và tính chẵn lẻ của khoảng cách từ $s$. Nếu bạn đếm hai phía có thứ tự, thì có hai cách.
:::

## Bài tập

::: solution exr:conn-find-paths
1. $(1, 2, 3, 4)$, $(1, 2, 5, 4)$, $(1, 6, 5, 4)$ và $(1, 6, 5, 2, 3, 4)$.
2. $(1, 2, 5, 6, 1)$ và $(2, 3, 4, 5, 2)$ có độ dài 4, và $(1, 2, 3, 4, 5, 6, 1)$ có độ dài 6.
3. $d(1, 4) = 3$: các đỉnh kề $2, 6$ của 1 và các đỉnh kề $3, 5$ của 4 không có đỉnh nào chung, nên không có đường đi nào độ dài 2. Đường kính là 3, đạt được tại các cặp $1, 4$ và $3, 6$; mọi cặp khác có khoảng cách nhiều nhất là 2.
:::

::: solution exr:conn-components-count
Các số chẵn $2, 4, \dots, 14$ tạo thành một khối. Các số 3, 9 và 15 nối vào khối đó qua 6, số 5 qua 10, và số 7 qua 14. Các số 11 và 13 không có bội nào không vượt quá 15 ngoài chính chúng, nên chúng là các đỉnh cô lập. Các thành phần liên thông có các tập đỉnh $\{2, \dots, 10, 12, 14, 15\}$, $\{11\}$ và $\{13\}$. Mỗi cạnh mới làm số thành phần liên thông giảm nhiều nhất 1, nên cần hai cạnh mới, và hai cạnh $\{2, 11\}$ và $\{2, 13\}$ là đủ.
:::

::: solution exr:conn-distances
Các lớp là $\{000\}$, $\{100, 010, 001\}$, $\{110, 101, 011\}$ và $\{111\}$, với 1, 3, 3 và 1 đỉnh. Trong $Q_d$, khoảng cách từ $00 \cdots 0$ tới một từ là số chữ số 1 của từ đó, nên có $\binom{d}{k}$ từ ở khoảng cách $k$.
:::

::: solution exr:conn-euler-given
$K_6$: cả sáu bậc đều bằng 5, nên không có cả hai. $K_{2,5}$: hai đỉnh của phía nhỏ có bậc 5 và các đỉnh còn lại có bậc 2, nên có một đường đi Euler giữa hai đỉnh đó, và không có chu trình Euler. Đồ thị Petersen: mười bậc lẻ, không có cả hai. Đồ thị bát diện: mọi bậc đều bằng 4, nên nó có một chu trình Euler. $W_5$: năm đỉnh ngoài có bậc 3 và đỉnh tâm có bậc 5, nên không có cả hai.
:::

::: solution exr:conn-min-degree-path
1. Cho $(v_0, \dots, v_l)$ là một đường đi dài nhất. Mọi đỉnh kề của $v_l$ đều nằm trên đường đi, vì nếu không thì đường đi còn dài thêm được. Vậy $v_l$ có ít nhất $k$ đỉnh kề trong số $v_0, \dots, v_{l-1}$, và $l \ge k$.
2. Cho $v_i$ là đỉnh kề của $v_l$ có chỉ số nhỏ nhất. Vì $v_l$ có ít nhất $k$ đỉnh kề trong số $l$ đỉnh, nên $i \le l - k$. Khi đó $(v_i, v_{i+1}, \dots, v_l, v_i)$ là một chu trình độ dài $l - i + 1 \ge k + 1 \ge 3$.
3. Trong $K_{k+1}$ ta có $\delta = k$, đường đi dài nhất có độ dài $k$, và chu trình dài nhất có độ dài $k + 1$.
:::

::: solution exr:conn-dominoes
1. Mỗi quân $\{a, b\}$ là một cạnh từ $a$ tới $b$, và một quân đôi là một khuyên. Mỗi đỉnh có 6 cạnh tới các đỉnh khác và một khuyên, nên bậc của nó là $6 + 2 = 8$. Đa đồ thị này liên thông, nên nó có một chu trình Euler theo @thm:euler-trail. Hai cạnh liên tiếp của chu trình có chung một đỉnh, và đỉnh đó là số mà tại đó hai quân chạm nhau.
2. Bây giờ mỗi bậc là $5 + 2 = 7$, nên cả sáu đỉnh đều có bậc lẻ. Một đường đi Euler cho phép nhiều nhất hai đỉnh như thế, nên không có hàng nào và cũng không có vòng nào.
3. Ba. Mỗi hàng là một đường đi không lặp cạnh, và mỗi đỉnh trong sáu đỉnh bậc lẻ phải là một đầu mút của một hàng, nên hai hàng là không đủ. Thêm các cạnh $01$, $23$, $45$. Mọi bậc trở thành chẵn, và một chu trình Euler, khi bỏ ba cạnh mới, tách thành nhiều nhất ba hàng.
:::

::: solution exr:conn-two-regular
Cho $K$ là một thành phần liên thông, và $(v_0, \dots, v_l)$ là một đường đi dài nhất trong $K$. Đỉnh $v_l$ có hai đỉnh kề, cả hai đều nằm trên đường đi: $v_{l-1}$ và một đỉnh $v_i$ nào đó với $i < l - 1$. Nếu $i > 0$, thì $v_i$ có ba đỉnh kề $v_{i-1}$, $v_{i+1}$ và $v_l$, điều này không thể xảy ra. Vậy $i = 0$, và $C = (v_0, \dots, v_l, v_0)$ là một chu trình. Mỗi đỉnh của $C$ có cả hai đỉnh kề nằm trên $C$, nên không có cạnh nào đi ra khỏi $C$. Vì $K$ liên thông, nên $K = C$.
:::

::: solution exr:conn-bridge-even
Giả sử $uv$ là một cầu, và cho $H$ là thành phần liên thông chứa $u$ trong $G - uv$. Khi đó $v$ không nằm trong $H$. Mỗi đỉnh của $H$ khác $u$ có cùng bậc trong $H$ như trong $G$, là một số chẵn, còn $u$ có bậc $\deg(u) - 1$, là một số lẻ. Vậy $H$ có đúng một đỉnh bậc lẻ, trái với @thm:odd-degree-even.
:::

::: solution exr:conn-gray-code
1. Danh sách chứa mỗi đỉnh của $Q_d$ đúng một lần, và hai phần tử đứng cạnh nhau bất kỳ trong đó, kể cả phần tử cuối và phần tử đầu, đều kề nhau trong $Q_d$. Với $d \ge 2$, danh sách có $2^d \ge 4$ phần tử, nên nó là một chu trình đi qua mọi đỉnh.
2. Danh sách mới chứa mỗi từ độ dài $d + 1$ đúng một lần. Trong mỗi nửa, hai từ đứng cạnh nhau khác nhau ở một vị trí, như trong mã cũ. Ở giữa, $0 w_{2^d}$ và $1 w_{2^d}$ chỉ khác nhau ở vị trí đầu tiên, và từ cuối $1 w_1$ với từ đầu $0 w_1$ cũng vậy. Từ mã $0, 1$ cấp 1 ta được $00, 01, 11, 10$ rồi $000, 001, 011, 010, 110, 111, 101, 100$.
:::

::: solution exr:conn-bfs-maze
1. Lối đi ngắn nhất có 20 bước.
2. Có 50 ô trống, và từ `S` có thể tới được tất cả các ô đó. Có hai ô xa nhất, với khoảng cách 24: ngõ cụt ở hàng 5 và cột 9, và ô ở hàng 7 và cột 7. Hàng và cột được đánh số từ 0 ở góc trên bên trái.
3. Với thứ tự của các danh sách mà `Maze` dựng ra, đường đi theo các đỉnh cha của tìm kiếm theo chiều sâu có độ dài 28. Cây tìm kiếm theo chiều sâu ghi lại lối đi đầu tiên mà phép tìm kiếm đã đi để tới mỗi ô, và không có gì trong phép tìm kiếm làm cho lối đi này ngắn. Mê cung có những vòng hành lang, và phép tìm kiếm đi theo phía dài của một vòng như thế.
:::

::: solution exr:conn-dirac-sharp
Với $n = 2k - 1$ lẻ và $k \ge 2$, lấy hai bản sao của $K_k$ có một đỉnh chung $w$. Mỗi đỉnh khác $w$ có bậc $k - 1 = (n - 1)/2 = \lceil n/2 \rceil - 1$. Khi bỏ $w$, đồ thị có 2 thành phần liên thông, nhiều hơn 1, nên nó không phải là đồ thị Hamilton theo @prop:conn-hamilton-components. Với $n = 2k$ chẵn và $k \ge 2$, lấy $K_{k-1, k+1}$. Bậc nhỏ nhất của nó là $k - 1 = n/2 - 1$, và khi bỏ $k - 1$ đỉnh của phía nhỏ, nó có $k + 1$ thành phần liên thông.
:::

::: solution exr:conn-petersen-hamilton
1. Mỗi nan hoa trên $C$ chuyển từ các đỉnh ngoài sang các đỉnh trong hoặc ngược lại. $C$ kết thúc ở nơi nó bắt đầu, nên nó chuyển một số chẵn lần. Nó chuyển ít nhất một lần, vì nó đi qua cả hai loại đỉnh, và có 5 nan hoa, nên nó dùng 2 hoặc 4 nan hoa.
2. Hai nan hoa cắt $C$ thành một đường đi qua năm đỉnh ngoài và một đường đi qua năm đỉnh trong. Đường đi ngoài là chu trình ngoài bỏ đi một cạnh $u_j u_{j+1}$, nên hai đầu mút của nó là $u_j$ và $u_{j+1}$. Các nan hoa tại hai đầu mút này đi tới $v_j$ và $v_{j+1}$, hai đầu mút của đường đi trong. Các đỉnh trong tạo thành chu trình $(v_0, v_2, v_4, v_1, v_3, v_0)$, nên hai đầu mút của một đường đi qua tất cả các đỉnh trong thì kề nhau. Nhưng $v_j$ và $v_{j+1}$ không kề nhau.
3. Đỉnh $u_0$ có các cạnh $u_4 u_0$, $u_0 u_1$ và nan hoa của nó, và $C$ không dùng nan hoa đó, nên nó dùng hai cạnh còn lại. Tương tự, $C$ dùng $v_0 v_2$ và $v_0 v_3$. Bây giờ đỉnh $u_1$ đã có hai cạnh của $C$, là nan hoa của nó và $u_0 u_1$, nên $u_1 u_2 \notin C$; tương tự $u_3 u_4 \notin C$, $v_2 v_4 \notin C$ và $v_1 v_3 \notin C$. Đỉnh $v_1$ cần một cạnh thứ hai ngoài nan hoa của nó, và chỉ còn lại $v_1 v_4$. Vậy $C$ chứa $(u_0, u_1, v_1, v_4, u_4, u_0)$, một chu trình độ dài 5, và $C$ sẽ khép lại sau 5 đỉnh thay vì 10.
:::

::: solution exr:conn-max-cut
Với một cách chia các đỉnh thành hai phía, ta đếm số cạnh nối hai phía. Việc chuyển một đỉnh $v$ có $a$ đỉnh kề ở phía của nó và $b < a$ đỉnh kề ở phía kia làm số đếm tăng thêm $a - b \ge 1$. Số đếm nhiều nhất là $m$, nên các bước chuyển phải dừng. Lúc kết thúc, mỗi đỉnh $v$ có ít nhất $\deg(v)/2$ đỉnh kề ở phía kia. Lấy tổng theo $v$ thì mỗi cạnh nối hai phía được đếm hai lần, nên số cạnh như thế ít nhất là $\frac{1}{2} \sum_v \deg(v)/2 = m/2$. Các cạnh này, cùng với mọi đỉnh, tạo thành một đồ thị con hai phía.
:::

::: solution exr:conn-hierholzer-compute
1. Với thứ tự các cạnh của `Complete(7).Edges()`, `Circuit` cho
$$ (0, 6, 5, 4, 6, 3, 5, 2, 4, 3, 2, 6, 1, 5, 0, 4, 1, 3, 0, 2, 1, 0) . $$
21 cặp phần tử đứng cạnh nhau chính là 21 cạnh của $K_7$, mỗi cạnh một lần.
2. Một vòng là $(0, 6, 6, 5, 5, 4, 4, 6, 3, 5, 2, 4, 3, 3, 2, 2, 6, 1, 5, 0, 4, 1, 3, 0, 2, 1, 1, 0, 0)$: các quân là $06, 66, 65, \dots, 10, 00$.
3. Ở Königsberg cả bốn bậc đều lẻ, nên `Trail` trả về `nil`. Một cây cầu mới giữa $C$ và $D$ chỉ để lại $A$ và $B$ có bậc lẻ, và `Trail` trả về một đường đi không lặp cạnh từ đỉnh này tới đỉnh kia.
:::

::: solution exr:conn-ore-closure
1. Giả sử $G$ thỏa mãn điều kiện và không phải là đồ thị Hamilton. Thêm các cạnh giữa các đỉnh không kề nhau chừng nào đồ thị vẫn chưa là đồ thị Hamilton. Các bậc chỉ tăng lên, nên điều kiện vẫn đúng. Đồ thị nhận được $H$ không phải là $K_n$, vì $K_n$ là đồ thị Hamilton khi $n \ge 3$. Lấy $u$ và $v$ không kề nhau trong $H$. Đồ thị $H + uv$ có một chu trình Hamilton, và chu trình đó dùng $uv$, nên $H$ có một đường đi Hamilton $(u = v_1, v_2, \dots, v_n = v)$. Cho $A$ là tập các $i \in \{1, \dots, n - 1\}$ với $v_1 v_{i+1} \in E(H)$, và $B$ là tập các $i$ với $v_i v_n \in E(H)$, như trong chứng minh của @thm:dirac. Khi đó $\lvert A \rvert + \lvert B \rvert = \deg u + \deg v \ge n$, trong một tập có $n - 1$ phần tử, nên có một $i$ thuộc cả hai tập. Chu trình $(v_1, \dots, v_i, v_n, v_{n-1}, \dots, v_{i+1}, v_1)$ của @fig:dirac-rotation là một chu trình Hamilton của $H$, mâu thuẫn.
2. Lấy một chu trình Hamilton của $G + uv$. Nếu nó không dùng $uv$, nó là một chu trình Hamilton của $G$. Nếu nó dùng $uv$, thì $G$ có một đường đi Hamilton từ $u$ tới $v$, và cách đếm của phần 1, với $\deg u + \deg v \ge n$, cho một chu trình Hamilton của $G$.
3. Cho $G = G_0, G_1, \dots, G_m$ là các đồ thị của quá trình, trong đó $G_{j+1} = G_j + u_j v_j$ và $\deg u_j + \deg v_j \ge n$ trong $G_j$. Đồ thị cuối cùng $G_m$ là đồ thị đầy đủ, nên nó là đồ thị Hamilton. Nếu $G_{j+1}$ là đồ thị Hamilton, thì phần 2, áp dụng cho $G_j$ và cạnh $u_j v_j$, cho thấy $G_j$ là đồ thị Hamilton. Đi ngược từ $j = m - 1$ về $j = 0$, ta thấy $G$ là đồ thị Hamilton.
4. Lấy chu trình $(1, 2, 3, 4, 5, 1)$ với dây cung $13$. Các đỉnh 2 và 4 không kề nhau và $\deg 2 + \deg 4 = 4 < 5$, nên định lý Ore không áp dụng được. Bao đóng thêm $14$ (các bậc $3 + 2$), rồi $35$ (các bậc $3 + 2$), rồi $24$ (các bậc $2 + 3$), rồi $25$ (các bậc $3 + 3$). Kết quả là $K_5$, nên phần 3 áp dụng được.
:::
