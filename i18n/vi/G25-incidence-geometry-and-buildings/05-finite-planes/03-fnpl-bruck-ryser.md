---
title: "Định lý của Bruck và Ryser"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/03-fnpl-bruck-ryser.md
source_hash: "ba1c2016"
translator: agent
reviewed_by: ""
---

Theo @prop:fnpl-matrix, ma trận $A$ của một mặt phẳng cấp $n$ thỏa $A^{\mathsf T} A = n I + J$. Hãy đọc điều này như một khẳng định về các dạng toàn phương. Với một cột $x \in \mathbb{Q}^v$, đặt $y = A x$ và $w = x_1 + \dots + x_v$. Khi đó $y^{\mathsf T} y = x^{\mathsf T} A^{\mathsf T} A x = n \, x^{\mathsf T} x + (\mathbf{1}^{\mathsf T} x)^2$, nên
$$ y_1^2 + \dots + y_v^2 = n (x_1^2 + \dots + x_v^2) + w^2 . $$ {#eq:fnpl-forms}
Vế trái là một tổng các bình phương của các dạng tuyến tính có hệ số nguyên. Vậy $n$ nhân với một tổng của $v$ bình phương, cộng thêm một bình phương nữa, lại là một tổng của $v$ bình phương. Với hầu hết các $n$, đây không phải là một hạn chế. Với một số $n$, điều này không thể xảy ra, và lý do là số học của các tổng bình phương.

## Tổng các bình phương

Công cụ thứ nhất là một đồng nhất thức của Euler. Với $a_1, \dots, a_4$ và $b_1, \dots, b_4$ trong một vành giao hoán,
$$ \begin{aligned} (a_1^2 + a_2^2 + a_3^2 + a_4^2)(b_1^2 + b_2^2 + b_3^2 + b_4^2) = {} & (a_1 b_1 + a_2 b_2 + a_3 b_3 + a_4 b_4)^2 \\ & + (a_1 b_2 - a_2 b_1 + a_3 b_4 - a_4 b_3)^2 \\ & + (a_1 b_3 - a_3 b_1 + a_4 b_2 - a_2 b_4)^2 \\ & + (a_1 b_4 - a_4 b_1 + a_2 b_3 - a_3 b_2)^2 . \end{aligned} $$ {#eq:fnpl-euler}
Để kiểm tra đồng nhất thức này, hãy khai triển vế phải. Mỗi tích trong $16$ tích $a_i^2 b_j^2$ xuất hiện một lần. $24$ tích còn lại triệt tiêu theo từng cặp. Cùng phép tính đó với hai số hạng cho $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$.

::: lemma lem:fnpl-four-squares (Định lý bốn bình phương của Lagrange) {lean="none: Mathlib has the statement as Nat.sum_four_squares; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Mỗi số nguyên không âm là một tổng của bốn bình phương của các số nguyên.
:::

::: proof
Ta có $0 = 0^2 + 0^2 + 0^2 + 0^2$ và $1 = 1^2 + 0^2 + 0^2 + 0^2$. Theo @eq:fnpl-euler, tích của hai tổng bốn bình phương lại là một tổng bốn bình phương. Mỗi số nguyên $N \ge 2$ là một tích các số nguyên tố, nên chỉ cần xét một số nguyên tố $p$. Với $p = 2$, ta có $2 = 1^2 + 1^2 + 0^2 + 0^2$. Giả sử $p$ lẻ.

*Một bội của $p$.* $(p + 1)/2$ số $x^2$ với $0 \le x \le (p - 1)/2$ đôi một khác nhau modulo $p$. Thật vậy, $x^2 \equiv x'^2$ cho $p \mid (x - x')(x + x')$, và $0 < x + x' < p$ trừ khi $x = x' = 0$. Tương tự, $(p + 1)/2$ số $-1 - y^2$ với $0 \le y \le (p - 1)/2$ đôi một khác nhau modulo $p$. Gộp lại, đó là $p + 1$ số, nên có một số $x^2$ và một số $-1 - y^2$ bằng nhau modulo $p$. Vậy $x^2 + y^2 + 1^2 + 0^2 = m p$ với một số nguyên $m \ge 1$. Vì $x, y < p/2$, ta có $m p < p^2/4 + p^2/4 + 1 < p^2$, nên $m < p$.

*Xuống thang.* Cho $m$ là số nguyên dương nhỏ nhất sao cho $m p$ là một tổng của bốn bình phương, chẳng hạn $m p = x_1^2 + x_2^2 + x_3^2 + x_4^2$. Khi đó $m < p$. Giả sử $m > 1$. Nếu $m$ chẵn, thì số các $x_i$ lẻ là một số chẵn. Đánh số chúng sao cho $x_1 \equiv x_2$ và $x_3 \equiv x_4$ modulo $2$. Khi đó
$$ \frac{m}{2} p = \Big( \frac{x_1 + x_2}{2} \Big)^2 + \Big( \frac{x_1 - x_2}{2} \Big)^2 + \Big( \frac{x_3 + x_4}{2} \Big)^2 + \Big( \frac{x_3 - x_4}{2} \Big)^2 $$
là một tổng của bốn bình phương của các số nguyên, trái với cách chọn $m$. Nếu $m$ lẻ và $m \ge 3$, chọn $y_i \equiv x_i \pmod m$ với $|y_i| < m/2$. Khi đó $y_1^2 + \dots + y_4^2 \equiv x_1^2 + \dots + x_4^2 \equiv 0 \pmod m$, nên $y_1^2 + \dots + y_4^2 = m r$ với $0 \le r < m$, vì tổng này nhỏ hơn $4 \cdot m^2/4$. Nếu $r = 0$, thì mọi $y_i = 0$, nên $m$ chia hết mỗi $x_i$, và $m^2$ chia hết $m p$. Khi đó $m$ chia hết $p$, và điều này sai với $1 < m < p$. Vậy $1 \le r < m$. Theo @eq:fnpl-euler, với $a = x$ và $b = y$,
$$ m^2 p r = (m p)(m r) = z_1^2 + z_2^2 + z_3^2 + z_4^2 . $$
Modulo $m$, ta có thể thay mỗi $y_i$ bởi $x_i$. Khi đó $z_1 \equiv x_1^2 + \dots + x_4^2 \equiv 0$, và $z_2 \equiv x_1 x_2 - x_2 x_1 + x_3 x_4 - x_4 x_3 = 0$. Tương tự, $z_3 \equiv z_4 \equiv 0$. Vậy $p r = (z_1/m)^2 + \dots + (z_4/m)^2$ là một tổng của bốn bình phương của các số nguyên với $1 \le r < m$. Điều này trái với cách chọn $m$. Vậy $m = 1$.
:::

Công cụ thứ hai quyết định những số nguyên nào là tổng hai bình phương. Ở đây "số nguyên" và "số nguyên dương" khác nhau: $0 = 0^2 + 0^2$, nhưng $0$ không phải là một cấp.

::: lemma lem:fnpl-two-squares (Hai bình phương) {lean="none: this library has not stated it yet"}
1. Một số nguyên dương là tổng hai bình phương của các số nguyên khi và chỉ khi mỗi số nguyên tố $p \equiv 3 \pmod 4$ chia hết số đó một số chẵn lần.
2. Một số nguyên dương là tổng hai bình phương của các số hữu tỉ thì là tổng hai bình phương của các số nguyên.
:::

::: proof
*Một số nguyên tố $p \equiv 3 \pmod 4$.* Giả sử $p$ chia hết $a^2 + b^2$. Giả sử $p \nmid a$. Khi đó $c = b/a$ trong $\mathbb{F}_p$ thỏa $c^2 = -1$. Vậy $c^4 = 1$ và $c^2 \ne 1$, và $c$ có cấp $4$ trong nhóm $\mathbb{F}_p^\times$ cấp $p - 1$. Theo định lý Lagrange, $4$ chia hết $p - 1$, và điều này sai. Vậy $p \mid a$, và tương tự $p \mid b$. Khi đó $p^2$ chia hết $a^2 + b^2$, và $(a/p)^2 + (b/p)^2 = (a^2 + b^2)/p^2$. Lặp lại điều này cho đến khi $p$ không còn chia hết tổng. Vậy $p$ chia hết $a^2 + b^2$ một số chẵn lần, nếu $a^2 + b^2 \ne 0$.

*Phần 1.* Một chiều là đoạn vừa rồi. Ngược lại, cho $N > 0$ chứa mỗi số nguyên tố $p \equiv 3 \pmod 4$ một số chẵn lần. Khi đó $N = k^2 p_1 \cdots p_r$, trong đó các $p_i$ là các số nguyên tố đôi một khác nhau, mỗi số bằng $2$ hoặc $\equiv 1 \pmod 4$. Ở đây $2 = 1^2 + 1^2$, và mỗi số nguyên tố $p \equiv 1 \pmod 4$ là tổng hai bình phương theo @thm:ufd-two-squares. Đồng nhất thức $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$ làm cho tích $p_1 \cdots p_r$ là một tổng $a^2 + b^2$, với $1 = 1^2 + 0^2$ khi $r = 0$. Khi đó $N = (k a)^2 + (k b)^2$.

*Phần 2.* Cho $N = (a/c)^2 + (b/c)^2$ với các số nguyên $a, b$ và $c \ge 1$. Khi đó $c^2 N = a^2 + b^2$. Theo đoạn đầu tiên, mỗi số nguyên tố $p \equiv 3 \pmod 4$ chia hết $c^2 N$ một số chẵn lần, và cũng chia hết $c^2$ một số chẵn lần. Vậy số nguyên tố đó chia hết $N$ một số chẵn lần, và theo phần 1, $N$ là tổng hai bình phương của các số nguyên.
:::

## Định lý

Bruck và Ryser đã chứng minh định lý sau năm 1949 [@bruck1949]. Trong bài báo của hai ông, đó là Định lý 1, dưới dạng sau. Giả sử $n \equiv 1$ hoặc $2 \pmod 4$, và giả sử phần không có ước chính phương của $n$ có một ước nguyên tố dạng $4 k + 3$. Khi đó không có mặt phẳng xạ ảnh nào cấp $n$. Theo @lem:fnpl-two-squares, đây là khẳng định dưới đây. Chứng minh của hai ông dùng lý thuyết của Minkowski và Hasse về các dạng toàn phương hữu tỉ. Moorhouse đưa ra một chứng minh theo tinh thần này dưới dạng Định lý 14.1 trong các bài giảng của ông, và ông nói rằng các chứng minh sơ cấp hơn đã xuất hiện về sau [@moorhouse2007]. Chứng minh dưới đây thuộc loại sơ cấp: chứng minh chỉ cần @lem:fnpl-four-squares và @lem:fnpl-two-squares.

Trước chứng minh, đây là kế hoạch của chứng minh.

1. Đồng nhất thức @eq:fnpl-forms đúng với mọi $x$ hữu tỉ, với $v = n^2 + n + 1$ biến.
2. Với $n \equiv 1, 2 \pmod 4$, thêm một biến nữa làm cho số biến là một bội của $4$, và @eq:fnpl-euler biến $n$ nhân với một tổng các bình phương thành một tổng các bình phương.
3. Ta gán cho các biến các giá trị hữu tỉ lần lượt từng biến một, sao cho các bình phương ở hai vế triệt tiêu theo từng cặp.
4. Còn lại một phương trình $n \alpha^2 = 1 + \beta^2$, và @lem:fnpl-two-squares làm cho $n$ là tổng hai bình phương của các số nguyên.

::: theorem thm:fnpl-bruck-ryser (Bruck và Ryser) {lean="none: Mathlib has no theorem on the orders of planes; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Giả sử $n \equiv 1$ hoặc $2 \pmod 4$. Nếu có một mặt phẳng xạ ảnh cấp $n$, thì $n$ là tổng hai bình phương của các số nguyên.
:::

Đây là **định lý Bruck-Ryser**.

::: proof
*Bước 1.* Cho $A$ là ma trận liên thuộc của mặt phẳng, và đặt $v = n^2 + n + 1$. Với $n \equiv 1 \pmod 4$, ta được $v \equiv 1 + 1 + 1 = 3$, và với $n \equiv 2 \pmod 4$, ta được $v \equiv 4 + 2 + 1 \equiv 3 \pmod 4$. Vậy $v + 1$ chia hết cho $4$. Ta lấy $v + 1$ biến hữu tỉ $x_1, \dots, x_{v+1}$. Đặt $y = A (x_1, \dots, x_v)^{\mathsf T}$ và $w = x_1 + \dots + x_v$. Ta cộng $n x_{v+1}^2$ vào cả hai vế của @eq:fnpl-forms và được
$$ y_1^2 + \dots + y_v^2 + n x_{v+1}^2 = n (x_1^2 + \dots + x_{v+1}^2) + w^2 . $$

*Bước 2.* Theo @lem:fnpl-four-squares, có các số nguyên với $n = a_1^2 + a_2^2 + a_3^2 + a_4^2$. Chia $x_1, \dots, x_{v+1}$ thành $(v + 1)/4$ khối gồm bốn biến. Với khối $b = (x_1, x_2, x_3, x_4)$, cho $z_1, \dots, z_4$ là bốn dạng tuyến tính trong các bình phương ở vế phải của @eq:fnpl-euler, và làm như vậy với mỗi khối. Khi đó $n (x_1^2 + \dots + x_{v+1}^2) = z_1^2 + \dots + z_{v+1}^2$. Ánh xạ $x \mapsto z$ là tuyến tính, và là đơn ánh, vì $z = 0$ cho $n \, x^{\mathsf T} x = 0$. Vậy ánh xạ này là một song ánh của $\mathbb{Q}^{v+1}$, và ta có thể lấy $z_1, \dots, z_{v+1}$ làm các biến hữu tỉ tự do. Khi đó mỗi $y_i$, $w$ và $x_{v+1}$ là một dạng tuyến tính theo các $z_k$ với hệ số hữu tỉ, và
$$ y_1^2 + \dots + y_v^2 + n x_{v+1}^2 = z_1^2 + \dots + z_{v+1}^2 + w^2 . $$ {#eq:fnpl-br-step}

*Bước 3.* Ta bỏ mỗi lần một bình phương ở mỗi vế. Viết $y_1 = c z_1 + (\text{một dạng theo } z_2, \dots, z_{v+1})$. Đặt $\varepsilon = 1$ nếu $c \ne 1$, và $\varepsilon = -1$ nếu $c = 1$. Điều kiện $y_1 = \varepsilon z_1$ được viết thành $(c - \varepsilon) z_1 = (\text{một dạng theo } z_2, \dots, z_{v+1})$, với $c - \varepsilon \ne 0$. Vậy điều kiện này được thỏa khi $z_1$ là một dạng tuyến tính hữu tỉ xác định theo $z_2, \dots, z_{v+1}$. Ta thay $z_1$ bởi dạng này ở mọi chỗ. Khi đó $y_1^2 = z_1^2$, và @eq:fnpl-br-step trở thành
$$ y_2^2 + \dots + y_v^2 + n x_{v+1}^2 = z_2^2 + \dots + z_{v+1}^2 + w^2 $$
với mọi $z_2, \dots, z_{v+1}$ hữu tỉ, trong đó bây giờ mọi dạng đều theo các biến này. Ta lặp lại điều này cho $y_2$ và $z_2$, và cứ thế, cho tới $y_v$ và $z_v$. Mỗi bước đều làm được, vì hệ số $c - \varepsilon$ của bước đó khác $0$.

*Bước 4.* Sau $v$ bước, chỉ còn $z_{v+1}$ là tự do, và $x_{v+1} = \alpha z_{v+1}$ và $w = \beta z_{v+1}$ với $\alpha$ và $\beta$ hữu tỉ. Đồng nhất thức là $n x_{v+1}^2 = z_{v+1}^2 + w^2$. Với $z_{v+1} = 1$, đồng nhất thức cho $n \alpha^2 = 1 + \beta^2$. Vế phải ít nhất là $1$, nên $\alpha \ne 0$, và
$$ n = \Big( \frac{1}{\alpha} \Big)^2 + \Big( \frac{\beta}{\alpha} \Big)^2 . $$
Vậy $n$ là tổng hai bình phương của các số hữu tỉ, và theo @lem:fnpl-two-squares, $n$ là tổng hai bình phương của các số nguyên.
:::

Chứng minh không bao giờ cần biết $A$. Chứng minh chỉ dùng sự tồn tại của một ma trận với $A^{\mathsf T} A = n I + J$. Đây là lý do chứng minh ngắn, và cũng là lý do chứng minh không thể thấy gì hơn số học của $n$.

::: example ex:fnpl-br-six (Không có mặt phẳng cấp 6)
Cho $n = 6$. Khi đó $v = 43$, và với $x_{44}$, có $44 = 4 \cdot 11$ biến. Chương trình viết $6 = 0^2 + 1^2 + 1^2 + 2^2$. Với $a = (0, 1, 1, 2)$, các dạng của khối thứ nhất là
$$ \begin{aligned} z_1 &= x_2 + x_3 + 2 x_4, & z_2 &= -x_1 - 2 x_3 + x_4, \\ z_3 &= -x_1 + 2 x_2 - x_4, & z_4 &= -2 x_1 - x_2 + x_3 . \end{aligned} $$
Bạn có thể kiểm tra rằng $z_1^2 + z_2^2 + z_3^2 + z_4^2 = 6 (x_1^2 + x_2^2 + x_3^2 + x_4^2)$: mỗi $x_i^2$ nhận hệ số $1 + 1 + 4 = 6$, và các số hạng chéo triệt tiêu. Mười khối còn lại dùng cùng các dạng đó. Sau $43$ bước của chứng minh, ta sẽ có $6 \alpha^2 = 1 + \beta^2$ với $\alpha$ và $\beta$ hữu tỉ. Khi đó $6$ là tổng hai bình phương của các số hữu tỉ. Nhưng $6 = 2 \cdot 3$ chứa số nguyên tố $3 \equiv 3 \pmod 4$ đúng một lần, nên theo @lem:fnpl-two-squares, $6$ không phải là tổng hai bình phương của các số nguyên, và cũng không phải là tổng hai bình phương của các số hữu tỉ. Vậy không có mặt phẳng cấp $6$.
:::

Với $n = 10$, cùng các bước đó kết thúc với $10 = 3^2 + 1^2$, và điều này đúng. Vậy định lý không cho thông tin nào về cấp $10$.

::: corollary cor:fnpl-excluded (Các cấp bị loại trừ) {lean="none: this library has not stated it yet"}
1. Không có mặt phẳng xạ ảnh cấp $n$ với $n \equiv 6 \pmod 8$.
2. Trong các cấp $2 \le n \le 40$, định lý của Bruck và Ryser loại trừ đúng $6$, $14$, $21$, $22$, $30$, $33$ và $38$.
:::

::: proof
*Phần 1.* Cho $n \equiv 6 \pmod 8$. Khi đó $n \equiv 2 \pmod 4$. Mỗi bình phương là $0$, $1$ hoặc $4$ modulo $8$, nên một tổng hai bình phương là $0$, $1$, $2$, $4$ hoặc $5$ modulo $8$, không bao giờ là $6$. Vậy $n$ không phải là tổng hai bình phương, và @thm:fnpl-bruck-ryser loại trừ $n$.

*Phần 2.* Định lý chỉ nói về $n \equiv 1, 2 \pmod 4$. Từ $2$ đến $40$, đó là $2$, $5$, $6$, $9$, $10$, $13$, $14$, $17$, $18$, $21$, $22$, $25$, $26$, $29$, $30$, $33$, $34$, $37$, $38$. Mười hai số trong số đó là tổng hai bình phương: $2 = 1 + 1$, $5 = 4 + 1$, $9 = 9 + 0$, $10 = 9 + 1$, $13 = 9 + 4$, $17 = 16 + 1$, $18 = 9 + 9$, $25 = 25 + 0$, $26 = 25 + 1$, $29 = 25 + 4$, $34 = 25 + 9$ và $37 = 36 + 1$. Vậy định lý không loại trừ các số này. Các số còn lại là $6 = 2 \cdot 3$, $14 = 2 \cdot 7$, $21 = 3 \cdot 7$, $22 = 2 \cdot 11$, $30 = 2 \cdot 3 \cdot 5$, $33 = 3 \cdot 11$ và $38 = 2 \cdot 19$. Mỗi số chứa một số nguyên tố $\equiv 3 \pmod 4$ đúng một lần, nên theo @lem:fnpl-two-squares, số đó không phải là tổng hai bình phương, và định lý loại trừ số đó. Chương trình tìm được cùng danh sách này, và cho tới $60$, chương trình thêm $42$, $46$, $54$ và $57$.
:::

@fig:fnpl-orders cho thấy mọi cấp cho tới $40$. Các lũy thừa của số nguyên tố có mặt phẳng. Định lý loại trừ bảy cấp. Với cấp $10$, cuộc tìm kiếm bằng máy tính của @sec:fnpl-ten chỉ ra rằng không có mặt phẳng nào. Với mười hai cấp $12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39, 40$, tính đến ngày 2026-12-31 chưa ai biết có một mặt phẳng hay không. @sec:fnpl-small trở lại các câu hỏi còn mở này.

::: figure fig:fnpl-orders {fig=g25-fnpl-orders width=0.95}
Các cấp từ $2$ đến $40$. Một ô được tô đầy là một lũy thừa của số nguyên tố, và mặt phẳng của cấp đó là $\mathbf{P}^2(\mathbb{F}_q)$. Một dấu chéo đánh dấu một cấp mà định lý của Bruck và Ryser loại trừ. Cấp $10$, có một vòng tròn, bị loại trừ bởi một cuộc tìm kiếm bằng máy tính. Các ô trắng là các cấp mà câu hỏi còn mở tính đến ngày 2026-12-31.
:::

::: check chk:fnpl-bruck-ryser
1. Viết $15$ và $28$ thành tổng của bốn bình phương.
2. Định lý có loại trừ $n = 45$ không? Còn $n = 49$? Còn $n = 62$?
3. Chứng minh dùng điều kiện $n \equiv 1$ hoặc $2 \pmod 4$ ở đâu?
:::
