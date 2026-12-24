---
title: Mặt phẳng eliptic
source: content/G2-classical-geometry/07-spherical-geometry/06-sph-elliptic.md
source_hash: "8a6021a1"
translator: agent
reviewed_by: ""
---

Trên mặt cầu, hai điểm xuyên tâm đối nằm trên vô hạn đường tròn lớn, nên tiên đề liên thuộc I1 không đúng. Ta sửa điều này bằng cách dán mỗi điểm với điểm xuyên tâm đối của nó. Năm 1871, Felix Klein gọi nó là mặt phẳng eliptic [@klein1871].

::: definition def:sph-elliptic-plane (Mặt phẳng eliptic)
**Mặt phẳng eliptic** có các điểm là các cặp $\{ x, -x \}$ gồm hai điểm xuyên tâm đối của $S^2$. Các đường thẳng của nó là các đường tròn lớn, mỗi đường được xem như tập các cặp mà nó chứa. Khoảng cách của các điểm $\{ x, -x \}$ và $\{ y, -y \}$ là $\arccos |\langle x, y \rangle|$.
:::

::: lean def:sph-elliptic-plane
:::

Khoảng cách là số nhỏ hơn trong hai số $d(x, y)$ và $d(x, -y)$, nên nó nằm trong $[0, \pi/2]$, và nó không phụ thuộc vào việc chọn $x$ và $y$ trong các cặp của chúng. Mỗi cặp sinh ra một đường thẳng đi qua $0$, nên mặt phẳng eliptic là tập các đường thẳng đi qua $0$ trong $\mathbb{R}^3$, và các đường thẳng của nó là các mặt phẳng đi qua $0$. @fig:sph-elliptic vẽ hai mô hình. Chương 8 nghiên cứu tập này như mặt phẳng xạ ảnh thực, không có khoảng cách.

::: proposition prop:sph-elliptic-lines (Các đường thẳng của mặt phẳng eliptic) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Hai điểm phân biệt của mặt phẳng eliptic nằm trên đúng một đường thẳng.
2. Hai đường thẳng phân biệt của mặt phẳng eliptic gặp nhau tại đúng một điểm.
3. Mặt phẳng eliptic là một hình học liên thuộc không có đường thẳng song song.
:::

::: proof
(1) Hai điểm phân biệt là các cặp $\{ x, -x \}$ và $\{ y, -y \}$ với $y \ne \pm x$. Theo @prop:sph-great-circles-meet, có đúng một đường tròn lớn chứa $x$ và $y$, và nó cũng chứa $-x$ và $-y$.

(2) Theo @prop:sph-great-circles-meet, hai đường tròn lớn phân biệt gặp nhau tại hai điểm $\pm u$, chúng tạo thành một điểm của mặt phẳng eliptic.

(3) Phần (1) là tiên đề I1. Mỗi đường thẳng có vô hạn điểm, điều này cho I2. Các cặp của $e_1$, $e_2$ và $e_3$ không nằm trên một đường thẳng, vì $e_1$, $e_2$, $e_3$ không nằm trong một mặt phẳng, điều này cho I3. Theo (2), không có hai đường thẳng nào song song.
:::

::: figure fig:sph-elliptic {fig=g2-sph-elliptic width=1}
(a) Một điểm của mặt phẳng eliptic là một cặp $x$, $-x$, ở đây được nối bằng một đường chấm đi qua $0$. Hai đường tròn lớn gặp nhau tại $u$ và $-u$, chúng tạo thành một điểm. (b) Mỗi cặp có một đại diện trong nửa mặt cầu trên đóng, ở đây nhìn từ trên xuống thành một đĩa. Các điểm đối nhau trên vành, như $P$ và $P'$, tạo thành một điểm. Mỗi đường thẳng là một nửa đường tròn lớn, từ một điểm của vành tới điểm đối diện, và hai đường thẳng gặp nhau một lần.
:::

## Không phải một mặt phẳng Hilbert

Mặt phẳng eliptic không có đường song song, nên tiên đề Playfair đúng. Nhưng nó không phải là một mặt phẳng Hilbert, vì trong mỗi mặt phẳng Hilbert, cách dựng bằng các góc so le trong cho một đường song song đi qua mỗi điểm nằm ngoài một đường thẳng (@prop:hax-alternate-angles).

Thật ra các tiên đề thứ tự không đúng. Theo @thm:hax-plane-separation, một đường thẳng của một mặt phẳng Hilbert chia mặt phẳng thành hai phía, nhưng một đường thẳng của mặt phẳng eliptic thì không. Cho $\ell$ là đường tròn lớn có cực $n$, và cho $P$ và $Q$ là các điểm không nằm trên $\ell$. Chọn các đại diện $x$ của $P$ và $y$ của $Q$ với $\langle x, n \rangle > 0$ và $\langle y, n \rangle > 0$. Cung $xy$ gồm các vectơ đơn vị $(\lambda x + \mu y)/|\lambda x + \mu y|$ với $\lambda, \mu \ge 0$, nên nó nằm trong nửa mặt cầu mở $\langle \cdot, n \rangle > 0$. Vậy $P$ và $Q$ được nối bằng một đường đi không gặp $\ell$, và không có hai phía.

Các điểm gần $\ell$ đến từ dải $|\langle x, n \rangle| < \sin \varepsilon$ trên mặt cầu, với $x$ được dán với $-x$. Cắt dải tại hai chỗ xuyên tâm đối và giữ lại một nửa. Ánh xạ xuyên tâm đối dán hai đầu của nó và đổi dấu của $\langle x, n \rangle$, nên phép dán có một nửa vòng xoắn. Vậy mặt phẳng eliptic chứa một dải Möbius, và nó không định hướng được.

## Diện tích và tam giác

Một tam giác nhỏ trong mặt phẳng eliptic đến từ hai tam giác xuyên tâm đối trên mặt cầu có cùng các góc. Mặt phẳng eliptic có diện tích $2\pi$, và định lý Girard vẫn đúng mà không cần thay đổi. Vậy tổng các góc của mỗi tam giác lớn hơn $\pi$. Chương 10 và 11 dựng mặt phẳng hyperbolic, nơi tổng này nhỏ hơn $\pi$.

::: check chk:sph-elliptic
1. Tìm khoảng cách eliptic của các điểm cho bởi $(1, 0, 0)$ và $(-1, 1, 0)/\sqrt{2}$.
2. Tìm điểm mà các đường thẳng $x_1 = 0$ và $x_2 = x_3$ của mặt phẳng eliptic gặp nhau.
3. Khoảng cách lớn nhất của hai điểm của mặt phẳng eliptic là bao nhiêu?
:::
