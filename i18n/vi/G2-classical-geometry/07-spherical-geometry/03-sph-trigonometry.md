---
title: Lượng giác cầu
source: content/G2-classical-geometry/07-spherical-geometry/03-sph-trigonometry.md
source_hash: "428edc20"
translator: agent
reviewed_by: ""
---

Một tam giác trên mặt cầu có ba cạnh và ba góc. Các nhà thiên văn cần những định luật nối chúng với nhau để tính vị trí của các ngôi sao. Ta chứng minh chúng bằng tích vô hướng và tích có hướng.

## Tam giác và các góc của nó

::: definition def:sph-triangle (Tam giác cầu)
Một **tam giác cầu** $ABC$ được cho bởi ba điểm $A$, $B$, $C$ của $S^2$ không cùng nằm trên một đường tròn lớn. Các cạnh của nó là các cung $BC$, $CA$, $AB$, với các độ dài
$$a = d(B, C), \quad b = d(C, A), \quad c = d(A, B).$$
Góc của nó tại $C$ là góc giữa các vectơ tiếp xúc tại $C$ của các cung $CA$ và $CB$. Ta cũng viết $A$, $B$, $C$ cho các góc.
:::

::: lean def:sph-triangle
:::

Các đỉnh độc lập tuyến tính, nên không có hai đỉnh nào bằng nhau hay xuyên tâm đối, và mọi cạnh và mọi góc đều nằm trong $(0, \pi)$.

Vectơ tiếp xúc tại $C$ của cung $CA$ là vectơ đơn vị $t_A$ theo hướng của $A - \langle A, C \rangle C$. Như trong @sec:sph-great-circles,
$$A = \cos b \, C + \sin b \, t_A, \qquad B = \cos a \, C + \sin a \, t_B,$$
trong đó $t_B$ là vectơ tiếp xúc của cung $CB$, và $\cos C = \langle t_A, t_B \rangle$. Ánh xạ $v \mapsto C \times v$ xoay mặt phẳng trực giao với $C$ một góc vuông, và nó biến $t_A$ thành một bội của $C \times A$. Vậy góc tại $C$ cũng là góc giữa các pháp tuyến $C \times A$ và $C \times B$ của các mặt phẳng chứa hai cạnh.

::: theorem thm:sph-law-cosines (Định lý côsin)
Trong một tam giác cầu,
$$\cos c = \cos a \cos b + \sin a \sin b \cos C.$$
:::

::: proof
Lấy tích trong của hai công thức của $A$ và $B$ ở trên. Vì $t_A$ và $t_B$ trực giao với $C$,
$$\cos c = \langle A, B \rangle = \cos a \cos b + \sin a \sin b \, \langle t_A, t_B \rangle = \cos a \cos b + \sin a \sin b \cos C.$$
:::

::: lean thm:sph-law-cosines
:::

Định lý côsin cho cạnh thứ ba từ hai cạnh và góc xen giữa chúng, và nó cho mỗi góc từ ba cạnh.

## Tam giác cực

Các cực của các cạnh của một tam giác tạo thành một tam giác thứ hai, được vẽ trong @fig:sph-polar.

::: definition def:sph-polar-triangle (Tam giác cực)
Cho $ABC$ là một tam giác cầu. Cho $A'$ là vectơ đơn vị trực giao với $B$ và $C$ với $\langle A', A \rangle > 0$, và định nghĩa $B'$ và $C'$ theo cùng cách. Tam giác $A'B'C'$ là **tam giác cực** của $ABC$.
:::

::: lean def:sph-polar-triangle
:::

Vậy $A'$ là cực của đường tròn lớn $BC$ nằm cùng phía với $A$. Nếu $\det(A, B, C) > 0$, thì $A' = (B \times C)/|B \times C|$, và $B'$ và $C'$ có được bằng một hoán vị vòng quanh các chữ cái.

::: figure fig:sph-polar {fig=g2-sph-polar width=0.5}
Một tam giác $ABC$ và tam giác cực $A'B'C'$ của nó. Đỉnh $A'$ là cực của cạnh $BC$ nằm về phía của $A$. Chương trình vẽ hình kiểm tra rằng các cạnh của $A'B'C'$ là $\pi - A$, $\pi - B$ và $\pi - C$.
:::

::: proposition prop:sph-polar-duality (Đối ngẫu cực) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A'B'C'$ là tam giác cực của $ABC$, với các cạnh $a'$, $b'$, $c'$ và các góc $A'$, $B'$, $C'$.

1. $A'B'C'$ là một tam giác cầu, và tam giác cực của nó là $ABC$.
2. Các cạnh của mỗi tam giác bằng $\pi$ trừ các góc của tam giác kia:
$$a' = \pi - A, \quad b' = \pi - B, \quad c' = \pi - C, \qquad a = \pi - A', \quad b = \pi - B', \quad c = \pi - C'.$$
:::

::: proof
(1) Cho $M$ là ma trận có các hàng $A'$, $B'$, $C'$, và $N$ là ma trận có các cột $A$, $B$, $C$. Tích $MN$ có các phần tử $\langle A', A \rangle$, $\langle B', B \rangle$, $\langle C', C \rangle$ trên đường chéo, tất cả đều dương, và $0$ ở những chỗ khác. Vậy $M$ khả nghịch, và $A'$, $B'$, $C'$ độc lập tuyến tính. Ngoài ra $A \perp B', C'$ và $\langle A, A' \rangle > 0$, nên $A$ là đỉnh thứ nhất của tam giác cực của $A'B'C'$.

(2) Cho $t_B$ và $t_C$ là các vectơ tiếp xúc tại $A$ của các cung $AB$ và $AC$, trong mặt phẳng $P$ trực giao với $A$. Điểm $B'$ trực giao với $A$ và $C$, nên nó nằm trong $P$ và trực giao với $t_C$. Từ $B = \cos c \, A + \sin c \, t_B$ ta được $\langle B', t_B \rangle > 0$. Tương tự, $C' \in P$, $C' \perp t_B$ và $\langle C', t_C \rangle > 0$.

Lấy tọa độ trong $P$ với $t_B = (1, 0)$ và $t_C = (\cos A, \sin A)$. Các vectơ đơn vị trực giao với $t_C$ là $\pm(\sin A, -\cos A)$, và điều kiện $\langle B', t_B \rangle > 0$ cho $B' = (\sin A, -\cos A)$. Tương tự, $C' = (0, 1)$. Vậy $\cos a' = \langle B', C' \rangle = -\cos A$, và $a' = \pi - A$. Hai cạnh kia được suy ra theo cùng cách. Theo (1), tam giác cực của $A'B'C'$ là $ABC$, nên cùng lập luận áp dụng cho $A'B'C'$ cho $a = \pi - A'$, $b = \pi - B'$ và $c = \pi - C'$.
:::

Tam giác cực biến các phát biểu về cạnh thành các phát biểu về góc.

::: theorem thm:sph-dual-law-cosines (Định lý côsin đối ngẫu) {lean="none: chứng minh cần đối ngẫu cực, mà thư viện này chưa phát biểu"}
Trong một tam giác cầu,
$$\cos C = -\cos A \cos B + \sin A \sin B \cos c.$$
:::

::: proof
Áp dụng @thm:sph-law-cosines cho tam giác cực: $\cos c' = \cos a' \cos b' + \sin a' \sin b' \cos C'$. Theo @prop:sph-polar-duality, $c' = \pi - C$, $a' = \pi - A$, $b' = \pi - B$ và $C' = \pi - c$. Vì $\cos(\pi - x) = -\cos x$ và $\sin(\pi - x) = \sin x$, đây là $-\cos C = \cos A \cos B - \sin A \sin B \cos c$.
:::

Định lý đối ngẫu cho mỗi cạnh từ ba góc, nên trên mặt cầu các góc xác định kích thước của một tam giác (@cor:sph-no-similar).

## Định lý sin

::: theorem thm:sph-law-sines (Định lý sin) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trong một tam giác cầu,
$$\frac{\sin A}{\sin a} = \frac{\sin B}{\sin b} = \frac{\sin C}{\sin c}.$$
:::

::: proof
Theo @thm:sph-law-cosines, $\sin a \sin b \cos C = \cos c - \cos a \cos b$. Vậy
$$\sin^2 a \sin^2 b \sin^2 C = (1 - \cos^2 a)(1 - \cos^2 b) - (\cos c - \cos a \cos b)^2 = \Delta,$$
trong đó
$$\Delta = 1 - \cos^2 a - \cos^2 b - \cos^2 c + 2 \cos a \cos b \cos c.$$
Khi đó $\sin^2 C / \sin^2 c = \Delta / (\sin^2 a \sin^2 b \sin^2 c)$. Vế phải không đổi khi ta hoán vị $a$, $b$, $c$, nên ba thương $\sin^2 A / \sin^2 a$, $\sin^2 B / \sin^2 b$, $\sin^2 C / \sin^2 c$ bằng nhau. Mọi giá trị sin đều dương, nên ta có thể lấy căn bậc hai.
:::

Số $\Delta$ là định thức của ma trận các tích trong của $A$, $B$, $C$, nên $\Delta = \det(A, B, C)^2$ (@exr:sph-law-sines).

## Tam giác nhỏ

Một phần nhỏ của mặt cầu trông phẳng, và định lý của mặt phẳng là giới hạn của định lý trên mặt cầu.

::: proposition prop:sph-small-triangles (Tam giác nhỏ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trên mặt cầu bán kính $R$, cho một tam giác có các độ dài cạnh $a$, $b$, $c$ và góc $C$ đối diện $c$. Với $a$, $b$ và $C$ cố định,
$$c^2 = a^2 + b^2 - 2ab \cos C + O(1/R^2) \quad \text{khi } R \to \infty.$$
:::

::: proof
Trên mặt cầu đơn vị, các cạnh là $a/R$, $b/R$, $c/R$, nên @thm:sph-law-cosines cho
$$\cos \frac{c}{R} = \cos \frac{a}{R} \cos \frac{b}{R} + \sin \frac{a}{R} \sin \frac{b}{R} \cos C.$$
Theo bất đẳng thức tam giác, $c \le a + b$, nên $c$ bị chặn. Dùng $\cos x = 1 - x^2/2 + O(x^4)$ và $\sin x = x + O(x^3)$ với $x$ nhỏ. Vế trái là $1 - c^2/(2R^2) + O(R^{-4})$, và vế phải là $1 - (a^2 + b^2)/(2R^2) + ab \cos C / R^2 + O(R^{-4})$. Trừ đi $1$ và nhân với $-2R^2$.
:::

::: check chk:sph-trigonometry
1. Một tam giác cầu đều có cạnh $a = \pi/3$. Tìm $\cos A$ bằng định lý côsin.
2. Tam giác cực của một tam giác có các góc $\pi/2$, $\pi/2$, $\pi/3$. Các cạnh của tam giác đó là bao nhiêu?
3. Một tam giác cầu có các góc $A = B = \pi/2$. Dùng định lý côsin đối ngẫu để tìm các cạnh $a$ và $b$.
:::
