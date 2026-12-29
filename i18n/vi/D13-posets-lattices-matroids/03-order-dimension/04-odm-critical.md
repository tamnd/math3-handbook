---
title: "Cặp tới hạn"
source: content/D13-posets-lattices-matroids/03-order-dimension/04-odm-critical.md
source_hash: "4e5d9386"
translator: agent
reviewed_by: ""
---

Một bộ hiện thực phải đảo mỗi cặp không so sánh được trong một mở rộng nào đó. Mục này chỉ ra rằng chỉ cần kiểm tra một số ít cặp trong các cặp này, đó là các cặp tới hạn. Mục này cũng nêu một phép thử cho biết khi nào một mở rộng có thể đảo mọi cặp của một tập cặp.

Cho $L$ là một mở rộng tuyến tính của $P$ và cho $x \parallel y$. Ta nói rằng $L$ *đảo* cặp có thứ tự $(x, y)$ khi $y <_L x$. Theo @sec:odm-realizers, một họ các mở rộng tuyến tính là một bộ hiện thực khi và chỉ khi mỗi cặp có thứ tự $(x, y)$ mà $x \parallel y$ đều bị một mở rộng trong họ đảo. Một tập $S$ gồm các cặp như vậy là *đảo được* khi có một mở rộng tuyến tính đảo mọi cặp trong $S$.

::: definition def:odm-critical (Cặp tới hạn) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Một cặp có thứ tự $(a, b)$ gồm hai phần tử mà $a \parallel b$ là một **cặp tới hạn** (critical pair) khi hai điều kiện sau đúng. Mỗi phần tử nằm ngặt dưới $a$ đều nằm ngặt dưới $b$, và mỗi phần tử nằm ngặt trên $b$ đều nằm ngặt trên $a$.
:::

Thứ tự của hai phần tử là quan trọng. Một cặp tới hạn $(a, b)$ gần với một quan hệ $a < b$: nếu thêm $a < b$ vào $P$, thì không có quan hệ mới nào được tạo ra qua một phần tử thứ ba.

::: example ex:odm-critical-s3 (Các cặp tới hạn của $S_3$)
Trong $S_3$, mỗi cặp $(a_i, b_i)$ là tới hạn, vì không có phần tử nào nằm dưới $a_i$ và không có phần tử nào nằm trên $b_i$. Không có cặp nào khác là tới hạn. Với $i \ne j$, phần tử $b_i$ nằm trên $a_j$ nhưng không nằm trên $a_i$, nên $(a_i, a_j)$ không tới hạn. Phần tử $a_j$ nằm dưới $b_i$ nhưng không nằm dưới $b_j$, nên $(b_i, b_j)$ không tới hạn. Và $a_j$ nằm dưới $b_i$ nhưng không nằm dưới $a_i$, nên $(b_i, a_i)$ không tới hạn. Chứng minh của @prop:odm-standard đã chỉ ra rằng không có mở rộng nào đảo hai trong các cặp $(a_i, b_i)$. Vậy ba cặp này cần ba mở rộng.
:::

Trở ngại trong ví dụ này có một dạng tổng quát. Với $i \ne j$, các cặp $(a_i, b_i)$ và $(a_j, b_j)$ thỏa mãn $a_i \le b_j$ và $a_j \le b_i$.

::: definition def:odm-alternating (Chu trình xen kẽ) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Một **chu trình xen kẽ** (alternating cycle) của $P$ là một dãy $(a_1, b_1), \dots, (a_k, b_k)$ gồm các cặp có thứ tự, trong đó $k \ge 1$ và $a_i \parallel b_i$ với mọi $i$, sao cho $a_i \le b_{i+1}$ với $i = 1, \dots, k - 1$ và $a_k \le b_1$.
:::

Ta đọc các chỉ số theo modulo $k$, để $b_{k+1} = b_1$. Các cặp không nhất thiết khác nhau. Một chu trình có $k = 1$ sẽ có $a_1 \le b_1$, trái với $a_1 \parallel b_1$, nên $k \ge 2$. @fig:odm-cycle cho thấy một chu trình xen kẽ của $S_3$ có ba cặp.

::: figure fig:odm-cycle {fig=d13-odm-cycle width=0.55}
Chu trình xen kẽ $(a_1, b_1), (a_2, b_2), (a_3, b_3)$ của $S_3$. Các đoạn thẳng đậm có màu là các quan hệ $a_1 < b_2$, $a_2 < b_3$ và $a_3 < b_1$, còn các đoạn thẳng màu xám là các quan hệ khác của $S_3$. Một mũi tên nét đứt đi xuống từ $b_i$ đến $a_i$ chỉ mong muốn đặt $b_i$ trước $a_i$. Các đoạn thẳng đậm và các mũi tên cùng nhau tạo thành một đường đi khép kín.
:::

::: lemma lem:odm-alternating (Các tập đảo được) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $S$ là một tập gồm các cặp có thứ tự $(a, b)$ của các phần tử của một tập sắp thứ tự hữu hạn $P$, trong đó $a \parallel b$. Khi đó $S$ đảo được khi và chỉ khi không có chu trình xen kẽ nào chỉ gồm các cặp trong $S$.
:::

::: proof
Cho $L$ đảo mọi cặp của $S$. Giả sử $(a_1, b_1), \dots, (a_k, b_k)$ là một chu trình xen kẽ gồm các cặp trong $S$. Khi đó $b_i <_L a_i$, và $a_i \le b_{i+1}$ cho $a_i = b_{i+1}$ hoặc $a_i <_L b_{i+1}$. Dọc theo chu trình,
$$ b_1 <_L a_1 \le_L b_2 <_L a_2 \le_L \dots \le_L b_k <_L a_k \le_L b_1 , $$
nên $b_1 <_L b_1$, điều này không thể xảy ra.

Bây giờ giả sử không có chu trình xen kẽ nào chỉ gồm các cặp trong $S$. Lập một đồ thị có hướng trên $P$, với một cung $x \to y$ cho mỗi quan hệ $x < y$, và một cung $b \to a$ cho mỗi cặp $(a, b) \in S$. Giả sử đồ thị này có một chu trình có hướng. Không có chu trình nào chỉ dùng các cung loại thứ nhất, vì một chu trình như vậy sẽ cho $x < x$. Vậy chu trình có một cung loại thứ hai, và ta bắt đầu chu trình bằng một cung như vậy, $b_1 \to a_1$. Mỗi dãy liên tiếp tối đại các cung loại thứ nhất nối phần tử đầu với phần tử cuối của nó bằng một dãy quan hệ, nên theo tính bắc cầu, nó cho một quan hệ. Vậy chu trình có dạng
$$ b_1 \to a_1 \le b_2 \to a_2 \le \dots \le b_k \to a_k \le b_1 , $$
trong đó mỗi cung $b_i \to a_i$ đến từ một cặp $(a_i, b_i) \in S$, và $a_i \le b_{i+1}$ cho phép $a_i = b_{i+1}$ khi hai cung loại thứ hai gặp nhau. Đây là một chu trình xen kẽ gồm các cặp trong $S$, trái với giả thiết. Vậy đồ thị không có chu trình có hướng. Theo @thm:dig-topological-order, đồ thị có một thứ tự tôpô, tức là một danh sách các phần tử trong đó mỗi cung đi về phía trước. Danh sách này là một mở rộng tuyến tính của $P$ đảo mọi cặp của $S$.
:::

Vậy tập các cặp của $S_3$ trong @fig:odm-cycle không đảo được, và tập gồm hai cặp bất kỳ trong số đó cũng không đảo được. Bây giờ ta chỉ ra rằng chỉ các cặp tới hạn là quan trọng.

::: proposition prop:odm-coloring (Số chiều qua các cặp tới hạn) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn khác rỗng. Khi đó $\dim P$ là số $t \ge 1$ nhỏ nhất sao cho các cặp tới hạn của $P$ chia được thành $t$ phần, trong đó có thể có phần rỗng, và không phần nào chứa một chu trình xen kẽ.
:::

::: proof
Cho $L_1, \dots, L_t$ là một bộ hiện thực với $t = \dim P$. Đặt mỗi cặp tới hạn vào phần ứng với $L_i$ đầu tiên đảo cặp đó. Mỗi phần đảo được, nên theo @lem:odm-alternating, phần đó không chứa chu trình xen kẽ nào. Vậy số phần nhỏ nhất không vượt quá $\dim P$.

Ngược lại, giả sử các cặp tới hạn chia được thành các phần $S_1, \dots, S_t$ không chứa chu trình xen kẽ. Theo @lem:odm-alternating, có một mở rộng tuyến tính $L_i$ đảo mọi cặp trong $S_i$. Ta chỉ ra rằng $L_1, \dots, L_t$ là một bộ hiện thực. Cho $x \parallel y$. Tập gồm các phần tử $z \le x$ mà $z \parallel y$ chứa $x$. Cho $a$ là một phần tử tối tiểu của tập này. Tập gồm các phần tử $z \ge y$ mà $z \parallel a$ chứa $y$. Cho $b$ là một phần tử tối đại của tập này. Khi đó $a \parallel b$.

Ta chỉ ra rằng $(a, b)$ là tới hạn. Cho $z < a$. Khi đó $z \le x$, và nếu $z \parallel y$ thì điều này mâu thuẫn với cách chọn $a$. Nếu $y \le z$, thì $y < a$, trái với $a \parallel y$. Vậy $z < y$, và từ $y \le b$ suy ra $z < b$. Bây giờ cho $z > b$. Khi đó $z > y$, và nếu $z \parallel a$ thì điều này mâu thuẫn với cách chọn $b$. Nếu $z \le a$, thì $b < a$, trái với $a \parallel b$. Vậy $z > a$.

Vậy $(a, b)$ nằm trong một phần $S_i$ nào đó, và $L_i$ đặt $b$ trước $a$. Vì $y \le b$ và $a \le x$, mở rộng $L_i$ đặt $y$ trước $x$, nên nó đảo $(x, y)$. Do đó $\dim P \le t$.
:::

Với một xích, tập các cặp tới hạn là rỗng, và một phần rỗng cho $t = 1$. Với $S_n$, @ex:odm-critical-s3 và @prop:odm-standard chỉ ra rằng $n$ cặp tới hạn cần $n$ phần. Chương trình của chương này tính số chiều theo cách đó: nó liệt kê các cặp tới hạn và tìm một cách chia thành $t = 1, 2, \dots$ phần, với phép thử của @lem:odm-alternating.

::: check chk:odm-critical

1. Tìm các cặp tới hạn của $2 + 1$, với $a < b$ và $c$ đứng riêng. Tập các cặp này có đảo được không?
2. Chỉ ra rằng một xích không có cặp tới hạn nào, và trong một phản xích có ít nhất hai phần tử, mỗi cặp có thứ tự gồm hai phần tử khác nhau đều là tới hạn.
3. Trong $S_3$, hãy bắt đầu chứng minh của @prop:odm-coloring với $x = a_1$ và $y = a_2$. Chứng minh đó cho cặp tới hạn $(a, b)$ nào?
:::
