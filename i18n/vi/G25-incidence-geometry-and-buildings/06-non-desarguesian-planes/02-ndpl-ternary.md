---
title: "Tọa độ cho mỗi mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/02-ndpl-ternary.md
source_hash: "310ed16a"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng của Mục 6.1, các điểm nằm ngoài một đường thẳng là các cặp, và các đường thẳng khác là các đồ thị $y = m \circ x + b$. Mỗi mặt phẳng có tọa độ theo kiểu này. Cái giá phải trả là phép cộng và phép nhân không còn là các phép toán riêng rẽ. Điều còn lại là một phép toán ba biến: $T(m, x, b)$ là độ cao tại $x$ của đường thẳng có hệ số góc $m$ và tung độ gốc $b$.

## Đọc tọa độ từ một mặt phẳng

Giả sử $\Pi$ là một mặt phẳng xạ ảnh. Chọn bốn điểm $O$, $X$, $Y$, $J$, trong đó không có ba điểm nào cùng nằm trên một đường thẳng. Ta xem $l_\infty = XY$ là đường thẳng ở vô cực, $O$ là gốc tọa độ, $X$ và $Y$ là phương của hai trục, và $J$ là điểm $(1, 1)$. Đường thẳng $OJ$ cắt $l_\infty$ tại một điểm $U$. Ta có $U \ne X$, vì nếu không thì $O$, $J$, $X$ cùng nằm trên một đường thẳng, và tương tự, $U \ne Y$.

*Tập $R$.* Cho $R$ là tập các điểm của $OJ$ khác $U$. Ta viết $0$ cho $O$ và $1$ cho $J$. Vậy $R$ là một tập có hai phần tử khác nhau $0$ và $1$. Chưa có phần tử nào trong tập này là một số.

*Các điểm ngoài $l_\infty$.* Cho $P$ là một điểm không nằm trên $l_\infty$. Đường thẳng $PY$ không phải là $l_\infty$, nên đường thẳng này cắt $OJ$ tại một điểm. Điểm này không phải là $U$, vì một đường thẳng qua $U$ và $Y$ là $l_\infty$. Ta gọi điểm này là $a$. Tương tự, $PX$ cắt $OJ$ tại một điểm $b$ của $R$. Ta viết $P = (a, b)$. Ngược lại, cho $a, b \in R$. Đường thẳng qua $a$ và $Y$ và đường thẳng qua $b$ và $X$ khác nhau, vì một đường thẳng qua $X$ và $Y$ là $l_\infty$. Hai đường thẳng này cắt nhau tại một điểm, và điểm này không nằm trên $l_\infty$, vì hai đường thẳng đó cắt $l_\infty$ tại $Y$ và tại $X$. Vậy $P \mapsto (a, b)$ là một song ánh từ tập các điểm ngoài $l_\infty$ lên $R^2$. Điểm $a$ của $OJ$ nhận tọa độ $(a, a)$, nên $O = (0, 0)$ và $J = (1, 1)$.

*Các đường thẳng đứng.* Một đường thẳng $k \ne l_\infty$ qua $Y$ cắt $OJ$ tại một điểm $c \in R$. Các điểm ngoài $l_\infty$ của đường thẳng này là các điểm $(c, y)$ với $y \in R$. Ta viết $[c]$ cho đường thẳng này và gọi nó là đường thẳng $x = c$.

*Các điểm ở vô cực.* Cho $P \ne Y$ là một điểm của $l_\infty$. Đường thẳng $OP$ không phải là $[1]$, vì $[1]$ cắt $l_\infty$ tại $Y$. Vậy $OP$ cắt $[1]$ tại một điểm ngoài $l_\infty$, và điểm này là $(1, m)$ với đúng một $m \in R$. Ta viết $P = (m)$, và $Y = (\infty)$. Ngược lại, với mỗi $m \in R$, đường thẳng qua $O$ và $(1, m)$ không phải là $[0]$, vì $(1, m)$ không nằm trên $[0]$. Vậy đường thẳng này cắt $l_\infty$ tại một điểm khác $Y$. Vậy $m \mapsto (m)$ là một song ánh từ $R$ lên tập các điểm của $l_\infty$ khác $Y$. Mỗi điểm $P \ne X$ của đường thẳng $OX$ có $PX = OX$, nên tọa độ thứ hai của điểm đó là $0$. Vậy $OX$ cắt $[1]$ tại $(1, 0)$, và $X = (0)$. Đường thẳng $OU$ là $OJ$, và đường thẳng này cắt $[1]$ tại $J = (1, 1)$, nên $U = (1)$.

*Các đường thẳng khác.* Cho $k$ là một đường thẳng không đi qua $Y$. Khi đó $k \ne l_\infty$. Đường thẳng $k$ cắt $l_\infty$ tại một điểm $(m)$, và cắt $[0]$ tại một điểm $(0, b)$. Đường thẳng $k$ là đường thẳng qua hai điểm này, và ta viết $k = [m, b]$. Ngược lại, với $m, b \in R$, đường thẳng qua $(m)$ và $(0, b)$ không đi qua $Y$. Vậy $(m, b) \mapsto [m, b]$ là một song ánh từ $R^2$ lên tập các đường thẳng không đi qua $Y$.

*Phép toán.* Cho $m, x, b \in R$. Đường thẳng $[m, b]$ cắt $[x]$ tại một điểm. Điểm này không phải là $Y$, vì $Y$ không nằm trên $[m, b]$, và do đó điểm này không nằm trên $l_\infty$. Vậy điểm này là $(x, y)$ với đúng một $y \in R$, và ta định nghĩa $T(m, x, b) = y$. Khi đó
$$ [m, b] = \{ (x, T(m, x, b)) : x \in R \} \cup \{ (m) \} . $$ {#eq:ndpl-line}
@fig:ndpl-ternary cho thấy cách đọc $T(m, x, b)$ từ mặt phẳng.

::: figure fig:ndpl-ternary {fig=g25-ndpl-ternary width=0.8}
Cách đọc $T(m, x, b)$ từ một mặt phẳng. Đường thẳng $[m, b]$ nối điểm $(m)$ ở vô cực với điểm $(0, b)$ của trục $y$. Đường thẳng này cắt đường thẳng đứng $[x]$ tại điểm $(x, y)$, và $y = T(m, x, b)$. Đường thẳng qua $O$ và $(m)$ cắt $[1]$ tại $(1, m)$. Tọa độ của một điểm được đọc trên đường thẳng $OJ$ dọc theo các đường thẳng qua $Y$ và qua $X$.
:::

## Vành tam phân phẳng

::: definition def:ndpl-ternary (Vành tam phân phẳng) {lean="none: Mathlib has no ternary rings; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Một **vành tam phân phẳng** là một tập $R$ có hai phần tử khác nhau $0$ và $1$, cùng với một ánh xạ $T \colon R^3 \to R$ có năm tính chất sau, với mọi phần tử được nêu tên.

1. $T(0, x, b) = b$ và $T(m, 0, b) = b$.
2. $T(1, x, 0) = x$ và $T(m, 1, 0) = m$.
3. Nếu $m \ne m'$, thì với mọi $b$, $b'$, có đúng một $x$ với $T(m, x, b) = T(m', x, b')$.
4. Với mọi $m$, $x$, $y$, có đúng một $b$ với $T(m, x, b) = y$.
5. Nếu $x \ne x'$, thì với mọi $y$, $y'$, có đúng một cặp $(m, b)$ với $T(m, x, b) = y$ và $T(m, x', b) = y'$.
:::

Quy tắc 1 nói rằng các đường thẳng có hệ số góc $0$ là nằm ngang và $b$ là tung độ gốc. Quy tắc 2 nói rằng $[1, 0]$ là đường chéo $OJ$ và $(m)$ được tìm trên $[1]$. Quy tắc 3 nói rằng hai đường thẳng có hệ số góc khác nhau cắt nhau tại đúng một điểm. Quy tắc 4 nói rằng có đúng một đường thẳng có hệ số góc cho trước đi qua một điểm cho trước, và quy tắc 5 nói rằng hai điểm có $x$ khác nhau có đúng một đường thẳng đi qua. Với một vành chia $D$, ánh xạ $T(m, x, b) = m x + b$ thỏa cả năm quy tắc.

::: theorem thm:ndpl-ternary (Mặt phẳng và vành tam phân phẳng) {lean="none: this library has not stated it yet"}
1. Giả sử $\Pi$ là một mặt phẳng xạ ảnh có bốn điểm $O$, $X$, $Y$, $J$, trong đó không có ba điểm nào cùng nằm trên một đường thẳng. Khi đó tập $R$ và ánh xạ $T$ định nghĩa ở trên tạo thành một vành tam phân phẳng, và các đường thẳng của $\Pi$ là các tập @eq:ndpl-line, các đường thẳng $[c]$ và $l_\infty$.
2. Giả sử $(R, T)$ là một vành tam phân phẳng. Lấy làm các điểm các cặp $(x, y) \in R^2$, các ký hiệu $(m)$ với $m \in R$, và một ký hiệu $(\infty)$. Lấy làm các đường thẳng các tập @eq:ndpl-line với $m, b \in R$, các tập $[c] = \{ (c, y) : y \in R \} \cup \{ (\infty) \}$ với $c \in R$, và $l_\infty = \{ (m) : m \in R \} \cup \{ (\infty) \}$. Đây là một mặt phẳng xạ ảnh $\Pi(R, T)$. Với $O = (0, 0)$, $X = (0)$, $Y = (\infty)$ và $J = (1, 1)$, cách dựng của phần 1 cho lại $R$ và $T$.
:::

Chứng minh theo kế hoạch sau.

1. Phần 1: mỗi quy tắc là một khẳng định về phép nối hoặc phép cắt trong $\Pi$, đọc theo tọa độ.
2. Phần 2, P1: hai điểm cùng nằm trên một đường thẳng, trong bốn trường hợp về vị trí của hai điểm.
3. Phần 2, P2: hai đường thẳng cắt nhau tại đúng một điểm, trong các trường hợp về loại của hai đường thẳng.
4. Phần 2, P3 và khẳng định cuối: bốn điểm, và cách dựng đọc trong $\Pi(R, T)$.

::: proof
*Phần 1.* Mô tả các đường thẳng đã được chỉ ra ở trên. Ta kiểm tra năm quy tắc.

Quy tắc 1. Đường thẳng $[0, b]$ đi qua $X = (0)$ và qua $(0, b)$. Mỗi điểm $P$ trên đường thẳng này có $PX = [0, b]$, và đường thẳng này cắt $OJ$ tại điểm $b$, vì $(0, b)$ nằm trên nó. Vậy mỗi điểm của $[0, b]$ ngoài $l_\infty$ có tọa độ thứ hai là $b$, và $T(0, x, b) = b$. Theo định nghĩa, đường thẳng $[m, b]$ cắt $[0]$ tại $(0, b)$, nên $T(m, 0, b) = b$.

Quy tắc 2. Đường thẳng $[1, 0]$ đi qua $U = (1)$ và $O$, nên đường thẳng này là $OJ$, và các điểm của nó là các điểm $(x, x)$. Vậy $T(1, x, 0) = x$. Đường thẳng $[m, 0]$ là đường thẳng qua $O$ và $(m)$, và theo định nghĩa của $(m)$, đường thẳng này chứa $(1, m)$. Vậy $T(m, 1, 0) = m$.

Quy tắc 3. Giả sử $m \ne m'$. Các đường thẳng $[m, b]$ và $[m', b']$ khác nhau, vì hai đường thẳng này cắt $l_\infty$ tại $(m) \ne (m')$. Hai đường thẳng có đúng một điểm chung, và điểm này không nằm trên $l_\infty$. Một $x$ với $T(m, x, b) = T(m', x, b')$ cho điểm chung $(x, T(m, x, b))$. Vậy có đúng một $x$ như vậy.

Quy tắc 4. Điểm $(x, y)$ và điểm $(m)$ có đúng một đường thẳng đi qua. Đường thẳng này không đi qua $Y$, vì một đường thẳng qua $(m)$ và $Y$ là $l_\infty$, và $(x, y)$ không nằm trên $l_\infty$. Vậy đường thẳng đó là $[m, b]$ với đúng một $b$, và $T(m, x, b) = y$ đúng khi và chỉ khi $b$ là phần tử này.

Quy tắc 5. Giả sử $x \ne x'$. Các điểm $(x, y)$ và $(x', y')$ khác nhau và có đúng một đường thẳng đi qua. Đường thẳng này không đi qua $Y$, vì các điểm của một đường thẳng $[c]$ có cùng tọa độ thứ nhất. Vậy đường thẳng đó là $[m, b]$ với đúng một cặp, và hai phương trình đúng khi và chỉ khi $(m, b)$ là cặp này.

*Phần 2, P1.* Mỗi đường thẳng $[m, b]$ có đúng một điểm với tọa độ thứ nhất cho trước, và đúng một điểm trên $l_\infty$. Cho $P \ne Q$ là các điểm.

- $P = (x, y)$ và $Q = (x', y')$. Nếu $x = x'$, thì $[x]$ chứa cả hai điểm, và không đường thẳng nào khác chứa cả hai: $l_\infty$ không chứa điểm nào trong hai điểm, $[c]$ với $c \ne x$ không chứa điểm nào trong hai điểm, và $[m, b]$ chứa nhiều nhất một trong hai điểm. Nếu $x \ne x'$, thì không có đường thẳng $[c]$ nào chứa cả hai điểm, $l_\infty$ cũng không chứa cả hai điểm, và theo quy tắc 5, $[m, b]$ chứa cả hai điểm với đúng một cặp $(m, b)$.
- $P = (x, y)$ và $Q = (m)$. Các đường thẳng $[c]$ và $l_\infty$ không chứa cả hai điểm. Đường thẳng $[m', b]$ chứa $(m)$ chỉ khi $m' = m$, và theo quy tắc 4, $[m, b]$ chứa $(x, y)$ với đúng một $b$.
- $P = (x, y)$ và $Q = (\infty)$. Chỉ có $[x]$ chứa cả hai điểm.
- $P$ và $Q$ cùng nằm trên $l_\infty$. Chỉ có $l_\infty$ chứa cả hai điểm, vì mỗi đường thẳng khác có đúng một điểm trên $l_\infty$.

*Phần 2, P2.* Cho $k \ne k'$ là các đường thẳng.

- $[m, b]$ và $[m', b']$ với $m \ne m'$. Hai đường thẳng này không có điểm chung trên $l_\infty$, và theo quy tắc 3, có đúng một điểm chung $(x, y)$.
- $[m, b]$ và $[m, b']$ với $b \ne b'$. Hai đường thẳng này có điểm chung $(m)$. Một điểm chung $(x, y)$ sẽ cho hai giá trị của $b$ với $T(m, x, b) = y$, trái với quy tắc 4.
- $[m, b]$ và $[c]$. Điểm chung là $(c, T(m, c, b))$. Trên $l_\infty$, hai đường thẳng này có $(m) \ne (\infty)$.
- $[c]$ và $[c']$ với $c \ne c'$: chỉ có $(\infty)$. $[m, b]$ và $l_\infty$: chỉ có $(m)$. $[c]$ và $l_\infty$: chỉ có $(\infty)$.

*Phần 2, P3.* Lấy $(0, 0)$, $(1, 1)$, $(0)$ và $(\infty)$. Theo các quy tắc 1 và 2, đường thẳng qua $(0, 0)$ và $(1, 1)$ là $[1, 0]$, đường thẳng qua $(0, 0)$ và $(0)$ là $[0, 0]$, và đường thẳng qua $(1, 1)$ và $(0)$ là $[0, 1]$. Các đường thẳng qua $(\infty)$ và một trong các điểm còn lại là $[0]$, $[1]$ và $l_\infty$. Vì $0 \ne 1$, không đường thẳng nào trong sáu đường thẳng này chứa một điểm thứ ba trong bốn điểm.

*Phần 2, cách dựng.* Đường thẳng qua $(0, 0)$ và $(1, 1)$ là $[1, 0] = \{ (x, x) \} \cup \{ (1) \}$, và $U = (1)$. Ta gọi điểm $(x, x)$ là $x$. Cho $P = (a, b)$. Đường thẳng $PY$ là $[a]$, và đường thẳng này cắt $[1, 0]$ tại $(a, a)$. Theo quy tắc 1, đường thẳng $PX$ là $[0, b]$, và đường thẳng này cắt $[1, 0]$ tại $(b, b)$, vì $T(0, b, b) = b$. Vậy tọa độ của $P$ lại là $(a, b)$. Đường thẳng qua $O$ và $(m)$ là $[m, 0]$, và đường thẳng này cắt $[1]$ tại $(1, T(m, 1, 0)) = (1, m)$. Vậy điểm $(m)$ giữ nguyên tên của nó. Đường thẳng qua $(m)$ và $(0, b)$ là $[m, b]$, vì $T(m, 0, b) = b$, nên các đường thẳng giữ nguyên tên của chúng, và phép toán mới là $T$.
:::

Vậy một mặt phẳng là cùng một thứ với một vành tam phân phẳng, một khi bốn điểm đã được chọn. Các cách chọn khác nhau có thể cho các vành tam phân phẳng không đẳng cấu với nhau, và các luật của chúng có thể khác nhau. Mục 6.9 xếp các mặt phẳng theo những tính chất không phụ thuộc vào cách chọn như vậy.

Với một vành chia $D$ và $T(m, x, b) = m x + b$, mặt phẳng $\Pi(D, T)$ là $\mathbf{P}^2(D)$. Điểm $(x, y)$ là $[x : y : 1]$, điểm $(m)$ là $[1 : m : 0]$, và $(\infty)$ là $[0 : 1 : 0]$. Đường thẳng $[m, b]$ có hàng tọa độ $(m, -1, b)$, vì các vô hướng của $D^3$ tác động từ bên phải và $m x - y + b = 0$.

## Mặt phẳng Moulton theo tọa độ

::: example ex:ndpl-moulton (Phép toán tam phân của mặt phẳng Moulton)
Theo @eq:plax-bent, mặt phẳng Moulton của Chương 1 bẻ gãy các đường thẳng có hệ số góc âm tại trục $x$. Đổi chỗ hai tọa độ của mỗi điểm. Khi đó các đường thẳng bị bẻ gãy tại trục $y$. Đường thẳng $y = m(x - a)$ phía trên trục và $y = \frac{m}{2}(x - a)$ phía dưới trục trở thành $x = m(y - a)$ với $x \ge 0$ và $x = \frac{m}{2}(y - a)$ với $x \le 0$. Với $s = 1/m < 0$, đường thẳng này là $y = s x + a$ với $x \ge 0$ và $y = 2 s x + a$ với $x \le 0$. Các đường thẳng có hệ số góc $m \ge 0$ trở thành các đường thẳng đứng và các đường thẳng có hệ số góc dương, và các đường thẳng đứng trở thành các đường thẳng nằm ngang.

Lấy $O = (0, 0)$, $J = (1, 1)$, và lấy các điểm ở vô cực của các đường thẳng nằm ngang và của các đường thẳng đứng làm $X$ và $Y$. Đường thẳng $OJ$ là $y = x$, các đường thẳng qua $Y$ là thẳng đứng, và các đường thẳng qua $X$ là nằm ngang. Vậy tọa độ của một điểm là tọa độ thông thường của điểm đó. Đường thẳng qua $O$ theo phương $(m)$ cắt $x = 1$ tại $(1, m)$, nên $m$ là hệ số góc ở bên phải trục $y$. Vậy
$$ T(m, x, b) = \begin{cases} 2 m x + b & \text{nếu } m < 0 \text{ và } x < 0, \\ m x + b & \text{trong trường hợp ngược lại}. \end{cases} $$ {#eq:ndpl-moulton}
Ở đây $T(m, x, b) = T(m, x, 0) + b$ với phép cộng thông thường. Với $m \circ x = T(m, x, 0)$, ta được $(-1) \circ (1 + (-1)) = 0$, nhưng $(-1) \circ 1 + (-1) \circ (-1) = -1 + 2 = 1$. Vậy luật phân phối trái không đúng. @exr:ndpl-moulton-laws hỏi những luật nào khác không đúng.
:::

Ví dụ này cho thấy một vành tam phân phẳng trong đó $T(m, x, b)$ là tổng của một tích và $b$. Một vành như vậy được gọi là tuyến tính. Một vành tuyến tính không nhất thiết cho một mặt phẳng trong đó hình Desargues khép lại, và Mục 6.3 tìm các luật có ý nghĩa quyết định.

::: check chk:ndpl-ternary
1. Trong $\Pi(R, T)$, đường thẳng nào nối $(m)$ và $(\infty)$, và $[m, b]$ và $[0]$ có điểm chung nào?
2. Trong chứng minh của phần 1, quy tắc 5, vì sao đường thẳng qua $(x, y)$ và $(x', y')$ không thể đi qua $Y$?
3. Trong mặt phẳng Moulton với @eq:ndpl-moulton, tìm đường thẳng qua $(-1, 0)$ và $(1, -3)$.
:::
