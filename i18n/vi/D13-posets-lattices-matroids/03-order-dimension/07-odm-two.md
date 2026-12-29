---
title: "Các tập sắp thứ tự có số chiều hai"
source: content/D13-posets-lattices-matroids/03-order-dimension/07-odm-two.md
source_hash: "9785e2ab"
translator: agent
reviewed_by: ""
---

Các tập sắp thứ tự có số chiều nhiều nhất là $2$ có hai cách mô tả không dùng mở rộng tuyến tính. Cách thứ nhất dùng một thứ tự thứ hai trên cùng một tập. Cách thứ hai dùng các điểm trong mặt phẳng, như các tập sắp thứ tự các điểm của @sec:dlw-sequences.

Cho $P$ là một tập sắp thứ tự hữu hạn. Một *thứ tự liên hợp* của $P$ là một thứ tự bộ phận $Q$ trên cùng một tập, trong đó hai phần tử khác nhau so sánh được khi và chỉ khi chúng không so sánh được trong $P$. Chẳng hạn, một xích là một thứ tự liên hợp của một phản xích, và một phản xích là một thứ tự liên hợp của một xích.

::: theorem thm:odm-two (Số chiều hai và thứ tự liên hợp) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Một tập sắp thứ tự hữu hạn $P$ có $\dim P \le 2$ khi và chỉ khi $P$ có một thứ tự liên hợp.
:::

Kế hoạch chứng minh như sau. Từ một bộ hiện thực $L_1, L_2$, ta được một thứ tự liên hợp: đó là các cặp mà hai danh sách đặt theo hai thứ tự khác nhau, sắp thứ tự theo $L_1$. Từ một thứ tự liên hợp $Q$, ta được hai mở rộng tuyến tính: một từ $P$ cùng với $Q$, và một từ $P$ cùng với thứ tự ngược của $Q$.

::: proof
*Một bộ hiện thực cho một thứ tự liên hợp.* Nếu $P$ rỗng hoặc là một xích, thì phản xích trên cùng tập đó là một thứ tự liên hợp. Trong trường hợp ngược lại, cho $L_1, L_2$ là một bộ hiện thực của $P$. Định nghĩa $x <_Q y$ khi $x <_{L_1} y$ và $y <_{L_2} x$. Quan hệ này không phản xạ, và nó có tính bắc cầu, vì mỗi điều kiện trong hai điều kiện của nó có tính bắc cầu. Vậy nó là một thứ tự ngặt. Cho $x \ne y$. Theo định nghĩa của bộ hiện thực, $x$ và $y$ so sánh được trong $P$ khi và chỉ khi $L_1$ và $L_2$ đặt chúng theo cùng một thứ tự. Điều này xảy ra khi và chỉ khi chúng không so sánh được trong $Q$. Vậy $Q$ là một thứ tự liên hợp.

*Một thứ tự liên hợp cho một bộ hiện thực.* Cho $Q$ là một thứ tự liên hợp của $P$. Định nghĩa $x <_1 y$ khi $x < y$ trong $P$ hoặc $x <_Q y$. Ta chỉ ra rằng $<_1$ là một thứ tự tuyến tính ngặt.

- Quan hệ này không phản xạ, và hai phần tử khác nhau bất kỳ đều có quan hệ với nhau, vì chúng so sánh được trong $P$ hoặc trong $Q$.
- Quan hệ này bất đối xứng. Nếu $x <_1 y$ và $y <_1 x$, thì hoặc cả hai quan hệ đến từ $P$, hoặc cả hai đến từ $Q$, hoặc $x$ và $y$ so sánh được trong cả $P$ lẫn $Q$. Không trường hợp nào có thể xảy ra.
- Quan hệ này có tính bắc cầu. Cho $x <_1 y <_1 z$. Nếu cả hai quan hệ đến từ $P$, hoặc cả hai đến từ $Q$, thì $x <_1 z$. Giả sử $x < y$ trong $P$ và $y <_Q z$. Khi đó $x \ne z$, vì $x$ và $y$ không thể so sánh được trong cả hai thứ tự. Nếu $z < x$ trong $P$, thì $z < y$ trong $P$, điều này không thể xảy ra, vì $y$ và $z$ so sánh được trong $Q$. Nếu $z <_Q x$, thì $y <_Q x$, điều này không thể xảy ra, vì $x$ và $y$ so sánh được trong $P$. Vậy $x$ và $z$ có quan hệ trong $P$ hoặc trong $Q$, với $x$ đứng trước, và $x <_1 z$. Trường hợp $x <_Q y$ và $y < z$ trong $P$ cũng như vậy, với vai trò của $P$ và $Q$ đổi chỗ cho nhau.

Vậy $<_1$ cho một mở rộng tuyến tính $L_1$ của $P$. Thứ tự ngược $Q^{*}$, trong đó $x <_{Q^*} y$ khi $y <_Q x$, cũng là một thứ tự liên hợp của $P$. Vậy cùng lập luận đó cho một mở rộng tuyến tính $L_2$ từ $P$ và $Q^{*}$. Nếu $x$ đứng trước $y$ trong cả hai danh sách và $x \parallel y$ trong $P$, thì $x <_Q y$ và $y <_Q x$, điều này không thể xảy ra. Vậy các cặp đứng theo cùng một thứ tự trong cả hai danh sách là các quan hệ của $P$, và $L_1, L_2$ là một bộ hiện thực.
:::

Theo ngôn ngữ đồ thị, $Q$ là một thứ tự liên hợp của $P$ khi và chỉ khi đồ thị so sánh $G(Q)$ (@def:dlw-comparability-graph) là đồ thị bù của $G(P)$. Vậy $\dim P \le 2$ khi và chỉ khi đồ thị bù của $G(P)$ là một đồ thị so sánh. Trotter và Moore [@trottermoore1977] nêu định lý này như một kết quả đã biết của Dushnik và Miller [@dushnikmiller1941].

Bây giờ đến các điểm. Cho $L_1, L_2$ là một bộ hiện thực của $P$, trong đó $P$ có $n$ phần tử. Đặt mỗi phần tử $x$ tại điểm $(r_1(x), r_2(x))$, trong đó $r_i(x)$ là vị trí của $x$ trong $L_i$. Khi đó $x < y$ trong $P$ khi và chỉ khi điểm của $y$ nằm bên phải và phía trên điểm của $x$. Gọi $\pi(i)$ là vị trí trong $L_2$ của phần tử ở vị trí $i$ của $L_1$. Khi đó $P$ đẳng cấu với tập sắp thứ tự các điểm của dãy $\pi(1), \dots, \pi(n)$. Ngược lại, tập sắp thứ tự các điểm của một dãy $a_1, \dots, a_n$ gồm các số khác nhau có bộ hiện thực gồm danh sách $1, 2, \dots, n$ và danh sách các chỉ số theo thứ tự tăng dần của $a_i$. Vậy các tập sắp thứ tự có số chiều nhiều nhất là $2$ chính là các tập sắp thứ tự các điểm của các hoán vị.

::: example ex:odm-permutation (Các ước của $12$ dưới dạng điểm)
Các ước của $12$ có bộ hiện thực
$$ L_1 = 1 \, 3 \, 2 \, 6 \, 4 \, 12, \qquad L_2 = 1 \, 2 \, 4 \, 3 \, 6 \, 12 $$
từ @ex:odm-twelve. Các điểm là $1 \mapsto (1, 1)$, $3 \mapsto (2, 4)$, $2 \mapsto (3, 2)$, $6 \mapsto (4, 5)$, $4 \mapsto (5, 3)$ và $12 \mapsto (6, 6)$, nên $\pi = 1, 4, 2, 5, 3, 6$. Các cặp không so sánh được là $\{2, 3\}$, $\{3, 4\}$ và $\{4, 6\}$. Thứ tự liên hợp từ chứng minh có $3 <_Q 2$, $3 <_Q 4$ và $6 <_Q 4$, vì $L_1$ đặt $3$ trước $2$ và trước $4$, đặt $6$ trước $4$, và $L_2$ đảo các cặp này. @fig:odm-permutation cho thấy các điểm.
:::

::: figure fig:odm-permutation {fig=d13-odm-permutation width=0.5}
Các ước của $12$ tại các điểm $(r_1(x), r_2(x))$ ứng với bộ hiện thực của @ex:odm-permutation. Các đoạn thẳng là các quan hệ phủ. Mỗi đoạn thẳng đi lên và sang phải, và hai ước so sánh được khi và chỉ khi một điểm nằm phía trên và bên phải điểm kia.
:::

::: check chk:odm-two

1. Nêu một thứ tự liên hợp của phản xích $\{a, b, c\}$.
2. Cho $P = 2 + 1$ với bộ hiện thực $L_1 = a \, b \, c$ và $L_2 = c \, a \, b$. Tìm dãy $\pi$.
3. Vì sao ví dụ chuẩn $S_3$ không có thứ tự liên hợp nào?
:::
