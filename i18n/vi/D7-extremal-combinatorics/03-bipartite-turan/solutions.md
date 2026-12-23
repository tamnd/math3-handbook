---
title: "Lời giải"
source: content/D7-extremal-combinatorics/03-bipartite-turan/solutions.md
source_hash: "11edf93e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zara-opening
1. Tổng $\sum_j \binom{c_j}{2}$ không quá 21. Với bảy cột có tất cả 21 số 1, giá trị nhỏ nhất của tổng này là $7 \cdot 3 = 21$. Giá trị này chỉ xuất hiện nếu hai số $c_j$ bất kỳ hơn kém nhau không quá 1. Vì trung bình là 3, mọi $c_j$ bằng 3.
2. Theo @prop:zara-wide với $m = 3$, giá trị đó là $10 + 3 = 13$.
3. Đó là số cạnh lớn nhất của một đồ thị hai phía có 5 đỉnh trong mỗi phía và không có $K_{3,3}$.
:::

::: answer chk:zara-matrix
1. Nó cho $16 \cdot 4 + 16 = 80$.
2. Trong phép đếm các cặp $(S, j)$: một tập $S$ gồm $s$ hàng nằm trong nhiều nhất $t - 1$ cột.
3. Cận cho $z(100, 100; 2, 3)$ là $\sqrt 2 \cdot 1000 + 100 \approx 1514.2$. Cận cho $z(100, 100; 3, 2)$ là $100 \cdot 100^{2/3} + 200 \approx 2354.4$. Hai hàm này bằng nhau, vì ta có thể đổi vai trò của hàng và cột. Vậy $z(100, 100; 3, 2) \le 1514$.
:::

::: answer chk:zara-reiman
1. Ta có $\frac{31}{2} (1 + \sqrt{121}) = 186$. Cận này đạt được, vì $31 = 5^2 + 5 + 1$ và 5 là một số nguyên tố.
2. Bất đẳng thức Cauchy-Schwarz: mọi đường thẳng có cùng số điểm. Phép đếm các cặp: hai điểm bất kỳ nằm trên đúng một đường thẳng, chứ không phải chỉ nằm trên nhiều nhất một đường thẳng.
3. Với $q = 2$, giá trị đó là $\frac{1}{2} \cdot 2 \cdot 9 = 9 = \operatorname{ex}(7, C_4)$. Vậy công thức của Füredi cũng đúng ở đây, dù định lý của ông yêu cầu $q > 13$.
:::

::: answer chk:zara-norm-graph
1. Ta có $N(1 + \sqrt 2) = 1 - 2 = -1 = 4$. Phần tử nghịch đảo của 4 modulo 5 là 4, nên phần tử nghịch đảo của $1 + \sqrt 2$ là $4 (1 - \sqrt 2) = 4 + \sqrt 2$. Kiểm tra: $(1 + \sqrt 2)(4 + \sqrt 2) = 6 + 5 \sqrt 2 = 1$.
2. Chứng minh cần việc $N(X) = 0$ chỉ khi $X = 0$. Nhờ đó ta có thể chia cho $A_3 + X$ và cho $A_i - A_3$, và hệ số $N(Q)$ của $z^2$ khác 0.
3. Nó có $125 - 25 = 100$ đỉnh, với các bậc 24 và 23.
:::

::: answer chk:zara-even-cycles
1. Theo @lem:zara-ab-paths, đồ thị phải là đồ thị hai phía với hai màu là hai phía. Dây cung $v_0 v_3$ nối một chỉ số chẵn với một chỉ số lẻ, nên điều này có thể xảy ra. Các màu xen kẽ nhau, và có 2 cách tô màu như vậy.
2. Các cạnh tại $V_i$ chỉ đi đến $V_{i-1}$ và $V_{i+1}$. Ngoài ra $F$ là đồ thị hai phía, nên phần 2 của @lem:zara-dense áp dụng được, và một đường đi có độ dài chẵn có cả hai đầu mút trong cùng một tầng.
3. Với $k = 2$, nó cho $16 \, n^{3/2}$. Cận của @thm:tur-kst là $\frac{1}{2} n^{3/2} + \frac{n}{2}$, nhỏ hơn nhiều.
:::

::: answer chk:zara-wenger
1. Nó có 50 đỉnh và 125 cạnh. Cận với $n = 25$ là $\frac{25}{2} (1 + \sqrt{97}) \approx 135.6$, tức là 135.
2. Các vectơ $\gamma(z)$ với nhiều hơn $k$ giá trị $z$ khác nhau là phụ thuộc. Vậy các bước của một chu trình dài hơn có thể triệt tiêu nhau dù một số phương chỉ xuất hiện một lần.
3. Nó không có $C_6$, vì $3 \le 5$, và không có $C_4$. Nhưng nó có một $C_8$, nên chu vi vòng của nó là 8.
:::

::: answer chk:zara-exponents
1. Đồ thị này chứa $C_4$, nên số mũ ít nhất là $\frac{3}{2}$ nếu nó tồn tại. Nó là một đồ thị con của $K_{3,3}$, nên số mũ không quá $\frac{5}{3}$.
2. Một đồ thị không chứa $K_{4,7}$ thì không chứa $K_{4,t}$, nên $\operatorname{ex}(n, K_{4,t}) \ge \operatorname{ex}(n, K_{4,7})$. Cận trên của @thm:tur-kst có số mũ $2 - \frac{1}{4}$ với mọi $t \ge 4$.
3. Đồ thị $H$ không phải là đồ thị hai phía, nên số mũ của nó là 2.
:::

::: answer chk:zara-unit-distances
1. Các vectơ là $(3, 4)$, $(4, 3)$, $(3, -4)$, $(4, -3)$ và các vectơ đối của chúng, vì $(5, 0)$ quá dài so với lưới. Mỗi phương cho $2 \cdot 1 = 2$ cặp, tổng cộng 8 cặp.
2. Bốn đỉnh của một hình vuông cạnh 1.
3. Không thể đặt trong mặt phẳng bốn điểm có cả sáu khoảng cách bằng 1. Thật vậy, với hai điểm ở khoảng cách 1, chỉ có hai điểm ở khoảng cách 1 từ cả hai, và hai điểm này cách nhau $\sqrt 3$. Mệnh đề không cho thấy điều đó, vì $K_4$ chỉ có 4 đỉnh và không chứa $K_{2,3}$.
:::

::: answer chk:zara-computing
1. Cả ba cột bằng nhau, nên có một lớp. Hàng tiếp theo có các số 1 nằm ở đầu và có chung nhiều nhất một cột với 111, nên nó là 100 hoặc 000.
2. Tầng thứ nhất cho 2 số 1 và không tốn gì. Tầng thứ hai cho 2 số 1 và tốn 2 cặp. Ở tầng thứ ba, một số 1 tốn 2 cặp, và còn lại 2 cặp, nên có thêm 1 số nữa. Cận là 5.
3. Số bộ ba là $\binom{100}{3} = 161\,700$.
:::

## Bài tập

::: solution exr:zara-four
1. Các hàng $1100$, $1010$, $1001$, $0111$ có $2 + 2 + 2 + 3 = 9$ số 1. Hai hàng trong ba hàng đầu chỉ có chung cột thứ nhất, và mỗi hàng trong ba hàng đó có chung một cột với hàng cuối.
2. Các số $c_j$ đếm số 1 trong các cột có tổng 9, và $\sum_j \binom{c_j}{2} \le \binom{4}{2} = 6$. Cách chọn đều nhất $3, 2, 2, 2$ cho $3 + 1 + 1 + 1 = 6$. Trong mọi cách chọn khác, có hai số hơn kém nhau ít nhất 2. Khi đó việc chuyển một số 1 từ cột lớn hơn sang cột nhỏ hơn làm cho tổng nhỏ đi. Vậy các tổng khác lớn hơn 6.
3. Tổng đúng bằng 6, nên mỗi cặp hàng xuất hiện trong đúng một cột. Xét cột có 3 số 1. Gọi $a, b, c$ là các hàng chứa những số 1 này, và gọi $d$ là hàng còn lại. Các cặp $ad$, $bd$, $cd$ còn lại cho ba cột kia. Vậy ma trận được xác định, nếu không phân biệt thứ tự của các hàng và các cột.
:::

::: solution exr:zara-thirteen
1. Cận là $13 \sqrt{13} + 13 \approx 59.87$, tức là 59. Cận của @thm:zara-reiman là $\frac{13}{2} (1 + \sqrt{49}) = 52$, và đó là giá trị đúng, vì có một mặt phẳng cấp 3.
2. Cận là $2^{1/3} \cdot 13 \cdot 13^{2/3} + 2 \cdot 13 \approx 1.25992 \cdot 71.8741 + 26 \approx 116.56$, tức là 116.
:::

::: solution exr:zara-squares-seven
1. Các bình phương là $1, 4, 9 = 2$, tức là $1, 2, 4$. Các số không là thặng dư bậc hai là $3, 5, 6$.
2. Ta có $(2 + \sqrt 3)(1 + 2 \sqrt 3) = 2 + 6 + 5 \sqrt 3 = 1 + 5 \sqrt 3$. Chuẩn của $2 + \sqrt 3$ là $4 - 3 = 1$, nên phần tử nghịch đảo là phần tử liên hợp $2 - \sqrt 3 = 2 + 6 \sqrt 3$. Chuẩn của $1 + 2 \sqrt 3$ là $1 - 12 = -11 = 3$, và chuẩn của tích là $1 - 75 = -74 = 3 = 1 \cdot 3$.
3. Ở đây $2 = 3^2$. Vậy $(3 + \sqrt 2)(3 - \sqrt 2) = 9 - 2 = 0$, và $3 + \sqrt 2$ không có phần tử nghịch đảo.
:::

::: solution exr:zara-norm-nine
1. Ta có $N(1 + 2 \sqrt 2) = 1 + 4 = 2$. Phần tử nghịch đảo là $(1 - 2 \sqrt 2)/2 = 2 (1 + \sqrt 2) = 2 + 2 \sqrt 2$. Kiểm tra: $(1 + 2 \sqrt 2)(2 + 2 \sqrt 2) = 2 + 8 + 6 \sqrt 2 = 1$.
2. Đặt $g = 1 + \sqrt 2$. Khi đó $g^2 = 3 + 2 \sqrt 2 = 2 \sqrt 2$, $g^3 = 2 \sqrt 2 + 4 = 1 + 2 \sqrt 2$, $g^4 = 8 = 2$. Vậy $g^5 = 2 + 2 \sqrt 2$, $g^6 = \sqrt 2$, $g^7 = 2 + \sqrt 2$ và $g^8 = 1$. Cả 8 phần tử khác 0 đều xuất hiện. Các lũy thừa chẵn có chuẩn 1, và các lũy thừa lẻ có chuẩn 2.
:::

::: solution exr:zara-six
*Cận dưới.* Lấy một điểm của mặt phẳng Fano và một đường thẳng đi qua nó. Điểm có 3 số 1 trong hàng của nó, đường thẳng có 3 số 1 trong cột của nó, và một trong các số 1 này là chung. Sau khi xóa, còn lại $21 - 3 - 3 + 1 = 16$ số 1 trong 6 hàng và 6 cột.

*Cận trên.* Cho một ma trận có 17 số 1. Cách chọn đều nhất cho 6 cột là năm cột có 3 số 1 và một cột có 2 số 1. Vậy $\sum_j \binom{c_j}{2} \ge 5 \cdot 3 + 1 = 16$. Nhưng chỉ có $\binom{6}{2} = 15$ cặp hàng. Vậy có một cặp hàng xuất hiện hai lần, và có một hình chữ nhật. Điều này cũng đúng khi có nhiều hơn 17 số 1.
:::

::: solution exr:zara-order-three
1. Cho $P$ là một điểm. Mỗi điểm trong $q^2 + q$ điểm khác nằm trên đúng một đường thẳng qua $P$, và mỗi đường thẳng qua $P$ có $q$ điểm trong số đó. Với $q \ge 1$, điều này cho $(q^2 + q)/q = q + 1$ đường thẳng qua $P$. Với $q = 0$, có một điểm và một đường thẳng. Hai đường thẳng khác nhau không thể có chung hai điểm, vì hai điểm chỉ nằm trên một đường thẳng. Cho $L \ne M$ là hai đường thẳng. Nếu mọi điểm của $M$ nằm trên $L$, thì $M = L$, vì cả hai có $q + 1$ điểm. Vậy $M$ có một điểm $P$ không nằm trên $L$. Có $q + 1$ điểm trên $L$, và chúng được nối với $P$ bằng $q + 1$ đường thẳng. Các đường thẳng này khác nhau, vì một đường thẳng có hai điểm của $L$ chính là $L$. Vậy chúng là tất cả các đường thẳng qua $P$. Một trong số đó là $M$, nên $M$ gặp $L$.
2. Các hiệu của hai phần tử của $\{0, 1, 3, 9\}$ là $\pm 1, \pm 3, \pm 9, \pm 2, \pm 8, \pm 6$. Modulo 13, đó là $1, 12, 3, 10, 9, 4, 2, 11, 8, 5, 6, 7$, nên mỗi số khác 0 xuất hiện đúng một lần. Cho $x \ne y$ là hai điểm. Có đúng một cặp $(a, b)$ gồm các phần tử của $\{0, 1, 3, 9\}$ với $x - y = a - b$. Cả hai điểm nằm trong tập ứng với $i$ khi và chỉ khi $i = x - a = y - b$ với một cặp như vậy. Vậy có đúng một tập chứa cả hai. Có $13 = 3^2 + 3 + 1$ điểm và cũng có 13 tập, mỗi tập có 4 điểm, và ma trận có $13 \cdot 4 = 52$ số 1.
3. Xóa một điểm và một đường thẳng đi qua nó. Theo phần 1, hàng đó có 4 số 1, cột đó cũng có 4 số 1, và chúng có một số 1 chung. Vậy còn lại $52 - 4 - 4 + 1 = 45$ số 1.
:::

::: solution exr:zara-k23
1. Hai đỉnh có nhiều nhất 2 đỉnh kề chung. Vậy với các bậc $d_v$, ta được $\sum_v \binom{d_v}{2} \le 2 \binom{n}{2}$. Đặt $e = e(G)$. Theo bất đẳng thức Cauchy-Schwarz, $\sum_v d_v^2 \ge 4 e^2/n$, và $\sum_v d_v = 2e$. Vậy $\frac{4 e^2}{n} - 2e \le 2 n (n - 1)$, tức là $e^2 - \frac{n}{2} e - \frac{n^2 (n - 1)}{2} \le 0$. Nghiệm lớn hơn là
$$ \frac{1}{2} \left( \frac{n}{2} + \sqrt{\frac{n^2}{4} + 2 n^2 (n - 1)} \right) = \frac{n}{4} \left( 1 + \sqrt{8n - 7} \right) . $$
2. Với $n = 4$, cận là $1 + 5 = 6$, đúng bằng số cạnh của $K_4$, và $K_4$ có quá ít đỉnh để chứa $K_{2,3}$. Đồ thị quân xe có bậc 6, nên nó có $16 \cdot 6/2 = 48$ cạnh, và cận là $4 (1 + 11) = 48$. Hai ô trên cùng một hàng có hai ô còn lại của hàng đó làm các đỉnh kề chung, và hai ô trên cùng một cột cũng tương tự. Hai ô khác hàng và khác cột có hai đỉnh kề chung là hai góc còn lại của hình chữ nhật mà chúng tạo ra. Vậy đồ thị này không có $K_{2,3}$.
:::

::: solution exr:zara-paths
Ta dùng quy nạp theo $n$. Nếu $n \le k$, thì $e \le \binom{n}{2} \le \frac{(k-1) n}{2}$. Cho $n > k$, và giả sử khẳng định đúng với các đồ thị nhỏ hơn. Nếu $G$ không liên thông, cộng các cận của các thành phần liên thông của nó. Bây giờ cho $G$ liên thông. Với $k = 1$, không có cạnh nào cả, nên giả sử $k \ge 2$ và do đó $n \ge 3$.

Trước hết giả sử có một đỉnh $v$ có bậc không quá $\frac{k-1}{2}$. Xóa đỉnh này. Phần còn lại có nhiều nhất $\frac{(k-1)(n-1)}{2}$ cạnh, và khẳng định được suy ra.

Bây giờ giả sử mọi bậc đều ít nhất là $\frac{k}{2}$. Cho $v_0 v_1 \dots v_\ell$ là một đường đi dài nhất. Nó có $\ell \le k - 1$ cạnh, và $\ell \ge 2$, vì $G$ liên thông và có ít nhất 3 đỉnh. Mọi đỉnh kề của $v_0$ và của $v_\ell$ nằm trên đường đi. Gọi $I$ là tập các $i$ với $0 \le i \le \ell - 1$ sao cho $v_0 v_{i+1}$ là một cạnh, và $J$ là tập các $i$ như vậy sao cho $v_i v_\ell$ là một cạnh. Khi đó $\lvert I \rvert + \lvert J \rvert \ge \frac{k}{2} + \frac{k}{2} = k > \ell$, nên có một $i$ nằm trong cả hai tập. Khi đó $v_0 v_{i+1} v_{i+2} \dots v_\ell v_i v_{i-1} \dots v_0$ là một chu trình qua cả $\ell + 1$ đỉnh của đường đi. Vì $\ell + 1 \le k < n$ và $G$ liên thông, có một cạnh nối chu trình với một đỉnh ở ngoài. Bắt đầu từ đỉnh đó và đi quanh chu trình: đường đi này có $\ell + 1$ cạnh, mâu thuẫn.

Để có đẳng thức, lấy $n/k$ bản sao rời nhau của $K_k$. Một đường đi nằm trong một bản sao, nên nó có nhiều nhất $k - 1$ cạnh, và số cạnh là $\frac{n}{k} \binom{k}{2} = \frac{(k-1) n}{2}$.
:::

::: solution exr:zara-trees
1. Sắp thứ tự các đỉnh của $T$ thành $x_0, x_1, \dots, x_k$ sao cho mỗi $x_i$ với $i \ge 1$ có đúng một đỉnh kề trong các đỉnh đứng trước. Đặt $x_0$ tại một đỉnh bất kỳ. Khi đến lượt $x_i$, đỉnh kề đứng trước của nó đã được đặt tại một đỉnh $v$ có ít nhất $k$ đỉnh kề. Nhiều nhất $i - 1 \le k - 1$ đỉnh kề trong số này đã được dùng, vì chính $v$ là một trong $i$ đỉnh đã dùng. Vậy còn một đỉnh kề tự do cho $x_i$.
2. Cho $G$ có $n$ đỉnh và ít nhất $(k - 1) n$ cạnh. Theo phần 1 của @lem:zara-dense với $a = k - 1 > 0$, nó có một đồ thị con trong đó mỗi bậc ít nhất là $k$. Đồ thị con này chứa $T$.
3. Đồ thị đầy đủ $K_k$ có mọi bậc bằng $k - 1$, và nó có ít đỉnh hơn $T$.
:::

::: solution exr:zara-loops
1. Điều kiện là $N(2A) = a^2$. Với mỗi giá trị $a$ trong $p - 1$ giá trị, số $a^2$ khác 0, nên theo @lem:zara-norm có $p + 1$ phần tử $X$ với $N(X) = a^2$. Mỗi phần tử có dạng $X = 2A$ với đúng một $A$. Điều này cho $(p - 1)(p + 1) = p^2 - 1$ đỉnh.
2. Theo chứng minh của @thm:zara-norm-graph, bậc của một đỉnh là $p^2 - 1$, và nhỏ hơn 1 đơn vị đối với một đỉnh có khuyên. Vậy tổng các bậc là $(p^3 - p^2)(p^2 - 1) - (p^2 - 1) = (p^2 - 1)(p^3 - p^2 - 1)$. Một nửa của số đó là $\frac{1}{2} \cdot 8 \cdot 17 = 68$ với $p = 3$ và $\frac{1}{2} \cdot 48 \cdot 293 = 7032$ với $p = 7$.
:::

::: solution exr:zara-eight-cycle
1. Các vectơ $\gamma(z)$ và $\gamma(w)$ độc lập, nên bốn điểm khác nhau. Từ mỗi điểm đến điểm tiếp theo, bước đi lần lượt là $t \, \gamma(z)$, $s \, \gamma(w)$, $-t \, \gamma(z)$, $-s \, \gamma(w)$. Vậy hai điểm liên tiếp nằm trên một đường thẳng có phương được phép. Hai đường thẳng có phương $\gamma(z)$ khác nhau, vì $s \, \gamma(w)$ không phải là một bội của $\gamma(z)$. Điều này cũng đúng với hai đường thẳng kia. Vậy có bốn điểm khác nhau và bốn đường thẳng khác nhau, và chúng tạo thành một $C_8$.
2. Cho một $C_8$ có các bước $t_1 \gamma(z_1), \dots, t_4 \gamma(z_4)$. Theo chứng minh của @thm:zara-wenger, ở đây cần $4 \le k$, mỗi giá trị trong các $z_i$ xuất hiện ít nhất hai lần, và hai giá trị cạnh nhau khác nhau. Vậy $z_1 = z_3$ và $z_2 = z_4$ với $z_1 \ne z_2$, và các tổng $t_1 + t_3$ và $t_2 + t_4$ bằng 0. Vậy các điểm tạo thành một hình bình hành như trong phần 1. Ta chọn điểm đầu theo $p^k$ cách, chọn $(z_1, z_2)$ theo $p (p - 1)$ cách và chọn $(t_1, t_2)$ theo $(p - 1)^2$ cách. Mỗi $C_8$ xuất hiện 8 lần: với 4 điểm đầu và 2 chiều đi. Vậy có $\frac{1}{8} p^{k+1} (p - 1)^3$ chu trình.
:::

::: solution exr:zara-rhombus
1. Cả hai điểm $a$ và $c$ ở khoảng cách 1 từ $b$ và từ $d$. Vậy chúng là hai điểm chung của các đường tròn bán kính 1 có tâm $b$ và $d$. Hình gồm hai đường tròn không thay đổi nếu ta quay nó nửa vòng quanh trung điểm của $bd$. Phép quay này đổi chỗ $b$ và $d$, và nó đổi chỗ $a$ và $c$, vì không điểm chung nào là trung điểm đó: nếu không, $a = c$ sẽ là điểm chung duy nhất. Vậy trung điểm của $ac$ và trung điểm của $bd$ trùng nhau, tức là $a + c = b + d$.
2. Chọn lần lượt từng vectơ. Nếu $2^{j}$ tổng của $j$ vectơ đầu khác nhau, thì $v_{j+1}$ không được là hiệu của hai tổng trong số đó. Điều này loại trừ hữu hạn vectơ, và có vô hạn vectơ có độ dài 1. Các tổng ứng với $S$ và với $S \cup \{i\}$, trong đó $i \notin S$, có khoảng cách 1. Có $k \, 2^{k-1} = \frac{1}{2} n \log_2 n$ cặp như vậy.
:::

::: solution exr:zara-forest
1. *Cận dưới.* Nếu một đỉnh của $H$ có bậc ít nhất 2, thì một đồ thị gồm $\lfloor n/2 \rfloor$ cạnh rời nhau không chứa $H$. Trong trường hợp còn lại, $H$ có hai cạnh rời nhau, và một hình sao có $n - 1 \ge \lfloor n/2 \rfloor$ cạnh không chứa $H$. *Cận trên.* Vì $H$ có ít nhất hai cạnh, $h \ge 3$. Thêm các cạnh giữa các thành phần liên thông của $H$ cho đến khi nó là một cây $T$ có $h$ đỉnh và $k = h - 1 \ge 2$ cạnh. Một đồ thị không chứa $H$ thì không chứa $T$, nên theo @exr:zara-trees nó có ít hơn $(k - 1) n = (h - 2) n$ cạnh.
2. *Cận dưới.* Cho $n \ge s$. Lấy $s - 1$ đỉnh và nối mỗi đỉnh đó với mọi đỉnh khác. Mọi cạnh chứa một trong $s - 1$ đỉnh này, nên không có $s$ cạnh rời nhau. Có ít nhất $(s - 1)(n - s + 1)$ cạnh. *Cận trên.* Cho $G$ không có $s$ cạnh rời nhau, và lấy một số lớn nhất có thể $m \le s - 1$ cạnh rời nhau. Gọi $U$ là tập $2m$ đầu mút của chúng. Không cạnh nào nối hai đỉnh nằm ngoài $U$. Cho $ab$ là một trong $m$ cạnh đó. Nếu $a$ và $b$ có hai đỉnh kề khác nhau $a'$ và $b'$ nằm ngoài $U$, thì $aa'$ và $bb'$ thay cho $ab$ cho $m + 1$ cạnh rời nhau, mâu thuẫn. Vậy một trong hai đỉnh $a$, $b$ không có đỉnh kề nằm ngoài $U$, hoặc cả hai có cùng một đỉnh kề duy nhất ở đó. Trong cả hai trường hợp, có nhiều nhất $n + 1$ cạnh đi từ $a$ và $b$ ra ngoài. Vậy $e(G) \le \binom{2m}{2} + m (n + 1) \le \binom{2s}{2} + (s - 1)(n + 1)$. Sau khi chia cho $n$, cả hai cận tiến tới $s - 1$.
3. Một đồ thị không chứa hình sao $s$ cạnh khi và chỉ khi mọi bậc không quá $s - 1$. Vậy $\operatorname{ex}(n, H) \le \frac{(s-1) n}{2}$. Với $n = js + i$ và $0 \le i < s$, lấy $j$ bản sao rời nhau của $K_s$, chúng có $j \binom{s}{2} \ge \frac{(s-1)(n - s)}{2}$ cạnh. Vậy giới hạn là $\frac{s-1}{2}$. Rừng của phần 2 có cùng số cạnh, nhưng giới hạn của nó lớn gấp đôi.
:::

::: solution exr:zara-unit-four-thirds
1. Lấy tổng, theo tất cả các đường tròn, của số điểm của $P$ nằm trên đường tròn: tổng này là $2U$. Bỏ các đường tròn có nhiều nhất hai điểm. Tổng mất đi không quá $2n$. Trên mỗi đường tròn còn lại, nối các điểm liên tiếp bằng các cung. Một đường tròn có $j \ge 3$ điểm cho $j$ cung giữa các cặp khác nhau, nên có ít nhất $2U - 2n$ cung. Hai điểm nằm trên nhiều nhất hai đường tròn bán kính 1, nên mỗi cặp được nối bằng nhiều nhất hai cung. Giữ một cung cho mỗi cặp được nối. Có ít nhất $U - n$ cung như vậy, và chúng là các cạnh của một đồ thị trên $P$. Hai đường tròn có nhiều nhất hai điểm chung, nên có nhiều nhất $2 \binom{n}{2} \le n^2$ cặp cạnh cắt nhau. Như trong @exr:altr-unit-circles, số giao cắt của đồ thị không quá số này.
2. Gọi $m \ge U - n$ là số cạnh. Nếu $m < 4n$, thì $m \le 4 n^{4/3}$. Nếu $m \ge 4n$, thì @thm:altr-crossing-lemma cho $\frac{m^3}{64 n^2} \le n^2$, nên $m \le (64 n^4)^{1/3} = 4 n^{4/3}$. Trong cả hai trường hợp, $U \le 4 n^{4/3} + n \le 5 n^{4/3}$.
3. Bình phương khoảng cách giữa một điểm loại thứ nhất và một điểm loại thứ hai là $\frac{1}{2} (\cos^2 \alpha + \sin^2 \alpha) + \frac{1}{2} (\cos^2 \beta + \sin^2 \beta) = 1$. Lấy $\lfloor n/2 \rfloor$ điểm loại thứ nhất và $\lceil n/2 \rceil$ điểm loại thứ hai. Điều này cho $\lfloor n/2 \rfloor \lceil n/2 \rceil = \lfloor n^2/4 \rfloor$ cặp.
:::

::: solution exr:zara-theta
Cho $G$ có $n$ đỉnh và ít nhất $30 \, n^{4/3}$ cạnh, và giả sử nó không có $\theta_{3,3}$. Một đồ thị con hai phía có ít nhất một nửa số cạnh thì có ít nhất $15 \, n^{1/3} \cdot n$ cạnh. Theo phần 1 của @lem:zara-dense, nó có một đồ thị con $G'$ với mọi bậc lớn hơn $\delta = 15 \, n^{1/3}$. Lấy các tầng tính từ một đỉnh $x$ của $G'$.

1. Giả sử có ít nhất $3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$ cạnh giữa $V_1$ và $V_2$. Theo @lem:zara-dense, một đồ thị con $D$ của đồ thị này có mọi bậc ít nhất là 4. Cho $y \in V_1$ là một đỉnh của $D$, và cho $b_1, b_2, b_3 \in V_2$ là các đỉnh kề của $y$ trong $D$. Mỗi $b_i$ có ít nhất 3 đỉnh kề trong $V_1$ khác $y$. Vậy ta có thể chọn các đỉnh khác nhau $a_1, a_2, a_3 \ne y$ sao cho $a_i$ kề với $b_i$. Ba đường đi $x a_i b_i y$ tạo thành một $\theta_{3,3}$, mâu thuẫn.
2. Giả sử $v \in V_3$ có các đỉnh kề $b_1, b_2, b_3 \in V_2$ với ba đỉnh cha khác nhau $a_1, a_2, a_3$. Khi đó các đường đi $x a_i b_i v$ tạo thành một $\theta_{3,3}$.
3. Giả sử có ít nhất $6 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ cạnh giữa $V_2$ và $V_3$. Với mỗi $v \in V_3$, các đỉnh kề của đỉnh này ở tầng trước có nhiều nhất hai đỉnh cha khác nhau. Chỉ giữ các cạnh đến những đỉnh kề có chung một đỉnh cha trong số đó, và chọn đỉnh cha cho nhiều cạnh hơn. Còn lại ít nhất $3 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ cạnh, nên có một đồ thị con $D$ với mọi bậc ít nhất là 4. Cho $y \in V_2$ là một đỉnh của $D$ với đỉnh cha $a$, và cho $v_1, v_2, v_3 \in V_3$ là các đỉnh kề của $y$ trong $D$. Mọi đỉnh kề của $v_i$ trong $D$ có cùng đỉnh cha với $y$, tức là $a$. Mỗi $v_i$ có ít nhất 3 đỉnh kề trong $D$ khác $y$, nên ta có thể chọn các đỉnh khác nhau $b_1, b_2, b_3 \ne y$ sao cho $b_i$ kề với $v_i$. Các đường đi $a b_i v_i y$ tạo thành một $\theta_{3,3}$, mâu thuẫn.
4. Đặt $m = n^{1/3} \ge 1$, khi đó $\delta = 15m$. Ta có $\lvert V_1 \rvert > \delta$. Các cạnh tại $V_1$ cho $\delta \lvert V_1 \rvert < \lvert V_1 \rvert + 3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$, nên $\lvert V_2 \rvert > \frac{\delta - 4}{3} \lvert V_1 \rvert \ge \lvert V_1 \rvert$. Các cạnh tại $V_2$ cho $\delta \lvert V_2 \rvert < 3 (\lvert V_1 \rvert + \lvert V_2 \rvert) + 6 (\lvert V_2 \rvert + \lvert V_3 \rvert) \le 12 \lvert V_2 \rvert + 6 \lvert V_3 \rvert$, nên $\lvert V_3 \rvert > \frac{\delta - 12}{6} \lvert V_2 \rvert$. Vì $15m - 12 \ge 3m$ và $15m - 4 \ge 11m$, ta được $\lvert V_3 \rvert > \frac{3m}{6} \cdot \frac{11m}{3} \cdot 15m > m^3 = n$. Điều này không thể xảy ra.
:::

::: solution exr:zara-girth-deletion
1. Số cạnh trung bình là $p \binom{n}{2}$, tức là $\frac{1}{2} n^{1 + b}$, sai khác một thừa số tiến tới 1. Theo @prop:altr-short-cycles, số chu trình độ dài $2k$ trung bình là $\frac{1}{4k} n^{2kb}$, cũng sai khác một thừa số như vậy. Số thứ hai nhỏ hơn với $n$ lớn nếu $2kb < 1 + b$, tức là nếu $b < \frac{1}{2k-1}$. Điều này cũng đúng với $b = \frac{1}{2k-1}$, vì $\frac{1}{4k} < \frac{1}{2}$. Nếu $b > \frac{1}{2k-1}$, thì thương của số chu trình và số cạnh tiến tới vô cùng. Phương pháp này bỏ một cạnh cho mỗi chu trình, nên cận của nó cho số cạnh còn lại là số âm. Để có $n^{1 + 1/k}$ cạnh, ta cần $b = \frac{1}{k}$, và số này lớn hơn $\frac{1}{2k-1}$ với $k \ge 2$. Vậy số mũ tốt nhất mà phương pháp này cho là $1 + \frac{1}{2k-1}$.
2. Giả sử đồ thị có ít nhất $(n^{1/k} + 1) n$ cạnh. Theo @lem:zara-dense, nó có một đồ thị con với mọi bậc lớn hơn $n^{1/k} + 1$. Lấy các tầng $V_i$ tính từ một đỉnh $x$ của đồ thị con này. Cho $0 \le i \le k - 1$. Một cạnh bên trong $V_i$ sẽ cho một chu trình có độ dài không quá $2i + 1 \le 2k$. Một đỉnh của $V_{i+1}$ có hai đỉnh kề trong $V_i$ sẽ cho một chu trình có độ dài không quá $2i + 2 \le 2k$. Vậy mỗi đỉnh của $V_i$ có nhiều nhất một đỉnh kề trong $V_{i-1}$, không có đỉnh kề nào trong $V_i$, và có nhiều hơn $n^{1/k}$ đỉnh kề trong $V_{i+1}$. Hai đỉnh khác nhau của $V_i$ không có đỉnh kề chung trong $V_{i+1}$. Vậy $\lvert V_{i+1} \rvert > n^{1/k} \lvert V_i \rvert$, và $\lvert V_k \rvert > n$. Đây là một mâu thuẫn.
:::

::: solution exr:zara-equality-graph
1. Ma trận kề của $G$ có $2 e(G) = \frac{n}{2} (1 + \sqrt{4n - 3})$ số 1 và không có hình chữ nhật. Theo @thm:zara-reiman, nó là ma trận liên thuộc của một mặt phẳng xạ ảnh. Vậy hai hàng bất kỳ có chung đúng một cột, tức là hai đỉnh bất kỳ có đúng một đỉnh kề chung. Mọi cột có đúng $q + 1$ số 1, nên mọi bậc bằng nhau.
2. Với $n = 1$, cận là $\frac{1}{2}$, nên đẳng thức không thể xảy ra, và với $n = 2$, hai đỉnh không có đỉnh kề chung. Cho $n \ge 3$. Theo phần 1, đồ thị $G$ là một đồ thị tình bạn, và @thm:srg-friendship nói rằng nó là một đồ thị cối xay gió: một số tam giác có chung một đỉnh. Nếu có từ hai tam giác trở lên, thì đỉnh chung có bậc ít nhất 4 và các đỉnh khác có bậc 2. Mọi bậc bằng nhau, nên chỉ có một tam giác. Với $K_3$, cận là $\frac{3}{4} (1 + 3) = 3$, và đẳng thức xảy ra.
3. Phần tử của $M^2 = M M^{\mathsf T}$ ứng với hai hàng là số cột mà chúng có chung. Vậy $M^2 = J + qI$, trong đó $J$ là ma trận toàn số 1 và $n = q^2 + q + 1$. Vectơ toàn số 1 là một vectơ riêng của $M$ với trị riêng $q + 1$. Mỗi vectơ riêng $v$ trực giao với nó có $Jv = 0$, nên $M^2 v = qv$ và trị riêng của nó là $\sqrt q$ hoặc $-\sqrt q$. Vậy vết của $M$ là $q + 1 + j \sqrt q$ với một số nguyên $j$. Vết là một số nguyên và $\sqrt q$ là số vô tỉ, nên $j = 0$. Vết là số các số 1 trên đường chéo, nên số này là $q + 1$.
4. Thay các số 1 trên đường chéo bằng các số 0. Kết quả là ma trận kề của một đồ thị không chứa $C_4$. Số cạnh là $\frac{1}{2} \left( (q + 1)(q^2 + q + 1) - (q + 1) \right) = \frac{1}{2} q (q + 1)^2$. Với $q$ nguyên tố và ma trận của phép đối cực trong @thm:tur-polarity, đây là đồ thị cực.
:::

::: solution exr:zara-triples
Hàm `Triples` của gói đếm các bộ ba này. Trong $\binom{100}{3} = 161\,700$ bộ ba, 44 620 bộ ba không có đỉnh kề chung, 37 832 bộ ba có một và 79 248 bộ ba có hai. Phép kiểm tra: 24 đỉnh có bậc 23 và 76 đỉnh có bậc 24. Vậy có $24 \binom{23}{3} + 76 \binom{24}{3} = 42\,504 + 153\,824 = 196\,328$ cặp gồm một đỉnh và ba đỉnh kề của nó. Số này bằng $37\,832 + 2 \cdot 79\,248$.

Với $N(A - B) = ab$, không đỉnh nào có khuyên, nên cả 100 đỉnh có bậc 24, và có 1200 cạnh thay cho 1188. Bây giờ 43 300 bộ ba không có đỉnh kề chung, 34 400 bộ ba có một và 84 000 bộ ba có hai. Phép kiểm tra là $100 \binom{24}{3} = 202\,400 = 34\,400 + 2 \cdot 84\,000$. Lần này cũng không bộ ba nào có ba đỉnh kề chung.
:::

::: solution exr:zara-lean
Với phần 1, viết điều kiện cho mỗi hình chữ nhật trong chín hình chữ nhật thành $M_{ij} + M_{ij'} + M_{i'j} + M_{i'j'} \le 3$. Mỗi phần tử nằm trong 4 trong số 9 hình chữ nhật. Vậy tổng của chín điều kiện là $4S \le 27$ với $S$ là số các số 1, và $S \le 6$. Chiến thuật `omega` tìm ra điều này.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.NormNum

/-- A matrix of zeros and ones with 3 rows and 3 columns and without a rectangle
has at most 6 ones. -/
example (M : Matrix (Fin 3) (Fin 3) ℕ) (h01 : ∀ i j, M i j ≤ 1)
    (h : ∀ i i' j j', i < i' → j < j' →
      ¬ (M i j = 1 ∧ M i j' = 1 ∧ M i' j = 1 ∧ M i' j' = 1)) :
    ∑ i, ∑ j, M i j ≤ 6 := by
  have key : ∀ i i' j j', i < i' → j < j' → M i j + M i j' + M i' j + M i' j' ≤ 3 := by
    intro i i' j j' hi hj
    have := h i i' j j' hi hj
    have := h01 i j
    have := h01 i j'
    have := h01 i' j
    have := h01 i' j'
    omega
  have a := fun i i' hi => key i i' 0 1 hi (by decide)
  have b := fun i i' hi => key i i' 0 2 hi (by decide)
  have c := fun i i' hi => key i i' 1 2 hi (by decide)
  have := a 0 1 (by decide)
  have := a 0 2 (by decide)
  have := a 1 2 (by decide)
  have := b 0 1 (by decide)
  have := b 0 2 (by decide)
  have := b 1 2 (by decide)
  have := c 0 1 (by decide)
  have := c 0 2 (by decide)
  have := c 1 2 (by decide)
  simp only [Fin.sum_univ_three]
  omega

/-- Six ones are possible. -/
example : ∃ M : Matrix (Fin 3) (Fin 3) ℕ, (∀ i j, M i j ≤ 1) ∧
    (∀ i i' j j', i < i' → j < j' →
      ¬ (M i j = 1 ∧ M i j' = 1 ∧ M i' j = 1 ∧ M i' j' = 1)) ∧
    ∑ i, ∑ j, M i j = 6 :=
  ⟨!![1, 1, 0; 0, 1, 1; 1, 0, 1], by simp [Fin.forall_fin_succ], by simp [Fin.forall_fin_succ],
    by simp [Fin.sum_univ_three]⟩
```

Với phần 2, có $\binom{n}{2}^2$ hình chữ nhật, và mỗi phần tử nằm trong $(n - 1)^2$ hình trong số đó. Vậy $(n - 1)^2 S \le 3 \binom{n}{2}^2$, tức là $S \le \frac{3}{4} n^2$. Cận này còn xa cấp $n^{3/2}$. Với $n = 3$, nó cho 6 sau khi làm tròn, nhưng với $n = 4$, nó cho 12, còn giá trị đúng là 9.
:::
