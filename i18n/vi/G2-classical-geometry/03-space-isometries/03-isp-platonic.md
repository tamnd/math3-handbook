---
title: Các khối Platon
source: content/G2-classical-geometry/03-space-isometries/03-isp-platonic.md
source_hash: "9879ddb9"
translator: agent
reviewed_by: ""
---

Một khối lập phương có sáu mặt hình vuông, ba mặt tại mỗi góc, và mỗi mặt, mỗi cạnh và mỗi góc trông giống hệt mọi mặt, mọi cạnh và mọi góc khác. Có thêm bốn khối nữa có tính chất này, và không có khối nào khác. Euclid kết thúc bộ *Cơ sở* bằng sự kiện này [@heath1908]. Trong mục này ta chứng minh nó bằng công thức Euler và dựng năm khối bằng tọa độ.

Một đa diện lồi là giao bị chặn của hữu hạn nửa không gian đóng và có một điểm trong. Biên của nó gồm các đa giác lồi, gọi là các mặt. Hai mặt gặp nhau tại một cạnh hoặc một đỉnh hoặc không gặp nhau, và mỗi cạnh nằm trên đúng hai mặt. Hai mặt có một cạnh chung tạo thành một góc, gọi là góc nhị diện tại cạnh đó.

::: definition def:isp-regular-polyhedron (Đa diện đều) {lean="none: định nghĩa dùng các mặt và góc nhị diện của một đa diện lồi, mà thư viện này chưa định nghĩa"}
Một **đa diện đều** là một đa diện lồi có các tính chất sau: mọi mặt của nó là các đa giác đều bằng nhau, tại mỗi đỉnh có cùng một số mặt gặp nhau, và mọi góc nhị diện của nó bằng nhau. Một đa diện đều còn được gọi là một **khối Platon**.
:::

::: definition def:isp-schlafli (Ký hiệu Schläfli) {lean="none: định nghĩa dùng đa diện đều, mà thư viện này chưa định nghĩa"}
Một đa diện đều có các mặt là các $p$-giác đều, với $q$ mặt tại mỗi đỉnh, có **ký hiệu Schläfli** $\{p, q\}$.
:::

Một mặt có ít nhất $3$ cạnh và một đỉnh nằm trên ít nhất $3$ mặt, nên $p \ge 3$ và $q \ge 3$. Khối lập phương là $\{4, 3\}$. Ludwig Schläfli dùng các ký hiệu này cho các hình đều trong mỗi số chiều [@schlafli1901].

::: proposition prop:isp-schlafli-inequality (Bất đẳng thức Schläfli) {lean="none: Lean chỉ chứng minh các công thức và (p - 2)(q - 2) < 4 cho các số V, E và F được giả thiết thỏa công thức Euler và các đẳng thức đếm qV = 2E và pF = 2E; Lean không có khối đa diện"}
Một đa diện đều $\{p, q\}$ với $V$ đỉnh, $E$ cạnh và $F$ mặt thỏa
$$\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E}, \qquad V = \frac{2E}{q}, \qquad F = \frac{2E}{p}.$$
Nói riêng $(p - 2)(q - 2) < 4$.
:::

::: proof
Đếm các cặp (mặt, cạnh của mặt đó). Mỗi mặt có $p$ cạnh và mỗi cạnh nằm trên $2$ mặt, nên $pF = 2E$. Đếm các cặp (đỉnh, cạnh tại đỉnh đó) theo cùng cách. Mỗi đỉnh nằm trên $q$ cạnh và mỗi cạnh có $2$ đầu mút, nên $qV = 2E$. Thay $V = 2E/q$ và $F = 2E/p$ vào công thức Euler $V - E + F = 2$, mà @thm:sph-legendre-euler chứng minh cho mỗi đa diện lồi. Chia cho $2E$:
$$\frac{1}{q} - \frac{1}{2} + \frac{1}{p} = \frac{1}{E}.$$
Vế phải dương, nên $1/p + 1/q > 1/2$. Nhân với $2pq$: $2q + 2p > pq$, tức là $(p - 2)(q - 2) < 4$.
:::

Các cặp $(p, q)$ với $p, q \ge 3$ và $(p - 2)(q - 2) < 4$ là $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ và $(5, 3)$. Với mỗi cặp, công thức cho $E$, rồi cho $V$ và $F$.

| Ký hiệu | Tên | $V$ | $E$ | $F$ |
|---|---|---|---|---|
| $\{3, 3\}$ | khối tứ diện đều | $4$ | $6$ | $4$ |
| $\{4, 3\}$ | khối lập phương | $8$ | $12$ | $6$ |
| $\{3, 4\}$ | khối bát diện đều | $6$ | $12$ | $8$ |
| $\{5, 3\}$ | khối mười hai mặt đều | $20$ | $30$ | $12$ |
| $\{3, 5\}$ | khối hai mươi mặt đều | $12$ | $30$ | $20$ |

Có một cách nhìn thứ hai về bất đẳng thức này, đó là cách nhìn của Euclid. Một góc của một $p$-giác đều bằng $(1 - 2/p)\pi$. Tại một đỉnh của một đa diện lồi, tổng các góc của các mặt nhỏ hơn $2\pi$, vì các mặt gập lên ra khỏi một mặt phẳng. Vậy $q(1 - 2/p)\pi < 2\pi$, và đây lại là $(p - 2)(q - 2) < 4$. @fig:isp-schlafli cho thấy năm trường hợp. Sáu tam giác, bốn hình vuông hoặc ba lục giác lấp đầy đúng góc $2\pi$, nên chúng nằm phẳng và lát kín mặt phẳng, như trong Chương 4.

::: figure fig:isp-schlafli {fig=g2-isp-schlafli width=1}
Các mặt tại một đỉnh, trải phẳng ra mặt phẳng. Với $\{3, 3\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 3\}$ và $\{5, 3\}$ còn lại một khe hở, và khép khe hở lại thì các mặt gập thành một góc khối. Ba lục giác $\{6, 3\}$ không để lại khe hở và vẫn nằm phẳng.
:::

## Năm khối tồn tại

::: theorem thm:isp-five-solids (Năm đa diện đều) {lean="none: phát biểu dùng đa diện đều, mà thư viện này chưa định nghĩa"}
Ký hiệu Schläfli của một đa diện đều là một trong $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ và $\{3, 5\}$. Với mỗi ký hiệu này có một đa diện đều.
:::

::: proof
Khẳng định thứ nhất là @prop:isp-schlafli-inequality và danh sách sau nó. Với khẳng định thứ hai, đặt $\varphi = (1 + \sqrt{5})/2$, nên $\varphi^2 = \varphi + 1$. Lấy bao lồi của các điểm sau.

1. Khối tứ diện đều: $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$, $(-1, -1, 1)$.
2. Khối lập phương: $8$ điểm $(\pm 1, \pm 1, \pm 1)$.
3. Khối bát diện đều: $6$ điểm $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$, $(0, 0, \pm 1)$.
4. Khối hai mươi mặt đều: $12$ điểm $(0, \pm 1, \pm\varphi)$, $(\pm 1, \pm\varphi, 0)$, $(\pm\varphi, 0, \pm 1)$.
5. Khối mười hai mặt đều: $8$ điểm $(\pm 1, \pm 1, \pm 1)$ và $12$ điểm $(0, \pm\varphi, \pm\varphi^{-1})$, $(\pm\varphi^{-1}, 0, \pm\varphi)$, $(\pm\varphi, \pm\varphi^{-1}, 0)$.

Trong mỗi trường hợp, các mặt và số lượng của chúng có thể kiểm tra bằng tay, và @exr:isp-icosahedron-edges làm điều đó cho khối hai mươi mặt đều. Mỗi mô hình cũng là đều. Trong @sec:isp-solid-groups ta tìm, cho mỗi mô hình, một nhóm các phép quay biến mô hình thành chính nó và đưa mỗi cạnh có hướng đến mọi cạnh có hướng khác. Một phép quay giữ nguyên độ dài và góc. Vậy mọi mặt bằng nhau, mọi đỉnh nằm trên cùng một số mặt, và mọi góc nhị diện bằng nhau. Các mặt là đều vì một phép quay quanh tâm của một mặt hoán vị vòng quanh các cạnh của nó.
:::

::: example ex:isp-icosahedron
Trong khối hai mươi mặt đều, lấy đỉnh $a = (0, 1, \varphi)$. Với $\varphi^2 = \varphi + 1$, bình phương khoảng cách từ $a$ đến $(1, \varphi, 0)$ là $1 + (\varphi - 1)^2 + \varphi^2 = 4$. Năm đỉnh cách $a$ một khoảng $2$ là $(0, -1, \varphi)$, $(\pm 1, \varphi, 0)$ và $(\pm\varphi, 0, 1)$, và sáu đỉnh còn lại ở xa hơn. Các cạnh có độ dài $2$, năm cạnh gặp nhau tại $a$, và đầu mút của chúng tạo thành một ngũ giác đều. Năm tam giác gặp nhau tại $a$, như $\{3, 5\}$ nói.
:::

@fig:isp-opening ở đầu chương cho thấy năm mô hình. Định lý không nói gì về tính duy nhất. Hai đa diện đều có cùng ký hiệu thì đồng dạng, và @exr:isp-five-solids-unique yêu cầu một chứng minh. Chứng minh dựng khối từng mặt một: các mặt tại một đỉnh được xác định bởi $p$ và $q$ sai khác một phép đẳng cự, và khi đó các mặt kề với chúng cũng vậy [@coxeter1948].

## Đối ngẫu

Đặt một điểm tại tâm của mỗi mặt của một khối lập phương. Sáu điểm đó là các đỉnh của một khối bát diện đều. Đặt một điểm tại tâm của mỗi mặt của khối bát diện đều đó, và tám điểm thu được là các đỉnh của một khối lập phương nhỏ hơn.

::: definition def:isp-dual (Đa diện đối ngẫu) {lean="none: định nghĩa dùng đa diện đều, mà thư viện này chưa định nghĩa"}
**Đa diện đối ngẫu** của một đa diện đều $P$ là bao lồi của các tâm của các mặt của $P$.
:::

Nếu $P$ là $\{p, q\}$ thì đối ngẫu của nó là $\{q, p\}$. Một mặt của $P$ cho một đỉnh của đối ngẫu, và $q$ mặt tại một đỉnh của $P$ cho một mặt của đối ngẫu có $q$ cạnh. Vậy đối ngẫu của khối tứ diện đều là một khối tứ diện đều, khối lập phương và khối bát diện đều đối ngẫu với nhau, và khối mười hai mặt đều và khối hai mươi mặt đều đối ngẫu với nhau. @fig:isp-duals cho thấy ba cặp này.

::: example ex:isp-cube-dual
Tâm của các mặt của khối lập phương $(\pm 1, \pm 1, \pm 1)$ là $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$ và $(0, 0, \pm 1)$. Đây là các đỉnh của khối bát diện đều trong @thm:isp-five-solids. Tâm của mặt $x + y + z = 1$ của khối bát diện đều đó là $(1/3, 1/3, 1/3)$, nên đối ngẫu của khối bát diện đều là khối lập phương có các đỉnh $(\pm 1/3, \pm 1/3, \pm 1/3)$.
:::

::: figure fig:isp-duals {fig=g2-isp-duals width=1}
Ba cặp đối ngẫu. Mỗi khối được vẽ cùng với đối ngẫu của nó ở bên trong, có các đỉnh là tâm của các mặt. (a) Khối tứ diện đều và khối tứ diện đều đối ngẫu của nó. (b) Khối lập phương và khối bát diện đều. (c) Khối mười hai mặt đều và khối hai mươi mặt đều.
:::

::: check chk:isp-platonic
1. Dùng @prop:isp-schlafli-inequality để tìm $E$ cho $\{3, 5\}$.
2. Ký hiệu nào là đối ngẫu của $\{5, 3\}$?
3. Vì sao không có đa diện đều nào có các mặt là lục giác?
:::
