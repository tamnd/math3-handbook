---
title: "Bài toán quy hoạch nguyên và bao của nó"
source: content/C7-combinatorial-optimization/07-total-unimodularity/02-tuni-integer-program.md
source_hash: "8387e805"
translator: agent
reviewed_by: ""
---

Hãy vẽ 25 điểm nguyên của @ex:tuni-plane trên giấy kẻ ô và căng một sợi dây chun quanh chúng. Nó có hình gì? @fig:tuni-hull cho thấy câu trả lời. Sợi dây có các góc $(0, 0)$, $(6, 0)$, $(3, 3)$ và $(0, 5)$. Nếu ngay từ đầu ta biết đa giác này, thì phương pháp đơn hình sẽ tìm ra điểm nguyên tốt nhất, vì mọi góc đều nguyên.

::: figure fig:tuni-hull {fig=c7-tuni-hull width=0.62}
Đa giác của xưởng có viền nét đứt và một góc không nguyên. Đa giác màu đậm với viền nét liền là bao lồi của 25 điểm nguyên. Giá trị $5x + 8y$ lớn nhất tại hình vuông nhỏ với đa giác màu nhạt, và tại điểm $(0, 5)$ với đa giác màu đậm.
:::

## Định nghĩa

::: definition def:tuni-integer-program (Bài toán quy hoạch nguyên) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính trên các số nguyên"}
Cho $A$ là một ma trận hữu tỉ cỡ $m \times n$, $b$ là một cột hữu tỉ và $c$ là một hàng hữu tỉ. Một **bài toán quy hoạch nguyên** là bài toán
$$ \max cx \quad \text{với điều kiện} \quad Ax \le b, \quad x \in \mathbb{Z}^n . $$ {#eq:tuni-ip}
Nếu các ẩn chỉ được nhận các giá trị 0 và 1, thì đó là một *bài toán quy hoạch 0/1*. [[linear-program|Bài toán quy hoạch tuyến tính]] không có điều kiện $x \in \mathbb{Z}^n$ là *bài toán nới lỏng tuyến tính* của nó. Ta viết $\operatorname{opt}$ cho giá trị của @eq:tuni-ip và $\operatorname{lp}$ cho giá trị của bài toán nới lỏng, nếu các giá trị này tồn tại.
:::

Các bài toán cực tiểu hóa, các phương trình và các cận cũng được phép, vì ta viết lại được chúng thành những hàng như trên. Một bài toán quy hoạch 0/1 là một bài toán quy hoạch nguyên có thêm các hàng $0 \le x_j \le 1$.

Bài toán nới lỏng tuyến tính là một bài toán nới lỏng theo nghĩa của @def:gopt-relaxation, nên $\operatorname{opt} \le \operatorname{lp}$. Với xưởng, điều này là $40 \le 41.25$. Nếu $c$ có các phần tử nguyên, thì $\operatorname{opt}$ là một số nguyên, và do đó $\operatorname{opt} \le \lfloor \operatorname{lp} \rfloor$. Ở đây ta được 41.

Hai giá trị có thể cách xa nhau: @exr:tuni-ratio yêu cầu tìm một bài toán có tỉ số $\operatorname{lp} / \operatorname{opt}$ lớn tùy ý. Và bài toán nới lỏng có thể có nghiệm khi bài toán quy hoạch nguyên không có nghiệm nào, như với $\frac14 \le x \le \frac34$.

## Bao nguyên

::: definition def:tuni-integer-hull (Bao nguyên) {lean="none: Mathlib có bao lồi, nhưng không có bao nguyên của một tập đa diện"}
Cho $P \subseteq \mathbb{R}^n$ là một [[polyhedron-convex|tập đa diện]]. **Bao nguyên** của $P$ là bao lồi của các điểm nguyên của nó,
$$ P_I = \operatorname{conv} (P \cap \mathbb{Z}^n) . $$
:::

::: proposition prop:tuni-integer-hull (Bao nguyên của một tập đa diện bị chặn) {lean="none: một hệ quả ngắn của mệnh đề về bao lồi của các tập hữu hạn"}
Cho $P \subseteq \mathbb{R}^n$ là một tập đa diện bị chặn. Khi đó $P_I$ là một đa diện lồi, và mọi góc của nó là các điểm nguyên của $P$. Nếu $P$ chứa một điểm nguyên, thì với mỗi hàng $c$
$$ \max \{cx : x \in P \cap \mathbb{Z}^n\} = \max \{cx : x \in P_I\} . $$
:::

::: proof
Một tập bị chặn chỉ chứa hữu hạn điểm nguyên. Vậy $P_I$ là bao lồi của một tập hữu hạn, tức là một đa diện lồi. Một góc của bao lồi của một tập là một điểm của tập đó. Đẳng thức là @prop:pldy-linear-over-hull.
:::

Một tập đa diện bị chặn $P$ là nguyên khi và chỉ khi $P = P_I$, như ta đã thấy trong @sec:pldy-integral. Dù thế nào đi nữa, một bài toán quy hoạch nguyên trên một tập đa diện bị chặn *là* một bài toán quy hoạch tuyến tính, trên một tập đa diện khác. Khó khăn đã chuyển chỗ: ta cần các bất đẳng thức của $P_I$. Với xưởng, một bất đẳng thức mới là đủ. Đường thẳng qua $(0, 5)$ và $(3, 3)$ là $2x + 3y = 15$, và
$$ P_I = \{(x, y) : x, y \ge 0, \ x + y \le 6, \ 2x + 3y \le 15\} . $$
Với các bài toán khác, có rất nhiều bất đẳng thức. Trong phần lớn các trường hợp, không ai biết hết chúng.

Điều gì xảy ra khi tập đa diện không bị chặn? Với một tập đa diện *hữu tỉ*, tức là có $A$ và $b$ hữu tỉ, bao nguyên luôn là một tập đa diện. Ta phát biểu điều này mà không chứng minh [@meyer1974; @schrijver1986, Chương 16]. Với dữ liệu vô tỉ, điều này có thể sai.

::: example ex:tuni-irrational (Một bao nguyên không phải là tập đa diện)
Cho $P = \{(x, y) : x \ge 1, \ 0 \le y \le \sqrt2\, x\}$. Các cặp $(x, y) = (1, 1)$, $(5, 7)$, $(29, 41)$ thỏa $y^2 = 2x^2 - 1$. Nếu $(x, y)$ thỏa phương trình này, thì $(3x + 2y, 4x + 3y)$ cũng thỏa. Do đó có vô hạn cặp như thế. Chúng nằm trong $P$, và với chúng $\sqrt2\, x - y = 1/(\sqrt2\, x + y)$, một đại lượng tiến tới 0. Không điểm nguyên nào nằm trên đường thẳng. Giả sử $P_I$ là một tập đa diện, và xét hàm $y - \sqrt2\, x$. Nó âm tại mỗi điểm nguyên, nên nó âm trên $P_I$. Nhưng trên các điểm nguyên, nó đến gần 0 tùy ý. Vậy trên $P_I$ nó có cận trên nhưng không có giá trị lớn nhất. Theo @cor:pldy-optimal-face, điều này không thể xảy ra với một tập đa diện.
:::

Trong cả chương này, ta tránh rắc rối đó: các tập đa diện đều bị chặn hoặc có dữ liệu hữu tỉ.

## Đã khó ngay với các số không và số một

Việc xác định xem một bài toán quy hoạch nguyên có nghiệm hay không khó đến đâu? Hãy lấy công thức
$$ (u \lor v \lor \lnot w) \land (\lnot u \lor w) . $$
Cho mỗi biến một ẩn có giá trị 1 thay cho “đúng” và 0 thay cho “sai”. Mệnh đề tuyển thứ nhất đúng khi và chỉ khi $x_u + x_v + (1 - x_w) \ge 1$, và mệnh đề tuyển thứ hai đúng khi và chỉ khi $(1 - x_u) + x_w \ge 1$. Vậy một mệnh đề tuyển là một bất đẳng thức.

::: proposition prop:tuni-binary-np-complete (Các bài toán quy hoạch 0/1 là NP-đầy đủ) {lean="none: Mathlib không có tính NP-đầy đủ"}
Đầu vào là một ma trận $A$ có các phần tử $0, 1, -1$ và một cột nguyên $b$. Câu hỏi “Có một vectơ $x \in \{0, 1\}^n$ với $Ax \le b$ hay không?” là NP-đầy đủ.
:::

::: proof
*Thuộc NP.* Chứng chỉ là vectơ $x$. Nó có $n$ phần tử 0 hoặc 1. Phép kiểm tra tính $Ax$ bằng nhiều nhất $mn$ phép cộng và so sánh kết quả với $b$. Vậy thời gian là đa thức theo kích thước đầu vào (@def:npc-class-np).

*NP-khó.* Ta quy dẫn từ CNF-SAT, một bài toán NP-đầy đủ (@thm:ckl-cook-levin). Giả sử một công thức có các biến $u_1, \dots, u_n$ và các mệnh đề tuyển $C_1, \dots, C_m$. Hãy xóa mỗi bản sao thứ hai của một literal trong một mệnh đề tuyển, và xóa mỗi mệnh đề tuyển chứa cả một biến và phủ định của nó. Một mệnh đề tuyển như thế luôn đúng. Với mỗi mệnh đề tuyển $C_i$ còn lại, gọi $S_i$ là tập các biến xuất hiện không có phủ định, và $N_i$ là tập các biến xuất hiện có phủ định. Hai tập này rời nhau. Lấy bất đẳng thức
$$ \sum_{j \in S_i} x_j + \sum_{j \in N_i} (1 - x_j) \ge 1, \quad \text{tức là} \quad -\sum_{j \in S_i} x_j + \sum_{j \in N_i} x_j \le \lvert N_i \rvert - 1 . $$
Mọi phần tử của ma trận là 0, 1 hoặc $-1$, và các vế phải là các số nguyên từ $-1$ đến $n - 1$. Với $x \in \{0, 1\}^n$, vế trái của dạng thứ nhất đếm các literal đúng của $C_i$. Vậy $x$ thỏa mọi bất đẳng thức khi và chỉ khi phép gán thỏa mãn công thức. Một mệnh đề tuyển rỗng cho $0 \le -1$, và điều này là đúng ý, vì không phép gán nào thỏa mãn nó. Nếu không còn mệnh đề tuyển nào, thì mỗi $x$ là một nghiệm. Cách dựng này mất thời gian đa thức.
:::

Vậy với các bài toán quy hoạch nguyên tổng quát, ta không mong đợi có thuật toán đa thức. Lý do nằm ở số ẩn. Nếu $n$ cố định, thì một thuật toán của Lenstra giải bài toán trong thời gian đa thức [@lenstra1983]. Ta phát biểu điều này mà không chứng minh.

Bài toán nới lỏng thì dễ, nhưng với công thức ở trên nó luôn có nghiệm $x = (\frac12, \frac12, \frac12)$, vì mỗi mệnh đề tuyển có ít nhất hai literal. Nó không cho ta biết gì về công thức.

::: check chk:tuni-integer-program
1. Cho $P = \{x \in \mathbb{R} : \frac12 \le x \le \frac{7}{2}\}$. Tập $P_I$ là gì? Với những $c$ nào thì các giá trị của $cx$ trên $P$ và trên $P_I$ bằng nhau?
2. Mệnh đề tuyển $(\lnot u \lor \lnot v \lor \lnot w)$ cho bất đẳng thức nào?
3. Vì sao $\operatorname{opt} \le \lfloor \operatorname{lp} \rfloor$ sai với hàng $c = (\frac12, 1)$?
4. Với những mệnh đề tuyển nào thì điểm có mọi tọa độ $\frac12$ vi phạm bất đẳng thức?
:::
