---
title: Cônic trong mặt phẳng xạ ảnh
source: content/G2-classical-geometry/09-projective-maps/05-pmap-conics.md
source_hash: "65d0e063"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng afin, đường elip, parabol và đường hypebol là ba loại đường cong. Trong mặt phẳng xạ ảnh, chúng trở thành một đường cong, được nhìn trong ba bản đồ afin. Trong mục này $F$ là một trường với $1 + 1 \ne 0$.

::: definition def:pmap-projective-conic (Cônic xạ ảnh)
Cho $S$ là một ma trận đối xứng khả nghịch cỡ $3 \times 3$ trên $F$. Tập $C_S = \{[x] \in \mathbf{P}^2(F) : x^{\mathsf T} S x = 0\}$ là một **cônic xạ ảnh** nếu nó khác rỗng. Ta gọi $S$ là một ma trận của cônic.
:::

::: lean def:pmap-projective-conic
:::

Điều kiện $x^{\mathsf T} S x = 0$ không phụ thuộc vào việc chọn $x$ trong lớp của nó, vì $(\lambda x)^{\mathsf T} S (\lambda x) = \lambda^2 x^{\mathsf T} S x$. Các ma trận $S$ và $\lambda S$ cho cùng một cônic. Ma trận thực $\operatorname{diag}(1, 1, -1)$ cho đường tròn $x^2 + y^2 = z^2$, mà trong bản đồ $z = 1$ là đường tròn đơn vị.

Một phép biến đổi xạ ảnh $[A]$ biến $C_S$ thành một cônic. Thật vậy, $y = Ax$ cho $x^{\mathsf T} S x = y^{\mathsf T} S' y$ với $S' = A^{-\mathsf T} S A^{-1}$, nên $[A](C_S) = C_{S'}$. Ma trận $S'$ vẫn đối xứng và khả nghịch.

::: theorem thm:pmap-conic-normal-form (Sai khác ánh xạ xạ ảnh chỉ có một cônic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi cônic xạ ảnh trên $F$ đều là ảnh của cônic $xz = y^2$ qua một phép biến đổi xạ ảnh.
:::

::: proof
Cho $C = C_S$ và $f(x) = x^{\mathsf T} S x$. Chọn một điểm $P$ trên $C$, và đưa nó đến $[1:0:0]$ bằng một phép biến đổi xạ ảnh. Khi đó $f$ không có số hạng $x^2$, nên $f = x L(y, z) + g(y, z)$ với $L$ tuyến tính và $g$ bậc hai. Nếu $L = 0$ thì hàng thứ nhất của $S$ bằng không, điều này sai. Chọn $(y, z)$ với $L(y, z) \ne 0$ và đặt $x = -g(y, z)/L(y, z)$. Ta được một điểm thứ hai $Q \ne P$ của $C$. Đưa $Q$ đến $[0:0:1]$ bằng một phép biến đổi xạ ảnh giữ cố định $[1:0:0]$.

Bây giờ $f$ không có số hạng $x^2$ và không có số hạng $z^2$, nên $f = s\,xz + t\,xy + u\,yz + v\,y^2$. Ở đây $s \ne 0$, vì nếu không thì hàng thứ nhất của $S$ là $(0, t/2, 0)$ và hàng thứ ba là $(0, u/2, 0)$, và chúng phụ thuộc. Khai triển tích
$$(sx + uy)\Big(z + \frac{t}{s}y\Big) = s\,xz + t\,xy + u\,yz + \frac{ut}{s}y^2.$$
Với $X = sx + uy$, $Y = y$, $Z = z + (t/s)y$ và $w = v - ut/s$, ta được $f = XZ + wY^2$. Phép đổi tọa độ này khả nghịch. Nếu $w = 0$, dạng $XZ$ có ma trận suy biến với hàng giữa bằng không, điều này sai. Vậy $w \ne 0$, và với $X' = -X/w$ cônic là $X'Z = Y^2$.
:::

Trên $\mathbb{R}$, đường tròn $x^2 + y^2 = z^2$ là một cônic, nên về mặt xạ ảnh nó giống $xz = y^2$. Phép thế $x \mapsto z - x$, $z \mapsto z + x$ cho thấy điều này trực tiếp. Luật quán tính Sylvester (@thm:form-sylvester) cho cùng kết quả từ phía bên kia: một ma trận thực khả nghịch $S$ với $C_S$ khác rỗng có ký số $(2, 1)$ hoặc $(1, 2)$. Vậy $S$ hoặc $-S$ tương đẳng với $\operatorname{diag}(1, 1, -1)$.

Trong bản đồ $z = 1$, đường tròn là một đường elip. Các bản đồ khác cho thấy các đường cong khác. Cônic $xz = y^2$ trong bản đồ $z = 1$ là parabol $x = y^2$, và trong bản đồ $y = 1$ nó là đường hypebol $xz = 1$. Tổng quát, trong một bản đồ, một cônic là một đường elip, một parabol hay một đường hypebol khi nó cắt đường thẳng ở vô cực của bản đồ tại $0$, $1$ hay $2$ điểm. Bạn tìm parabol và đường hypebol như các ảnh của một đường tròn trong @exr:pmap-affine-types.

::: proposition prop:pmap-conic-parametrization (Tham số hóa hữu tỉ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ánh xạ $[s:t] \mapsto [s^2 : st : t^2]$ là một song ánh từ $\mathbf{P}^1(F)$ lên cônic $xz = y^2$. Vậy một cônic trên $\mathbb{F}_q$ có đúng $q + 1$ điểm.
:::

::: proof
Ảnh nằm trên cônic, vì $s^2 t^2 = (st)^2$. Cho $[x:y:z]$ nằm trên cônic. Nếu $x \ne 0$, thì $[x:y:z] = [x^2 : xy : xz] = [x^2 : xy : y^2]$, là ảnh của $[x:y]$. Nếu $x = 0$, thì $y = 0$, và điểm đó là $[0:0:1]$, ảnh của $[0:1]$. Ảnh xác định $[s:t]$: nó là $[s^2 : st]$ khi $s \ne 0$ và $[st : t^2]$ khi $t \ne 0$. Việc đếm suy ra từ @thm:pmap-conic-normal-form, vì $\mathbf{P}^1(\mathbb{F}_q)$ có $q + 1$ điểm.
:::

Chùm đường thẳng qua một điểm $P$ là một đường thẳng của mặt phẳng đối ngẫu. Vậy một ánh xạ xạ ảnh từ chùm tại $P$ đến chùm tại $Q$ là có nghĩa.

::: theorem thm:pmap-steiner (Phép dựng Steiner) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $P \ne Q$ là hai điểm của $\mathbf{P}^2(F)$, và $\varphi$ là một ánh xạ xạ ảnh từ chùm tại $P$ đến chùm tại $Q$ với $\varphi(PQ) \ne PQ$. Khi đó các điểm $\ell \cap \varphi(\ell)$ tạo thành một cônic xạ ảnh qua $P$ và $Q$. Mọi cônic qua $P$ và $Q$ đều được tạo ra theo cách này.
:::

::: proof
Lấy tọa độ với $P = [1:0:0]$ và $Q = [0:0:1]$. Các đường thẳng qua $P$ là $[0:b:c]$, các đường thẳng qua $Q$ là $[a:b:0]$, và $PQ$ là $[0:1:0]$, tức là đường thẳng $y = 0$. Viết $\varphi$ dưới dạng $(b, c) \mapsto M(b, c)^{\mathsf T}$ với một ma trận khả nghịch $M = (m_{ij})$ cỡ $2 \times 2$.

Một điểm $[x:y:z]$ nằm trên đường thẳng $[0:b:c]$ qua $P$ với $[b:c] = [z:-y]$, và nằm trên đường thẳng $[a:b:0]$ qua $Q$ với $[a:b] = [y:-x]$. Vậy nó nằm trên một cặp $\ell$, $\varphi(\ell)$ nào đó khi và chỉ khi $M(z, -y)^{\mathsf T}$ và $(y, -x)^{\mathsf T}$ phụ thuộc:
$$m_{11}\,xz - m_{12}\,xy + m_{21}\,yz - m_{22}\,y^2 = 0.$$
Ma trận $S$ của dạng này có $\det S = \tfrac14 m_{11} \det M$, và $\varphi(PQ) = PQ$ nghĩa là $M(1, 0)^{\mathsf T} \in F(0, 1)^{\mathsf T}$, tức là $m_{11} = 0$. Vậy quỹ tích là một cônic khi và chỉ khi $\varphi(PQ) \ne PQ$. Nó chứa $P$ và $Q$.

Ngược lại, trong các tọa độ này, một cônic qua $P$ và $Q$ có một phương trình không có số hạng $x^2$ và không có số hạng $z^2$. Nó có dạng như trên với một $M$ nào đó. Vì $\det S \ne 0$, cả $m_{11}$ và $\det M$ đều khác không, nên $M$ cho một ánh xạ xạ ảnh $\varphi$ với $\varphi(PQ) \ne PQ$.
:::

Trong @fig:pmap-steiner, đường thẳng $PX$ được ghép cặp với đường thẳng $QX$. Hãy đọc hệ số góc của các đường thẳng như các điểm của đường thẳng xạ ảnh: ánh xạ giữa các hệ số góc là một ánh xạ phân tuyến tính. Steiner lấy cách dựng này làm định nghĩa của một cônic [@steiner1832]. Nó không cần mêtric, và nó cho cônic từ hai chùm đường thẳng và một ánh xạ xạ ảnh giữa chúng.

::: figure fig:pmap-steiner {fig=g2-pmap-steiner width=0.6}
Phép dựng Steiner. Mỗi đường thẳng qua $P$ được ghép cặp với một đường thẳng qua $Q$ bởi một ánh xạ xạ ảnh, và mỗi cặp cắt nhau tại một điểm của đường elip.
:::

::: check chk:pmap-conics
1. Viết ma trận $S$ của cônic $xz = y^2$, và kiểm tra rằng $\det S \ne 0$.
2. Trên $\mathbb{R}$, $x^2 + y^2 + z^2 = 0$ có phải là một cônic xạ ảnh không?
3. Cônic $x^2 + y^2 = z^2$ trên $\mathbb{F}_5$ có bao nhiêu điểm? Hãy liệt kê chúng.
:::
