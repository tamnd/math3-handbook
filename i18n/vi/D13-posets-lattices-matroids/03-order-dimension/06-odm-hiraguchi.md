---
title: "Định lý Hiraguchi"
source: content/D13-posets-lattices-matroids/03-order-dimension/06-odm-hiraguchi.md
source_hash: "212b49ce"
translator: agent
reviewed_by: ""
---

Cận theo độ rộng là yếu khi tập sắp thứ tự có một phản xích lớn. Khi đó chỉ có ít phần tử nằm ngoài phản xích, và mục này chỉ ra rằng số các phần tử đó chặn số chiều. Kết hợp với cận theo độ rộng, ta được **định lý Hiraguchi**: một tập sắp thứ tự có $n \ge 4$ phần tử có số chiều nhiều nhất là $\lfloor n/2 \rfloor$. Ví dụ chuẩn $S_k$, có $2k$ phần tử và số chiều $k$, cho thấy cận này là chính xác.

Với một phần tử $x$ của $P$, ta viết $P - x$ cho tập $P \setminus \{x\}$ với thứ tự của $P$. Theo @sec:odm-realizers, $\dim (P - x) \le \dim P$ khi $P - x$ khác rỗng. Bổ đề tiếp theo chặn sự thay đổi theo chiều ngược lại.

::: lemma lem:odm-remove (Bỏ đi một phần tử) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có ít nhất hai phần tử, và cho $x \in P$. Khi đó $\dim P \le 1 + \dim (P - x)$.
:::

::: proof
Đặt $t = \dim (P - x)$, khi đó $t \ge 1$, và cho $L_1, \dots, L_t$ là một bộ hiện thực của $P - x$. Gọi $D$ là tập các phần tử nằm ngặt dưới $x$, và $U$ là tập các phần tử nằm ngặt trên $x$. Ta dựng $t + 1$ mở rộng tuyến tính của $P$.

- $M_1$ liệt kê các phần tử của $P - x$ không thuộc $U$, theo thứ tự của $L_1$, rồi đến $x$, rồi đến các phần tử của $U$, theo thứ tự của $L_1$.
- $M_2$ liệt kê các phần tử của $D$, theo thứ tự của $L_1$, rồi đến $x$, rồi đến các phần tử khác của $P - x$, theo thứ tự của $L_1$.
- Với $i = 2, \dots, t$, danh sách $L_i'$ là $L_i$ với $x$ được đặt ngay sau phần tử cuối cùng của $D$, hoặc ở đầu danh sách khi $D$ rỗng.

*Đây là các mở rộng tuyến tính.* Nếu $p < q$ trong $P - x$ và $p \in U$, thì $q \in U$. Vậy $M_1$ không bao giờ đặt $q$ trước $p$, và nó đặt các phần tử của $D$ trước $x$ và các phần tử của $U$ sau $x$. Lập luận tương tự, với $D$ thay cho $U$, đúng cho $M_2$. Trong $L_i'$, mỗi phần tử của $D$ đứng trước $x$. Mỗi $u \in U$ nằm trên mọi phần tử của $D$, nên $L_i$ đặt $u$ sau phần tử cuối cùng của $D$, và $u$ đứng sau $x$ trong $L_i'$.

*Chúng lập thành một bộ hiện thực.* Cho $p \parallel q$ trong $P - x$. Nếu có một $L_i$ với $i \ge 2$ đảo $(p, q)$, thì $L_i'$ cũng đảo cặp đó. Trong trường hợp ngược lại, $L_1$ đặt $q$ trước $p$. Danh sách $M_1$ giữ thứ tự này, trừ khi $p \notin U$ và $q \in U$. Danh sách $M_2$ giữ thứ tự này, trừ khi $p \in D$ và $q \notin D$. Nếu cả hai ngoại lệ cùng xảy ra, thì $p < x < q$, trái với $p \parallel q$. Vậy $M_1$ hoặc $M_2$ đảo $(p, q)$. Cuối cùng, cho $z \parallel x$. Khi đó $z \notin U$, nên $M_1$ đặt $z$ trước $x$. Và $z \notin D$, nên $M_2$ đặt $x$ trước $z$.
:::

Bổ đề chính của mục này chặn số chiều bằng số phần tử nằm ngoài một phản xích.

::: lemma lem:odm-antichain (Cận theo phản xích) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $A$ là một phản xích của một tập sắp thứ tự hữu hạn $P$. Khi đó $\dim P \le \max(2, \lvert P \setminus A \rvert)$.
:::

Kế hoạch chứng minh có ba bước.

1. Khi có ít nhất ba phần tử nằm ngoài $A$, bỏ đi một trong số đó và dùng @lem:odm-remove cùng phép quy nạp.
2. Khi có nhiều nhất hai phần tử nằm ngoài $A$, viết $A$ theo một thứ tự và theo thứ tự đảo ngược, rồi chèn hai phần tử đó vào cả hai danh sách.
3. Chọn thứ tự của $A$ và các vị trí chèn bằng cách xét các trường hợp, tùy theo quan hệ giữa hai phần tử với nhau và với $A$.

::: proof
Ta quy nạp theo $m = \lvert P \setminus A \rvert$.

*Bước 1: $m \ge 3$.* Cho $x \in P \setminus A$. Khi đó $A$ là một phản xích của $P - x$, và có $m - 1 \ge 2$ phần tử nằm ngoài nó. Theo giả thiết quy nạp, $\dim (P - x) \le m - 1$. Vì $P$ có ít nhất hai phần tử, @lem:odm-remove cho $\dim P \le m$.

*Bước 2: $m \le 2$.* Ta phải chỉ ra rằng $\dim P \le 2$. Nếu $P$ có nhiều nhất một phần tử, thì điều này đúng. Trong trường hợp ngược lại, bỏ các phần tử ra khỏi $A$ cho đến khi có đúng hai phần tử nằm ngoài $A$; một tập con của một phản xích là một phản xích. Vậy cho $P \setminus A = \{x, y\}$ với $x \ne y$, và đặt $k = \lvert A \rvert \ge 0$. Với $z \in \{x, y\}$, gọi $D_z$ là tập các phần tử của $A$ nằm ngặt dưới $z$, và $U_z$ là tập các phần tử của $A$ nằm ngặt trên $z$. Nhiều nhất một trong hai tập $D_z$ và $U_z$ khác rỗng: nếu $a < z < a'$ với $a, a' \in A$, thì $a < a'$.

Liệt kê $A$ theo một thứ tự $a_1, \dots, a_k$ mà ta sẽ chọn sau. Với $z \in \{x, y\}$, chọn các số $g_z \in \{0, \dots, k\}$ và $h_z \in \{1, \dots, k + 1\}$. Cho $L_1$ là danh sách $a_1, \dots, a_k$ với $z$ được đặt ngay sau $a_{g_z}$, hoặc ở đầu danh sách khi $g_z = 0$. Cho $L_2$ là danh sách đảo ngược $a_k, \dots, a_1$ với $z$ được đặt ngay sau $a_{h_z}$, hoặc ở đầu danh sách khi $h_z = k + 1$. Khi $x$ và $y$ có cùng một chỗ trong một danh sách, ta chọn thứ tự của chúng ở chỗ đó. Khi đó $a_i$ đứng trước $z$ trong $L_1$ khi và chỉ khi $i \le g_z$, và đứng trước $z$ trong $L_2$ khi và chỉ khi $i \ge h_z$. Vậy:

- $a_i$ đứng trước $z$ trong cả hai danh sách khi và chỉ khi $h_z \le i \le g_z$;
- $a_i$ đứng sau $z$ trong cả hai danh sách khi và chỉ khi $g_z < i < h_z$;
- với mỗi $i$ còn lại, hai danh sách đặt $a_i$ và $z$ theo hai thứ tự khác nhau.

Hai danh sách lập thành một bộ hiện thực của $P$ nếu mỗi cặp so sánh được đứng theo thứ tự của nó trong cả hai danh sách, và mỗi cặp không so sánh được đứng theo hai thứ tự khác nhau. Khi đó mỗi danh sách là một mở rộng tuyến tính, và các cặp đứng theo cùng một thứ tự trong cả hai danh sách chính là các quan hệ của $P$. Hai phần tử của $A$ luôn đứng theo hai thứ tự khác nhau. Với các cặp chứa $z \in \{x, y\}$, ba quy tắc ở trên cho biết điều ta cần. Nếu $D_z = \{a_p, \dots, a_q\}$ khác rỗng, lấy $g_z = q$ và $h_z = p$. Nếu $U_z = \{a_p, \dots, a_q\}$ khác rỗng, lấy $g_z = p - 1$ và $h_z = q + 1$. Nếu cả hai tập đều rỗng, lấy $g_z$ tùy ý và $h_z = g_z + 1$. Trong mỗi trường hợp, $D_z$ và $U_z$ phải là những khối gồm các vị trí liên tiếp. Với cặp $x, y$, quy tắc như sau. Nếu $x < y$, ta cần $g_x \le g_y$ và $h_x \ge h_y$, và ta đặt $x$ trước ở một chỗ chung. Nếu $x \parallel y$, chỉ cần $g_x \le g_y$ và $h_x \le h_y$: ta đặt $x$ trước ở một chỗ chung của $L_1$, và đặt $y$ trước ở một chỗ chung của $L_2$.

*Bước 3: các trường hợp.* Nếu $y < x$, ta đổi tên hai phần tử, nên có thể giả sử $x < y$ hoặc $x \parallel y$. Gọi $R$ là tập các phần tử còn lại của $A$, theo một thứ tự bất kỳ, và đặt $r = \lvert R \rvert$. Bảng sau cho thứ tự của $A$ và các số trong mỗi trường hợp.

| Trường hợp | Thứ tự của $A$ | $g_x$, $h_x$ | $g_y$, $h_y$ |
| --- | --- | --- | --- |
| 1a: $x < y$, $D_x \ne \varnothing$ | $D_x$, $D_y \setminus D_x$, $R$ | $\lvert D_x \rvert$, $1$ | $\lvert D_y \rvert$, $1$ |
| 1b: $x < y$, $U_y \ne \varnothing$ | $R$, $U_x \setminus U_y$, $U_y$ | $k - \lvert U_x \rvert$, $k + 1$ | $k - \lvert U_y \rvert$, $k + 1$ |
| 1c: $x < y$, còn lại | $R$, $U_x \setminus D_y$, $U_x \cap D_y$, $D_y \setminus U_x$ | $r$, $r + \lvert U_x \rvert + 1$ | $k$, $r + \lvert U_x \setminus D_y \rvert + 1$ |
| 2a: $x \parallel y$, $U_x = U_y = \varnothing$ | $D_x \setminus D_y$, $D_x \cap D_y$, $D_y \setminus D_x$, $R$ | $\lvert D_x \rvert$, $1$ | $\lvert D_x \cup D_y \rvert$, $\lvert D_x \setminus D_y \rvert + 1$ |
| 2b: $x \parallel y$, $D_x = D_y = \varnothing$ | $R$, $U_x \setminus U_y$, $U_x \cap U_y$, $U_y \setminus U_x$ | $r$, $r + \lvert U_x \rvert + 1$ | $r + \lvert U_x \setminus U_y \rvert$, $k + 1$ |
| 2c: $x \parallel y$, còn lại | $D_x$, $R$, $U_y$ | $\lvert D_x \rvert$, $1$ | $k - \lvert U_y \rvert$, $k + 1$ |

Các trường hợp này bao quát mọi khả năng. Nếu $x < y$, thì $D_x \subseteq D_y$ và $U_y \subseteq U_x$, và $D_x$ và $U_y$ không đồng thời khác rỗng, vì nếu $a < x < y < a'$ thì $a < a'$. Trong trường hợp 1a, $U_x$ rỗng, do đó $U_y$ cũng rỗng. Trong trường hợp 1b, $D_y$ rỗng, do đó $D_x$ cũng rỗng. Trong trường hợp 1c, $D_x = U_y = \varnothing$. Nếu $x \parallel y$ và cả 2a lẫn 2b đều không xảy ra, thì có một tập $U_z$ và một tập $D_{z'}$ khác rỗng, với $z \ne z'$. Ta đặt tên các phần tử sao cho $D_x \ne \varnothing$ và $U_y \ne \varnothing$. Khi đó $U_x = D_y = \varnothing$, và $D_x \cap U_y = \varnothing$, vì nếu $y < a < x$ thì $y < x$.

Trong mỗi hàng, $D_z$ hoặc $U_z$ là một khối gồm các vị trí liên tiếp, và các số tuân theo quy tắc của Bước 2. Chẳng hạn, trong trường hợp 1c, tập $U_x$ chiếm các vị trí $r + 1, \dots, r + \lvert U_x \rvert$, và $D_y$ chiếm các vị trí từ $r + \lvert U_x \setminus D_y \rvert + 1$ đến $k$. Khi $U_x$ rỗng, các số $g_x = r$ và $h_x = r + 1$ đúng theo quy tắc cho một phần tử không có quan hệ nào với $A$; cách kiểm tra tương tự đúng cho các tập rỗng khác. Các điều kiện cho cặp $x, y$ cũng đúng. Trong trường hợp 1c, $r \le k$ và $\lvert U_x \setminus D_y \rvert \le \lvert U_x \rvert$. Trong trường hợp 2c, $\lvert D_x \rvert \le k - \lvert U_y \rvert$, vì $D_x$ và $U_y$ rời nhau. Các hàng khác tương tự. Vậy trong mỗi trường hợp, hai danh sách lập thành một bộ hiện thực, và $\dim P \le 2$.
:::

::: example ex:odm-two-outside (Hai phần tử nằm ngoài một phản xích)
Cho $A = \{a_1, a_2, a_3\}$, và thêm $x$ và $y$ với các quan hệ duy nhất là $a_1 < x$ và $y < a_3$. Khi đó $x \parallel y$, $D_x = \{a_1\}$ và $U_y = \{a_3\}$, nên ta ở trường hợp 2c với $R = \{a_2\}$. Thứ tự của $A$ là $a_1, a_2, a_3$, với $g_x = 1$, $h_x = 1$, $g_y = 2$ và $h_y = 4$. Vậy
$$ L_1 = a_1 \, x \, a_2 \, y \, a_3, \qquad L_2 = y \, a_3 \, a_2 \, a_1 \, x . $$
Cả hai danh sách đều đặt $a_1$ trước $x$ và $y$ trước $a_3$, và chúng đặt mỗi cặp khác theo hai thứ tự khác nhau. Vậy $L_1, L_2$ là một bộ hiện thực.
:::

Chương trình của chương này dựng hai danh sách đó cho mỗi phản xích $A$ mà $\lvert P \setminus A \rvert = 2$, trong mỗi tập sắp thứ tự có nhiều nhất $6$ phần tử, và kiểm tra rằng chúng lập thành một bộ hiện thực.

::: theorem thm:odm-hiraguchi (Định lý Hiraguchi) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n \ge 4$ phần tử. Khi đó $\dim P \le \lfloor n/2 \rfloor$.
:::

Sau đây là kế hoạch của toàn bộ chứng minh, dùng hai bổ đề ở trên.

1. Bỏ đi một phần tử làm số chiều giảm nhiều nhất $1$ (@lem:odm-remove).
2. Hai danh sách là đủ khi có nhiều nhất hai phần tử nằm ngoài một phản xích $A$. Kết hợp với bước 1, điều này cho $\dim P \le \max(2, \lvert P \setminus A \rvert)$ (@lem:odm-antichain).
3. Nếu độ rộng nhiều nhất là $n/2$, thì @prop:odm-width cho cận cần tìm.
4. Trong trường hợp ngược lại, một phản xích lớn nhất để lại ít hơn $n/2$ phần tử nằm ngoài nó, và bước 2 cho cận cần tìm.

::: proof
Đặt $w = w(P)$. Nếu $w \le n/2$, thì $\dim P \le w \le \lfloor n/2 \rfloor$ theo @prop:odm-width, vì $w$ là một số nguyên. Trong trường hợp ngược lại, cho $A$ là một phản xích có $w > n/2$ phần tử. Khi đó $\lvert P \setminus A \rvert = n - w < n/2$, nên $n - w \le \lfloor n/2 \rfloor$. Vì $n \ge 4$, ta cũng có $2 \le \lfloor n/2 \rfloor$. Theo @lem:odm-antichain, $\dim P \le \max(2, n - w) \le \lfloor n/2 \rfloor$.
:::

Điều kiện $n \ge 4$ là cần thiết. Một phản xích có hai hoặc ba phần tử có số chiều $2 > \lfloor n/2 \rfloor$, và một tập sắp thứ tự có một phần tử có số chiều $1$. Với $n = 2k$, ví dụ chuẩn $S_k$ đạt cận này. Với $n = 2k + 1$ và $k \ge 2$, tập sắp thứ tự gồm $S_k$ và thêm một phần tử đứng riêng đạt cận này, vì nó chứa $S_k$. Vậy mọi tập sắp thứ tự có $4$ hoặc $5$ phần tử có số chiều nhiều nhất là $2$, và $S_3$ là một tập sắp thứ tự có $6$ phần tử và số chiều $3$.

::: check chk:odm-hiraguchi

1. Áp dụng @lem:odm-antichain cho $S_3$ với $A = \{a_1, a_2, a_3\}$. Cận này có chính xác không?
2. Cho $P$ là xích $x < y$ và $A = \varnothing$. Trường hợp nào của bảng được áp dụng, và chứng minh cho hai danh sách nào?
3. Vì sao Bước 1 của chứng minh cần ít nhất ba phần tử nằm ngoài $A$, mà không phải hai?
:::
