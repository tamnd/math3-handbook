---
title: "Hai mươi lá bài"
source: content/D7-extremal-combinatorics/09-polynomial-method/01-capm-opening.md
source_hash: "3046abe0"
translator: agent
reviewed_by: ""
---

## Lá bài, điểm và đường thẳng

Ta đặt tên cho ba giá trị của mỗi đặc điểm là $0$, $1$ và $2$. Khi đó một lá bài là một điểm $x = (x_1, x_2, x_3, x_4)$ của không gian $\mathbb{F}_3^4$. Lấy ba phần tử của $\mathbb{F}_3$. Nếu chúng bằng nhau cả ba hoặc đôi một khác nhau, thì tổng của chúng bằng 0, vì $3a = 0$ và $0 + 1 + 2 = 0$. Trong mọi trường hợp còn lại, có hai phần tử bằng nhau và phần tử thứ ba khác chúng, tức là $a, a, b$, và tổng $2a + b = b - a$ khác 0. Vậy ba lá bài khác nhau tạo thành một đường thẳng khi và chỉ khi tổng của chúng là vectơ không.

Đây cũng là đường thẳng theo nghĩa hình học. Đường thẳng qua hai điểm khác nhau $x$ và $y$ của $\mathbb{F}_3^n$ là tập các điểm $x + t(y - x)$ với $t \in \mathbb{F}_3$. Nó có ba điểm, ứng với $t = 0, 1, 2$. Điểm thứ ba là $2y - x = -x - y$, và ba điểm này có tổng bằng 0. Vậy hai điểm khác nhau bất kỳ $x$ và $y$ nằm trên đúng một đường thẳng, và điểm thứ ba của đường thẳng này là $-x - y$. Ba điểm này cũng là một cấp số cộng $x$, $x + d$, $x + 2d$ với $d \ne 0$.

::: definition def:capm-cap-set (Tập mũ)
Cho $n \ge 1$. Một **tập mũ** (cap set) là một tập con $A$ của $\mathbb{F}_3^n$ không chứa đường thẳng nào. Nói cách khác, không có ba điểm khác nhau $x, y, z \in A$ nào với $x + y + z = 0$. Ta viết $c(n)$ cho số điểm lớn nhất của một tập mũ trong $\mathbb{F}_3^n$.
:::

Ta cũng nói gọn rằng $A$ *là tập mũ*. Định nghĩa này có một dạng khác, mà ta sẽ dùng thường xuyên:
$$ A \text{ là tập mũ} \iff \text{với mọi } x, y, z \in A \text{ thỏa mãn } x + y + z = 0 \text{, ta có } x = y = z . $$ {#eq:capm-all-equal}
Giả sử $A$ là tập mũ và $x + y + z = 0$. Khi đó hai trong ba điểm bằng nhau, chẳng hạn $x = y$. Vậy $z = -2x = x$, vì $-2 = 1$ trong $\mathbb{F}_3$, và cả ba điểm bằng nhau. Chiều ngược lại là rõ ràng.

Một phép tịnh tiến $x \mapsto x + v$ và một ánh xạ tuyến tính khả nghịch biến đường thẳng thành đường thẳng, nên chúng biến tập mũ thành tập mũ.

Trên một đường thẳng, hai điểm là một tập mũ còn ba điểm thì không. Vậy $c(1) = 2$.

::: example ex:capm-plane (Mặt phẳng)
Trong $\mathbb{F}_3^2$, bốn điểm $(0,0)$, $(1,0)$, $(0,1)$, $(1,1)$ là một tập mũ. Ở tọa độ thứ nhất chỉ có các giá trị 0 và 1 xuất hiện. Nếu ba trong số các điểm này tạo thành một đường thẳng, thì các tọa độ thứ nhất của chúng bằng nhau cả ba hoặc đôi một khác nhau, nên ở đây chúng bằng nhau cả ba. Các tọa độ thứ hai cũng vậy. Vậy ba điểm này bằng nhau, và chúng không phải là một đường thẳng.

Năm điểm thì luôn chứa một đường thẳng. Mặt phẳng có 9 điểm, và có 4 phương, mỗi phương có 3 đường thẳng song song. Trong một tập mũ có 5 điểm, mỗi đường thẳng có không quá 2 điểm, nên ba đường thẳng song song của một phương có 2, 2 và 1 điểm. Vậy mỗi phương nối đúng hai cặp điểm của tập mũ. Bốn phương cùng nhau nối $4 \cdot 2 = 8$ cặp. Nhưng 5 điểm có $\binom 52 = 10$ cặp, và mỗi cặp nằm trên một đường thẳng. Vậy $c(2) = 4$.
:::

Lập luận thứ nhất đúng với mọi số chiều. Các điểm có mọi tọa độ thuộc $\{0, 1\}$ là một tập mũ gồm $2^n$ điểm, nên $c(n) \ge 2^n$. Trong không gian 3 chiều, ta được 8 điểm, nhưng có thể đạt được 9 điểm (@exr:capm-bowl), và @prop:capm-small-caps cho thấy không thể đạt được 10. Trong không gian 4 chiều, ta được 16 điểm, còn @fig:capm-opening có 20.

::: proposition prop:capm-twenty (Hai mươi điểm không có đường thẳng)
Tập $Q$ gồm mọi $x \in \mathbb{F}_3^4$ với $x \ne 0$ và $x_1^2 + x_2^2 + x_3^2 = x_4^2$ là một tập mũ có 20 điểm.
:::

::: proof
*Đếm số điểm.* Một bình phương trong $\mathbb{F}_3$ bằng 0 hoặc 1, và nó chỉ bằng 0 khi $x_i = 0$. Vậy $x_1^2 + x_2^2 + x_3^2$ là số tọa độ khác 0 trong ba tọa độ đầu, tính modulo 3. Nếu $x_4 = 0$, số này phải là 3, vì $x \ne 0$. Ta được $2^3 = 8$ điểm. Nếu $x_4 = \pm 1$, số này phải là 1. Ta được $2 \cdot 3 \cdot 2 = 12$ điểm. Tổng là 20.

*Không có đường thẳng.* Đặt $q(x) = x_1^2 + x_2^2 + x_3^2 - x_4^2$ và $b(x, y) = x_1 y_1 + x_2 y_2 + x_3 y_3 - x_4 y_4$. Khi đó $q(x + y) = q(x) + 2 b(x, y) + q(y)$. Giả sử $x, y, z \in Q$ khác nhau và $x + y + z = 0$. Khi đó $0 = q(-z) = q(x + y) = 2 b(x, y)$, nên $b(x, y) = 0$. Do đó $q(sx + ty) = s^2 q(x) + 2st \, b(x, y) + t^2 q(y) = 0$ với mọi $s, t \in \mathbb{F}_3$. Các vectơ $x$ và $y$ độc lập tuyến tính: cả hai khác 0, ta có $y \ne x$, và $y = -x$ sẽ cho $z = 0$. Vậy $q$ bằng 0 trên mặt phẳng $P$ sinh bởi chúng.

Vì $P$ có số chiều 2 và $u_4 = 0$ là một phương trình tuyến tính, trong $P$ có một vectơ $u \ne 0$ với $u_4 = 0$. Vì $q(u) = 0$, phép đếm ở trên cho thấy $u_1$, $u_2$ và $u_3$ đều khác 0. Chọn $v \in P$ không phải là bội của $u$. Nếu $v_4 = 0$, thì $v_1, v_2, v_3$ cũng khác 0. Ta có thể thay $v$ bằng $-v$, nên giả sử $v_1 = u_1$. Khi đó $u - v$ là một vectơ khác 0 của $P$ có tọa độ thứ tư bằng 0 và tọa độ thứ nhất bằng 0, mâu thuẫn. Nếu $v_4 \ne 0$, thì đúng một trong các số $v_1, v_2, v_3$ khác 0, chẳng hạn $v_i$, và $b(u, v) = u_i v_i \ne 0$. Nhưng khi đó $q(u + v) = 2 b(u, v) \ne 0$ mặc dù $u + v \in P$, lại là một mâu thuẫn.
:::

B. Davis và D. Maclagan kể lịch sử của trò chơi với các lá bài này và cho một chứng minh ngắn rằng 20 là số lớn nhất [@davismaclagan2003]. @exr:capm-dimension-four dẫn bạn qua một dạng của chứng minh đó. Vậy $c(4) = 20$.

## Câu hỏi

::: remark rem:capm-rate (Tốc độ)
Số $c(n)$ tăng nhanh đến mức nào? Ta biết $2^n \le c(n) \le 3^n$, nên $2 \le c(n)^{1/n} \le 3$. Ta gọi $c(n)^{1/n}$ là [tốc độ]{.idx} trong không gian $n$ chiều. Ta sẽ thấy trong @sec:capm-constructions rằng các tốc độ có giới hạn khi $n \to \infty$ và không có tốc độ nào lớn hơn giới hạn này. Bài toán tập mũ hỏi giới hạn đó là bao nhiêu. Nói riêng, giới hạn đó có nhỏ hơn 3 không?
:::

Câu trả lời cho câu hỏi cuối là có. Giới hạn không vượt quá 2.7552 (@thm:capm-ellenberg-gijswijt). Chứng minh cần vài trang và chỉ dùng đại số tuyến tính. Chứng minh này đếm các đơn thức, và nên xem nó là bước thứ hai của một phương pháp. Bước thứ nhất là một định lý về các nghiệm của một đa thức, và ta bắt đầu với định lý này. @sec:capm-nullstellensatz chứng minh định lý đó và @sec:capm-regular-subgraph áp dụng nó cho đồ thị. Từ @sec:capm-slice-rank đến @sec:capm-sunflowers, ta đếm các đơn thức. @sec:capm-constructions và @sec:capm-limits nói về các cận dưới và về giới hạn của phương pháp, còn @sec:capm-computing có các chương trình.

::: check chk:capm-opening
1. Lá bài nào cùng với các lá bài $(0, 1, 2, 2)$ và $(1, 1, 0, 2)$ tạo thành một đường thẳng?
2. Không gian $\mathbb{F}_3^n$ có bao nhiêu đường thẳng? Cho biết con số đó với $n = 4$.
3. Trong @fig:capm-opening, hãy chọn hai điểm lớn trong ô vuông ở giữa. Điểm thứ ba của đường thẳng qua chúng nằm ở đâu?
:::
