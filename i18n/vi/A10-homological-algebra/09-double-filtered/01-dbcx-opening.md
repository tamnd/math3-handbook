---
title: "Hàng trước hay cột trước?"
source: content/A10-homological-algebra/09-double-filtered/01-dbcx-opening.md
source_hash: "0cdb7096"
translator: agent
reviewed_by: ""
---

## Một lưới, hai thứ tự làm việc

Cho $k$ là một trường. Phức kép $C$ của @fig:dbcx-opening có $12$ phần tử cơ sở tại chín vị trí $(p, q)$ với $0 \leq p, q \leq 2$:

| | $p = 0$ | $p = 1$ | $p = 2$ |
| --- | --- | --- | --- |
| $q = 2$ | $a$ | $v, h$ | $g$ |
| $q = 1$ | $x$ | $u, b, s$ | $t$ |
| $q = 0$ | $e$ | $y$ | $w$ |

Các vi phân khác $0$ là
$$ \begin{aligned} d_I &\colon \ x \mapsto u, \quad y \mapsto w, \quad a \mapsto v, \quad s \mapsto t, \quad h \mapsto g , \\ d_{II} &\colon \ y \mapsto u, \quad b \mapsto v, \quad s \mapsto h, \quad t \mapsto g . \end{aligned} $$ {#eq:dbcx-nine}
Ta muốn tìm đối đồng điều của $\operatorname{Tot}(C)$. Vi phân $D = d_I + (-1)^pd_{II}$ có hai phần. Ta làm một phần trước rồi sửa kết quả sau, theo hai cách.

*Cột trước.* Lấy đối đồng điều của $d_{II}$. Các cặp $y, u$ và $b, v$ và $s, h$ và $t, g$ mất đi. Còn lại bốn lớp, là các lớp của
$$ e \ \text{ tại } (0, 0), \qquad x \ \text{ tại } (0, 1), \qquad a \ \text{ tại } (0, 2), \qquad w \ \text{ tại } (2, 0) . $$
Trên chúng $d_I$ bằng $0$, vì $d_Ix = u$ và $d_Ia = v$ không còn lớp nào nữa.

*Hàng trước.* Lấy đối đồng điều của $d_I$. Bây giờ các cặp $x, u$ và $y, w$ và $a, v$ và $s, t$ và $h, g$ mất đi. Còn lại hai lớp, là lớp của $e$ tại $(0, 0)$ và lớp của $b$ tại $(1, 1)$. Trên chúng $d_{II}$ bằng $0$.

Vậy hai thứ tự làm việc cho hai câu trả lời khác nhau, với các số chiều $4$ và $2$. Cả hai là trang thứ hai của các dãy phổ, và một trang thứ hai vẫn có thể có các vi phân.

## Phức toàn phần nói gì

Thứ tự làm việc thứ nhất đã quên một điều. Phần tử $x$ không là một đối chu trình của $D$, vì $Dx = d_Ix + d_{II}x = u$. Ta sửa nó bằng $y$:
$$ D(x + y) = u + (w - u) = w . $$ {#eq:dbcx-correct}
Vậy $w$ là một đối bờ, và $x$ không là phần đầu của một đối chu trình. Các lớp của $x$ và $w$ mất đi cùng nhau. Đây là một vi phân $d_2$ từ $(0, 1)$ đến $(2, 0)$. Trong lưới, nó là một bậc thang: từ $x$ sang phải đến $u$, xuống $y$, và sang phải đến $w$.

Bây giờ cả hai phép đếm cho $2$, nhưng các vị trí khác nhau: $(0, 0)$ và $(0, 2)$ trong một phép đếm, và $(0, 0)$ và $(1, 1)$ trong phép đếm kia. Đối chu trình đứng sau chúng là một:
$$ D(a + b) = v - v = 0 . $$
Nó có thành phần $a$ trong cột $0$ và thành phần $b$ trong cột $1$. Khi đọc theo cột, ta thấy thành phần đầu tiên của nó từ bên trái, là $a$. Khi đọc theo hàng, ta thấy thành phần đầu tiên từ dưới lên, là $b$. Cả hai có bậc toàn phần $2$.

::: example ex:dbcx-opening (Đối đồng điều của phức toàn phần)
Các bậc $0, \dots, 4$ của $\operatorname{Tot}(C)$ có các số chiều $1, 2, 5, 3, 1$. Các hạng của $D$ là $0, 2, 2, 1$. Vậy đối đồng điều có các số chiều $1, 0, 1, 0, 0$. Các lớp của $e$ và của $a + b$ là một cơ sở.
:::

Vậy một phức có hai dãy phổ với một giới hạn. Thường thì một trong hai dãy cho ngay giới hạn, và khi đó dãy kia là một khẳng định về các trang của nó.

::: check chk:dbcx-opening
1. Kiểm tra trong @eq:dbcx-nine rằng các hình vuông bắt đầu tại $s$ và tại $y$ giao hoán.
2. Bạn sẽ bỏ các phần tử cơ sở nào khỏi $C$ để cả hai thứ tự làm việc cho cùng các lớp tại cùng các vị trí?
3. Thay $d_Iy = w$ bằng $d_Iy = 0$. Hai phép đếm cho gì, và bây giờ đối đồng điều toàn phần là gì?
:::
