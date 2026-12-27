---
title: "Một bậc thang không bao giờ xuất hiện"
source: content/F8-model-theory/12-stability-forking/01-stbl-opening.md
source_hash: "dd60ea65"
translator: agent
reviewed_by: ""
---

Trong chương này, $T$ là một [[complete-theory|lý thuyết đầy đủ]] có mô hình vô hạn, trong một ngôn ngữ $\mathcal{L}$. Các chữ $x, y, z$ chỉ các bộ biến, và $a, b, c$ chỉ các bộ phần tử. Ta không đánh dấu điều này trong ký hiệu. Trong một công thức $\varphi(x, y)$, bộ $x$ chỉ một đối tượng và bộ $y$ chỉ một tham số. Vậy với mỗi $b$, công thức $\varphi(x, b)$ định nghĩa một tập.

Cho $\mathfrak{M}$ là một cấu trúc. Một *bậc thang độ dài* $n$ cho $\varphi(x, y)$ trong $\mathfrak{M}$ gồm các bộ $a_1, \dots, a_n$ và $b_1, \dots, b_n$ trong $\mathfrak{M}$ sao cho với mọi $i, j$ từ $1$ đến $n$
$$ \mathfrak{M} \models \varphi(a_i, b_j) \quad \text{khi và chỉ khi} \quad i < j . $$
Bảng của $\varphi$ trên các bộ này có các số $1$ ở phía trên đường chéo, và các số $0$ ở trên chính đường chéo và ở phía dưới nó. Nếu có một bậc thang độ dài $n$, thì có một bậc thang với mỗi độ dài nhỏ hơn: chỉ cần bỏ các bộ cuối cùng.

::: example ex:stbl-first-staircases (Thứ tự, đẳng thức và vectơ)
Trong $(\mathbb{Z}, <)$, công thức $x < y$ có bậc thang với mọi độ dài. Lấy $a_i = b_i = i$.

Cho $E$ là một quan hệ tương đương, và cho $\varphi(x, y)$ nói rằng $x$ có quan hệ $E$ với $y$. Ba lớp cho ta một bậc thang độ dài $2$: đặt $a_1$ và $b_2$ vào một lớp, $b_1$ vào lớp thứ hai và $a_2$ vào lớp thứ ba. Không có bậc thang nào có độ dài $3$. Trong một bậc thang như vậy, ta sẽ có $a_1 \mathrel{E} b_2$, $a_1 \mathrel{E} b_3$ và $a_2 \mathrel{E} b_3$. Do đó $a_2$ và $b_2$ thuộc lớp của $a_1$, và $a_2 \mathrel{E} b_2$ cũng đúng. Nhưng bảng có số $0$ ở chỗ này.

Ví dụ này bao gồm cả đẳng thức. Nó cũng bao gồm cả các vectơ. Cố định một vectơ $c$ trong một không gian vectơ và cho $\varphi(x, y)$ nói rằng $x - y$ là một bội của $c$. Đây là một quan hệ tương đương, và các lớp của nó là các lớp kề của đường thẳng sinh bởi $c$. Vậy bậc thang dài nhất có độ dài $2$ nếu không gian có ít nhất ba lớp kề như thế.
:::

Với các điểm và các đường thẳng, cận là $3$. Viết đường thẳng dưới dạng $x_2 = y_1 x_1 + y_2$, với điểm $(x_1, x_2)$ và tham số $(y_1, y_2)$. Giả sử có một bậc thang độ dài $4$. Hai điểm $a_1$ và $a_2$ đều nằm trên các đường thẳng $b_3$ và $b_4$. Chúng là hai điểm khác nhau, vì $a_1$ nằm trên $b_2$ còn $a_2$ thì không. Hai điểm khác nhau cùng nằm trên nhiều nhất một đường thẳng, nên $b_3 = b_4$. Nhưng $a_3$ nằm trên $b_4$ và không nằm trên $b_3$. Điều này vô lý.

Lập luận này dùng một tính chất của các đường thẳng. Lập luận tiếp theo dùng được cho mọi phương trình. Nó dựa vào [[rank-of-matrix|hạng]] của một ma trận.

::: proposition prop:stbl-polynomial (Các bậc thang của một phương trình)
Cho $K$ là một trường, và cho $g_1, \dots, g_N$ và $h_1, \dots, h_N$ là các hàm lần lượt từ hai tập $X$ và $Y$ vào $K$. Khi đó một bậc thang cho quan hệ
$$ g_1(x) h_1(y) + \dots + g_N(x) h_N(y) = 0 $$
giữa $X$ và $Y$ có độ dài nhiều nhất là $N$.
:::

::: proof
Gọi $f(x, y)$ là tổng ở vế trái, và cho $a_1, \dots, a_n$ và $b_1, \dots, b_n$ là một bậc thang. Xét ma trận $F$ cỡ $n \times n$ với các phần tử $f(a_i, b_j)$. Các phần tử của nó ở phía trên đường chéo là $0$, và các phần tử ở trên chính đường chéo khác $0$. Vậy $F$ là ma trận tam giác dưới, và định thức của nó là tích các phần tử trên đường chéo, tích này khác $0$ (@prop:triangular-det). Do đó $n$ cột của $F$ độc lập tuyến tính.

Gọi $v_k$ là cột với các phần tử $g_k(a_1), \dots, g_k(a_n)$. Cột thứ $j$ của $F$ là $h_1(b_j) v_1 + \dots + h_N(b_j) v_N$. Vậy mọi cột của $F$ nằm trong không gian sinh bởi $v_1, \dots, v_N$. Số chiều của không gian này nhiều nhất là $N$. Vậy $n \leq N$.
:::

Mỗi đa thức $f(x, y)$ trên $K$ đều có dạng này: gom các hạng tử có cùng đơn thức theo $x$. Vậy ta có thể lấy $N$ là số các đơn thức theo $x$ xuất hiện trong $f$. Với đường thẳng $x_2 - y_1 x_1 - y_2 = 0$, đó là $x_2$, $x_1$ và $1$. Mệnh đề cho ta cận $3$, và @exr:stbl-half-graph yêu cầu tìm một bậc thang đạt cận này.

::: example ex:stbl-circles (Điểm và đường tròn)
Đường tròn có tâm $(y_1, y_2)$ và bình phương bán kính $y_3$ có phương trình
$$ (x_1^2 + x_2^2) - 2 y_1 x_1 - 2 y_2 x_2 + (y_1^2 + y_2^2 - y_3) = 0 . $$
Ở đây $N = 4$ với các hàm $x_1^2 + x_2^2$, $x_1$, $x_2$ và $1$ của điểm. Vậy một bảng của các điểm và các đường tròn không có bậc thang nào độ dài $5$. Trên $\mathbb{R}$ có một bậc thang độ dài $4$. Lấy ba điểm không cùng nằm trên một đường thẳng. Sau đó lấy các đường tròn lần lượt không đi qua điểm nào, đi qua một, hai và cả ba điểm trong số đó, cùng với một điểm thứ tư không nằm trên đường tròn nào trong bốn đường tròn này.
:::

Một phương trình $g(x) = h(y)$ là trường hợp $N = 2$, với $g(x) \cdot 1 - 1 \cdot h(y) = 0$. Vậy nó không có bậc thang nào độ dài $3$.

Một cận cho các phương trình chưa phải là một cận cho mọi công thức, vì một công thức còn có thể dùng “hoặc”, “không” và các lượng từ. Các lượng từ có thể gây hại. Trong trường $\mathbb{R}$, công thức
$$ \exists z \, (z \neq 0 \wedge x + z^2 = y) $$
nói rằng $x < y$, nên nó có bậc thang với mọi độ dài. Ngôn ngữ của các trường không có thứ tự nào, thế mà một thứ tự vẫn xuất hiện. Trong trường $\mathbb{C}$, cùng công thức ấy chỉ nói rằng $x \neq y$. @cor:stbl-first-stable chỉ ra rằng trong $\mathbb{C}$ không có công thức nào có bậc thang với mọi độ dài.

::: pitfall pit:stbl-both-directions
Một bậc thang đòi hỏi cả các số $0$ lẫn các số $1$. Công thức $x = x$ đúng với mọi cặp, nên bảng của nó có số $1$ ở khắp nơi, và nó không có bậc thang nào độ dài $1$: số ở ô ứng với $i = j = 1$ phải là $0$. Một bảng lớn toàn số $1$ không phải là dấu hiệu của một thứ tự.
:::

::: check chk:stbl-opening

1. Tìm các bậc thang dài nhất cho công thức $x \neq y$ trong một tập vô hạn.
2. Cho $K$ là một trường và cho $\varphi(x, y)$ là $x_1 y_1 + x_2 y_2 = 1$. Khi đó @prop:stbl-polynomial cho ta cận nào?
3. Trong một đồ thị, cho $\varphi(x, y)$ nói rằng có một cạnh giữa $x$ và $y$. Mô tả một bậc thang độ dài $3$ dưới dạng một đồ thị trên sáu đỉnh.
:::
