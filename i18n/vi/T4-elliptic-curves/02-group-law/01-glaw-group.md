---
title: Nhóm các điểm
source: content/T4-elliptic-curves/02-group-law/01-glaw-group.md
source_hash: "f3d32d0d"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường, và tạm thời giả sử đặc số của nó khác 2 và khác 3. Lấy $a, b \in K$ với $4a^3 + 27b^2 \neq 0$, và gọi $E$ là đường bậc ba
$$ y^2 = x^3 + ax + b . $$
Điều kiện này nói rằng $x^3 + ax + b$ có các nghiệm phân biệt, và theo @prop:cubc-weierstrass-smooth điều đó làm cho đường bậc ba không kỳ dị. Trong mặt phẳng xạ ảnh, đường cong là $y^2z = x^3 + axz^2 + bz^3$, với một điểm ở vô cực, $O = [0 : 1 : 0]$.

Ta viết $E(K)$ cho tập các điểm $(x, y) \in K^2$ nằm trên đường cong, cùng với $O$.

## Các đường thẳng cắt đường cong

Ba sự kiện từ Chương 1 làm nền cho phép dựng.

1. Một đường thẳng trên $K$ cắt $E$ tại ba điểm, tính cả bội (@thm:cubc-line-cubic).
2. Nếu hai trong ba điểm nằm trong $E(K)$ thì điểm thứ ba cũng vậy. Với một đường thẳng không thẳng đứng, ba tọa độ $x$ là các nghiệm của một đa thức bậc ba trên $K$, và hai trong số đó nằm trong $K$. Các đường thẳng đứng và $O$ được xử lý trong @thm:cubc-rational-third.
3. Các đường thẳng qua $O$ là các đường thẳng đứng và đường thẳng ở vô cực $z = 0$ (@ex:cubc-weierstrass-infinity). Đường thẳng $z = 0$ cắt $E$ tại nơi $x^3 = 0$, nên $O$ là một điểm uốn với tiếp tuyến $z = 0$.

Với $P, Q \in E(K)$, điểm thứ ba của đường thẳng qua $P$ và $Q$ là $P * Q$. Khi $P = Q$, đường thẳng đó là tiếp tuyến tại $P$. Quy tắc dây cung và tiếp tuyến này (@def:cubc-chord-tangent) chưa phải là một phép toán nhóm (@pit:glaw-star-not-group), và thêm một bước với $O$ sẽ sửa được nó.

::: definition def:glaw-group (Nhóm các điểm)
Cho $E$ là đường bậc ba không kỳ dị $y^2 = x^3 + ax + b$ trên $K$, với điểm $O = [0 : 1 : 0]$. Với $P, Q \in E(K)$, đặt
$$ P + Q = O * (P * Q) , $$
là điểm thứ ba của đường thẳng qua $O$ và $P * Q$. Phép toán này trên $E(K)$ là **luật nhóm** của $E$, và $E(K)$ cùng với nó là nhóm các $K$-điểm của $E$.
:::

Đường thẳng qua $O$ và $R = (x, y)$ là đường thẳng đứng qua $R$, và nó cắt đường cong thêm một lần tại $(x, -y)$. Vậy $O * R$ là điểm đối xứng của $R$ qua trục $x$. Để cộng $P$ và $Q$, bạn tìm $P * Q$ rồi lấy đối xứng.

Với $P = (x, y)$, viết $-P = (x, -y)$, và đặt $-O = O$. Ba quy tắc suy ra từ các sự kiện về đường thẳng (@fig:glaw-inverse).

::: figure fig:glaw-inverse {fig=t4-glaw-inverse width=0.6}
Phần tử nghịch đảo trên $y^2 = x^3 - 2$. Đường thẳng đứng qua $P = (3, 5)$ cắt đường cong thêm một lần tại $-P = (3, -5)$, và điểm thứ ba của nó là $O$ ở đỉnh và đáy của hình. Vậy $P * (-P) = O$, và $P + (-P) = O * O = O$.
:::

- $O * O = O$. Tiếp tuyến tại $O$ là đường thẳng ở vô cực, và nó cắt $E$ ba lần tại $O$.
- $O * P = -P$. Với $P = O$ đây là quy tắc ở trên. Với $P$ afin, đó là đường thẳng đứng qua $P$.
- $P * Q = Q * P$. Đường thẳng qua $P$ và $Q$ cũng là đường thẳng qua $Q$ và $P$.

::: theorem thm:glaw-group-law (Các điểm của một đường cong eliptic tạo thành một nhóm)
Phép toán $+$ biến $E(K)$ thành một nhóm abel. Phần tử không của nó là $O$, và nghịch đảo của một điểm $P$ là $-P$: nghịch đảo của $(x, y)$ là $(x, -y)$.
:::

::: proof
1. Phần tử không. $O + P = O * (O * P) = O * (-P) = P$.
2. Nghịch đảo. Đường thẳng qua $P$ và $-P$ có điểm thứ ba là $O$, nên $P + (-P) = O * O = O$.
3. Tính giao hoán. $P + Q = O * (P * Q) = O * (Q * P) = Q + P$.
4. Tính kết hợp. Đẳng thức $(P + Q) + R = P + (Q + R)$ được chứng minh trong @sec:glaw-associativity.
:::

Tổng vẫn nằm trong $E(K)$ theo sự kiện 2, và điểm đối xứng cũng vậy.

::: pitfall pit:glaw-star-not-group (Điểm thứ ba không phải là một luật nhóm)
Phép toán $*$ có tính giao hoán, nhưng không có tính kết hợp. Lấy $y^2 = x^3 + 1$ với $P = (2, 3)$ và $Q = (0, 1)$. Tiếp tuyến tại $Q$ là $y = 1$, và nó cắt đường cong tại nơi $x^3 = 0$, nên $Q * Q = Q$. Đường thẳng qua $P$ và $Q$ là $y = x + 1$, với điểm thứ ba $(-1, 0)$. Vậy $P * (Q * Q) = (-1, 0)$, trong khi $(P * Q) * Q = P$.
:::

## Một nhóm cấp sáu

Đường cong xuyên suốt $y^2 = x^3 + 1$ có $4a^3 + 27b^2 = 27 \neq 0$. Thử các $x$ nhỏ cho các điểm $(-1, 0)$, $(0, \pm 1)$ và $(2, \pm 3)$.

::: example ex:glaw-double-two-three (Nhân đôi điểm (2, 3))
Cho $P = (2, 3)$ trên $y^2 = x^3 + 1$. Từ $2y\,y' = 3x^2$, tiếp tuyến tại $P$ có hệ số góc 2, nên nó là $y = 2x - 1$. Thay vào phương trình:
$$ (2x - 1)^2 = x^3 + 1 , \qquad x^3 - 4x^2 + 4x = 0 , \qquad x(x - 2)^2 = 0 . $$
Nghiệm thứ ba $x = 0$ cho $P * P = (0, -1)$, nên $2P = (0, 1)$.
:::

Đường thẳng qua $P$ và $2P = (0, 1)$ là $y = x + 1$, và $(x + 1)^2 = x^3 + 1$ cho $x(x - 2)(x + 1) = 0$. Điểm thứ ba $(-1, 0)$ đối xứng với chính nó, nên $3P = (-1, 0)$.

::: proposition prop:glaw-e1-z6 (Một nhóm cyclic cấp 6)
Trên $y^2 = x^3 + 1$ trên $\mathbb{Q}$, sáu điểm
$$ O, \quad (2, 3), \quad (0, 1), \quad (-1, 0), \quad (0, -1), \quad (2, -3) $$
tạo thành một nhóm con của $E(\mathbb{Q})$. Nó là nhóm cyclic cấp 6, sinh bởi $P = (2, 3)$, và các phần tử của nó là $O = 6P$, $P$, $2P$, $3P$, $4P$, $5P$ theo thứ tự đã liệt kê.
:::

::: proof
@ex:glaw-double-two-three và phép tính sau nó cho $2P = (0, 1)$ và $3P = (-1, 0)$. Vì $3P$ có $y = 0$, nó bằng nghịch đảo $-3P$ của chính nó, nên $6P = 3P + 3P = O$. Khi đó $4P = -2P$ và $5P = -P$. Vì $2P, 3P \neq O$, cấp của $P$ là 6.
:::

Euler đã chỉ ra rằng sáu điểm này là toàn bộ $E(\mathbb{Q})$. Tổng là $kP + lP = (k + l)P$, với $k + l$ lấy theo môđulô 6 (@fig:glaw-e1-table).

::: figure fig:glaw-e1-table {fig=t4-glaw-e1-table width=0.95}
Bên trái: sáu điểm hữu tỉ của $y^2 = x^3 + 1$, được đánh nhãn bằng các bội của $P = (2, 3)$. Bên phải: bảng cộng của nhóm. Ô ở hàng $kP$ và cột $lP$ là $(k + l)P$, với $k + l$ lấy theo môđulô 6, và bảng đối xứng qua đường chéo vì nhóm là abel.
:::

Chẳng hạn, đường thẳng qua $3P$ và $P$ lại là $y = x + 1$, với điểm thứ ba $2P$, nên $3P + P = -2P = 4P$.

::: check chk:glaw-group
1. Trên $y^2 = x^3 + 1$, hãy cộng $(0, 1)$ và $(0, -1)$ bằng hình vẽ.
2. Dùng đường thẳng $y = x + 1$ để giải thích vì sao $P + 2P + 3P = O$ với $P = (2, 3)$.
3. Vì sao một điểm $(x, 0)$ của $E(K)$ có cấp 2?
:::
