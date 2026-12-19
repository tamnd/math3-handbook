---
title: Đường bậc ba có một điểm hữu tỉ
source: content/T4-elliptic-curves/02-group-law/06-glaw-nagell.md
source_hash: "1485664c"
translator: agent
reviewed_by: ""
---

Các đường bậc ba $u^3 + v^3 = k$ của Diophantus và Euler không có số hạng $y^2$ nào. Mục này chỉ ra rằng một đường bậc ba không kỳ dị có một điểm uốn hữu tỉ là một phương trình Weierstrass trá hình.

## Đưa điểm uốn ra vô cực

Một *phép đổi tọa độ xạ ảnh* trên $K$ thay $x$, $y$, $z$ bằng ba dạng tuyến tính của chúng, với hệ số trong $K$ và ma trận khả nghịch. Nó biến đường thẳng thành đường thẳng, đường bậc ba không kỳ dị thành đường bậc ba không kỳ dị, điểm uốn thành điểm uốn, và $K$-điểm thành $K$-điểm.

::: theorem thm:glaw-cubic-to-weierstrass (Phép rút gọn Nagell cho một đường bậc ba có điểm uốn hữu tỉ)
Cho $C$ là một đường bậc ba phẳng không kỳ dị trên $K$, và cho $P \in C(K)$ là một điểm uốn. Khi đó một phép đổi tọa độ xạ ảnh trên $K$ đưa $C$ thành một phương trình Weierstrass, và đưa $P$ thành điểm $O = [0 : 1 : 0]$.
:::

::: proof
Gọi $T$ là tiếp tuyến tại $P$. Các hệ số của nó là các đạo hàm riêng của đa thức bậc ba tại $P$, nên nó được định nghĩa trên $K$.

Bước 1: chọn tọa độ. Cho $z$ mới xác định $T$, cho $x$ mới triệt tiêu tại $P$ và độc lập với $z$, và cho $y(P) \neq 0$. Khi đó $P = [0 : 1 : 0]$ và $T$ là $z = 0$.

Bước 2: đọc ra dạng của phương trình. Vì $T$ chỉ cắt $C$ tại $P$, dạng bậc ba $F$ của $C$ có $F(x, y, 0) = cx^3$ với $c \neq 0$. Vậy
$$ F = cx^3 + dy^2z + exyz + fyz^2 + gx^2z + hxz^2 + mz^3 . $$ {#eq:glaw-nagell-form}
Tại $P$, đạo hàm riêng duy nhất có thể khác không là $F_z = d$, nên $d \neq 0$.

Bước 3: co giãn. Trong bản đồ $z = 1$, đặt $x = -\tfrac{d}{c}X$ và $y = \tfrac{d}{c}Y$. Khi đó $cx^3 = -\tfrac{d^3}{c^2}X^3$ và $dy^2 = \tfrac{d^3}{c^2}Y^2$. Chia $F$ cho $d^3/c^2$ ta được
$$ Y^2 + a_1XY + a_3Y = X^3 + a_2X^2 + a_4X + a_6 , $$
với
$$ a_1 = -\frac{e}{d} , \quad a_2 = -\frac{g}{d} , \quad a_3 = \frac{cf}{d^2} , \quad a_4 = \frac{ch}{d^2} , \quad a_6 = -\frac{c^2m}{d^3} . $$
Đây là một phương trình Weierstrass, và điểm $P$ ở vô cực theo hướng trục $y$ là điểm $O$ của nó.
:::

Điểm uốn là cần thiết, vì $O$ là một điểm uốn và một phép đổi tuyến tính biến điểm uốn thành điểm uốn. Một đường bậc ba có một điểm hữu tỉ không phải điểm uốn vẫn có một mô hình Weierstrass, nhưng phép đổi không còn tuyến tính. Nagell cũng đưa ra một cách dựng cho trường hợp đó [@nagell1928], và @exr:glaw-nagell đi theo cách dựng ấy.

Phép đổi biến đường thẳng thành đường thẳng và $P$ thành $O$, nên nó chuyển nhóm dây cung và tiếp tuyến của $C(K)$ với phần tử không $P$ thành nhóm của @def:glaw-group.

## Đường bậc ba Fermat

Lấy $u^3 + v^3 = kw^3$ với $k \in \mathbb{Q}$, $k \neq 0$; với $k = 1$ đây là đường bậc ba Fermat (@fig:glaw-fermat-cubic). Gradient tại $[1 : -1 : 0]$ là $(3, 3, 0)$, nên tiếp tuyến là $u + v = 0$. Nó cắt đường bậc ba tại nơi $-kw^3 = 0$, tức là tại $[1 : -1 : 0]$ ba lần, nên điểm này là một điểm uốn hữu tỉ.

Chứng minh của @thm:glaw-cubic-to-weierstrass cho ta các tọa độ. Lấy $z = u + v$, xác định tiếp tuyến, $x = w$, triệt tiêu tại điểm uốn, và $y = u - v$. Khi đó $u = (y + z)/2$ và $v = (z - y)/2$, và
$$ u^3 + v^3 = (u + v)\big( (u + v)^2 - 3uv \big) = z \cdot \frac{z^2 + 3y^2}{4} . $$
Đường bậc ba trở thành $-4kx^3 + 3y^2z + z^3 = 0$, có dạng @eq:glaw-nagell-form với $c = -4k$, $d = 3$ và $m = 1$. Bước 3 và một phép co giãn với $\lambda = \tfrac13$ cho mệnh đề sau, mà ta cũng có thể kiểm tra trực tiếp.

::: proposition prop:glaw-fermat-cubic (Đường bậc ba Fermat như một phương trình Weierstrass)
Cho $k \in \mathbb{Q}$ với $k \neq 0$. Các ánh xạ
$$ (u, v) \mapsto (X, Y) = \left( \frac{12k}{u + v}, \frac{36k(u - v)}{u + v} \right) , \qquad (X, Y) \mapsto (u, v) = \left( \frac{36k + Y}{6X}, \frac{36k - Y}{6X} \right) $$
là các song ánh ngược nhau giữa các điểm hữu tỉ của $u^3 + v^3 = k$ và các điểm hữu tỉ khác $O$ của
$$ Y^2 = X^3 - 432k^2 $$ {#eq:glaw-fermat-model}
Điểm $[1 : -1 : 0]$ ở vô cực của đường bậc ba tương ứng với $O$.
:::

::: proof
Một điểm hữu tỉ của đường bậc ba afin có $u + v \neq 0$, vì $u + v = 0$ sẽ cho $u^3 + v^3 = 0 \neq k$. Một điểm hữu tỉ của @eq:glaw-fermat-model có $X \neq 0$, vì $X = 0$ sẽ cho $Y^2 = -432k^2 < 0$. Vậy cả hai ánh xạ đều được định nghĩa.

Cho $(X, Y)$ nằm trên @eq:glaw-fermat-model và cho $(u, v)$ là ảnh của nó. Khi đó $u + v = 12k/X$ và $uv = (1728k^2 - X^3)/(36X^2)$, nên $(u + v)^2 - 3uv = X/12$ và $u^3 + v^3 = k$.

Vì $u - v = Y/(3X)$, ánh xạ thứ nhất đưa $(u, v)$ trở lại $(X, Y)$. Theo thứ tự ngược lại, $(36k + Y)/(6X) = 72ku/(72k) = u$, và tương tự tọa độ thứ hai là $v$. Ảnh của ánh xạ thứ nhất nằm trên @eq:glaw-fermat-model vì các ánh xạ đến từ phép đổi tọa độ ở trên, phép đổi này đưa $[1 : -1 : 0]$ thành $O$.
:::

Với $k = 1$ mô hình là $Y^2 = X^3 - 432$, với $j = 0$. Các điểm $(1, 0)$ và $(0, 1)$ đi tới $(12, 36)$ và $(12, -36)$. Euler đã chứng minh rằng $u^3 + v^3 = w^3$ không có nghiệm nguyên khác không [@weil1984]. Theo ngôn ngữ của chương này, định lý của ông nói rằng $Y^2 = X^3 - 432$ có đúng ba điểm hữu tỉ: $O$ và $(12, \pm 36)$. Tiếp tuyến tại $(12, 36)$, có hệ số góc 6, chỉ gặp đường cong tại đó, nên $2(12, 36) = (12, -36)$, và nhóm là nhóm cyclic cấp 3.

## Tổng của hai lập phương hữu tỉ

Những số hữu tỉ nào là tổng của hai lập phương hữu tỉ? Trên mô hình, phép đổi chỗ $u$ và $v$ là ánh xạ $P \mapsto -P$.

::: example ex:glaw-sum-cubes-nine (Số 9)
Điểm $(1, 2)$ của $u^3 + v^3 = 9$ đi tới $P = (36, -108)$ trên $Y^2 = X^3 - 34992$. Khi đó $2P = (252, 3996)$ quay về
$$ \left( \frac{20}{7} \right)^3 + \left( -\frac{17}{7} \right)^3 = \frac{8000 - 4913}{343} = \frac{3087}{343} = 9 . $$
Tiếp theo $3P = (73, -595)$ cho $u = -271/438$ và $v = 919/438$, một nghiệm thứ ba.
:::

::: example ex:glaw-sum-cubes-seven (Số 7)
Đường bậc ba $u^3 + v^3 = 7$ có điểm $(2, -1)$, đi tới $P = (84, 756)$ trên $Y^2 = X^3 - 21168$. Khi đó $2P = (28, 28)$ quay về $(5/3, 4/3)$, và quả thật $125 + 64 = 7 \cdot 27$. Tiếp theo $3P = (57, -405)$ cho $(-17/38, 73/38)$.
:::

Số 7 không phải là tổng của hai lập phương nguyên dương, nhưng luật nhóm tìm được hai lập phương hữu tỉ dương sau hai bước. Một nghiệm duy nhất sinh ra vô hạn nghiệm, trừ khi nó là một điểm xoắn.

::: figure fig:glaw-fermat-cubic {fig=t4-glaw-fermat-cubic width=0.95}
Trái: đường bậc ba Fermat thực $u^3 + v^3 = 1$, với tiệm cận $u + v = 0$ của nó, cũng là tiếp tuyến tại điểm uốn $[1 : -1 : 0]$ ở vô cực. Phải: mô hình Weierstrass $Y^2 = X^3 - 432$ của nó. Các điểm $(1, 0)$ và $(0, 1)$ bên trái tương ứng với $(12, 36)$ và $(12, -36)$ bên phải, và điểm uốn ở vô cực tương ứng với $O$.
:::

::: check chk:glaw-nagell
1. Trong @eq:glaw-nagell-form, vì sao $d \neq 0$?
2. Điểm nào của $Y^2 = X^3 - 432 \cdot 81$ tương ứng với nghiệm $(2, 1)$ của $u^3 + v^3 = 9$?
3. Ánh xạ $(u, v) \mapsto (v, u)$ tác động thế nào trên mô hình?
:::
