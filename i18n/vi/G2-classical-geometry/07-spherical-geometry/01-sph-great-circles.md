---
title: Đường tròn lớn và khoảng cách
source: content/G2-classical-geometry/07-spherical-geometry/01-sph-great-circles.md
source_hash: "aa936f2b"
translator: agent
reviewed_by: ""
---

Mặt cầu đơn vị là tập $S^2 = \{ x \in \mathbb{R}^3 : \langle x, x \rangle = 1 \}$ của các vectơ có độ dài $1$. Các điểm của nó là các điểm của hình học của ta, và các đường thẳng của nó đến từ các mặt phẳng đi qua $0$.

## Đường tròn lớn

Một mặt phẳng đi qua $0$ cắt mặt cầu theo một đường tròn bán kính $1$.

::: definition def:sph-great-circle (Đường tròn lớn)
Một **đường tròn lớn** là giao của $S^2$ với một mặt phẳng đi qua $0$. Với một vectơ đơn vị $n$, đường tròn lớn có cực $n$ là tập $C_n = \{ x \in S^2 : \langle n, x \rangle = 0 \}$.
:::

::: lean def:sph-great-circle
:::

Các vectơ $n$ và $-n$ cho cùng một đường tròn lớn, nên mỗi đường tròn lớn có hai cực. Xích đạo là đường tròn lớn có các cực $(0, 0, \pm 1)$, và các kinh tuyến là các đường tròn lớn đi qua hai cực này. Các vĩ tuyến khác không phải là đường tròn lớn.

::: definition def:sph-antipodal (Điểm xuyên tâm đối)
Các điểm $x$ và $-x$ của $S^2$ là các **điểm xuyên tâm đối**. Điểm $-x$ là điểm xuyên tâm đối của $x$, và ánh xạ $x \mapsto -x$ là ánh xạ xuyên tâm đối.
:::

::: lean def:sph-antipodal
:::

Nếu $x$ nằm trên một đường tròn lớn, thì $-x$ cũng nằm trên nó, vì $\langle n, -x \rangle = -\langle n, x \rangle$. Vậy mỗi đường tròn lớn là một hợp của các cặp điểm xuyên tâm đối.

::: proposition prop:sph-great-circles-meet (Đường tròn lớn và điểm) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Hai đường tròn lớn phân biệt gặp nhau tại đúng hai điểm, và hai điểm này xuyên tâm đối.
2. Hai điểm $x$ và $y$ của $S^2$ với $y \ne \pm x$ nằm trên đúng một đường tròn lớn. Cực của nó là $(x \times y) / |x \times y|$.
3. Hai điểm xuyên tâm đối nằm trên vô hạn đường tròn lớn.
:::

::: proof
(1) Cho các cực là $n$ và $m$, với $m \ne \pm n$. Hai mặt phẳng phân biệt, nên chúng gặp nhau theo một đường thẳng đi qua $0$. Tích có hướng $n \times m$ trực giao với $n$ và với $m$, và nó khác $0$, nên nó sinh ra đường thẳng này. Đường thẳng gặp mặt cầu tại hai điểm $\pm u$ với $u = (n \times m) / |n \times m|$.

(2) Các vectơ $x$ và $y$ độc lập tuyến tính, nên chúng sinh ra đúng một mặt phẳng đi qua $0$. Vectơ $x \times y$ trực giao với mặt phẳng này và khác $0$.

(3) Mỗi mặt phẳng chứa đường thẳng sinh bởi $x$ đều chứa $x$ và $-x$, và có vô hạn mặt phẳng như vậy.
:::

Theo phần (1), hai đường thẳng luôn gặp nhau, nên không có đường song song. Phần (3) cho thấy tiên đề liên thuộc I1 của @def:hax-incidence-geometry không đúng trên mặt cầu. Ta sửa điều này trong @sec:sph-elliptic. @fig:sph-great-circles minh họa các phần (1) và (2).

::: figure fig:sph-great-circles {fig=g2-sph-great-circles width=1}
(a) Các đường tròn lớn có các cực $n$ và $m$ cắt nhau tại $u$ và tại điểm xuyên tâm đối $-u$ của nó, điểm này bị khuất sau mặt cầu. (b) Khoảng cách của $x$ và $y$ là góc $d$ giữa chúng tại tâm $0$.
:::

## Khoảng cách cầu

::: definition def:sph-distance (Khoảng cách cầu)
**Khoảng cách cầu** của hai điểm $x$ và $y$ của $S^2$ là $d(x, y) = \arccos \langle x, y \rangle$, một số trong $[0, \pi]$.
:::

::: lean def:sph-distance
:::

Khoảng cách bằng $0$ đúng khi $x = y$, và bằng $\pi$ đúng khi $y = -x$. Nó cũng là một độ dài. Cho $y \ne \pm x$, và cho $u$ là vectơ đơn vị theo hướng của $y - \langle x, y \rangle x$, phần của $y$ trực giao với $x$. Với $d = d(x, y)$, ta được $y = \cos d \, x + \sin d \, u$. Đường cong

$$\gamma(t) = \cos t \, x + \sin t \, u, \quad 0 \le t \le d,$$

chạy dọc theo đường tròn lớn đi qua $x$ và $y$, từ $x$ đến $y$. Tốc độ của nó là $|\gamma'(t)| = |-\sin t \, x + \cos t \, u| = 1$, nên độ dài của nó là $d$. Ảnh của $\gamma$ là [cung]{.idx} ngắn hơn $xy$ của đường tròn lớn từ $x$ đến $y$. Trên Trái Đất, với bán kính $6371$ km, khoảng cách tính bằng kilômét là $6371 \, d(x, y)$.

## Bất đẳng thức tam giác

::: theorem thm:sph-triangle-inequality (Bất đẳng thức tam giác)
Với mỗi ba điểm $x$, $y$, $z$ của $S^2$,
$$d(x, z) \le d(x, y) + d(y, z).$$
Khi $d(x, y) + d(y, z) \le \pi$, đẳng thức xảy ra đúng khi $y$ nằm trên cung $xz$.
:::

::: proof
Đặt $a = d(x, y)$ và $b = d(y, z)$. Nếu $a + b \ge \pi$, bất đẳng thức đúng vì $d(x, z) \le \pi$. Nếu $a = 0$ hoặc $b = 0$, nó đúng với dấu bằng. Vậy cho $0 < a$, $0 < b$ và $a + b < \pi$. Như trên, viết
$$x = \cos a \, y + \sin a \, u, \qquad z = \cos b \, y + \sin b \, v,$$
với các vectơ đơn vị $u$ và $v$ trực giao với $y$. Khi đó
$$\langle x, z \rangle = \cos a \cos b + \sin a \sin b \, \langle u, v \rangle \ge \cos a \cos b - \sin a \sin b = \cos(a + b),$$
vì $\langle u, v \rangle \ge -1$ và $\sin a \sin b > 0$. Hàm arccos giảm trên $[-1, 1]$, nên $d(x, z) \le a + b$.

Đẳng thức xảy ra đúng khi $\langle u, v \rangle = -1$, tức là khi $v = -u$. Khi đó $x$, $y$ và $z$ nằm trên đường tròn lớn đi qua $y$ trong mặt phẳng của $y$ và $u$. Điểm $x$ ở góc $a$ về một phía của $y$ và $z$ ở góc $b$ về phía kia, nên $y$ nằm trên cung $xz$.
:::

::: lean thm:sph-triangle-inequality
:::

Vậy $(S^2, d)$ là một không gian mêtric, và các cung của đường tròn lớn là các đường ngắn nhất của nó. Chúng đóng vai trò của các đoạn thẳng trong mặt phẳng.

::: check chk:sph-great-circles
1. Tính $d(x, y)$ với $x = (1, 0, 0)$ và $y = (1, 1, 0)/\sqrt{2}$, và với $x = (0, 0, 1)$ và $y = (0, 0, -1)$.
2. Tìm một cực của đường tròn lớn đi qua $(1, 0, 0)$ và $(0, 0, 1)$. Tọa độ nào bằng $0$ trên đường tròn này?
3. Các đường tròn lớn $x_3 = 0$ và $x_1 = 0$ gặp nhau ở đâu?
:::
