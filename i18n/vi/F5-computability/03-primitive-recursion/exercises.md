---
title: Bài tập
source: content/F5-computability/03-primitive-recursion/exercises.md
source_hash: "c85b1460"
translator: agent
reviewed_by: ""
---

::: exercise exr:prec-pred {level=1}
1. Chứng tỏ rằng $\operatorname{pred}$ không là một hàm hợp chỉ của các hàm ban đầu. (Dùng điều mà @sec:prec-initial nói về những hàm hợp như vậy.)
2. Tính giá trị của hạng thức $\operatorname{pred} = \operatorname{Rec}(0, \operatorname{proj}^2_1)$ tại $3$ bằng cách khai triển phép đệ quy, và đếm các lời gọi theo nghĩa của @alg:prec-eval.
:::

::: exercise exr:prec-ackermann-hand {level=1}
Tính $A(1, 3)$ và $A(2, 2)$ từ @eq:prec-ackermann, ghi lại mỗi lần dùng một đẳng thức. Đối chiếu kết quả với $A(1, n) = n + 2$ và $A(2, n) = 2n + 3$.
:::

::: exercise exr:prec-loop-monus {level=1}
Viết các chương trình LOOP cho $\operatorname{sg}(x)$, có độ sâu $1$, và cho $x \mathbin{\dot -} y$, có độ sâu $2$. Chạy chương trình thứ hai trên $5, 2$ và trên $2, 5$.
:::

::: exercise exr:prec-divides {level=2}
Chứng tỏ theo hai cách rằng vị từ $x \mid y$, “$x$ chia hết $y$”, là đệ quy nguyên thủy: bằng một lượng từ tồn tại bị chặn, và bằng $\operatorname{rem}$. Chú ý trường hợp $x = 0$, khi $0 \mid y$ đúng khi $y = 0$, và kiểm tra rằng hai cách cho cùng kết quả ở đó.
:::

::: exercise exr:prec-prime-bound {level=2}
1. Chứng minh rằng $p_{n + 1} \le p_0 p_1 \cdots p_n + 1$, và suy ra $p_n \le 2^{2^n}$.
2. Dùng phần 1 để định nghĩa $p_n$ bằng một phép cực tiểu hóa bị chặn duy nhất, không dùng phép đệ quy của @prop:prec-nth-prime. (Gợi ý: $p_n$ là số nguyên tố có đúng $n$ số nguyên tố nhỏ hơn nó.)
:::

::: exercise exr:prec-row-three {level=2}
Chứng minh rằng $A(3, n) = 2^{n + 3} - 3$ với mọi $n$.
:::

::: exercise exr:prec-ackermann-rows {level=2}
Cho $2 \uparrow\uparrow k$ là tháp gồm $k$ số hai, $2 \uparrow\uparrow 1 = 2$ và $2 \uparrow\uparrow (k + 1) = 2^{2 \uparrow\uparrow k}$.

1. Chứng minh rằng $A(4, n) = 2 \uparrow\uparrow (n + 3) - 3$.
2. $A(4, 2)$ có bao nhiêu chữ số thập phân?
:::

::: exercise exr:prec-fibonacci {level=2}
Định nghĩa các số Fibonacci bằng đệ quy theo toàn bộ giá trị trước: cho bước $g$ của @eq:prec-course-of-values, và tính $\overline{F}(4)$ dưới dạng một danh sách. So sánh với cặp $a, b$ của @sec:prec-course-of-values: định nghĩa nào trong hai định nghĩa mang nhiều thông tin hơn từ một bước sang bước tiếp theo?
:::

::: exercise exr:prec-rows-pr {level=2}
1. Chứng minh rằng với mỗi $m$ cố định, hàng $n \mapsto A(m, n)$ là đệ quy nguyên thủy, bằng quy nạp theo $m$ với @eq:prec-ackermann-iterate.
2. Chứng minh cho một hạng thức $t_m$ cho mỗi hàng. Tại sao điều này không chứng tỏ rằng $A$ là đệ quy nguyên thủy?
:::

::: exercise exr:prec-ackermann-steps {level=2}
Cho $N(m, n)$ là số bước của @alg:prec-ackermann, với phép đệ quy của @sec:prec-ackermann. Chứng minh rằng $N(1, n) = 2n + 2$ và $N(2, n) = 2n^2 + 7n + 5$, và đối chiếu đẳng thức thứ hai với bảng ở đó.
:::

::: exercise exr:prec-diagonal-max {level=2}
Cho $f_0, f_1, \dots$ là danh sách của @thm:prec-diagonal và $D(x) = \max_{e \le x} f_e(x) + 1$.

1. Chứng tỏ rằng $D$ là toàn phần và tính được, và rằng với mọi hàm đệ quy nguyên thủy một biến $f$ có một $e$ với $D(x) > f(x)$ với mọi $x \ge e$.
2. Suy ra rằng $D$ không là đệ quy nguyên thủy. Lập luận này giống với chứng minh nào trong hai chứng minh của chương này, chứng minh bằng sự tăng trưởng hay chứng minh bằng đường chéo?
:::

::: exercise exr:prec-loop-depth-one {level=3}
Chứng minh rằng với mọi chương trình LOOP $P$ có độ sâu nhiều nhất $1$ có một hằng số $c$ sao cho hàm $f$ mà $P$ tính thỏa $f(x) \le c\,(\max x + 1)$ với mọi $x$. (Chứng tỏ rằng mọi thanh ghi nằm dưới một cận như vậy trong suốt lần chạy.) Suy ra rằng không chương trình nào có độ sâu $1$ tính $x \cdot y$.
:::

::: exercise exr:prec-loop-while {level=3}
1. Thêm vào các chương trình LOOP các lệnh $R_i \leftarrow R_i \mathbin{\dot -} 1$ và $\mathrm{IF}\ R_i = 0\ \mathrm{THEN}\ Q\ \mathrm{END}$. Chứng tỏ rằng các chương trình mới không tính thêm hàm nào, bằng cách biến mỗi lệnh mới thành một chương trình LOOP.
2. Thay vào đó, thêm lệnh $\mathrm{WHILE}\ R_i \ne 0\ \mathrm{DO}\ Q\ \mathrm{END}$, lệnh này chạy $Q$ chừng nào $R_i \ne 0$, và đọc lại $R_i$ trước mỗi lượt. Chứng tỏ rằng có một chương trình với một WHILE tính $A$, và có một chương trình với một WHILE không dừng.
:::

::: exercise exr:prec-ackermann-graph {level=3}
*Đồ thị* của $A$ là vị từ $A(m, n) = v$ của $m, n, v$. Chứng minh rằng nó là đệ quy nguyên thủy, dù $A$ không là đệ quy nguyên thủy.

1. Với một ngăn xếp $a_1, \dots, a_j, b$ của @alg:prec-ackermann, với $b$ ở đỉnh, cho *giá trị* của nó là $A(a_1, A(a_2, \dots A(a_j, b) \dots))$. Chứng tỏ rằng một bước không thay đổi giá trị, và giá trị ít nhất là $b + j$.
2. Suy ra rằng trong lần chạy trên $m, n$ với $A(m, n) = v$, mọi ngăn xếp có nhiều nhất $v + 1$ số, mỗi số nhiều nhất là $\max(m, v)$, và lần chạy cần nhiều nhất $K(m, v) = (v + 1)^2 (m + 1)^{v}$ bước.
3. Chứng tỏ rằng hàm chạy $t$ bước của @alg:prec-ackermann trên một ngăn xếp đã mã hóa là đệ quy nguyên thủy, và hoàn thành chứng minh.
4. Tại sao điều này không cho phép bạn tính $A(m, n)$ bằng một phép tìm kiếm bị chặn cho $v$?
:::

::: exercise exr:prec-ackermann1928 {level=4 source=ackermann1928}
Đọc bài báo của Ackermann [@ackermann1928]. Hàm $\varphi(a, b, n)$ của ông có ba đối số: $\varphi(a, b, 0) = a + b$, và mỗi mức $n + 1$ lặp lại mức $n$.

1. Viết các đẳng thức của ông, và kiểm tra rằng các mức $n = 1$ và $n = 2$ là $a \cdot b$ và $a^b$. Mức $n = 3$ là gì?
2. Tìm chỗ ông chứng minh rằng $\varphi$ không thể được định nghĩa bằng các phép đệ quy của chương này, và so sánh kế hoạch chứng minh của ông với kế hoạch của @thm:prec-ackermann-dominates.
:::

::: exercise exr:prec-peter1935 {level=4 source=peter1935}
Đọc bài báo của Péter [@peter1935] và bài báo của Robinson [@robinson1948].

1. Hàm hai đối số của Péter không hoàn toàn là hàm $A$ của @def:prec-ackermann. Robinson đã đơn giản hóa những gì?
2. Péter cũng ra khỏi lớp bằng một lập luận đường chéo, bên cạnh lập luận bằng sự tăng trưởng. So sánh lập luận đường chéo của bà với @thm:prec-diagonal.
:::

::: exercise exr:prec-compute {level=2 compute=true}
Dùng gói Go `examples/F5/prec`, với `go test ./F5/prec` từ `examples`, hoặc chương trình của riêng bạn.

1. Với $m \le 3$ và $n \le 6$, kiểm tra rằng `AckStack` trả về $A(m, n)$ trong $N(m, n)$ bước, và rằng với $m \ge 1$ ngăn xếp cao nhất chứa $A(m, n)$ số. Chiều cao bằng bao nhiêu khi $m = 0$?
2. Chạy `AckStack(4, 1, nil)` và đo thời gian. Chứng tỏ rằng một bước tăng số lớn nhất trên ngăn xếp nhiều nhất $1$, và suy ra rằng lần chạy trên $4, 2$ cần ít nhất $2^{65\,536} - 7$ bước.
3. Tính giá trị $\operatorname{mult}(3, 4)$ và $4!$ bằng `Eval`, và kiểm tra các số đếm $2 + y(3x + 5)$ và $178$ của @sec:prec-recursion.
:::

::: exercise exr:prec-lean {level=2 lean=true}
Mathlib định nghĩa hàm Ackermann-Péter là `ack`, với các bổ đề `ack_one`, `ack_two` và `ack_three` cho các hàng đầu tiên, và chứng minh `exists_lt_ack_of_nat_primrec`, dạng của @thm:prec-ackermann-dominates cho các hàm một biến. Chứng minh `ack 3 2 = 29` trong Lean từ `ack_three`. Đọc phát biểu của `exists_lt_ack_of_nat_primrec` và so sánh nó với @thm:prec-ackermann-dominates.
:::

::: lean exr:prec-lean
:::
