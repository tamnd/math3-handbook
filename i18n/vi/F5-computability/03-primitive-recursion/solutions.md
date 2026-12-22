---
title: Lời giải
source: content/F5-computability/03-primitive-recursion/solutions.md
source_hash: "b87e470c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prec-initial
1. $(x, y, z) \mapsto y$ là $\operatorname{proj}^3_2$. Hằng $2$ của hai đối số là $\operatorname{succ} \circ \operatorname{succ} \circ \operatorname{zero} \circ \operatorname{proj}^2_1$.
2. $h(5, 7) = \operatorname{succ}(\operatorname{succ}(7)) = 9$.
3. Mọi hàm hợp của các hàm ban đầu là một hằng $c$ hoặc có dạng $x_i + c$, và $x + y$ không thuộc dạng nào: nó không là hằng, và $x + y = x_1 + c$ sai tại $y = c + 1$, $x + y = x_2 + c$ sai tại $x = c + 1$.
:::

::: answer chk:prec-recursion
1. $\operatorname{pow} = \operatorname{Rec}(\operatorname{succ} \circ \operatorname{zero}, \operatorname{mult} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$.
2. $h(x, 0) = x$ và $h(x, y + 1) = h(x, y)^2$, nên $h(2, \cdot) = 2, 4, 16, 256$ và $h(x, y) = x^{2^y}$.
3. $3y + 2$ lời gọi: $14$ cho $\operatorname{add}(5, 4)$ và $17$ cho $\operatorname{add}(4, 5)$. Số đếm chỉ phụ thuộc vào đối số thứ hai.
:::

::: answer chk:prec-predicates
1. $\mu y \le 10 \, [\, y^2 > 30 \,] = 6$, vì $5^2 = 25 \le 30 < 36$. Với cận $4$ không $y$ nào thỏa, và giá trị là $4 + 1 = 5$.
2. Các tích với $w = 0, 1, 2, 3$ là $1$, $1 \cdot 1 = 1$, $1 \cdot 1 \cdot 0 = 0$ và $0$, nên tổng là $2$.
3. $7 = T(3) + 1$, nên $m + n = 3$ và $n = 1$: $\pi_1(7) = 2$ và $\pi_2(7) = 1$. Khi đó $\operatorname{code}(1, 0) = \operatorname{cons}(1, \operatorname{cons}(0, 0)) = \operatorname{cons}(1, 1) = 1 + \pi(1, 1) = 1 + T(2) + 1 = 5$, và $\operatorname{lh}(5) = 2$, vì $\operatorname{tl}(5) = 1$, $\operatorname{tl}(1) = 0$.
:::

::: answer chk:prec-loop
1. Nó tính $2x$: $R_0$ bắt đầu tại $x$ và vòng lặp cộng $1$ vào nó $x$ lần. Với $R_1 \leftarrow R_1 + 1$ trong thân, nó vẫn tính $2x$, vì vòng lặp đọc $R_1$ một lần, khi nó bắt đầu.
2. $R_0 \leftarrow 0$; $R_2 \leftarrow 0$; $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow R_2;\ R_2 \leftarrow R_2 + 1\ \mathrm{END}$. Sau lượt $i$, $R_2 = i$ và $R_0 = i - 1$, nên chương trình kết thúc với $R_0 = x - 1$ khi $x \ge 1$, và với $R_0 = 0$ khi $x = 0$.
3. Các lệnh trước vòng lặp ngoài đếm được $4$, và lượt $y$ đếm được $4 + y(1 + (y - 1)!)$. Vậy FactL thực hiện $4$ lệnh trên $0$, $4 + 6 = 10$ lệnh trên $1$, và $10 + 8 = 18$ lệnh trên $2$.
:::

::: answer chk:prec-course-of-values
1. $\overline{h}(3) = \operatorname{code}(F_2, F_1, F_0) = \operatorname{code}(1, 1, 0) = \operatorname{cons}(1, \operatorname{cons}(1, \operatorname{cons}(0, 0)))$.
2. $g(y, z) = 1$ nếu $y = 0$, và $g(y, z) = \sum_{1 \le i \le y} \operatorname{entry}(z, i)$ nếu $y \ge 1$. Các giá trị là $1, 1, 2, 4, 8$, nên $h(4) = 8$.
3. Lịch sử $\overline{h}(x, y)$ có độ dài $y$, nên các phần tử từ $1$ tới $y$ là các giá trị từ $h(x, y - 1)$ xuống tới $h(x, 0)$. Với $i > y$, $\operatorname{entry}$ bằng $0$ theo định nghĩa của nó trong @prop:prec-coding.
:::

::: answer chk:prec-ackermann
1. $A(1, 2) = A(0, A(1, 1)) = A(1, 1) + 1$, $A(1, 1) = A(1, 0) + 1$ và $A(1, 0) = A(0, 1) = 2$, nên $A(1, 2) = 4 = 2 + 2$. Và $A(2, 0) = A(1, 1) = 3$, $A(2, 1) = A(1, 3) = 5$, $A(2, 2) = A(1, 5) = 7 = 2 \cdot 2 + 3$.
2. Các ngăn xếp là $1, 2$; $0, 1, 1$; $0, 0, 1, 0$; $0, 0, 0, 1$; $0, 0, 2$; $0, 3$; và $4$. Lần chạy cần $6$ bước, tức là $N(1, 2) = 2 \cdot 2 + 2$.
3. $\operatorname{proj}^1_1$ có cận $0$. $\operatorname{succ}$ có cận $1$ và $\operatorname{proj}^3_3$ có cận $0$, nên hàm hợp có cận $K + 2 = 3$. Với phép đệ quy, $M = 3$ và $K = \max(4, 2) = 4$, nên chứng minh cho cận $6$. Cận $2$ cũng đúng: $x + y \le 2t < 2t + 3 = A(2, t)$ với $t = \max(x, y)$. Cận $1$ thì không: $A(1, 2) = 4 = 2 + 2$.
:::

::: answer chk:prec-diagonal
1. $\operatorname{cons}(1, 0) = 1 + \pi(1, 0) = 1 + T(1) = 2$. $\operatorname{cons}(1, 2) = 1 + T(3) + 2 = 9$. $\operatorname{cons}(2, 9) = 1 + T(11) + 9 = 1 + 66 + 9 = 76$.
2. $f_7(7) = \operatorname{proj}^1_1(\operatorname{zero}(7)) = 0$, nên $d(7) = 1$.
3. Lập luận chỉ chéo hóa đối với danh sách $f_0, f_1, \dots$ các hàm đệ quy nguyên thủy, và chứng tỏ rằng $d$ khác mỗi hàm trong đó. Để chứng tỏ rằng một hàm khác mọi hàm toàn phần tính được, ta cần một danh sách tính được của tất cả các hàm đó, và điểm thứ nhất của @sec:prec-diagonal chứng tỏ rằng không có danh sách như vậy. Hơn nữa, bản thân $A(n, n)$ là toàn phần và tính được, nên nó không khác chính nó.
:::

## Bài tập

::: solution exr:prec-pred
1. Một hàm hợp của các hàm ban đầu là một hằng hoặc $x_1 + c$, như @sec:prec-initial chứng tỏ. $\operatorname{pred}$ không là hằng, vì $\operatorname{pred}(0) = 0 \ne 1 = \operatorname{pred}(2)$, và nó không là $x_1 + c$, vì $\operatorname{pred}(0) = \operatorname{pred}(1)$.
2. $h(0) = 0$, $h(1) = \operatorname{proj}^2_1(0, 0) = 0$, $h(2) = \operatorname{proj}^2_1(1, 0) = 1$ và $h(3) = \operatorname{proj}^2_1(2, 1) = 2$. Việc tính giá trị thực hiện một lời gọi cho phép đệ quy và một lời gọi cho mỗi bước trong ba bước, tổng cộng $4$.
:::

::: solution exr:prec-ackermann-hand
$A(1, 0) = A(0, 1) = 2$, $A(1, 1) = A(0, A(1, 0)) = 3$, $A(1, 2) = A(0, A(1, 1)) = 4$ và $A(1, 3) = A(0, A(1, 2)) = 5 = 3 + 2$. Khi đó $A(2, 0) = A(1, 1) = 3$, $A(2, 1) = A(1, A(2, 0)) = A(1, 3) = 5$ và $A(2, 2) = A(1, A(2, 1)) = A(1, 5)$. Khai triển như trên, $A(1, 5) = 7 = 2 \cdot 2 + 3$.
:::

::: solution exr:prec-loop-monus
Với $\operatorname{sg}$: $R_0 \leftarrow 0$; $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow 0;\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$. Với $x \mathbin{\dot -} y$, đặt chương trình cho $\operatorname{pred}$ của @chk:prec-loop vào bên trong một vòng lặp trên $R_2$, với các thanh ghi mới mà nó xóa ở mỗi lượt:
$$ R_0 \leftarrow R_1;\ \mathrm{LOOP}\ R_2\ \mathrm{DO}\ R_3 \leftarrow 0;\ R_4 \leftarrow 0;\ \mathrm{LOOP}\ R_0\ \mathrm{DO}\ R_3 \leftarrow R_4;\ R_4 \leftarrow R_4 + 1\ \mathrm{END};\ R_0 \leftarrow R_3\ \mathrm{END}. $$
Trên $5, 2$ thanh ghi $R_0$ đi qua $5, 4, 3$, và kết quả là $3$. Trên $2, 5$ nó đi qua $2, 1, 0, 0, 0, 0$, và kết quả là $0$.
:::

::: solution exr:prec-divides
Bằng một lượng từ: $x \mid y$ đúng khi $\exists q \le y \, [\, q \cdot x = y \,]$. Nếu $x \ge 1$ chia hết $y$, thương $q = y / x$ không vượt quá $y$, nên cận không làm mất gì. Với $x = 0$ công thức nói $y = 0$. Theo các phần 2 và 3 của @thm:prec-closure, vị từ này là đệ quy nguyên thủy.

Bằng số dư: $\chi(x, y) = \overline{\operatorname{sg}}(\operatorname{rem}(y, x))$. Với $x \ge 1$, $\operatorname{rem}(y, x) = 0$ đúng khi $x \mid y$. Với $x = 0$ các công thức của @sec:prec-predicates cho $\operatorname{rem}(y, 0) = y \mathbin{\dot -} 0 = y$, số này bằng $0$ đúng khi $y = 0$. Vậy hai cách cho cùng kết quả với mọi $x$ và $y$.
:::

::: solution exr:prec-prime-bound
1. Số $N = p_0 \cdots p_n + 1 \ge 2$ có một ước nguyên tố $q$. Mỗi $p_i$ cho số dư $1$ khi chia $N$, nên $q$ không là số nào trong chúng, và $q > p_n$. Vậy $p_{n + 1} \le q \le N$. Bây giờ $p_0 = 2 = 2^{2^0}$, và nếu $p_i \le 2^{2^i}$ với mọi $i \le n$, thì
$$ p_{n + 1} \le 2^{2^0 + 2^1 + \cdots + 2^n} + 1 = 2^{2^{n + 1} - 1} + 1 \le 2^{2^{n + 1}}. $$
2. $p_n$ là số nguyên tố $y$ duy nhất có đúng $n$ số nguyên tố nhỏ hơn nó, và $p_n \le 2^{2^n}$. Vậy
$$ p_n = \mu y \le 2^{2^n} \, \Bigl[\, y \text{ nguyên tố} \wedge \sum_{z < y} \chi_{\mathrm{prime}}(z) = n \,\Bigr], $$
một phép cực tiểu hóa bị chặn với cận đệ quy nguyên thủy $n \mapsto 2^{2^n}$, của một vị từ được xây dựng bằng @thm:prec-closure.
:::

::: solution exr:prec-row-three
Bằng quy nạp theo $n$. $A(3, 0) = A(2, 1) = 5 = 2^3 - 3$. Nếu $A(3, n) = 2^{n + 3} - 3$, thì $A(3, n + 1) = A(2, A(3, n)) = 2(2^{n + 3} - 3) + 3 = 2^{n + 4} - 3$.
:::

::: solution exr:prec-ackermann-rows
1. Bằng quy nạp theo $n$. $A(4, 0) = A(3, 1) = 2^4 - 3 = 13$, và $2 \uparrow\uparrow 3 = 2^{2^2} = 16$. Nếu $A(4, n) = 2 \uparrow\uparrow (n + 3) - 3$, thì theo @exr:prec-row-three
$$ A(4, n + 1) = A(3, A(4, n)) = 2^{A(4, n) + 3} - 3 = 2^{2 \uparrow\uparrow (n + 3)} - 3 = 2 \uparrow\uparrow (n + 4) - 3. $$
2. $A(4, 2) = 2^{65\,536} - 3$. Vì $65\,536 \log_{10} 2 \approx 19\,728.3$, lũy thừa $2^{65\,536}$ xấp xỉ $2.0 \cdot 10^{19\,728}$, và việc trừ đi $3$ không thay đổi số chữ số của nó: $19\,729$.
:::

::: solution exr:prec-fibonacci
$g(y, z) = y$ với $y \le 1$, và $g(y, z) = \operatorname{entry}(z, 1) + \operatorname{entry}(z, 2)$ với $y \ge 2$, một định nghĩa theo trường hợp. Khi đó $\overline{F}(4)$ là mã của $(F_3, F_2, F_1, F_0) = (2, 1, 1, 0)$. Lịch sử mang tất cả các giá trị trước đó từ một bước sang bước tiếp theo, còn cặp $a, b$ chỉ mang hai giá trị cuối. Cả hai đều là đệ quy nguyên thủy, và cặp rẻ hơn: các mã của nó vẫn nhỏ, trong khi lịch sử lớn lên ở mỗi bước.
:::

::: solution exr:prec-rows-pr
1. Hàng $0$ là $\operatorname{succ}$. Nếu hàng $A_m$ có một hạng thức $t_m$, thì hàng $m + 1$ là $t_{m + 1} = \operatorname{Rec}(A(m, 1), t_m \circ \operatorname{proj}^2_2)$: nó bắt đầu tại $A(m + 1, 0) = A(m, 1)$, một số cố định, và bước của nó là $h(n + 1) = A_m(h(n))$, tức là @eq:prec-ackermann.
2. Mỗi hàng có hạng thức riêng của nó, và $t_{m + 1}$ chứa $t_m$, nên các hạng thức lớn lên theo $m$. Một hàm đệ quy nguyên thủy của hai đối số phải được cho bởi một hạng thức, trong đó $m$ là một đối số, không phải một phần của hạng thức. @thm:prec-ackermann-not-pr chứng tỏ rằng không một hạng thức đơn lẻ nào làm được việc đó.
:::

::: solution exr:prec-ackermann-steps
$N(1, 0) = 1 + N(0, 1) = 2$, và $N(1, n + 1) = 1 + N(1, n) + N(0, A(1, n)) = N(1, n) + 2$, nên $N(1, n) = 2n + 2$. Khi đó $N(2, 0) = 1 + N(1, 1) = 5$ và
$$ N(2, n + 1) = 1 + N(2, n) + N(1, 2n + 3) = N(2, n) + 4n + 9. $$
Công thức $2n^2 + 7n + 5$ bằng $5$ tại $n = 0$, và nó tăng $2(2n + 1) + 7 = 4n + 9$ từ $n$ tới $n + 1$. Các giá trị $5, 14, 27, 44, 65, 90$ của nó với $n \le 5$ là các giá trị của bảng.
:::

::: solution exr:prec-diagonal-max
1. Để tính $D(x)$, tìm các mã của $f_0, \dots, f_x$ như trong chứng minh của @thm:prec-diagonal, tính giá trị của mỗi hàm tại $x$, và lấy giá trị lớn nhất cộng $1$. Mọi hàm đệ quy nguyên thủy một biến $f$ là một $f_e$ nào đó, và với $x \ge e$ phép lấy cực đại bao gồm $f_e(x)$, nên $D(x) > f(x)$.
2. Nếu $D = f_e$, thì $D(e) > f_e(e) = D(e)$ theo phần 1, một điều sai. Lập luận là một lập luận đường chéo, nhưng kết luận của nó là về sự tăng trưởng, như trong @thm:prec-ackermann-dominates: cuối cùng $D$ vượt qua mọi hàm đệ quy nguyên thủy, như $n \mapsto A(n, n)$.
:::

::: solution exr:prec-loop-depth-one
Ta chứng tỏ rằng mọi chương trình $P$ có độ sâu nhiều nhất $1$ có một hằng số $c_P \ge 1$ với tính chất sau. Nếu mọi thanh ghi nhiều nhất là $B \ge 1$ lúc bắt đầu, thì mọi thanh ghi nhiều nhất là $c_P B$ lúc kết thúc. Với $R_i \leftarrow 0$ và $R_i \leftarrow R_j$, $c = 1$. Với $R_i \leftarrow R_i + 1$, $B + 1 \le 2B$, nên $c = 2$. Với một danh sách lệnh, nhân các hằng số với nhau. Với một vòng lặp $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$ với $Q$ có độ sâu $0$ và $q$ lệnh: một lượt tăng thanh ghi lớn nhất nhiều nhất $q$, vì chỉ các lệnh tăng làm nó tăng và một lệnh sao chép không vượt quá nó. Vòng lặp thực hiện nhiều nhất $B$ lượt, nên lúc kết thúc mọi thanh ghi nhiều nhất là $B + qB$, và $c = 1 + q$.

Lúc bắt đầu, các thanh ghi chứa $x_1, \dots, x_k$ và các số không, tất cả nhiều nhất là $B = \max x + 1$. Vậy $f(x) \le c_P (\max x + 1)$. Nếu một chương trình có độ sâu $1$ tính $x \cdot y$, thì $n^2 \le c_P (n + 1)$ với mọi $n$, điều này sai với $n = c_P + 1$, khi $n^2 = c_P n + n > c_P n + c_P$.
:::

::: solution exr:prec-loop-while
1. Với các thanh ghi mới $T$ và $U$, lệnh $R_i \leftarrow R_i \mathbin{\dot -} 1$ trở thành $T \leftarrow 0;\ U \leftarrow 0;\ \mathrm{LOOP}\ R_i\ \mathrm{DO}\ T \leftarrow U;\ U \leftarrow U + 1\ \mathrm{END};\ R_i \leftarrow T$, và $\mathrm{IF}\ R_i = 0\ \mathrm{THEN}\ Q\ \mathrm{END}$ trở thành $T \leftarrow 0;\ T \leftarrow T + 1;\ \mathrm{LOOP}\ R_i\ \mathrm{DO}\ T \leftarrow 0\ \mathrm{END};\ \mathrm{LOOP}\ T\ \mathrm{DO}\ Q\ \mathrm{END}$. Vòng lặp cuối chạy $Q$ một lần nếu $R_i = 0$ và không lần nào trong trường hợp ngược lại. Mỗi phép dịch xóa các thanh ghi mới của nó trước, nên nó cũng đúng bên trong các vòng lặp. Thay mọi lệnh mới cho một chương trình LOOP cho cùng một hàm.
2. Giữ ngăn xếp của @alg:prec-ackermann trong một thanh ghi $Z$ dưới dạng một mã, với đỉnh đứng đầu. Bước trên các mã là một hàm đệ quy nguyên thủy $\operatorname{step}(z)$, theo các trường hợp $\operatorname{hd}(\operatorname{tl}(z)) = 0$ và $\operatorname{hd}(z) = 0$ với $\operatorname{cons}$, như trong @exr:prec-ackermann-graph, và $\operatorname{sg}(\operatorname{lh}(z) \mathbin{\dot -} 1)$ cũng vậy. Theo @thm:prec-loop mỗi hàm có một chương trình LOOP, chạy như một chương trình con như trong chứng minh ở đó. Chương trình đặt $Z \leftarrow \operatorname{code}(R_2, R_1)$ và $F \leftarrow \operatorname{sg}(\operatorname{lh}(Z) \mathbin{\dot -} 1)$, rồi chạy $\mathrm{WHILE}\ F \ne 0\ \mathrm{DO}\ Z \leftarrow \operatorname{step}(Z);\ F \leftarrow \operatorname{sg}(\operatorname{lh}(Z) \mathbin{\dot -} 1)\ \mathrm{END}$, và kết thúc với $R_0 \leftarrow \operatorname{hd}(Z)$. Theo @prop:prec-ackermann-computable nó dừng với $A(x_1, x_2)$. Chương trình $R_0 \leftarrow 0;\ R_0 \leftarrow R_0 + 1;\ \mathrm{WHILE}\ R_0 \ne 0\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$ không bao giờ dừng. Vậy các chương trình WHILE tính nhiều hàm hơn các chương trình LOOP, và một số lần chạy của chúng không kết thúc.
:::

::: solution exr:prec-ackermann-graph
1. Một bước chỉ thay đổi lần áp dụng trong cùng $A(a_j, b)$. Nếu $a_j = 0$ nó thay lần áp dụng đó bởi $b + 1 = A(0, b)$. Nếu $a_j > 0$ và $b = 0$, bởi $A(a_j - 1, 1) = A(a_j, 0)$. Trong trường hợp còn lại, bởi $A(a_j - 1, A(a_j, b - 1)) = A(a_j, b)$. Mỗi thay thế là một đẳng thức của @eq:prec-ackermann, nên giá trị không thay đổi. Theo phần 1 của @prop:prec-ackermann-monotone, mỗi lần áp dụng trong $j$ lần áp dụng cộng thêm ít nhất $1$, nên giá trị ít nhất là $b + j$.
2. Ngăn xếp đầu tiên $m, n$ có giá trị $A(m, n) = v$, và mọi ngăn xếp sau đó cũng vậy. Vậy $b + j \le v$: ngăn xếp có $j + 1 \le v + 1$ số, và $b \le v$. Các số $a_i$ dưới đỉnh nhiều nhất là $m$, vì một bước chỉ đẩy vào dưới đỉnh các số $m' - 1$ và $m'$, trong đó $m'$ đã có ở đó từ trước. Một ngăn xếp với $j$ số dưới đỉnh có thể được chọn theo nhiều nhất $(m + 1)^j (v + 1)$ cách, và $\sum_{j \le v} (m + 1)^j (v + 1) \le (v + 1)^2 (m + 1)^v$. Lần chạy dừng, nên không ngăn xếp nào xuất hiện hai lần: một ngăn xếp lặp lại sẽ lặp lại toàn bộ lần chạy sau nó. Vậy lần chạy cần ít hơn $K(m, v)$ bước.
3. Mã hóa ngăn xếp $a_1, \dots, a_j, b$ thành $z = \operatorname{code}(b, a_j, \dots, a_1)$. Với $b = \operatorname{hd}(z)$, $a = \operatorname{hd}(\operatorname{tl}(z))$ và $r = \operatorname{tl}(\operatorname{tl}(z))$, cho $\operatorname{step}(z)$ là $z$ nếu $\operatorname{lh}(z) < 2$, và trong trường hợp ngược lại là $\operatorname{cons}(b + 1, r)$ nếu $a = 0$, $\operatorname{cons}(1, \operatorname{cons}(a - 1, r))$ nếu $a > 0 = b$, $\operatorname{cons}(b - 1, \operatorname{cons}(a, \operatorname{cons}(a - 1, r)))$ nếu $a, b > 0$. Đây là một định nghĩa theo trường hợp, nên nó là đệ quy nguyên thủy, và $\operatorname{run}(z, t)$, bước áp dụng $t$ lần, cũng vậy, theo một phép đệ quy nguyên thủy theo $t$. Bây giờ
$$ A(m, n) = v \iff \operatorname{run}\bigl(\operatorname{code}(n, m), K(m, v)\bigr) = \operatorname{code}(v). $$
Nếu vế trái đúng, lần chạy kết thúc với $v$ trong vòng $K(m, v)$ bước theo phần 2, rồi giữ nguyên. Nếu vế phải đúng, lần chạy đã kết thúc với $v$, nên $A(m, n) = v$. Vế phải là một vị từ đệ quy nguyên thủy của $m, n, v$.
4. Một phép tìm kiếm $\mu v \le b(m, n) \, [A(m, n) = v]$ cần một cận đệ quy nguyên thủy $b(m, n) \ge A(m, n)$. Với một cận như vậy, $n \mapsto A(n, n)$ sẽ là đệ quy nguyên thủy, trái với @thm:prec-ackermann-not-pr. Vậy không hàm đệ quy nguyên thủy nào chặn $A$, và đồ thị thì dễ trong khi hàm thì không.
:::

::: solution exr:prec-ackermann1928
1. Bài báo định nghĩa $\varphi(a, b, 0) = a + b$, $\varphi(a, 0, 1) = 0$, $\varphi(a, 0, 2) = 1$, $\varphi(a, 0, n) = a$ với $n \ge 3$, và $\varphi(a, b + 1, n + 1) = \varphi(a, \varphi(a, b, n + 1), n)$. Mức $1$ cộng $a$ vào giá trị trước, bắt đầu từ $0$, nên $\varphi(a, b, 1) = a \cdot b$. Mức $2$ nhân với $a$, bắt đầu từ $1$, nên $\varphi(a, b, 2) = a^b$. Mức $3$ nâng $a$ lên lũy thừa giá trị trước, bắt đầu từ $a$, nên $\varphi(a, b, 3)$ là một tháp gồm $b + 1$ bản sao của $a$.
2. Một cách sơ lược, Ackermann chứng tỏ rằng mọi hàm được xây dựng bằng các phép đệ quy của chương này bị chặn bởi một mức cố định của $\varphi$, bằng quy nạp theo định nghĩa của nó. Bản thân hàm $\varphi$ thì không, vì mức của nó là một đối số. Đây là kế hoạch của @thm:prec-ackermann-dominates, với các mức của $\varphi$ thay cho các hàng của $A$.
:::

::: solution exr:prec-peter1935
1. Péter viết các hàng dưới dạng các hàm $\varphi_m$ và bắt đầu từ $\varphi_0(n) = 2n + 1$, với $\varphi_{m + 1}(0) = \varphi_m(1)$ và $\varphi_{m + 1}(n + 1) = \varphi_m(\varphi_{m + 1}(n))$ [@peter1935, p. 56]. Robinson giữ hai đẳng thức cuối, viết các hàng thành một hàm hai đối số, và thay hàng đầu tiên bởi $A(0, n) = n + 1$ [@robinson1948]. Với những lựa chọn này, mỗi hàng là phép lặp của hàng trước nó, bắt đầu tại $1$, như trong @eq:prec-ackermann-iterate. Các hàng $1$ và $2$ thành $n + 2$ và $2n + 3$, và các chứng minh của @sec:prec-ackermann chỉ cần ba đẳng thức.
2. Một lập luận đường chéo cần một danh sách các hàm đệ quy nguyên thủy và một cách tính giá trị của hàm thứ $e$ tại $x$. @thm:prec-diagonal lấy danh sách từ các mã của các hạng thức và tính giá trị bằng một chương trình với một ngăn xếp. Péter viết trước các định nghĩa về tính tính được năm 1936, nên bà không thể viện dẫn một chương trình. Bà phải chứng tỏ rằng hàm đường chéo của bà được cho bởi các đẳng thức của một phép đệ quy, thuộc một loại tổng quát hơn đệ quy nguyên thủy. Ý tưởng, thay đổi giá trị thứ $e$ của hàm thứ $e$, là như nhau.
:::

::: solution exr:prec-compute
1. Phép kiểm thử `TestAckermann` đối chiếu `AckStack` với `Ack`, với các hàng của @eq:prec-ackermann-iterate và với `AckSteps` với $m \le 3$ và $n \le 6$, và `TestStackTrace` in ra các bước và các chiều cao với $n \le 5$. Với $m \ge 1$ chiều cao là $A(m, n)$; với $m = 0$ ngăn xếp không bao giờ lớn hơn hai số đầu tiên của nó, nên chiều cao là $2$.
2. Khi không có `-short`, `TestAckermann` chạy `AckStack(4, 1, nil)`: $2\,862\,984\,010$ bước cho $65\,533$, với ngăn xếp cao nhất gồm $65\,533$ số. Phép kiểm thử mất khoảng một phút trên một máy chủ bận. Một bước đẩy vào nhiều nhất một số lớn hơn các số mà nó lấy ra, cụ thể là $n' + 1$, nên số lớn nhất trên ngăn xếp tăng nhiều nhất $1$ mỗi bước. Nó bắt đầu tại $4$ và kết thúc tại $A(4, 2) = 2^{65\,536} - 3$, nên lần chạy cần ít nhất $2^{65\,536} - 7$ bước, nhiều hơn rất nhiều so với số bước mà bất kỳ máy tính nào có thể thực hiện.
3. Phép kiểm thử `TestCalls` kiểm tra $58$ lời gọi cho $\operatorname{mult}(3, 4) = 12$, số đếm $2 + y(3x + 5)$ với $x$ và $y$ nhỏ, và $178$ lời gọi cho $4! = 24$.
:::

::: solution exr:prec-lean
`exists_lt_ack_of_nat_primrec` nói: nếu `Nat.Primrec f` với `f : ℕ → ℕ`, thì `∃ m, ∀ n, f n < ack m n`. Đây là @thm:prec-ackermann-dominates với $k = 1$. `Nat.Primrec` của Mathlib làm việc với các hàm một đối số và mã hóa nhiều đối số bằng một phép ghép cặp, đó là lý do một đối số là đủ. `ack_three` nói `ack 3 n = 2 ^ (n + 3) - 3`, và `norm_num` viết lại bằng nó và hoàn thành phần số học. (`ack_three` là một bổ đề `simp`, nên chỉ riêng `simp` cũng đóng được mục tiêu.)

```lean
import Mathlib

example : ack 3 2 = 29 := by
  norm_num [ack_three]

#check @exists_lt_ack_of_nat_primrec
#check @not_primrec₂_ack
```
:::
