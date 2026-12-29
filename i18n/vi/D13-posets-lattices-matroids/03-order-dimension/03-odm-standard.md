---
title: "Các ví dụ chuẩn"
source: content/D13-posets-lattices-matroids/03-order-dimension/03-odm-standard.md
source_hash: "bceb24ec"
translator: agent
reviewed_by: ""
---

Tập sắp thứ tự có ba cặp đan chéo trong @sec:odm-opening là tập đầu tiên của một họ. Mỗi tập trong họ cần số mở rộng tuyến tính bằng số cặp của nó. Điều này cho các tập sắp thứ tự với mọi số chiều, và cho số chiều của tập sắp thứ tự các tập con của một tập.

::: definition def:odm-standard-example (Ví dụ chuẩn) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $n \ge 2$. Ta gọi **ví dụ chuẩn** $S_n$ là tập sắp thứ tự có $2n$ phần tử $a_1, \dots, a_n, b_1, \dots, b_n$, trong đó $a_i < b_j$ khi và chỉ khi $i \ne j$, và không có quan hệ ngặt nào khác.
:::

Không phần tử nào của $S_n$ vừa nằm trên vừa nằm dưới các phần tử khác, nên quan hệ có tính bắc cầu, và $S_n$ là một tập sắp thứ tự. Các phần tử $a_1, \dots, a_n$ lập thành một phản xích, và các phần tử $b_1, \dots, b_n$ cũng vậy. Với mỗi $i$, ta có $a_i \parallel b_i$. Tập sắp thứ tự $S_2$ chỉ có các quan hệ $a_1 < b_2$ và $a_2 < b_1$, nên nó là $2 + 2$. @fig:odm-standard vẽ $S_3$ và $S_4$.

::: figure fig:odm-standard {fig=d13-odm-standard width=0.85}
Các ví dụ chuẩn $S_3$ (bên trái) và $S_4$ (bên phải). Các phần tử $a_i$ ở hàng dưới và các phần tử $b_i$ ở hàng trên, với $b_i$ ở phía trên $a_i$. Một đoạn thẳng nối $a_i$ và $b_j$ với mỗi cặp chỉ số $i \ne j$, và không có đoạn thẳng nào nối $a_i$ và $b_i$.
:::

::: proposition prop:odm-standard (Ví dụ chuẩn có số chiều $n$) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Với mỗi $n \ge 2$, $\dim S_n = n$.
:::

::: proof
*Ít nhất là $n$.* Với mỗi $i$, một bộ hiện thực phải đặt $b_i$ trước $a_i$ trong một mở rộng nào đó, vì $a_i \parallel b_i$. Ta chỉ ra rằng một mở rộng tuyến tính $L$ không thể làm điều này cho hai chỉ số $i \ne j$. Nếu $b_i <_L a_i$ và $b_j <_L a_j$, thì các quan hệ $a_i < b_j$ và $a_j < b_i$ cho
$$ b_i <_L a_i <_L b_j <_L a_j <_L b_i , $$
điều này không thể xảy ra. Vậy mỗi mở rộng phục vụ nhiều nhất một chỉ số, và một bộ hiện thực có ít nhất $n$ mở rộng.

*Nhiều nhất là $n$.* Với mỗi $i$, cho $L_i$ là danh sách sau. Đầu tiên là các phần tử $a_j$ với $j \ne i$, theo thứ tự tăng dần của $j$, rồi đến $b_i$, rồi đến $a_i$. Cuối cùng là các phần tử $b_j$ với $j \ne i$, theo thứ tự tăng dần của $j$. Trong $L_i$, phần tử $a_i$ đứng trước mỗi $b_j$ với $j \ne i$, và mỗi $a_j$ khác đứng trước mọi phần tử $b_k$. Vậy $L_i$ là một mở rộng tuyến tính. Ta kiểm tra các cặp không so sánh được. Cặp $a_i, b_i$ đứng theo thứ tự $b_i, a_i$ trong $L_i$, và theo thứ tự $a_i, b_i$ trong $L_j$ với $j \ne i$. Cho $i < j$. Khi đó $L_i$ đặt $a_j$ trước $a_i$ và $b_i$ trước $b_j$, còn $L_j$ đặt $a_i$ trước $a_j$ và $b_j$ trước $b_i$. Vậy mỗi cặp không so sánh được xuất hiện theo cả hai thứ tự, và $L_1, \dots, L_n$ là một bộ hiện thực.
:::

::: example ex:odm-s3 (Một bộ hiện thực của $S_3$)
Với $n = 3$, chứng minh cho ba mở rộng tuyến tính
$$ \begin{aligned} L_1 &= a_2 \, a_3 \, b_1 \, a_1 \, b_2 \, b_3, \\ L_2 &= a_1 \, a_3 \, b_2 \, a_2 \, b_1 \, b_3, \\ L_3 &= a_1 \, a_2 \, b_3 \, a_3 \, b_1 \, b_2 . \end{aligned} $$
Mỗi $L_i$ đặt $b_i$ trước $a_i$ và không đặt $b_j$ nào khác trước $a_j$. Theo nửa đầu của chứng minh, không có hai trong ba lần đảo thứ tự này cùng nằm trong một mở rộng. Vậy hai cách xếp hạng không bao giờ cho ra $S_3$, như @sec:odm-opening đã khẳng định.
:::

Các ví dụ chuẩn nằm bên trong tập sắp thứ tự các tập con của một tập. Gọi $B_n$ là tập các tập con của $\{1, \dots, n\}$, sắp thứ tự theo quan hệ bao hàm.

::: corollary cor:odm-cube (Các tập con của một tập $n$ phần tử) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Với mỗi $n \ge 1$, $\dim B_n = n$.
:::

::: proof
Cho mỗi tập $X$ tương ứng với bộ $(u_1, \dots, u_n)$, trong đó $u_i = 1$ khi $i \in X$ và $u_i = 0$ trong trường hợp ngược lại. Ánh xạ này là một phép nhúng thứ tự của $B_n$ vào tích của $n$ xích $0 < 1$. Thật vậy, $X \subseteq Y$ khi và chỉ khi $u_i \le v_i$ với mọi $i$. Vậy $\dim B_n \le n$ theo @prop:odm-embedding.

Về cận dưới, $B_1$ là một xích có hai phần tử, nên số chiều của nó là $1$. Tập sắp thứ tự $B_2$ không phải là xích, vì $\{1\} \parallel \{2\}$, nên số chiều của nó ít nhất là $2$. Cho $n \ge 3$, và đặt $a_i = \{i\}$ và $b_i = \{1, \dots, n\} \setminus \{i\}$. Ta được $2n$ tập khác nhau, vì mỗi tập $a_i$ có một phần tử, còn mỗi tập $b_j$ có $n - 1 \ge 2$ phần tử. Ta có $a_i \subseteq b_j$ khi và chỉ khi $i \ne j$, và $b_j \not\subseteq a_i$ do kích thước. Hai tập một phần tử khác nhau thì không so sánh được, và hai tập khác nhau có $n - 1$ phần tử cũng vậy. Vậy các tập này lập thành một bản sao của $S_n$ trong $B_n$. Vì một tập con có số chiều không vượt quá số chiều của cả tập sắp thứ tự (@sec:odm-realizers), $\dim B_n \ge \dim S_n = n$.
:::

Trường hợp $n = 0$ thì khác: $B_0$ có một phần tử và có số chiều $1$.

Phép nhúng $B_n$ vào một tích của $n$ xích gợi ý một quy tắc cho tích. Với hai tập sắp thứ tự $P$ và $Q$, tích $P \times Q$ gồm các cặp $(p, q)$, trong đó $(p, q) \le (p', q')$ khi $p \le p'$ và $q \le q'$.

::: proposition prop:odm-product (Số chiều của một tích) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Với hai tập sắp thứ tự hữu hạn $P$ và $Q$, $\dim (P \times Q) \le \dim P + \dim Q$.
:::

::: proof
Nếu $P$ hoặc $Q$ rỗng, thì $P \times Q$ rỗng, và số chiều của nó là $0$. Trong trường hợp ngược lại, đặt $s = \dim P$ và $t = \dim Q$. Theo @prop:odm-embedding, có một phép nhúng thứ tự $f$ của $P$ vào một tích của $s$ xích và một phép nhúng thứ tự $g$ của $Q$ vào một tích của $t$ xích. Ánh xạ $(p, q) \mapsto (f(p), g(q))$ đi vào một tích của $s + t$ xích. Nó là một phép nhúng thứ tự, vì $(f(p), g(q)) \le (f(p'), g(q'))$ đúng khi và chỉ khi $f(p) \le f(p')$ và $g(q) \le g(q')$, tức là khi và chỉ khi $p \le p'$ và $q \le q'$. Lại theo @prop:odm-embedding, $\dim (P \times Q) \le s + t$.
:::

Bất đẳng thức có thể ngặt. Cho $P$ và $Q$ là hai phản xích, mỗi phản xích có hai phần tử. Khi đó $P \times Q$ là một phản xích có bốn phần tử, có số chiều $2$, trong khi $\dim P + \dim Q = 4$. Với các tập con, $B_m \times B_n$ là một bản sao của $B_{m + n}$, và đẳng thức xảy ra. Số chiều của một tích có thể nhỏ hơn tổng bao nhiêu là một câu hỏi nghiên cứu, và @sec:odm-interval nhắc đến một tuyên bố gần đây về câu hỏi này.

::: check chk:odm-standard

1. Chỉ ra rằng $L_1$ của @ex:odm-s3 là một mở rộng tuyến tính của $S_3$.
2. Cho $C_m$ và $C_k$ là hai xích lần lượt có $m$ và $k$ phần tử, trong đó $m, k \ge 1$. Số chiều của $C_m \times C_k$ là bao nhiêu?
3. Tập gồm các phần tử $a_1, a_2, a_3$ của $S_3$ là một phản xích. Những phần tử nào của $S_4$ lập thành một bản sao của $S_3$?
:::
