---
title: "Trò chơi mà mỗi người có hai chiến lược"
source: content/C21-game-theory/01-strategic-games/05-sgam-two-by-two.md
source_hash: "15fadff8"
translator: agent
reviewed_by: ""
---

Một trò chơi hai người mà mỗi người có hai chiến lược có thể được giải trọn vẹn bằng tay. Lời giải cho thấy một quy luật đúng tổng quát hơn nhiều: một trò chơi ở vị trí tổng quát có một số lẻ cân bằng.

Cho $(A, B)$ là một trò chơi hai ma trận cỡ $2 \times 2$. Cho người chơi hàng chơi hàng $1$ với xác suất $p$, và người chơi cột chơi cột $1$ với xác suất $q$. Đặt
$$ e_1 = a_{11} - a_{21} , \quad f_1 = a_{12} - a_{22} , \quad e_2 = b_{11} - b_{12} , \quad f_2 = b_{21} - b_{22} . $$
Phần hơn của hàng $1$ so với hàng $2$ đối với người chơi hàng, và của cột $1$ so với cột $2$ đối với người chơi cột, là
$$ d_1(q) = e_1 q + f_1 (1 - q) , \qquad d_2(p) = e_2 p + f_2 (1 - p) . $$ {#eq:sgam-advantage}
Các phản ứng tốt nhất suy ra từ các dấu: người chơi hàng lấy $p = 1$ nếu $d_1(q) > 0$, $p = 0$ nếu $d_1(q) < 0$, và $p$ bất kỳ nếu $d_1(q) = 0$; với người chơi cột cũng vậy, theo $d_2(p)$. @fig:sgam-two-by-two vẽ hai đồ thị của các phản ứng tốt nhất trong hình vuông các cặp $(p, q)$, và các cân bằng là các điểm mà hai đồ thị gặp nhau.

::: figure fig:sgam-two-by-two {fig=c21-sgam-two-by-two width=0.9}
Các phản ứng tốt nhất của người chơi hàng (màu mực) và của người chơi cột (màu nhấn) trong hình vuông các cặp $(p, q)$. Ở đây $p$ và $q$ là xác suất của hàng thứ nhất và của cột thứ nhất. (a) Trận chiến giới tính, với các cân bằng $(0, 0)$, $(\frac23, \frac13)$ và $(1, 1)$. (b) Trò khớp đồng xu, với cân bằng duy nhất $(\frac12, \frac12)$.
:::

::: proposition prop:sgam-two-by-two-odd (Cân bằng của các trò chơi $2 \times 2$) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi hai ma trận cỡ $2 \times 2$ với $e_1$, $f_1$, $e_2$ và $f_2$ đều khác không.

1. Bộ chiến lược thuần $(1, 1)$ là một cân bằng khi và chỉ khi $e_1 > 0$ và $e_2 > 0$, và $(1, 2)$ là cân bằng khi và chỉ khi $f_1 > 0$ và $e_2 < 0$. Bộ chiến lược $(2, 1)$ là một cân bằng khi và chỉ khi $e_1 < 0$ và $f_2 > 0$, và $(2, 2)$ là cân bằng khi và chỉ khi $f_1 < 0$ và $f_2 < 0$.
2. Có một cân bằng trong đó một người chơi nào đó trộn khi và chỉ khi $e_1 f_1 < 0$ và $e_2 f_2 < 0$. Cân bằng đó là duy nhất, với
$$ p^* = \frac{f_2}{f_2 - e_2} , \qquad q^* = \frac{f_1}{f_1 - e_1} . $$
3. Trò chơi có một hoặc ba cân bằng, và có ba cân bằng đúng khi $e_1 f_1 < 0$, $e_2 f_2 < 0$ và $e_1 e_2 > 0$.
:::

::: proof
Phần 1. Hàng $1$ là phản ứng tốt nhất duy nhất đối với cột $1$ nếu $a_{11} > a_{21}$, tức là $e_1 > 0$, và hàng $2$ là phản ứng tốt nhất duy nhất nếu $e_1 < 0$. Cột $1$ là phản ứng tốt nhất duy nhất đối với hàng $1$ nếu $e_2 > 0$. Điều này cho phép thử với $(1, 1)$, và ba phép thử kia suy ra theo cùng cách từ $f_1$, $e_2$ và $f_2$.

Phần 2. Nếu người chơi hàng trộn, $0 < p < 1$, thì theo @prop:sgam-support người đó bàng quan: $d_1(q) = 0$. Vì $d_1(0) = f_1 \ne 0$ và $d_1(1) = e_1 \ne 0$, điều này cần $0 < q < 1$, nên người chơi cột cũng trộn, và khi đó $d_2(p) = 0$ theo cùng cách. Cùng lập luận đó, với hai người chơi đổi vai, bắt đầu từ một người chơi cột trộn. Vậy trong một cân bằng như vậy, cả hai người chơi đều trộn. Hàm afin $d_1$ có một không điểm trong $(0, 1)$ khi và chỉ khi $e_1$ và $f_1$ trái dấu, và khi đó không điểm là $q^*$. Theo cùng cách, $d_2$ có không điểm $p^* \in (0, 1)$ khi và chỉ khi $e_2 f_2 < 0$. Ngược lại, $(p^*, q^*)$ làm cho cả hai người chơi bàng quan, nên nó là một cân bằng theo @prop:sgam-support.

Phần 3. Nếu $e_1 f_1 > 0$, thì hàng $1$ (nếu cả hai số đều dương) hoặc hàng $2$ (nếu cả hai số đều âm) là chiến lược trội ngặt. Theo phần 1, không cân bằng thuần nào dùng hàng kia, và có đúng một cột bổ sung hàng trội thành một cân bằng thuần, vì $e_2 \ne 0$ và $f_2 \ne 0$. Theo phần 2, không có cân bằng nào khác. Trường hợp $e_2 f_2 > 0$ cũng vậy. Cho $e_1 f_1 < 0$ và $e_2 f_2 < 0$, khi đó phần 2 cho một cân bằng hỗn hợp. Nếu $e_1 > 0$, thì $f_1 < 0$, và phần 1 chỉ còn để lại $(1, 1)$, cần $e_2 > 0$, và $(2, 2)$, cần $f_2 < 0$. Nếu $e_2 > 0$, thì $f_2 < 0$, và cả hai đều là cân bằng; nếu $e_2 < 0$, không bộ nào là cân bằng. Trường hợp $e_1 < 0$ cũng vậy, với $(1, 2)$ và $(2, 1)$. Vậy số cân bằng là ba khi $e_1 e_2 > 0$ và là một khi $e_1 e_2 < 0$.
:::

Trong trận chiến giới tính, $e_1 = 2$, $f_1 = -1$, $e_2 = 1$ và $f_2 = -2$. Phần 2 cho $p^* = \frac23$ và $q^* = \frac13$, và phần 3 cho ba cân bằng. Trong trò khớp đồng xu, $e_1 = 2$, $f_1 = -2$, $e_2 = -2$ và $f_2 = 2$, nên $e_1 e_2 < 0$ và các đồng xu công bằng là cân bằng duy nhất. Trong thế lưỡng nan của người tù, $e_1 = -2$ và $f_1 = -1$, nên hàng $D$ là chiến lược trội.

Giả thiết rằng $e_1$, $f_1$, $e_2$ và $f_2$ khác không là quan trọng. Trong trò chơi với $A = B = 0$, mọi bộ chiến lược đều là cân bằng. Chương 4 chứng minh, bằng thuật toán Lemke-Howson, rằng mỗi trò chơi hai ma trận không suy biến có một số lẻ cân bằng.

::: check chk:sgam-two-by-two
1. Tính $e_1$, $f_1$, $e_2$ và $f_2$ cho trò chơi con gà với các lợi ích $(6, 6)$, $(2, 7)$, $(7, 2)$ và $(0, 0)$, trong đó hàng $1$ và cột $1$ là chiến lược rẽ tránh. Trò chơi có bao nhiêu cân bằng?
2. Vẽ các phản ứng tốt nhất của thế lưỡng nan của người tù trong hình vuông. Chúng gặp nhau ở đâu?
3. Hãy nêu một trò chơi $2 \times 2$ với $e_1 = 0$ có vô số cân bằng.
:::
