---
title: Bài tập
source: content/A3-groups/06-symmetric-alternating/exercises.md
source_hash: "cb51d1ef"
translator: agent
reviewed_by: ""
---

::: exercise exr:alt-decompose {level=1}
Viết mỗi hoán vị sau thành tích các chu trình rời nhau, và tìm cấp và dấu của nó.

1. Hoán vị của $\{1, \dots, 6\}$ có hàng dưới là $3\ 5\ 1\ 6\ 2\ 4$.
2. $(1\ 2\ 3)(2\ 3\ 4)(3\ 4\ 5)$ trong $S_5$.
3. $(1\ 2)(1\ 3)(1\ 4)(1\ 5)$ trong $S_5$.
:::

::: exercise exr:alt-classes-s4 {level=1}
1. Dùng @prop:alt-class-size để tìm cỡ của năm lớp liên hợp của $S_4$, và kiểm tra rằng tổng của chúng bằng 24.
2. Tìm cấp của tâm hóa tử của $(1\ 2\ 3\ 4)$ trong $S_4$, và liệt kê các phần tử của nó.
:::

::: exercise exr:alt-sign-cycle-type {level=1}
1. Liệt kê các kiểu chu trình của $S_6$ và cho biết kiểu nào là chẵn.
2. Chứng minh rằng một hoán vị có cấp lẻ là hoán vị chẵn.
3. Có phải mọi hoán vị chẵn đều có cấp lẻ không? Hãy đưa ra một chứng minh hoặc một ví dụ.
:::

::: exercise exr:alt-fifteen-check {level=1}
Trong mỗi bàn của trò chơi mười lăm ô dưới đây, các quân được đặt như mô tả. Dùng @prop:alt-fifteen-puzzle để quyết định xem từ bàn đã xếp đúng thứ tự có thể đạt tới bàn đó hay không.

1. Ô trống ở vị trí gốc, và các quân được xếp theo thứ tự ngược: 15 ở ô 1, 14 ở ô 2, và cứ thế, với 1 ở ô 15.
2. Ô trống ở ô 1, tức là ô trên cùng bên trái, và các quân $1, \dots, 15$ được xếp theo thứ tự trong các ô $2, \dots, 16$.
3. Ô trống ở vị trí gốc, và bàn được phản xạ qua đường chéo đi từ góc trên bên trái đến góc dưới bên phải. Như vậy quân ở hàng $i$ và cột $j$ chuyển đến hàng $j$ và cột $i$.
:::

::: exercise exr:alt-s6-counts {level=2}
1. Liệt kê mười một kiểu chu trình của $S_6$ cùng với cỡ của các lớp tương ứng, và kiểm tra rằng tổng các cỡ bằng 720.
2. Tìm các lớp của $A_6$ và cỡ của chúng, và kiểm tra rằng tổng các cỡ bằng 360.
:::

::: exercise exr:alt-max-order-s10 {level=2}
1. Tìm cấp lớn nhất của một phần tử của $S_{10}$, và một phần tử có cấp này.
2. Tìm cấp lớn nhất của một phần tử của $A_{10}$.
:::

::: exercise exr:alt-conjugators {level=2}
Cho $\tau = (1\ 2\ 3)(4\ 5)$ và $\rho = (2\ 5\ 4)(1\ 3)$.

1. Chứng minh rằng các hoán vị $\sigma \in S_5$ với $\sigma\tau\sigma^{-1} = \rho$ tạo thành một lớp kề trái $\sigma_0 C_{S_5}(\tau)$, và có 6 hoán vị như vậy.
2. Liệt kê chúng, và cho biết có bao nhiêu hoán vị trong số đó là chẵn.
:::

::: exercise exr:alt-two-generators {level=2}
1. Cho $c = (1\ 2\ \dots\ n)$. Chứng minh rằng $c^{k}(1\ 2)c^{-k} = (k{+}1\ \ k{+}2)$ với $0 \leq k \leq n - 2$. Suy ra $(1\ 2)$ và $c$ sinh ra $S_n$.
2. Chứng minh rằng $(1\ 3)$ và $(1\ 2\ 3\ 4)$ không sinh ra $S_4$. Chúng sinh ra nhóm nào?
:::

::: exercise exr:alt-cycle-powers {level=2}
Cho $c$ là một chu trình độ dài $k$ và $m$ là một số nguyên, và đặt $d = \gcd(k, m)$.

1. Chứng minh rằng $c^m$ là tích của $d$ chu trình rời nhau có độ dài $k/d$.
2. Với những $m$ nào thì $c^m$ lại là một chu trình độ dài $k$?
3. Chứng minh rằng một chu trình độ dài $k$ là bình phương của một hoán vị nào đó khi $k$ lẻ. Một chuyển vị có phải là một bình phương không?
:::

::: exercise exr:alt-compute {level=2 compute=true}
Dùng các gói `perm` và `schreiersims` trong `examples/A3/`.

1. Chạy các bài kiểm thử và đọc ra cấp của nhóm khối Rubik và cấp 73 483 200 của nhóm $\langle U, R \rangle$ sinh bởi hai phép xoay một mặt.
2. Chơi trò chơi tám ô trong góc 3 x 3 dưới bên phải của bàn, với bốn vòng đi của ô trống quanh các khối 2 x 2 của góc đó. Chứng minh bằng một chương trình rằng chúng sinh ra một nhóm cấp $8!/2$.
3. Với $n = 7$, kiểm tra bốn hoán tử trong chứng minh của @thm:alt-an-simple, với mọi $\sigma$ của mỗi trường hợp.
:::

::: exercise exr:alt-inverse-conjugate {level=3}
1. Chứng minh rằng mọi $\sigma \in S_n$ đều liên hợp với $\sigma^{-1}$ trong $S_n$.
2. Chứng minh rằng $(1\ 2\ 3\ 4\ 5)$ liên hợp với nghịch đảo của nó trong $A_5$.
3. Chứng minh rằng $(1\ 2\ 3\ 4\ 5)$ không liên hợp với bình phương của nó trong $A_5$.
:::

::: exercise exr:alt-three-cycles-proof {level=3}
Cho $n \geq 3$. Chứng minh rằng $n - 2$ chu trình $(1\ 2\ k)$, $k = 3, \dots, n$, sinh ra $A_n$. Trước hết hãy kiểm tra rằng với $a, b, c \geq 3$ phân biệt,
$$ (1\ a\ b) = (1\ 2\ b)(1\ 2\ a)^{-1}, \quad (2\ a\ b) = (1\ 2\ b)^{-1}(1\ 2\ a), \quad (a\ b\ c) = (1\ 2\ a)^{-1}(1\ b\ c)(1\ 2\ a) . $$
:::

::: exercise exr:alt-commutator-sn {level=3}
Nhắc lại nhóm con hoán tử $G'$ của @sec:hom-abelianization.

1. Chứng minh rằng $[(a\ b), (a\ c)]$ là một chu trình độ dài 3, và suy ra $S_n' = A_n$ với $n \geq 2$.
2. Chứng minh rằng $A_n' = A_n$ với $n \geq 5$.
3. Tìm $A_4'$.
:::

::: exercise exr:alt-normal-s4 {level=3}
Tìm tất cả các nhóm con chuẩn tắc của $S_4$. Dùng các cỡ lớp $1, 3, 8, 6, 6$ và định lý Lagrange, rồi kiểm tra xem hợp nào của các lớp là nhóm con.
:::

::: exercise exr:alt-a4-no-six {level=3}
1. Chứng minh rằng $A_4$ không có nhóm con cấp 6, bằng phương trình lớp $12 = 1 + 3 + 4 + 4$ của @ex:alt-classes-a4.
2. Suy ra hai chu trình độ dài 3 có giá khác nhau trong $A_4$ sinh ra $A_4$.
:::

::: exercise exr:alt-icosahedron-a5 {level=3}
15 trục đi qua trung điểm của các cặp cạnh đối diện của khối hai mươi mặt đều chia thành 5 bộ ba trục đôi một vuông góc với nhau. Hãy thừa nhận sự kiện này. Gọi $I$ là nhóm các phép quay của khối hai mươi mặt đều.

1. Chứng minh rằng $I$ tác động lên 5 bộ ba, và một phép quay một góc $2\pi/5$ quanh một trục đỉnh hoán vị chúng theo một chu trình độ dài 5.
2. Dùng tính đơn của $I$ để chứng minh rằng tác động này cho một đồng cấu đơn ánh $I \to S_5$ với ảnh nằm trong $A_5$.
3. Suy ra $I \cong A_5$.
:::

::: exercise exr:alt-fifteen-story {level=4 source=johnson1879}
Johnson và Story đã chứng minh rằng mọi cách sắp xếp chẵn của các quân trong trò chơi mười lăm ô, với ô trống ở vị trí gốc, đều có thể đạt được [@johnson1879]. Bài tập này đưa ra một chứng minh bằng các công cụ của chương này. Đánh số các ô từ 1 đến 16 theo từng hàng, khi đó vị trí gốc của ô trống là ô 16.

1. Gọi $H$ là tập các hoán vị của các ô $1, \dots, 15$ được tạo ra bởi các đường đi của ô trống từ vị trí gốc về vị trí gốc. Chứng minh rằng $H$ là một nhóm con của $A_{15}$.
2. Cho $B$ là một khối 2 x 2 gồm các ô, và $f \in B$ là một ô sao cho ô trống có thể đi từ vị trí gốc đến $f$ mà không đi vào ba ô còn lại của $B$. Chứng minh rằng $H$ chứa cả hai chu trình độ dài 3 của ba ô thuộc $B \setminus \{f\}$.
3. Cho $K$ là một nhóm các hoán vị của một tập, chứa mọi chu trình độ dài 3 của một tập con $Y$ với $|Y| \geq 4$. Giả sử $(y_1\ y_2\ z)$ thuộc $K$, với $y_1, y_2 \in Y$ và $z \notin Y$. Chứng minh rằng $K$ chứa mọi chu trình độ dài 3 của $Y \cup \{z\}$.
4. Thêm từng ô một, bắt đầu từ $\{11, 12, 15\}$, và dùng phần 2, phần 3 cùng @exr:alt-a4-no-six để chứng minh rằng $H = A_{15}$.
:::

::: exercise exr:alt-gods-number {level=4 source=rokicki2013}
Một nước đi của khối Rubik xoay một mặt một phần tư vòng theo một trong hai chiều hoặc xoay nửa vòng, nên có 18 nước đi. Năm 2010, Rokicki, Kociemba, Davidson và Dethridge đã chứng minh bằng một tính toán lớn rằng mọi vị trí đều có thể giải được trong nhiều nhất 20 nước đi [@rokicki2013]. Bài tập này đưa ra một cận dưới bằng cách đếm.

1. Trong một dãy nước đi ngắn nhất, hai nước đi liên tiếp không xoay cùng một mặt. Chứng minh rằng có nhiều nhất $18 \cdot 15^{j-1}$ dãy như vậy có độ dài $j \geq 1$.
2. Suy ra có một vị trí cần ít nhất 17 nước đi.
3. Phép xoay hai mặt đối diện giao hoán với nhau, nên có thể chọn một dãy ngắn nhất trong đó mỗi cặp như vậy được xếp theo một thứ tự cố định. Đếm các dãy theo quy tắc này bằng một chương trình, và chứng minh rằng có một vị trí cần ít nhất 18 nước đi.
:::
