---
title: "Cơ sở Gröbner quyết định được gì"
source: content/A7-commutative-algebra/13-groebner-bases/08-grob-decide.md
source_hash: "e43fe383"
translator: agent
reviewed_by: ""
---

Với thuật toán Buchberger, nhiều câu hỏi về các iđêan của $P$ trở thành các tính toán hữu hạn. Với tính thuộc iđêan, đó là @cor:grob-membership, và với sự bằng nhau của các iđêan, đó là @thm:grob-reduced. Mục này xét thêm không điểm, căn và giao, rồi hỏi một tính toán tốn bao nhiêu. Nếu hệ số của các đa thức đã cho nằm trong một trường con của $k$, chẳng hạn $\mathbb{Q}$ trong $\mathbb{C}$, thì mọi tính toán đều ở lại trong trường con ấy.

## Không điểm và căn

Cho $f_1, \dots, f_s \in P$. Theo định lý không điểm (@cor:nlst-any-field), chúng không có không điểm chung trên bao đóng đại số $\overline{k}$ đúng khi chúng sinh ra $P$. Điều này xảy ra đúng khi cơ sở Gröbner rút gọn của chúng là $\{1\}$.

::: proposition prop:grob-radical-membership (Tính thuộc căn)
Cho $I = (f_1, \dots, f_s)$ là một iđêan của $P$, cho $f \in P$, và cho $t$ là một biến mới. Cố định một thứ tự đơn thức bất kỳ trên $P[t]$. Khi đó $f \in \operatorname{rad}(I)$ đúng khi cơ sở Gröbner rút gọn của $(f_1, \dots, f_s, 1 - tf)$ trong $P[t]$ là $\{1\}$.
:::

::: proof
Theo thủ thuật Rabinowitsch (@lem:nlst-rabinowitsch), $f \in \operatorname{rad}(I)$ đúng khi $1$ nằm trong iđêan $(f_1, \dots, f_s, 1 - tf)$ của $P[t]$. Một iđêan là cả vành đúng khi cơ sở Gröbner rút gọn của nó là $\{1\}$.
:::

::: lean prop:grob-radical-membership
:::

Mệnh đề này đúng trên mọi trường. Nó quyết định $f$ có triệt tiêu trên mọi không điểm chung của $f_1, \dots, f_s$ trên $\overline{k}$ hay không.

*Chứng chỉ.* Nếu cơ sở là $\{1\}$, thì có các $g_i$ với $1 = \sum_i g_i f_i$. Để tìm chúng, hãy ghi lại, với mỗi phần tử mới, cách nó được tạo ra từ các phần tử sinh. Lấy $f_1 = x^2$ và $f_2 = 1 - xy$ theo lex. Hai bước đầu là
$$ S(f_1, f_2) = y f_1 + x f_2 = x , \qquad S(x, f_2) = y \cdot x + f_2 = 1 . $$
Thế đẳng thức thứ nhất vào đẳng thức thứ hai:
$$ 1 = y^2 f_1 + (1 + xy) f_2 . $$
Đây là chứng chỉ của @ex:nlst-degree với $d = 2$. Ta không cần cận nào cho bậc, nên phương pháp này thay thế việc tìm kiếm của @alg:nlst-certificate. Hãy xem $y$ là biến mới $t$. Khi đó cùng tính toán ấy cho thấy $x \in \operatorname{rad}((x^2))$.

## Giao và thương

::: proposition prop:grob-intersection (Giao của các iđêan)
Cho $I = (f_1, \dots, f_s)$ và $J = (h_1, \dots, h_m)$ là các iđêan của $P$, và cho $t$ là một biến mới. Cho $U$ là iđêan của $P[t]$ sinh bởi mọi $t f_i$ và mọi $(1 - t) h_j$. Khi đó $I \cap J = U \cap P$.
:::

::: proof
Cho $f \in I \cap J$. Khi đó $tf$ và $(1 - t)f$ nằm trong $U$, và tổng $f$ của chúng cũng vậy.

Ngược lại, cho $f \in U \cap P$. Khi đó $f = \sum_i a_i t f_i + \sum_j b_j (1 - t) h_j$ với $a_i, b_j \in P[t]$. Vì $f$ không chứa $t$, ta có thể thế giá trị bất kỳ cho $t$. Với $t = 1$ ta được $f = \sum_i a_i(1) f_i \in I$, và với $t = 0$ ta được $f = \sum_j b_j(0) h_j \in J$.
:::

::: lean prop:grob-intersection
:::

Vậy một cơ sở Gröbner của $U$ theo lex với $t$ là biến lớn nhất cho một cơ sở Gröbner của $I \cap J$, theo @thm:grob-elimination. Với $I = (x)$ và $J = (x^2, y)$ trong $k[x, y]$, cơ sở rút gọn của $U = (tx, (1 - t)x^2, (1 - t)y)$ theo lex với $t > x > y$ là
$$ tx, \qquad ty - y, \qquad x^2, \qquad xy . $$
Vậy $(x) \cap (x^2, y) = (x^2, xy)$, một phân tích nguyên sơ của Chương 4. Với $f \ne 0$, thương $(I : f)$ được tìm từ $I \cap (f)$, bằng cách chia các phần tử sinh cho $f$ (@exr:grob-quotient).

## Chi phí

Khẳng định của @thm:grob-algorithm không cho cận nào cho số bước, và cơ sở có thể lớn hơn nhiều so với dữ liệu vào. Theo lex, @exr:grob-mayr-meyer có các phần tử sinh bậc $d$ mà cơ sở của chúng có một phần tử bậc $d^{n - 1}$. Cận tổng quát của Hermann cho tính thuộc iđêan là hàm mũ kép theo $n$. Ta đã thấy nó cho các chứng chỉ trong @eq:nlst-hermann.

Một phương pháp tốt hơn có thể tránh được điều này không? Mayr và Meyer được ghi nhận là những người đưa ra câu trả lời phủ định [@mayrmeyer1982]. Với các số nguyên $n, d \ge 2$, họ đưa ra một iđêan có các phần tử sinh bậc không quá $cd$ với không quá $cn$ biến, trong đó $c$ là một hằng số. Có một phần tử của iđêan mà mọi cách viết nó thành tổ hợp của các phần tử sinh đều cần hệ số có bậc là hàm mũ kép theo $n$. Ta phát biểu điều này như [@swanson2003] thuật lại, và không chứng minh nó. Vậy tính thuộc iđêan quyết định được, nhưng không có thuật toán nhanh nào viết ra được các hệ số trong mọi trường hợp. Nhiều iđêan dùng trong thực tế còn xa trường hợp xấu nhất này. Chọn thứ tự tốt sẽ có ích, và grevlex thường cho các cơ sở nhỏ.

@fig:grob-map cho thấy các phần của chương phụ thuộc lẫn nhau ra sao.

::: figure fig:grob-map {fig=a7-grob-map width=0.85}
Sơ đồ của chương. Mỗi mũi tên nói rằng một phần được dùng trong phần tiếp theo. Thứ tự và phép chia dẫn đến cơ sở Gröbner, và thuật toán Buchberger tính chúng. Hai hàng dưới liệt kê những gì chúng quyết định.
:::

::: check chk:grob-decide
1. Có phải $x + y \in \operatorname{rad}((x^2, y^3))$ không? Cơ sở Gröbner nào quyết định điều đó, và lũy thừa nào của $x + y$ cho thấy điều đó bằng tay?
2. Hai đa thức $x^2 + 1$ và $x^2 + y^2$ có không điểm chung trong $\mathbb{R}^2$ không? Cơ sở Gröbner rút gọn của $(x^2 + 1, x^2 + y^2)$ trong $\mathbb{R}[x, y]$ có bằng $\{1\}$ không?
3. Tìm $(x) \cap (y)$ trong $k[x, y]$ bằng @prop:grob-intersection.
:::
