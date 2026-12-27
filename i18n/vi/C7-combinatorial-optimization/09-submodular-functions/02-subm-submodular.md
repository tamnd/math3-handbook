---
title: "Phần tăng thêm ngày càng nhỏ"
source: content/C7-combinatorial-optimization/09-submodular-functions/02-subm-submodular.md
source_hash: "42e8bfd6"
translator: agent
reviewed_by: ""
---

Một thành phố muốn mở các cửa hàng. Mỗi cửa hàng phục vụ 16 ô phố của một hình vuông gồm bốn nhân bốn ô phố quanh nó. Cửa hàng $e$ trong @fig:subm-diminishing đem lại bao nhiêu ô phố mới? Điều đó phụ thuộc vào những cửa hàng đã có. Nếu chỉ có cửa hàng $p$ đang mở, thì $e$ đem lại 13 ô phố mới. Nếu $p$ và $q$ đang mở, thì $e$ đem lại 9.

::: figure fig:subm-diminishing {fig=c7-subm-diminishing width=0.95}
Cửa hàng $e$ phục vụ 16 ô phố của hình vuông đậm. Các điểm đánh dấu những ô phố mới. (a) Nếu chỉ có cửa hàng $p$ đang mở, thì 13 ô phố là mới. (b) Nếu $p$ và $q$ đang mở, thì 9 ô phố là mới.
:::

Gọi $f(S)$ là số ô phố mà các cửa hàng của $S$ cùng nhau phục vụ. Lấy hai tập cửa hàng, $S = \{p, e\}$ và $T = \{p, q\}$. Tổng $f(S) + f(T)$ là $29 + 32 = 61$. Với hợp và giao, ta được $f(S \cup T) + f(S \cap T) = 41 + 16 = 57$. Tổng thứ nhất lớn hơn, và nó không bao giờ nhỏ hơn, như ta chứng minh bây giờ.

::: definition def:subm-submodular (Hàm dưới môđun)
Cho $E$ là một tập hữu hạn, và cho $f$ là một hàm từ các tập con của $E$ đến $\mathbb{R}$. Nó là một **hàm dưới môđun** (submodular function) nếu
$$ f(S \cup T) + f(S \cap T) \le f(S) + f(T) \qquad \text{với mọi } S, T \subseteq E . $$ {#eq:subm-submodular}
Hàm $f$ là *trên môđun* (supermodular) nếu $-f$ dưới môđun, và là *môđun* (modular) nếu nó vừa dưới môđun vừa trên môđun.
:::

Giá trị $f(\emptyset)$ có thể là một số bất kỳ. Bạn đã gặp bất đẳng thức này trước đây mà chưa có tên gọi: cho các lát cắt trong @lem:fcut-cut-submodular, và cho hạng của một matroid trong @thm:mati-rank-axioms. Định nghĩa so sánh hai tập. Bảng của mục trước so sánh giá trị tăng thêm của một phần tử ở hai chỗ. Cả hai nói cùng một điều.

::: proposition prop:subm-diminishing (Giá trị tăng thêm giảm dần) {lean="none: bài tập exr:subm-lean-forms chứng minh rằng phần 1 và phần 2 tương đương"}
Cho $E$ là một tập hữu hạn, và cho $f$ là một hàm từ các tập con của nó đến $\mathbb{R}$. Các điều sau tương đương.

1. $f$ dưới môđun.
2. Với mọi $A \subseteq B \subseteq E$ và mỗi $e \in E \setminus B$, ta có $f(A + e) - f(A) \ge f(B + e) - f(B)$.
3. Với mỗi $A \subseteq E$ và mọi $a \neq b$ trong $E \setminus A$, ta có $f(A + a) + f(A + b) \ge f(A + a + b) + f(A)$.
:::

::: proof
*Từ 1 suy ra 2.* Lấy $S = A + e$ và $T = B$. Khi đó $S \cup T = B + e$ và $S \cap T = A$. Bất đẳng thức @eq:subm-submodular trở thành $f(B + e) + f(A) \le f(A + e) + f(B)$.

*Từ 2 suy ra 3.* Lấy $B = A + b$ và $e = a$.

*Từ 3 suy ra 2.* Đặt $B = A + b_1 + \dots + b_m$. Theo phần 3, giá trị tăng thêm của $e$ đối với $A + b_1 + \dots + b_i$ không vượt quá giá trị tăng thêm của nó đối với $A + b_1 + \dots + b_{i-1}$. Cho $i$ chạy qua $1, \dots, m$.

*Từ 2 suy ra 1.* Đặt $S \setminus T = \{e_1, \dots, e_m\}$ và $A_i = (S \cap T) + e_1 + \dots + e_i$, $B_i = T + e_1 + \dots + e_i$. Khi đó $A_i \subseteq B_i$, và $e_{i+1}$ không thuộc $B_i$. Theo phần 2,
$$ f(S) - f(S \cap T) = \sum_{i=1}^{m} \bigl( f(A_i) - f(A_{i-1}) \bigr) \ge \sum_{i=1}^{m} \bigl( f(B_i) - f(B_{i-1}) \bigr) = f(S \cup T) - f(T) . $$
:::

Phần 3 là phép thử cho các ví dụ nhỏ. Với $n$ phần tử, nó có $\binom{n}{2} 2^{n-2}$ bất đẳng thức, còn định nghĩa có một bất đẳng thức cho mỗi cặp trong $2^n \cdot 2^n$ cặp. Nếu $E$ có nhiều nhất một phần tử, thì không có gì để thử, và mọi hàm đều dưới môđun.

Với một hàm môđun, ta có dấu bằng trong phần 3. Vậy giá trị tăng thêm của $e$ là như nhau với mỗi tập, và
$$ f(S) = c + x(S) \quad \text{với} \quad c = f(\emptyset), \quad x_e = f(\{e\}) - f(\emptyset), \quad x(S) = \sum_{e \in S} x_e . $$ {#eq:subm-modular}
Một hàm môđun được cho bởi $n + 1$ số. Trong chương này, ta đồng nhất một vectơ $x \in \mathbb{R}^E$ với hàm môđun $x(S)$.

## Chúng đến từ đâu

::: example ex:subm-families (Năm họ hàm dưới môđun)
*Lát cắt.* Cho $G$ là một đồ thị với các khả năng thông qua $u \ge 0$. Hàm $f(U) = u(\delta(U))$ trên các tập đỉnh là dưới môđun theo @lem:fcut-cut-submodular.

*Hàm phủ.* Cho mỗi $e \in E$ có một tập hữu hạn $C_e$ các điểm, và cho mỗi điểm một trọng số ít nhất bằng 0. Gọi $f(S)$ là trọng số của các điểm trong $\bigcup_{e \in S} C_e$. Giá trị tăng thêm của $e$ là trọng số của các điểm của $C_e$ chưa được phủ. Nó giảm khi tập lớn lên. Các cửa hàng và ô phố cho một hàm như vậy, và các dự án cùng với chi phí của các máy cũng vậy.

*Hạng.* Hàm hạng của một matroid là dưới môđun theo @thm:mati-rank-axioms.

*Entropy.* Cho $X_e$ với $e \in E$ là các biến ngẫu nhiên có hữu hạn giá trị trên cùng một không gian xác suất. Gọi $H(S)$ là *entropy* của các biến trong $S$ xét chung với nhau: tổng của $-p \log p$ trên các xác suất $p$ của mọi bộ giá trị đồng thời của chúng, trong đó $0 \log 0 = 0$. Nó đo mức độ bất định của các biến trong $S$. Khi ta biết nhiều biến khác hơn, một biến cho ta biết ít điều mới hơn. Chứng minh là @exr:subm-entropy.

*Phần tử lớn nhất.* Cho mỗi $e$ một số $w_e$, và gọi $f(S)$ là số $w_e$ lớn nhất với $e \in S$. Khi đó $f(\emptyset)$ là gì? Với $A \neq \emptyset$, giá trị tăng thêm của $e$ là số lớn hơn trong hai số $w_e - f(A)$ và 0, và nó giảm khi $A$ lớn lên. Với $A = \emptyset$, phần 3 của @prop:subm-diminishing nói rằng $f(\emptyset) \le w_a + w_b - \max(w_a, w_b) = \min(w_a, w_b)$. Vậy khi có từ hai phần tử trở lên, $f$ dưới môđun khi và chỉ khi $f(\emptyset)$ không vượt quá số nhỏ nhất trong các số $w_e$. Nếu không có số nào âm, thì $f(\emptyset) = 0$ là một cách chọn tốt. Với các số $4, -3, 2, -1$ thì không.
:::

Hàm $f(S) = \lvert S \rvert^2$ không dưới môđun, vì $1 + 1 < 4 + 0$ với hai tập có một phần tử. Nó trên môđun. Nói chung, với một hàm $g(\lvert S \rvert)$, cách tăng của $g$ quyết định câu trả lời, xem @exr:subm-concave-size.

Từ các hàm dưới môđun đã có, ta được các hàm mới. Nếu $f_1$ và $f_2$ dưới môđun, thì $f_1 + f_2$ và $cf_1$ với $c \ge 0$ cũng dưới môđun. Tổng của $f$ và một hàm môđun là dưới môđun. Vậy khoản lỗ của xưởng là một hàm dưới môđun: đó là một hàm phủ trừ đi các khoản thu. Và $S \mapsto f(E \setminus S)$ là dưới môđun, vì phép lấy phần bù đổi chỗ hợp và giao. Nhưng giá trị lớn nhất của hai hàm dưới môđun, và cả giá trị nhỏ nhất của chúng, có thể vi phạm bất đẳng thức.

Một hàm $f$ là *đơn điệu* (monotone) nếu $f(S) \le f(T)$ với $S \subseteq T$. Hàm phủ, hạng và entropy là đơn điệu. Lát cắt thì không: lát cắt của tập mọi đỉnh là rỗng.

::: remark rem:subm-lattice (Không phải mọi tập)
Đôi khi chỉ một số tập được phép, chẳng hạn các tập công việc mà với mỗi công việc còn chứa mọi công việc phải làm trước nó. Nếu hợp và giao của hai tập được phép cũng được phép, thì @eq:subm-submodular có nghĩa với các tập được phép. Khi đó người ta nói về một hàm dưới môđun trên một dàn tập hợp. Trong chương này, mọi tập đều được phép. Cách đi từ một vài tập đến một dàn là @exr:subm-lattice.
:::

Bảng của $f$ có $2^n$ giá trị. Một thuật toán cho $n$ lớn không thể đọc cả bảng. Vì thế ta giả sử $f$ được cho bởi một thủ tục trả về $f(S)$ với một tập $S$. Một lần gọi thủ tục là một *câu hỏi*, và ta đếm số câu hỏi của mỗi thuật toán bên cạnh số bước khác của nó.

::: check chk:subm-submodular
1. Cho $f(S)$ bằng 0 nếu $\lvert S \rvert$ chẵn và bằng 1 nếu $\lvert S \rvert$ lẻ. Với những $n$ nào thì $f$ dưới môđun?
2. Cho $f$ dưới môđun. Hàm nào trong các hàm sau luôn dưới môđun: $f(S) + 7$, $-f(S)$, $2f(S) - \lvert S \rvert$?
3. Cho $f(\emptyset) \ge 0$, và cho $S$ và $T$ rời nhau. Chứng minh rằng $f(S \cup T) \le f(S) + f(T)$ với một hàm dưới môđun $f$.
4. Tìm hai hàm dưới môđun trên hai phần tử mà giá trị nhỏ nhất của chúng không dưới môđun.
:::
