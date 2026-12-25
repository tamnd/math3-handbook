---
title: "Đối ngẫu cho bài toán quy hoạch tuyến tính"
source: content/C4-optimization/05-linear-programming/06-lpsx-duality.md
source_hash: "85745b5b"
translator: agent
reviewed_by: ""
---

Chương 4 đã viết bài toán đối ngẫu của một bài toán quy hoạch tuyến tính (@eq:ldual-lp-dual) và chứng minh đối ngẫu yếu cho nó. Đối ngẫu mạnh đến từ điều kiện Slater, hoặc từ nhận xét rằng các ràng buộc afin chỉ cần một điểm chấp nhận được. Mục này chứng minh đối ngẫu mạnh cho bài toán quy hoạch tuyến tính một cách trực tiếp, hai lần: một lần từ bổ đề Farkas và một lần từ bảng đơn hình cuối cùng của phương pháp đơn hình. Chứng minh thứ hai tính ra nghiệm đối ngẫu.

## Bài toán đối ngẫu

::: definition def:lpsx-dual (Bài toán đối ngẫu của một bài toán quy hoạch tuyến tính)
Bài toán đối ngẫu của bài toán @eq:lpsx-standard là
$$ \text{cực đại hóa } \ \langle b, y \rangle \quad \text{với ràng buộc} \quad A^{\mathsf T} y \le c , \qquad y \in \mathbb{R}^m . $$ {#eq:lpsx-dual}
Khi đó bài toán @eq:lpsx-standard được gọi là bài toán gốc. Giá trị của nó là $p^*$, và giá trị của bài toán đối ngẫu là $d^*$, với $d^* = -\infty$ nếu bài toán đối ngẫu không chấp nhận được.
:::

::: lean def:lpsx-dual
:::

Bài toán đối ngẫu có một biến cho mỗi phương trình của bài toán gốc và một ràng buộc cho mỗi biến của bài toán gốc. Với một bài toán có bất đẳng thức, cách ghép cặp này vẫn đúng. Bài toán gốc và bài toán đối ngẫu
$$ \begin{gathered} \text{cực tiểu hóa } \langle c, x \rangle \ \text{ với ràng buộc } \ Ax \ge b , \ x \ge 0 \\ \text{và} \qquad \text{cực đại hóa } \langle b, y \rangle \ \text{ với ràng buộc } \ A^{\mathsf T} y \le c , \ y \ge 0 \end{gathered} $$ {#eq:lpsx-dual-inequality}
là một cặp, vì các biến bù của $Ax - s = b$ thêm các cột $-e_i$ vào ma trận, và các ràng buộc $-y_i \le 0$ của chúng cho $y \ge 0$. Tổng quát, các quy tắc như sau, cho một bài toán gốc cực tiểu hóa.

| Bài toán gốc | Bài toán đối ngẫu |
|---|---|
| ràng buộc $\langle a_i, x \rangle = b_i$ | biến $y_i$ tự do |
| ràng buộc $\langle a_i, x \rangle \ge b_i$ | biến $y_i \ge 0$ |
| ràng buộc $\langle a_i, x \rangle \le b_i$ | biến $y_i \le 0$ |
| biến $x_j \ge 0$ | ràng buộc $\langle A_j, y \rangle \le c_j$ |
| biến $x_j$ tự do | ràng buộc $\langle A_j, y \rangle = c_j$ |
| biến $x_j \le 0$ | ràng buộc $\langle A_j, y \rangle \ge c_j$ |

Ở đây $a_i$ là hàng $i$ và $A_j$ là cột $j$ của $A$. Mỗi quy tắc suy ra từ @def:lpsx-dual sau các phép chuyển đổi của @sec:lpsx-programs. Bài toán đối ngẫu của bài toán đối ngẫu là bài toán gốc: viết @eq:lpsx-dual thành "cực tiểu hóa $\langle -b, y \rangle$ với ràng buộc $-A^{\mathsf T} y \ge -c$, $y$ tự do", và bảng cho "cực đại hóa $\langle -c, x \rangle$ với ràng buộc $-Ax = -b$, $x \ge 0$".

::: proposition prop:lpsx-weak-duality (Đối ngẫu yếu)
Nếu $x$ chấp nhận được với @eq:lpsx-standard và $y$ chấp nhận được với @eq:lpsx-dual, thì
$$ \langle c, x \rangle - \langle b, y \rangle = \sum_{j=1}^n x_j \, (c - A^{\mathsf T} y)_j \ge 0 . $$ {#eq:lpsx-gap}
Vậy $d^* \le p^*$.
:::

::: proof
Vì $Ax = b$, $\langle b, y \rangle = \langle Ax, y \rangle = \langle x, A^{\mathsf T} y \rangle$, từ đó có đẳng thức. Mỗi số hạng là tích của hai số $\ge 0$.
:::

::: lean prop:lpsx-weak-duality
:::

Đây là một trường hợp riêng của @thm:ldual-weak, với chứng minh một dòng. Số @eq:lpsx-gap là khe đối ngẫu của cặp $x, y$.

## Định lý đối ngẫu

::: theorem thm:lpsx-duality (Định lý đối ngẫu của quy hoạch tuyến tính) {lean="none: Mathlib không có định lý đối ngẫu cho quy hoạch tuyến tính và không có chứng minh rằng một nón sinh hữu hạn là đóng"}
Nếu bài toán gốc @eq:lpsx-standard có giá trị tối ưu hữu hạn $p^*$, thì bài toán đối ngẫu @eq:lpsx-dual có một nghiệm tối ưu, và $d^* = p^*$. Cả hai giá trị tối ưu đều đạt được.
:::

Đây là **định lý đối ngẫu của quy hoạch tuyến tính**. Nó không cần điều kiện kiểu Slater nào. J. von Neumann đã mô tả nó cho Dantzig năm 1947, và chứng minh được công bố đầu tiên là của D. Gale, H. Kuhn và A. Tucker [@gale1951].

::: proof
*Từ bổ đề Farkas.* Theo đối ngẫu yếu, chỉ cần tìm một $y$ với $A^{\mathsf T} y \le c$ và $\langle b, y \rangle \ge p^*$. Giả sử không có $y$ nào như vậy. Khi đó hệ $M y \le h$ với
$$ M = \begin{pmatrix} A^{\mathsf T} \\ -b^{\mathsf T} \end{pmatrix} , \qquad h = \begin{pmatrix} c \\ -p^* \end{pmatrix} $$
vô nghiệm, và theo @cor:cvxs-farkas-inequalities tồn tại $x \in \mathbb{R}^n$ và $t \in \mathbb{R}$ với $x \ge 0$, $t \ge 0$, $Ax - tb = 0$ và $\langle c, x \rangle - t p^* < 0$. Nếu $t > 0$, thì $x / t$ chấp nhận được với bài toán gốc với chi phí $\langle c, x \rangle / t < p^*$, điều này không thể xảy ra. Nếu $t = 0$, thì $Ax = 0$, $x \ge 0$ và $\langle c, x \rangle < 0$. Vì $p^*$ hữu hạn, bài toán gốc có một điểm chấp nhận được $x_0$, và $x_0 + \lambda x$ chấp nhận được với mọi $\lambda \ge 0$, với chi phí dần tới $-\infty$. Điều này cũng không thể xảy ra. Vậy $y$ tồn tại, và nó tối ưu với bài toán đối ngẫu với $\langle b, y \rangle = p^*$. Bài toán gốc đạt $p^*$ theo @thm:lpsx-fundamental.

*Từ phương pháp đơn hình.* Chạy phương pháp hai pha với quy tắc Bland. Vì $p^*$ hữu hạn, @cor:lpsx-three-outcomes nói rằng nó kết thúc với một cơ sở tối ưu $B$, cho bài toán đã bỏ các hàng thừa. Đặt $y = A_B^{-\mathsf T} c_B$ là các nhân tử của $B$, với $A_B$ lấy từ các hàng ban đầu của $A$, và đặt $y_i = 0$ với mỗi hàng $i$ đã bị xóa. Các chi phí rút gọn $c - A^{\mathsf T} y$ đều $\ge 0$ ở bước 1 của @alg:lpsx-tableau, nên $y$ chấp nhận được với bài toán đối ngẫu. Giá trị của nó là $\langle b, y \rangle = \langle c_B, x_B \rangle = p^*$, như trong chứng minh của @prop:lpsx-cost-identity. Theo đối ngẫu yếu, $y$ tối ưu.
:::

Chứng minh thứ hai nói nhiều hơn: nghiệm đối ngẫu tối ưu có thể đọc ra từ bảng đơn hình cuối cùng. Trong @eq:lpsx-diet-standard, cột của biến thặng dư $s_i$ là $-e_i$ với chi phí $0$, nên chi phí rút gọn của nó là $\bar c_{s_i} = 0 - \langle y, -e_i \rangle = y_i$. Hàng cuối của @fig:lpsx-tableau có các phần tử $1$, $1$ và $0$ dưới $s_1$, $s_2$ và $s_3$, và do đó $y = (1, 1, 0)$. Đây là các nhân tử của phần mở đầu và của Chương 4.

## Điều kiện bù và bốn trường hợp

::: proposition prop:lpsx-complementary-slackness (Điều kiện bù) {lean="none: chiều đi từ tính tối ưu cần định lý đối ngẫu, mà Mathlib không có"}
Cho $x$ chấp nhận được với @eq:lpsx-standard và $y$ chấp nhận được với @eq:lpsx-dual. Khi đó $x$ và $y$ cùng tối ưu khi và chỉ khi
$$ x_j \, (c - A^{\mathsf T} y)_j = 0 \quad \text{với mọi } j . $$ {#eq:lpsx-complementary}
Với cặp @eq:lpsx-dual-inequality, điều kiện là $x_j (c - A^{\mathsf T} y)_j = 0$ với mọi $j$ và $y_i (Ax - b)_i = 0$ với mọi $i$.
:::

::: proof
Nếu cả hai đều tối ưu, thì $\langle c, x \rangle = p^* = d^* = \langle b, y \rangle$ theo @thm:lpsx-duality, nên tổng @eq:lpsx-gap bằng $0$. Các số hạng của nó đều $\ge 0$, nên mỗi số hạng bằng $0$. Ngược lại, nếu mỗi số hạng bằng $0$, thì $\langle c, x \rangle = \langle b, y \rangle$, và theo đối ngẫu yếu không có $x'$ chấp nhận được nào có chi phí nhỏ hơn $\langle b, y \rangle$ và không có $y'$ chấp nhận được nào cho giá trị lớn hơn $\langle c, x \rangle$. Với cặp có bất đẳng thức, áp dụng điều này cho dạng chuẩn với các biến thặng dư $s = Ax - b$, mà chi phí rút gọn của chúng là $y_i$.
:::

Đây là [[complementary-slackness|điều kiện bù]] của Chương 3, cho bài toán quy hoạch tuyến tính. Nói bằng lời: một biến gốc dương có ràng buộc đối ngẫu chặt, và một ràng buộc đối ngẫu không chặt có biến gốc bằng $0$. Với bài toán khẩu phần, $x = (1, 2)$ làm nhu cầu thứ ba không chặt, $x_1 + 3x_2 = 7 > 6$, và quả thật $y_3 = 0$. Cả $x_1$ và $x_2$ đều dương, và cả hai ràng buộc đối ngẫu đều chặt: $2 + 1 + 0 = 3$ và $1 + 1 + 0 = 2$. Kiểm tra điều kiện bù là cách nhanh nhất để xác nhận một cặp đoán được. @fig:lpsx-duality cho thấy một cặp bài toán nhỏ với cả hai tập chấp nhận được.

::: figure fig:lpsx-duality {fig=c4-lpsx-duality width=0.95}
Một cặp bài toán đối ngẫu. (a) Bài toán gốc: cực tiểu hóa $2x_1 + 3x_2$ với ràng buộc $x_1 + x_2 \ge 2$, $x_1 + 3x_2 \ge 3$ và $x \ge 0$. Tập chấp nhận được của nó không bị chặn, và đường nét đứt của chi phí $\frac92$ tiếp xúc với nó tại $(\frac32, \frac12)$. (b) Bài toán đối ngẫu: cực đại hóa $2y_1 + 3y_2$ với ràng buộc $y_1 + y_2 \le 2$, $y_1 + 3y_2 \le 3$ và $y \ge 0$. Đường nét đứt của giá trị $\frac92$ tiếp xúc với tập chấp nhận được của nó tại $(\frac32, \frac12)$. Cả hai giá trị đều bằng $\frac92$, và bốn điều kiện bù đều thỏa mãn.
:::

::: proposition prop:lpsx-four-cases (Bốn trường hợp) {lean="none: chứng minh cần định lý đối ngẫu, mà Mathlib không có"}
Với một bài toán gốc @eq:lpsx-standard và bài toán đối ngẫu @eq:lpsx-dual của nó, đúng một trong các điều sau xảy ra.

1. Cả hai có nghiệm tối ưu, và $p^* = d^*$.
2. Bài toán gốc không bị chặn, $p^* = -\infty$, và bài toán đối ngẫu không chấp nhận được.
3. Bài toán đối ngẫu không bị chặn, $d^* = +\infty$, và bài toán gốc không chấp nhận được.
4. Cả hai đều không chấp nhận được.
:::

::: proof
Nếu $p^*$ hữu hạn, trường hợp 1 xảy ra theo @thm:lpsx-duality. Nếu $p^* = -\infty$, thì không có $y$ nào chấp nhận được với bài toán đối ngẫu, vì mỗi $y$ chấp nhận được sẽ cho cận $\langle b, y \rangle \le p^*$. Đây là trường hợp 2. Nếu bài toán gốc không chấp nhận được và bài toán đối ngẫu chấp nhận được, thì $d^*$ không hữu hạn. Nếu không, @thm:lpsx-duality, áp dụng cho bài toán đối ngẫu, mà bài toán đối ngẫu của nó là bài toán gốc, sẽ cho một nghiệm tối ưu của bài toán gốc. Vậy $d^* = +\infty$, trường hợp 3. Còn lại là trường hợp 4.
:::

Cả bốn trường hợp đều xảy ra. Bài toán khẩu phần là trường hợp 1. Với trường hợp 2, lấy "cực tiểu hóa $-x_1$ với ràng buộc $x_1 - x_2 = 0$, $x \ge 0$": các điểm $(t, t)$ có chi phí $-t$, và các ràng buộc đối ngẫu $y \le -1$ và $-y \le 0$ mâu thuẫn nhau. Trường hợp 3 là trường hợp 2 với vai trò đổi chỗ. Với trường hợp 4, lấy các ràng buộc $x_1 - x_2 = 1$ và $-x_1 + x_2 = 1$ và chi phí $c = (-1, -1)$. Cộng hai phương trình lại được $0 = 2$. Cộng các ràng buộc đối ngẫu $y_1 - y_2 \le -1$ và $-y_1 + y_2 \le -1$ lại được $0 \le -2$.

## Giá ẩn

Nghiệm đối ngẫu đo xem chi phí tối ưu phụ thuộc vào $b$ như thế nào. Gọi $p^*(b)$ là giá trị tối ưu của @eq:lpsx-standard như một hàm của vế phải.

::: proposition prop:lpsx-shadow-prices (Giá ẩn) {lean="none: chứng minh cần định lý đối ngẫu và tính ổn định của một cơ sở tối ưu, mà Mathlib không có"}
1. Cho $B$ là một cơ sở tối ưu với vế phải $b$, với $x_B = A_B^{-1} b > 0$, và đặt $y = A_B^{-\mathsf T} c_B$. Khi đó $B$ vẫn tối ưu với mọi $b'$ gần $b$, và $p^*(b') = \langle b', y \rangle$. Nói riêng $\partial p^* / \partial b_i = y_i$.
2. Nếu tập chấp nhận được của bài toán đối ngẫu không rỗng, thì có hữu hạn điểm $y^1, \dots, y^k$ của nó sao cho $p^*(b) = \max_l \langle b, y^l \rangle$ với mọi $b$ có $p^*(b)$ hữu hạn. Vậy $p^*$ lồi và tuyến tính từng khúc ở đó.
:::

::: proof
1. Điểm $A_B^{-1} b'$ phụ thuộc liên tục vào $b'$, nên nó vẫn $> 0$ với $b'$ gần $b$, và $B$ là một cơ sở chấp nhận được với $b'$. Các chi phí rút gọn của nó không phụ thuộc vào $b'$, nên chúng vẫn $\ge 0$, và $B$ tối ưu. Chi phí của nó là $\langle c_B, A_B^{-1} b' \rangle = \langle y, b' \rangle$.
2. Theo @thm:lpsx-minkowski-weyl, tập chấp nhận được của bài toán đối ngẫu là $\operatorname{conv} \{ y^1, \dots, y^k \} + \operatorname{cone} \{ z^1, \dots, z^l \}$. Nếu $p^*(b)$ hữu hạn, thì theo @thm:lpsx-duality nó bằng giá trị lớn nhất của $\langle b, y \rangle$ trên tập này. Giá trị lớn nhất đó hữu hạn, nên $\langle b, z^j \rangle \le 0$ với mỗi $j$, và nó bằng $\max_l \langle b, y^l \rangle$. Giá trị lớn nhất của hữu hạn hàm tuyến tính là lồi và tuyến tính từng khúc.
:::

Các số $y_i$ là **giá ẩn** của các ràng buộc: $y_i$ là tốc độ tăng của chi phí tối ưu khi $b_i$ tăng. Đây là @thm:ldual-sensitivity cho bài toán quy hoạch tuyến tính, ở đó tốc độ này đúng trên cả một lân cận. Với bài toán khẩu phần, cho nhu cầu thứ nhất bằng $t$ thay cho $4$. Chi phí tối ưu là
$$ p^*(t) = \max \Big\{ 6 , \ t + 3 , \ \frac{7t + 6}{5} , \ \frac{3t}{2} \Big\} , $$
giá trị lớn nhất trên bốn điểm của tập chấp nhận được của bài toán đối ngẫu, $(0, 2, 0)$, $(1, 1, 0)$, $(\frac75, 0, \frac15)$ và $(\frac32, 0, 0)$. Giá ẩn của nhu cầu thứ nhất bằng $0$ với $t < 3$, nơi nhu cầu không chặt. Nó bằng $1$ trên $(3, \frac92)$, $\frac75$ trên $(\frac92, 12)$ và $\frac32$ với $t > 12$. Tại mỗi góc của đồ thị, cơ sở tối ưu thay đổi. @fig:lpsx-shadow cho thấy đồ thị, và @exr:ldual-diet-range đã tìm ra cùng hàm này ở Chương 4.

::: figure fig:lpsx-shadow {fig=c4-lpsx-shadow width=0.75}
Chi phí tối ưu của bài toán khẩu phần như một hàm của nhu cầu thứ nhất $t$. Nó bằng $6$ cho tới $t = 3$, rồi tăng với các độ dốc $1$, $\frac75$ và $\frac32$, với các góc tại $t = 3$, $\frac92$ và $12$. Tại $t = 4$ chi phí là $7$, và đoạn thẳng màu nhấn có độ dốc $1$ là giá ẩn $y_1 = 1$.
:::

Hàm này lồi, như phần 2 nói: các giá tăng khi nhu cầu tăng, vì mỗi đơn vị mới phải đến từ một hỗn hợp thực phẩm đắt hơn.

Bảng đơn hình còn cho một phương pháp thứ hai. Phương pháp đơn hình đối ngẫu làm việc với các cơ sở có chi phí rút gọn $\ge 0$, để $y$ chấp nhận được với bài toán đối ngẫu, trong khi một số $x_{B(i)}$ âm. Nó thực hiện phép xoay để loại bỏ các phần tử âm, và dừng khi $x_B \ge 0$. Đó là phương pháp đơn hình áp dụng cho bài toán đối ngẫu, trên cùng bảng đơn hình. Đó là phương pháp được ưu tiên sau khi thay đổi $b$ hoặc sau khi thêm một ràng buộc mới, vì cơ sở tối ưu cũ vẫn chấp nhận được với bài toán đối ngẫu; C7 dùng nó theo cách này cho các bài toán quy hoạch nguyên.

F4 chứng minh bổ đề Farkas bằng phép khử Fourier-Motzkin, và phần ghi chú của nó hứa rằng bổ đề cho đối ngẫu của quy hoạch tuyến tính trong tập sách này. Chứng minh thứ nhất của @thm:lpsx-duality giữ lời hứa đó.

::: check chk:lpsx-duality
Dùng điều kiện bù để chứng tỏ rằng $x = (1, 2)$ và $y = (1, 1, 0)$ tối ưu cho bài toán khẩu phần ở dạng @eq:lpsx-dual-inequality. Sau đó dùng giá ẩn $y_2 = 1$ để ước lượng chi phí tối ưu khi nhu cầu thứ hai bằng $3.1$ thay cho $3$.
:::
