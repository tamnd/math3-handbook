---
title: "Giá trị nhỏ nhất"
source: content/C7-combinatorial-optimization/09-submodular-functions/05-subm-minimization.md
source_hash: "5534834d"
translator: agent
reviewed_by: ""
---

Trong xưởng, tập $\{1, 2\}$ có giá trị $-3$. Làm sao người chủ thuyết phục được một người cùng góp vốn rằng không có tập nào tốt hơn, mà không cần cả bảng? Hãy xét vectơ
$$ x = (-2, -1, 1) = \tfrac13 (2, -5, 1) + \tfrac23 (-4, 1, 1) . $$
Nó là một trung bình của hai góc của $B(f)$, nên $x \in B(f)$. Với mỗi tập $S$, ta có $f(S) \ge x(S)$. Và $x(S)$ ít nhất bằng tổng của mọi tọa độ âm, tức là $-2 - 1 = -3$. Điều này chứng minh rằng không có giá trị nào dưới $-3$. Người cùng góp vốn kiểm tra hai vectơ tham lam, mỗi vectơ bằng ba câu hỏi, rồi một trung bình và một tổng.

Với một vectơ $x \in \mathbb{R}^E$ và một tập $S$, gọi $x^-(S) = \sum_{e \in S} \min(x_e, 0)$ là tổng các tọa độ âm trong $S$. Cho $f$ dưới môđun với $f(\emptyset) = 0$. Với mỗi $x \in B(f)$ và mỗi $S \subseteq E$,
$$ x^-(E) \le x^-(S) \le x(S) \le f(S) . $$ {#eq:subm-easy-half}
Vậy mỗi điểm của đa diện cơ sở cho một cận dưới cho mọi giá trị của $f$. Bài toán tìm một tập có giá trị nhỏ nhất là bài toán **cực tiểu hóa hàm dưới môđun** (submodular function minimization). Định lý tiếp theo nói rằng cận dưới tốt nhất là chính xác.

::: theorem thm:subm-min-max (Giá trị nhỏ nhất và đa diện cơ sở) {lean="none: Mathlib không có đa diện cơ sở; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm dưới môđun trên các tập con của một tập hữu hạn $E$ với $f(\emptyset) = 0$. Khi đó
$$ \min \{f(S) : S \subseteq E\} = \max \{x^-(E) : x \in B(f)\} . $$ {#eq:subm-min-max}
Nếu mọi giá trị của $f$ đều nguyên, thì giá trị lớn nhất đạt được tại một điểm nguyên $x$.
:::

Chứng minh xét các tập mà ở đó $x$ không còn chừa chỗ nào. Với $x \in P(f)$, ta gọi $S$ là *chặt* nếu $x(S) = f(S)$.

::: lemma lem:subm-tight (Các tập chặt) {lean="none: phục vụ các chứng minh của chương này"}
Cho $f$ dưới môđun với $f(\emptyset) = 0$, và cho $x \in B(f)$.

1. Nếu $S$ và $T$ chặt, thì $S \cup T$ và $S \cap T$ cũng chặt.
2. Cho $A \subseteq E$. Nếu với mỗi $e \in A$ và mỗi $a \in E \setminus A$ có một tập chặt chứa $e$ và không chứa $a$, thì $A$ chặt.
3. Cho $e \neq a$, và giả sử không có tập chặt nào chứa $e$ mà không chứa $a$. Khi đó vectơ $x + \delta (\chi^{\{e\}} - \chi^{\{a\}})$ nằm trong $B(f)$ với mỗi $\delta > 0$ đủ nhỏ. Nếu $f$ và $x$ nguyên, thì $\delta = 1$ là đủ nhỏ.
:::

::: proof
*Phần 1.* Ta có $x(S) + x(T) = f(S) + f(T) \ge f(S \cup T) + f(S \cap T) \ge x(S \cup T) + x(S \cap T)$. Tổng đầu và tổng cuối bằng nhau, nên mọi chỗ đều là dấu bằng.

*Phần 2.* Các tập $\emptyset$ và $E$ là chặt. Cố định $e \in A$. Lấy giao của các tập chặt đã cho với mọi $a \in E \setminus A$, hoặc lấy $E$ nếu không có $a$ nào như vậy. Theo phần 1, ta được một tập chặt $T_e$ với $e \in T_e \subseteq A$. Hợp của các $T_e$ trên mọi $e \in A$ là $A$, và hợp này chặt.

*Phần 3.* Vectơ mới có cùng tổng trên $E$. Tổng của nó trên $S$ lớn hơn $x(S)$ chỉ khi $e \in S$ và $a \notin S$, và khi đó tổng này lớn hơn một lượng $\delta$. Với mỗi tập như vậy, $f(S) - x(S) > 0$. Vậy $\delta$ có thể là số nhỏ nhất trong các hiệu này. Trong trường hợp nguyên, mỗi hiệu ít nhất bằng 1.
:::

::: proof {of="thm:subm-min-max"}
Theo @eq:subm-easy-half, giá trị lớn nhất không vượt quá giá trị nhỏ nhất. Để chứng minh nửa còn lại, chọn $x \in B(f)$ có $x^-(E)$ lớn nhất. Nó tồn tại, vì $x^-(E)$ liên tục theo $x$, và $B(f)$ đóng, bị chặn và khác rỗng. Nếu $f$ nguyên, thì thay vào đó hãy chọn $x$ trong các điểm nguyên của $B(f)$. Có hữu hạn điểm như vậy, và có ít nhất một điểm theo @thm:subm-greedy.

Giả sử $x_e < 0$ và $x_a > 0$. Nếu không có tập chặt nào chứa $e$ mà không chứa $a$, thì theo phần 3 của @lem:subm-tight, ta có thể chuyển một lượng $\delta$ từ $a$ sang $e$, với $\delta \le -x_e$ và $\delta \le x_a$. Trong trường hợp nguyên, có thể lấy $\delta = 1$. Việc này sẽ làm $x^-(E)$ tăng thêm $\delta$. Nhưng $x$ là lựa chọn tốt nhất, nên có một tập chặt chứa $e$ và không chứa $a$.

Cố định $e$ với $x_e < 0$. Giao của các tập chặt này với mọi $a$ có $x_a > 0$ (hoặc $E$, nếu không có tọa độ nào dương) là một tập chặt $T_e$ chứa $e$ và không chứa tọa độ dương nào. Gọi $S$ là hợp của các $T_e$, với $S = \emptyset$ nếu không có tọa độ nào âm. Khi đó $S$ chặt, chứa mọi tọa độ âm và không chứa tọa độ dương nào. Vậy $f(S) = x(S) = x^-(E)$, và giá trị nhỏ nhất không vượt quá giá trị lớn nhất.
:::

::: example ex:subm-certificate (Đọc một chứng chỉ)
Lấy đường đi của Mục 9.4, và cộng thêm hàm môđun với các tọa độ $1, -3, 1$. Các giá trị cho $\emptyset$, 1, 2, 3 là $0, 2, -1, 2$, và cho 12, 13, 23, 123 là $-1, 4, -1, -1$. Vectơ $x = (0, -1, 0)$ có tổng $-1 = f(E)$, và bạn có thể kiểm tra rằng $x(S) \le f(S)$ với cả tám tập. Vậy $x \in B(f)$, và $x^-(E) = -1$ là giá trị nhỏ nhất.

Khi nào có dấu bằng trong @eq:subm-easy-half? Một tập $S$ có giá trị nhỏ nhất khi và chỉ khi nó chứa mọi tọa độ âm của $x$, không chứa tọa độ dương nào, và chặt. Ở đây đó là bốn tập $\{2\}$, $\{1, 2\}$, $\{2, 3\}$ và $\{1, 2, 3\}$. Họ này đóng với phép hợp và phép giao, và họ các tập có giá trị nhỏ nhất của mỗi hàm dưới môđun cũng vậy (@exr:subm-minimizers).
:::

Một chứng chỉ dài bao nhiêu? Một điểm của $B(f)$ là một trung bình của các góc. Đa diện này nằm trong một siêu phẳng, nên $n$ góc là đủ theo định lý Carathéodory (@thm:cvxs-caratheodory). Vậy $n$ thứ tự cùng với các hệ số của chúng chứng minh cận dưới, và $n^2$ câu hỏi kiểm tra chúng.

## Thời gian đa thức

Có một chứng chỉ là một chuyện, còn có một cách nhanh để tìm ra tập là chuyện khác. Thuật toán đa thức đầu tiên đến từ phương pháp ellipsoid [@grotschellovaszschrijver1981]. Ta suy ra nó từ @thm:pldy-gls, định lý mà Mục 2.8 phát biểu không kèm chứng minh.

::: proposition prop:subm-polynomial (Một tập có giá trị nhỏ nhất trong thời gian đa thức) {lean="none: dựa trên một định lý được phát biểu kèm nguồn"}
Cho $f$ là một hàm dưới môđun có giá trị nguyên trên các tập con của $E$, với $f(\emptyset) = 0$. Cho $F \ge 1$ là một số nguyên đã biết sao cho $\lvert f(S) \rvert \le F$ với mọi $S$. Nếu một câu hỏi được tính là một bước, thì có thể tìm một tập có giá trị nhỏ nhất trong thời gian đa thức theo $\lvert E \rvert$ và theo số chữ số của $F$.
:::

::: proof
*Một họ tập đa diện.* Với một số nguyên $q$ thỏa mãn $0 \le q \le F$, đặt $f_q(\emptyset) = 0$ và $f_q(S) = f(S) + q$ với $S \neq \emptyset$. Hàm này dưới môđun. Nếu $S$ và $T$ khác rỗng, thì vế phải của @eq:subm-submodular tăng thêm $2q$ và vế trái tăng thêm nhiều nhất $2q$. Nếu một trong hai tập rỗng, thì có dấu bằng. Các bất đẳng thức của $P(f_q)$ có các hệ số 0 và 1 và các vế phải nguyên có trị tuyệt đối không quá $2F$.

*Tối ưu hóa.* Cho $c$ là một hàng hữu tỉ. Nếu $c_e < 0$ với một $e$ nào đó, thì $cx$ không có giá trị lớn nhất trên $P(f_q)$, vì $x_e$ có thể giảm mãi. Nếu không, vectơ tham lam là tối ưu theo @thm:subm-greedy. Vậy phần 2 của @thm:pldy-gls đúng cho lớp tập đa diện này. Theo định lý ấy, phần 1 cũng đúng: ta có thể thử trong thời gian đa thức xem một điểm hữu tỉ $y$ có nằm trong $P(f_q)$ hay không.

*Giá trị nhỏ nhất.* Lấy $y = 0$. Nó nằm trong $P(f_q)$ khi và chỉ khi $f(S) \ge -q$ với mọi $S \neq \emptyset$. Vì $f(\emptyset) = 0$, số $q$ nhỏ nhất như vậy là $-\min f$. Một phép tìm kiếm nhị phân trên $0, \dots, F$ tìm được nó bằng nhiều nhất $\log_2 F + 2$ phép thử. Câu trả lời của các phép thử này là chính xác, nên giá trị cũng chính xác.

*Tập cần tìm.* Duyệt các phần tử $e$ của $E$. Nếu giá trị nhỏ nhất trên các tập con của $E - e$ vẫn như cũ, thì xóa hẳn $e$ khỏi $E$. Cuối cùng, không xóa được phần tử nào nữa. Vậy mỗi tập có giá trị nhỏ nhất còn lại chứa mọi phần tử còn lại, và tập gồm các phần tử này là một tập có giá trị nhỏ nhất.
:::

Vậy về lý thuyết, bài toán này dễ. Nhưng phương pháp ellipsoid chậm, và nó không làm việc với các tập và các phép trao đổi như các thuật toán cho luồng và matroid. Schrijver tìm ra một thuật toán thuộc loại này năm 2000 [@schrijver2000], còn Iwata, Fleischer và Fujishige tìm ra một thuật toán khác [@iwatafleischerfujishige2001]. Số bước và số câu hỏi của chúng bị chặn bởi một đa thức theo $n$ không phụ thuộc vào các giá trị của $f$. Ta phát biểu điều này không kèm chứng minh; về một thuật toán loại này cùng với chứng minh của nó, xem [@schrijver2003, Chapter 45]. Mục tiếp theo cho thấy một cách khác, có chương trình ngắn.

::: check chk:subm-minimization
1. Góc $(2, -5, 1)$ của xưởng cũng cho một cận dưới cho mọi giá trị. Đó là cận nào? Nó cách giá trị nhỏ nhất bao xa?
2. Cho $f$ đơn điệu với $f(\emptyset) = 0$. Giá trị lớn nhất trong @eq:subm-min-max là gì, và nó đạt được tại những điểm $x$ nào?
3. Cho $f(\emptyset) = 4$. Bạn dùng định lý cho hàm $f$ này như thế nào?
4. Trong chứng minh của @prop:subm-polynomial, vì sao ta đặt $f_q(\emptyset) = 0$, mà không đặt $f_q(\emptyset) = q$?
:::
