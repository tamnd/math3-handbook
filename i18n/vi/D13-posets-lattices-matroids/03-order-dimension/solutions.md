---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/03-order-dimension/solutions.md
source_hash: "82f2b88e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:odm-opening

1. Các căn hộ C, E và F. Mỗi căn trong số đó có giá thuê thấp hơn G và diện tích lớn hơn G.
2. Chẳng hạn A, C và F. Giá thuê của chúng tăng dần và diện tích của chúng cũng tăng dần, nên không căn nào trong số đó vừa rẻ hơn vừa rộng hơn một căn khác.
3. K tốt hơn E, G và J, là các căn hộ có giá thuê cao hơn và diện tích nhỏ hơn. Không căn hộ nào tốt hơn K: các căn hộ có giá thuê thấp hơn đều có diện tích nhỏ hơn $60$.
:::

::: answer chk:odm-realizers

1. Hai danh sách $a \, b \, c$ và $b \, a \, c$ lập thành một bộ hiện thực, vì chúng đặt $a$ và $b$ theo cả hai thứ tự. Tập sắp thứ tự này không phải là xích, nên $\dim P = 2$.
2. Các ước của $18$ là $2^a 3^b$ với $0 \le a \le 1$ và $0 \le b \le 2$. Ánh xạ $2^a 3^b \mapsto (a, b)$ là một phép nhúng thứ tự vào tích của các xích $0 < 1$ và $0 < 1 < 2$. Sắp xếp theo $a$ rồi theo $b$, và theo $b$ rồi theo $a$, ta được bộ hiện thực $1 \, 3 \, 9 \, 2 \, 6 \, 18$ và $1 \, 2 \, 3 \, 6 \, 9 \, 18$.
3. Nếu mọi danh sách đều là cùng một danh sách $L$, thì $x \le y$ đúng khi và chỉ khi $x = y$ hoặc $x <_L y$. Vậy hai phần tử bất kỳ đều so sánh được, và tập sắp thứ tự là một xích.
:::

::: answer chk:odm-standard

1. Các quan hệ của $S_3$ là $a_j < b_i$ với $i \ne j$. Danh sách $a_2 \, a_3 \, b_1 \, a_1 \, b_2 \, b_3$ đặt $a_2$ và $a_3$ trước $b_1$, đặt $a_1$ và $a_3$ trước $b_2$, và đặt $a_1$ và $a_2$ trước $b_3$.
2. Nếu $m = 1$ hoặc $k = 1$, thì tích là một xích, có số chiều $1$. Trong trường hợp ngược lại, hai phần tử $(2, 1)$ và $(1, 2)$ không so sánh được, nên số chiều ít nhất là $2$. Ánh xạ đồng nhất nhúng tích vào một tích của hai xích, nên theo @prop:odm-embedding, số chiều bằng $2$.
3. Chẳng hạn $a_1, a_2, a_3, b_1, b_2, b_3$. Các quan hệ giữa chúng là $a_j < b_i$ với $i \ne j$ và $i, j \le 3$, như trong $S_3$. Ba chỉ số bất kỳ cũng cho kết quả tương tự.
:::

::: answer chk:odm-critical

1. Các cặp có thứ tự không so sánh được là $(a, c)$, $(c, a)$, $(b, c)$ và $(c, b)$. Cặp $(a, c)$ là tới hạn, vì không có phần tử nào nằm dưới $a$ hoặc nằm trên $c$. Cặp $(c, b)$ cũng vậy. Cặp $(c, a)$ không tới hạn, vì $b$ nằm trên $a$ nhưng không nằm trên $c$. Cặp $(b, c)$ không tới hạn, vì $a$ nằm dưới $b$ nhưng không nằm dưới $c$. Hai cặp tới hạn lập thành một chu trình xen kẽ, vì $a \le b$ và $c \le c$. Vậy theo @lem:odm-alternating, tập hai cặp này không đảo được.
2. Trong một xích, không có hai phần tử nào không so sánh được, nên không có cặp nào là tới hạn. Trong một phản xích, không có phần tử nào nằm ngặt dưới hoặc ngặt trên một phần tử khác, nên mỗi cặp có thứ tự gồm hai phần tử khác nhau đều thỏa mãn hai điều kiện.
3. Các phần tử $z \le a_1$ mà $z \parallel a_2$ lập thành tập $\{a_1\}$, nên $a = a_1$. Các phần tử $z \ge a_2$ là $a_2$, $b_1$ và $b_3$. Trong số đó, $a_2$ và $b_1$ không so sánh được với $a_1$, và $b_1$ là tối đại. Vậy chứng minh cho cặp tới hạn $(a_1, b_1)$.
:::

::: answer chk:odm-width

1. Phần tử $c$ không so sánh được với cả $a$ lẫn $b$, nên nó phải đứng đầu: $L = c \, a \, b$.
2. Tập $\{4, 5, 6\}$ là một phản xích, và các xích $\{1, 2, 4\}$, $\{3, 6\}$ và $\{5\}$ phủ $P$. Vậy $w(P) = 3$, và @prop:odm-width cho $\dim P \le 3$. Thật ra $\dim P = 2$, theo @exr:odm-one-to-six.
3. Chứng minh cần $c_{j+1} \le c_j$, để từ $c_j \le y_{j+1}$ suy ra $c_{j+1} \le y_{j+1}$. Với một phần tử $c_i$ khác, phần tử tiếp theo $c_{i+1}$ có thể lớn hơn $c_i$, và khi đó không suy ra được mâu thuẫn nào.
:::

::: answer chk:odm-hiraguchi

1. Có ba phần tử nằm ngoài $A$, nên bổ đề cho $\dim S_3 \le \max(2, 3) = 3$. Vì $\dim S_3 = 3$, cận này là chính xác.
2. Ở đây $x < y$, $k = 0$ và $D_x = U_y = \varnothing$, nên trường hợp 1c được áp dụng với $r = 0$. Trường hợp này cho $g_x = g_y = 0$ và $h_x = h_y = 1$, và cả hai danh sách đều là $x \, y$. Một xích chỉ cần một danh sách, và hai danh sách bằng nhau.
3. Khi có hai phần tử nằm ngoài $A$, phép quy nạp cho $\dim (P - x) \le 2$, và @lem:odm-remove chỉ cho $\dim P \le 3$. Điều cần chứng minh là $\dim P \le 2$, nên cần Bước 2.
:::

::: answer chk:odm-two

1. Xích $a < b < c$. Hai phần tử khác nhau bất kỳ đều so sánh được trong xích này, và chúng không so sánh được trong phản xích.
2. Phần tử ở vị trí $1$ của $L_1$ là $a$, và nó ở vị trí $2$ của $L_2$. Tiếp theo, $b$ ở vị trí $3$ của $L_2$, và $c$ ở vị trí $1$. Vậy $\pi = 2, 3, 1$.
3. Vì $\dim S_3 = 3 > 2$, @thm:odm-two cho thấy $S_3$ không có thứ tự liên hợp nào.
:::

::: answer chk:odm-interval

1. Chẳng hạn $a : [1, 1]$, $b : [2, 2]$ và $c : [1, 2]$. Khi đó $r(a) = 1 < 2 = \ell(b)$, và đoạn của $c$ giao với hai đoạn kia. Chứng minh của @thm:odm-fishburn cho cùng các đoạn này.
2. Phần đầu của chứng minh của @thm:odm-fishburn: bốn đoạn sẽ cho $r(a) < \ell(b) \le r(c) < \ell(d) \le r(a)$.
3. Các tập $D(x) = \varnothing$, $D(y) = \{x\}$ và $D(z) = \{x, y\}$ là $D_1, D_2, D_3$. Chứng minh cho $[1, 1]$, $[2, 2]$ và $[3, 3]$.
:::

## Bài tập

::: solution exr:odm-two-plus-two
Lấy $L_1 = a \, b \, c \, d$ và $L_2 = c \, d \, a \, b$. Cả hai đều là mở rộng tuyến tính. Các cặp không so sánh được là $\{a, c\}$, $\{a, d\}$, $\{b, c\}$ và $\{b, d\}$. Danh sách $L_1$ đặt $a$ và $b$ lên đầu, còn $L_2$ đặt $c$ và $d$ lên đầu. Vậy mỗi cặp không so sánh được xuất hiện theo cả hai thứ tự, và $L_1, L_2$ là một bộ hiện thực. Vì $2 + 2$ không phải là xích, $\dim (2 + 2) = 2$.
:::

::: solution exr:odm-thirty
Mỗi ước của $30 = 2 \cdot 3 \cdot 5$ là tích của một tập duy nhất gồm các số nguyên tố trong $2, 3, 5$. Ngoài ra, $d$ là ước của $e$ khi và chỉ khi tập của $d$ chứa trong tập của $e$. Vậy ánh xạ cho mỗi ước tương ứng với tập các ước nguyên tố của nó là một phép đẳng cấu lên tập các tập con của $\{2, 3, 5\}$, sắp thứ tự theo quan hệ bao hàm, và tập sắp thứ tự này là một bản sao của $B_3$. Theo @cor:odm-cube, số chiều bằng $3$.
:::

::: solution exr:odm-dual
Nếu $L$ là một mở rộng tuyến tính của $P$, thì danh sách đảo ngược của nó là một mở rộng tuyến tính của $P^*$. Cho $L_1, \dots, L_t$ là một bộ hiện thực của $P$. Khi đó $x \le y$ trong $P^*$ khi và chỉ khi $y \le x$ trong $P$, tức là khi và chỉ khi $x = y$ hoặc mọi $L_i$ đều đặt $y$ trước $x$. Điều này đúng khi và chỉ khi $x = y$ hoặc mọi danh sách đảo ngược đều đặt $x$ trước $y$. Vậy các danh sách đảo ngược lập thành một bộ hiện thực của $P^*$, và $\dim P^* \le \dim P$. Vì $P^{**} = P$, ta cũng có $\dim P \le \dim P^*$.
:::

::: solution exr:odm-one-to-six
Cả hai danh sách đều đặt $1$ lên đầu, đặt $2$ trước $4$ và $6$, và đặt $3$ trước $6$, nên chúng là các mở rộng tuyến tính. Các cặp không so sánh được là $\{2, 3\}$, $\{2, 5\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$, $\{4, 6\}$ và $\{5, 6\}$. Danh sách thứ nhất có chúng theo các thứ tự $3, 2$; $5, 2$; $3, 4$; $5, 3$; $5, 4$; $6, 4$; $5, 6$, và danh sách thứ hai có các thứ tự ngược lại. Vậy hai danh sách lập thành một bộ hiện thực. Vì $2 \parallel 3$, $\dim P = 2$.
:::

::: solution exr:odm-s3-remove
Tập sắp thứ tự $S_3 - x$ có $5 \ge 4$ phần tử, nên @thm:odm-hiraguchi cho $\dim (S_3 - x) \le \lfloor 5/2 \rfloor = 2$. Ít nhất hai trong ba phần tử $a_1, a_2, a_3$ vẫn còn lại, và chúng không so sánh được. Vậy $S_3 - x$ không phải là xích, và $\dim (S_3 - x) = 2$ với mọi $x$.
:::

::: solution exr:odm-disjoint-union
Đặt $t = \max(2, \dim P, \dim Q)$. Vì một bộ hiện thực có thể lặp lại một danh sách, $P$ có một bộ hiện thực $M_1, \dots, M_t$ và $Q$ có một bộ hiện thực $N_1, \dots, N_t$. Cho $L_1$ là $M_1$ nối tiếp bởi $N_1$, cho $L_2$ là $N_2$ nối tiếp bởi $M_2$, và với $i \ge 3$, cho $L_i$ là $M_i$ nối tiếp bởi $N_i$. Đây là các mở rộng tuyến tính của $P + Q$. Một cặp không so sánh được nằm trong $P$ bị một $M_i$ nào đó đảo, do đó bị $L_i$ đảo, và điều tương tự đúng trong $Q$. Với $x \in P$ và $y \in Q$, danh sách $L_1$ đặt $x$ trước, còn $L_2$ đặt $y$ trước. Vậy $\dim (P + Q) \le t$.

Ngược lại, $P$ và $Q$ là các tập sắp thứ tự con của $P + Q$, nên $\dim (P + Q) \ge \max(\dim P, \dim Q)$. Ngoài ra, $P + Q$ không phải là xích, vì một phần tử của $P$ và một phần tử của $Q$ không so sánh được. Vậy $\dim (P + Q) \ge 2$.
:::

::: solution exr:odm-ordinal-sum
Đặt $t = \max(\dim P, \dim Q)$, và lấy các bộ hiện thực $M_1, \dots, M_t$ của $P$ và $N_1, \dots, N_t$ của $Q$. Cho $L_i$ là $M_i$ nối tiếp bởi $N_i$. Mỗi $L_i$ đặt mọi phần tử của $P$ trước mọi phần tử của $Q$, nên nó là một mở rộng tuyến tính của $P \oplus Q$. Các cặp không so sánh được của $P \oplus Q$ nằm trong $P$ hoặc nằm trong $Q$, và mỗi cặp đó bị một $M_i$ hoặc một $N_i$ nào đó đảo. Vậy $\dim (P \oplus Q) \le t$. Vì $P$ và $Q$ là các tập sắp thứ tự con, $\dim (P \oplus Q) \ge t$.
:::

::: solution exr:odm-forest
Mỗi phần tử $x$ của một rừng $P$ là đỉnh của một *nhánh*, tức là tập các phần tử $y \le x$. Các phần tử mà $x$ phủ là đỉnh của các nhánh nhỏ hơn. Các nhánh này rời nhau, và cùng với $x$, chúng tạo thành nhánh của $x$. Lý do là với $y < x$, một dãy các quan hệ phủ đi lên từ $y$ đến $x$ đi qua đúng một phần tử bị $x$ phủ. Hai nhánh khác nhau thì rời nhau hoặc một nhánh chứa nhánh kia, vì các phần tử nằm trên một phần tử lập thành một xích (@lem:lnx-forest-up).

Dựng $L_1$ như sau. Với một phần tử $x$, liệt kê lần lượt các nhánh của các phần tử mà $x$ phủ, mỗi nhánh được liệt kê theo cùng cách này, rồi đến $x$. Với $P$, liệt kê lần lượt các nhánh của các phần tử tối đại. Dựng $L_2$ theo cùng cách đó, với các nhánh theo thứ tự ngược lại ở mỗi bước. Trong cả hai danh sách, mỗi nhánh là một khối gồm các vị trí liên tiếp, kết thúc bằng đỉnh của nhánh. Vậy $y < x$ kéo theo $y$ đứng trước $x$, và cả hai danh sách đều là mở rộng tuyến tính.

Cho $x \parallel y$. Khi đó các nhánh của chúng rời nhau. Nếu $x$ và $y$ nằm dưới hai phần tử tối đại khác nhau, thì hai nhánh của hai phần tử tối đại đó xuất hiện theo hai thứ tự ngược nhau trong $L_1$ và $L_2$. Trong trường hợp ngược lại, cho $z$ là phần tử chung nhỏ nhất nằm trên cả hai; phần tử này tồn tại, vì các phần tử nằm trên $x$ lập thành một xích. Các phần tử $x'$ và $y'$ bị $z$ phủ, với $x \le x'$ và $y \le y'$, là khác nhau, theo cách chọn $z$. Các nhánh của chúng xuất hiện theo hai thứ tự ngược nhau trong $L_1$ và $L_2$, và $x$ và $y$ cũng vậy. Vậy $L_1, L_2$ là một bộ hiện thực, và $\dim P \le 2$.
:::

::: solution exr:odm-semiorder
Giả sử một nửa thứ tự chứa $a < b < c$ và $d$, trong đó $d$ không so sánh được với $a$, $b$ và $c$. Từ $a < b$ và $b < c$, ta được $\ell(a) + 1 < \ell(b)$ và $\ell(b) + 1 < \ell(c)$, nên $\ell(c) > \ell(a) + 2$. Đoạn của $d$ giao với đoạn của $a$, nên $\ell(d) \le r(a) = \ell(a) + 1$. Đoạn của $d$ giao với đoạn của $c$, nên $\ell(c) \le r(d) = \ell(d) + 1 \le \ell(a) + 2$. Điều này mâu thuẫn.
:::

::: solution exr:odm-six-compute
Chương trình trong `examples/D13/posetdim` liệt kê các tập sắp thứ tự có $n$ phần tử trên $0, \dots, n - 1$, trong đó $i < j$ trong tập sắp thứ tự kéo theo $i < j$ khi xem như các số. Mỗi tập sắp thứ tự có một cách đánh nhãn như vậy, nhờ một mở rộng tuyến tính. Chương trình giữ lại một tập sắp thứ tự từ mỗi lớp đẳng cấu nhờ một dạng chính tắc, và tính số chiều bằng cách tìm một bộ hiện thực gồm $1, 2, 3, \dots$ danh sách. Với $n = 6$, có $318$ tập sắp thứ tự, sai khác một phép đẳng cấu: một tập có số chiều $1$, $314$ tập có số chiều $2$, và $3$ tập có số chiều $3$. Ba tập đó như sau.

- Ví dụ chuẩn $S_3$.
- Tập sắp thứ tự có các quan hệ phủ $0 \lessdot 2$, $0 \lessdot 3$, $1 \lessdot 4$, $1 \lessdot 5$, $2 \lessdot 4$ và $3 \lessdot 5$.
- Tập sắp thứ tự đối ngẫu của nó, có các quan hệ phủ $0 \lessdot 2$, $0 \lessdot 4$, $1 \lessdot 3$, $1 \lessdot 4$, $2 \lessdot 5$ và $3 \lessdot 5$.

Tập sắp thứ tự thứ hai không đẳng cấu với $S_3$, vì nó có một xích $0 < 2 < 4$ gồm ba phần tử. Nó không đẳng cấu với tập sắp thứ tự đối ngẫu của nó. Trong tập sắp thứ tự thứ hai, hai phần tử tối đại $4$ và $5$ cùng phủ phần tử $1$. Trong tập sắp thứ tự đối ngẫu, phần tử tối đại $4$ phủ $0$ và $1$, phần tử tối đại $5$ phủ $2$ và $3$, nên chúng không phủ phần tử chung nào.
:::

::: solution exr:odm-graph-two-plus-two
Đồ thị $G(2 + 2)$ có hai cạnh $ab$ và $cd$. Đồ thị bù của nó có các cạnh $ac$, $ad$, $bc$ và $bd$, tạo thành một chu trình $a, c, b, d$ có độ dài $4$. Đồ thị bù này là $G(Q)$ với thứ tự $Q$ trong đó $a, b <_Q c, d$ và không có quan hệ nào khác. Chứng minh của @thm:odm-two cho $L_1$ từ $P$ và $Q$: ở đây $a < b$, $c < d$ và $a, b <_Q c, d$, nên $L_1 = a \, b \, c \, d$. Chứng minh cho $L_2$ từ $P$ và $Q^*$, nên $L_2 = c \, d \, a \, b$. Đây là bộ hiện thực của @exr:odm-two-plus-two.
:::

::: solution exr:odm-sequences
(a) Hai phần tử khác nhau so sánh được khi và chỉ khi cả hai danh sách đặt chúng theo cùng một thứ tự. Vậy một tập là một xích khi và chỉ khi cả hai danh sách đặt mỗi cặp của tập đó theo cùng một thứ tự. Điều này đúng khi và chỉ khi cả hai danh sách đặt toàn bộ tập đó theo cùng một thứ tự.

(b) Hai phần tử khác nhau không so sánh được khi và chỉ khi hai danh sách đặt chúng theo hai thứ tự khác nhau. Vậy một tập là một phản xích khi và chỉ khi $L_2$ liệt kê tập đó theo thứ tự đảo ngược của $L_1$.

(c) Hai danh sách là $1 \, 3 \, 2 \, 6 \, 4 \, 12$ và $1 \, 2 \, 4 \, 3 \, 6 \, 12$. Cả hai đều chứa $1, 2, 4, 12$ theo thứ tự này, nên chiều cao ít nhất là $4$. Dãy $\pi = 1, 4, 2, 5, 3, 6$ không có dãy con tăng nào gồm $5$ số hạng, vì nhiều nhất hai trong các số hạng ở giữa $4, 2, 5, 3$ tăng dần. Vậy chiều cao bằng $4$. Các dãy con giảm dài nhất của $\pi$, chẳng hạn $4, 2$, có hai số hạng, nên độ rộng bằng $2$.
:::

::: solution exr:odm-chain-remove
Đặt $Q = P \setminus C$ và $t = \dim Q$, và cho $L_1, \dots, L_t$ là một bộ hiện thực của $Q$.

*Mỗi $L_i$ mở rộng được lên $P$.* Lập một đồ thị có hướng trên $P$, với một cung $x \to y$ khi $x < y$ trong $P$, và một cung $x \to y$ khi $x, y \in Q$ và $x <_{L_i} y$. Giả sử đồ thị có một chu trình có hướng. Một chu trình chỉ gồm các cung loại thứ nhất sẽ cho $x < x$. Vậy chu trình có một cung loại thứ hai, và nó đi qua các phần tử của $Q$. Giữa hai lần liên tiếp đi qua $Q$, các cung loại thứ nhất cho một quan hệ $q < q'$ của $P$ với $q, q' \in Q$, nên $q <_{L_i} q'$. Vậy chu trình cho một vòng các quan hệ ngặt của $L_i$, điều này không thể xảy ra. Theo @thm:dig-topological-order, đồ thị có một thứ tự tôpô $M_i$. Nó là một mở rộng tuyến tính của $P$, và nó liệt kê $Q$ theo thứ tự của $L_i$.

*Thêm hai danh sách.* Theo @lem:odm-chain-up, có một mở rộng tuyến tính $U$ của $P$ đặt mỗi $c \in C$ sau mọi phần tử không so sánh được với $c$. Cùng bổ đề đó cho $P^*$, với danh sách được đảo ngược, cho một mở rộng tuyến tính $D$ của $P$ đặt mỗi $c \in C$ trước mọi phần tử không so sánh được với $c$.

*Một bộ hiện thực.* Cho $x \parallel y$. Nếu $x, y \in Q$, thì có một $L_i$ đặt $y$ trước $x$, và $M_i$ cũng vậy. Trong trường hợp ngược lại, một trong hai phần tử thuộc $C$, và phần tử kia không thuộc $C$, vì $C$ là một xích. Nếu $x \in C$, thì $U$ đặt $y$ trước $x$. Nếu $y \in C$, thì $D$ đặt $y$ trước $x$. Vậy $U, D, M_1, \dots, M_t$ là một bộ hiện thực, và $\dim P \le t + 2$.

Chương trình trong `examples/D13/posetdim` dựng các danh sách này cho mỗi xích của mỗi tập sắp thứ tự có nhiều nhất $6$ phần tử, và kiểm tra rằng chúng lập thành một bộ hiện thực.
:::

::: solution exr:odm-interval-four
1. Có một danh sách đảo cặp $([i, j], [j, k])$, nên $c(i, j, k)$ tồn tại. Giả sử $c = c(i, j, k) = c(j, k, l)$. Khi đó $L_c$ đặt $[k, l]$ trước $[j, k]$ và đặt $[j, k]$ trước $[i, j]$. Nhưng $[i, j] < [k, l]$, vì $j < k$, nên $L_c$ đặt $[i, j]$ trước $[k, l]$. Điều này mâu thuẫn.
2. Giả sử $S(i, j) = S(j, k)$. Khi đó $c(i, j, k) \in S(i, j) = S(j, k)$, nên $c(i, j, k) = c(j, k, l)$ với một $l$ nào đó mà $k < l \le n$. Điều này mâu thuẫn với bước 1.
3. Cho $i < j \le n - 2$ với $T(i) = T(j)$. Vì $j < n$, tập $S(i, j)$ thuộc $T(i) = T(j)$. Vậy $S(i, j) = S(j, k)$ với một $k$ nào đó mà $j < k < n$, trái với bước 2.
4. Với $j < n$, tập $S(i, j)$ chứa $c(i, j, n)$, nên nó là một tập con khác rỗng của $\{1, 2, 3\}$. Có $7$ tập như vậy. Với $i \le n - 2$, họ $T(i)$ chứa $S(i, i + 1)$, nên nó là một họ khác rỗng gồm các tập như vậy. Có $2^7 - 1 = 127$ họ như vậy. Theo bước 3 và nguyên lý chuồng bồ câu (@thm:pigeonhole), $n - 2 \le 127$, nên $n \le 129$. Do đó $I_{130}$ không có bộ hiện thực nào gồm ba danh sách, và $\dim I_{130} \ge 4$.

Bogart, Rabinovitch và Trotter đã chỉ ra nhiều hơn: $\dim I_n$ tiến tới vô cùng khi $n$ tiến tới vô cùng, như Biró, Hamburger, Pór và Trotter cho biết [@birohamburgerportrotter2016].
:::

::: solution exr:odm-planar-lattice
1. Nếu $x \lessdot y$, thì $x < y$, nên mỗi danh sách đặt $x$ trước $y$, và $r_1(x) < r_1(y)$ và $r_2(x) < r_2(y)$.
2. Mỗi điểm $q$ của đoạn thẳng từ $p(x)$ đến $p(y)$ thỏa mãn $p(x) \le q \le p(y)$ theo cả hai tọa độ. Nếu $q = p(z)$ với $z \ne x, y$, thì $r_i(x) < r_i(z) < r_i(y)$ với $i = 1, 2$, vì hai phần tử khác nhau có hai vị trí khác nhau. Vậy $x < z < y$, vì $L_1, L_2$ là một bộ hiện thực. Điều này mâu thuẫn với $x \lessdot y$.
3. Giả sử hai đoạn thẳng gặp nhau tại một điểm $q$. Khi đó $p(x) \le q \le p(v)$ theo cả hai tọa độ. Vì $x \ne v$, cả hai danh sách đều đặt $x$ trước $v$, nên $x < v$. Tương tự, $u < y$. Vậy $y$ và $v$ đều là cận trên của $x$ và $u$, và hội thỏa mãn $x \vee u \le y$ và $x \vee u \le v$. Từ $x \le x \vee u \le y$ và $x \lessdot y$, ta được $x \vee u \in \{x, y\}$. Từ $u \le x \vee u \le v$, ta được $x \vee u \in \{u, v\}$. Bốn phần tử khác nhau, nên điều này không thể xảy ra. Hai đoạn thẳng có chung một đầu mút chỉ gặp nhau tại đầu mút đó. Nếu không, chúng nằm trên một đường thẳng, và đầu mút kia của đoạn ngắn hơn nằm bên trong đoạn dài hơn, trái với bước 2.
4. Cả hai danh sách đều đặt $a$ và $b$ trước $c$ và $d$, và chúng đặt cặp $a, b$ và cặp $c, d$ theo cả hai thứ tự. Vậy chúng lập thành một bộ hiện thực. Các điểm là $p(a) = (1, 2)$, $p(b) = (2, 1)$, $p(c) = (3, 4)$ và $p(d) = (4, 3)$. Đoạn thẳng từ $p(a)$ đến $p(d)$ và đoạn thẳng từ $p(b)$ đến $p(c)$ gặp nhau tại $(2.5, 2.5)$. Bước 3 không đúng, vì $a$ và $b$ có hai cận trên $c$ và $d$, nhưng không có cận trên nhỏ nhất. Vậy tập sắp thứ tự nơ con bướm không phải là dàn.

Vậy hình vẽ tại các điểm $p(x)$ cho thấy dàn với mỗi phần tử nằm dưới các phần tử lớn hơn nó, và không có hai đoạn thẳng nào cắt nhau; dàn là *phẳng*. Kelly và Rival [@kellyrival1975, Proposition 5.2] phát biểu rằng một dàn hữu hạn là phẳng khi và chỉ khi số chiều của nó nhiều nhất là $2$. Họ ghi nhận xét này là của Baker, Fishburn và Roberts [@bakerfishburnroberts1972], như một sự kết hợp các kết quả của Zilber và của Dushnik và Miller.
:::

::: solution exr:odm-lean-intersection
Ba tính chất suy ra từ các tính chất của $r$ và $s$, lần lượt cho từng phần. Tính phản xạ và tính bắc cầu đúng ở mỗi phần. Tính phản đối xứng chỉ cần phần đến từ $r$. Các bổ đề `refl_of`, `trans_of` và `antisymm_of` của Mathlib [@mathlib2026] cho các tính chất này với một quan hệ có tên.

```lean
import Mathlib

example {α : Type*} (r s : α → α → Prop) [IsLinearOrder α r] [IsLinearOrder α s] :
    IsPartialOrder α (fun a b => r a b ∧ s a b) := by
  refine { refl := ?_, trans := ?_, antisymm := ?_ }
  · intro a
    exact ⟨refl_of r a, refl_of s a⟩
  · rintro a b c ⟨h1, h2⟩ ⟨h3, h4⟩
    exact ⟨trans_of r h1 h3, trans_of s h2 h4⟩
  · rintro a b ⟨h1, -⟩ ⟨h3, -⟩
    exact antisymm_of r h1 h3
```
:::
