---
title: Khi chỉ còn lại hoán vị đồng nhất
source: content/D2-combinatorics/02-lgv/03-lgv-noncrossing.md
source_hash: "a163264d"
translator: agent
reviewed_by: ""
---

Bổ đề trở thành một công thức đếm khi mọi họ không giao nhau đều thuộc về hoán vị đồng nhất. Trên mặt phẳng, điều này xảy ra khi các nguồn và các đích nằm đúng thứ tự, vì hai đường đi buộc phải cắt nhau thì phải gặp nhau. Mục này chứng minh điều đó cho các đường đi trên lưới và áp dụng nó cho hai đường đi, trường hợp mà định thức cho một bất đẳng thức ngặt của các hệ số nhị thức.

## Nguồn và đích tương thích

::: theorem thm:lgv-noncrossing-count (Đếm bằng một định thức) {lean="none: rests on thm:lgv-lemma"}
Giả sử trong bối cảnh của @thm:lgv-lemma mọi họ đường đi không giao nhau đều có $\sigma = \mathrm{id}$. Khi đó
$$ \det M = \sum_{\mathbf{P}} w(P_1) w(P_2) \cdots w(P_k) , $$
tổng lấy trên các danh sách đường đi $P_i$ từ $a_i$ tới $b_i$ không gặp nhau. Nếu mọi trọng số bằng 1, $\det M$ là số các danh sách như vậy.
:::

::: proof
Trong @eq:lgv-lemma mỗi số hạng có $\operatorname{sgn} \mathrm{id} = 1$.
:::

Điều kiện này đúng với các đường đi trên lưới có các đầu mút nằm theo thứ tự của @fig:lgv-opening. Ta liệt kê các điểm từ góc trên bên trái xuống góc dưới bên phải. Các điểm $p_1, \dots, p_k$ trong $\mathbb{Z}^2$ ở [thứ tự đông nam]{.idx} nếu mỗi $p_{i+1}$ nằm bên phải hoặc thẳng hàng dọc với $p_i$ và nằm dưới hoặc thẳng hàng ngang với nó: $x(p_i) \le x(p_{i+1})$ và $y(p_i) \ge y(p_{i+1})$.

::: lemma lem:lgv-crossing (Các đường đi cắt nhau thì gặp nhau) {lean="none: needs planar lattice-path geometry"}
Cho $A_1, \dots, A_k$ và $B_1, \dots, B_k$ là hai danh sách điểm ở thứ tự đông nam. Nếu $i < j$ và $l < m$, thì mọi đường đi trên lưới từ $A_i$ tới $B_m$ đều gặp mọi đường đi trên lưới từ $A_j$ tới $B_l$. Vậy trong lưới với các nguồn và các đích này, mọi họ không giao nhau đều có $\sigma = \mathrm{id}$.
:::

::: proof
Cho $P$ đi từ $A_i$ tới $B_m$ và $Q$ đi từ $A_j$ tới $B_l$. Mỗi bước tăng $s = x + y$ thêm 1, nên một đường đi có đúng một điểm trên mỗi đường thẳng $x + y = s$ nằm giữa hai đầu mút của nó. Với mỗi $s$ nằm trong miền của cả hai đường đi, gọi $d(s)$ là giá trị của $x - y$ tại điểm của $P$ trừ đi giá trị của nó tại điểm của $Q$. Cả hai điểm đều nằm trên đường thẳng $x + y = s$, nên $x - y$ cùng tính chẵn lẻ với $s$ tại cả hai điểm, và $d(s)$ là số chẵn. Một bước thay đổi $x - y$ đi $\pm 1$, nên $d$ thay đổi $-2$, $0$ hay $2$ khi đi từ $s$ tới $s + 1$. Và $d(s) = 0$ nghĩa là hai đường đi có chung điểm trên đường thẳng $x + y = s$.

Miền chung của $s$ không rỗng. Từ sự tồn tại của $Q$ và thứ tự của các đích, $x(B_m) \ge x(B_l) \ge x(A_j)$. Từ $P$ và thứ tự của các nguồn, $y(B_m) \ge y(A_i) \ge y(A_j)$. Vậy $P$ kết thúc trên một đường thẳng $x + y = s$ tại hoặc sau điểm bắt đầu của $Q$, và tương tự $Q$ kết thúc tại hoặc sau điểm bắt đầu của $P$.

Tại giá trị $s$ chung đầu tiên, một trong hai đường đi đang ở điểm bắt đầu của nó. Giả sử đó là $P$, tại $A_i$. Điểm $q$ của $Q$ tại đó nằm ở trên hoặc ngang và bên phải hoặc thẳng dọc so với $A_j$, nên $x(q) \ge x(A_j) \ge x(A_i)$. Hai điểm trên cùng một đường thẳng $x + y = s$ với $x(q) \ge x(A_i)$ có $x - y$ tại $q$ lớn hơn hoặc bằng, nên $d \le 0$. Nếu thay vào đó $s$ chung đầu tiên là điểm bắt đầu của $Q$, cùng lập luận với $y$ cho $d \le 0$. Tương tự, với các đích thay cho các nguồn, $d \ge 0$ tại $s$ chung cuối cùng. Vậy $d$ di chuyển theo các bước có độ lớn nhiều nhất là 2 qua các giá trị chẵn, từ $d \le 0$ tới $d \ge 0$, và nó nhận giá trị 0 trên đường đi.

Với khẳng định thứ hai, cho $\sigma \ne \mathrm{id}$. Khi đó có $i < j$ với $\sigma(i) > \sigma(j)$. Đặt $m = \sigma(i)$ và $l = \sigma(j)$: các đường đi $P_i$ và $P_j$ gặp nhau.
:::

Trong @fig:lgv-opening các nguồn và các đích ở thứ tự đông nam, nên theo @thm:lgv-noncrossing-count số họ như vậy là định thức của ma trận $3 \times 3$ gồm các hệ số nhị thức lấy từ @eq:lgv-lattice-count. Mục 4 cho thấy các họ này đếm cái gì.

## Hai đường đi

Với $k = 2$, định lý là một phát biểu về một định thức $2 \times 2$.

::: proposition prop:lgv-two-paths (Hai đường đi) {lean="none: rests on thm:lgv-lemma"}
Cho $A_1, A_2$ và $B_1, B_2$ ở thứ tự đông nam. Số cặp đường đi trên lưới, từ $A_1$ tới $B_1$ và từ $A_2$ tới $B_2$, không gặp nhau là
$$ m(A_1, B_1)\, m(A_2, B_2) - m(A_1, B_2)\, m(A_2, B_1) . $$
:::

::: proof
Đây là @thm:lgv-noncrossing-count với $k = 2$ và @lem:lgv-crossing. Để kiểm tra bằng tay, hãy đếm các cặp có gặp nhau. Phép tráo đuôi tại điểm gặp đầu tiên là một song ánh từ các cặp gặp nhau $A_1 \to B_1$, $A_2 \to B_2$ lên mọi cặp $A_1 \to B_2$, $A_2 \to B_1$, vì các cặp sau luôn gặp nhau theo @lem:lgv-crossing. Vậy số cặp gặp nhau là $m(A_1, B_2)\, m(A_2, B_1)$, và phần còn lại là công thức.
:::

Một dãy số dương $c_0, c_1, \dots, c_n$ là [lõm lôgarit]{.idx} nếu $c_k^2 \ge c_{k-1} c_{k+1}$ với $0 < k < n$. Khi đó các tỉ số $c_k / c_{k-1}$ giảm dần, nên dãy tăng rồi giảm. Điều này cho một chứng minh khác của @prop:bin-unimodal trong D1.

::: proposition prop:lgv-log-concave-binomial (Các hàng hệ số nhị thức là lõm lôgarit)
Với $n \ge 1$ và $0 \le k \le n$,
$$ \binom{n}{k}^2 - \binom{n}{k-1} \binom{n}{k+1} $$
là số cặp đường đi trên lưới không gặp nhau, từ $(0, 1)$ tới $(k, n - k + 1)$ và từ $(1, 0)$ tới $(k + 1, n - k)$. Đặc biệt, nó là số dương.
:::

::: proof
Đặt $A_1 = (0, 1)$, $A_2 = (1, 0)$, $B_1 = (k, n - k + 1)$ và $B_2 = (k + 1, n - k)$. Cả hai danh sách đều ở thứ tự đông nam. Mỗi đường đi từ một điểm $A$ tới một điểm $B$ có $n$ bước, và theo @eq:lgv-lattice-count
$$ m(A_1, B_1) = m(A_2, B_2) = \binom{n}{k} , \quad m(A_1, B_2) = \binom{n}{k+1} , \quad m(A_2, B_1) = \binom{n}{k-1} . $$
Vậy @prop:lgv-two-paths cho số đếm. Một cặp không gặp nhau là $N^{n-k} E^k$ từ $A_1$ cùng với $E^k N^{n-k}$ từ $A_2$. Đường đi thứ nhất có $x \le k$ và $y \ge 1$. Đường đi thứ hai chạy dọc $y = 0$ rồi dọc $x = k + 1$. Vậy chúng không có điểm chung, và số đếm ít nhất là 1.
:::

::: lean prop:lgv-log-concave-binomial
:::

@fig:lgv-two-paths cho thấy hai loại cặp. Chứng minh cho nhiều hơn bất đẳng thức: nó đếm hiệu số. Một chứng minh đại số viết $\binom{n}{k-1}\binom{n}{k+1} / \binom{n}{k}^2 = \frac{k (n - k)}{(k + 1)(n - k + 1)} < 1$ trong một dòng, nhưng nó không nói hiệu số đếm cái gì. Các đường đi cho một chứng minh bằng phép đếm, và cùng phương pháp đó cho thấy nhiều dãy khác là lõm lôgarit (@exr:lgv-log-concave).

::: figure fig:lgv-two-paths {fig=d2-lgv-two-paths width=1.0}
Trường hợp $n = 6$, $k = 3$. Bên trái: cặp đường đi trong chứng minh của @prop:lgv-log-concave-binomial, không gặp nhau. Bên phải: một cặp từ $A_1$ tới $B_2$ và từ $A_2$ tới $B_1$, buộc phải gặp nhau; vòng tròn đánh dấu điểm gặp nhau. Có $20^2 - 15 \cdot 15 = 175$ cặp thuộc loại thứ nhất.
:::

::: check chk:lgv-noncrossing
1. Đếm bằng tay các cặp đường đi không gặp nhau với $n = 2$ và $k = 1$, và so sánh với $\binom{2}{1}^2 - \binom{2}{0}\binom{2}{2}$.
2. Lấy $A_1 = (0, 0)$, $A_2 = (2, 0)$, $B_1 = (1, 2)$, $B_2 = (3, 1)$. Cả hai danh sách có ở thứ tự đông nam không? Tìm số cặp không gặp nhau.
:::
