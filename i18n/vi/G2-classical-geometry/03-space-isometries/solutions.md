---
title: Lời giải
source: content/G2-classical-geometry/03-space-isometries/solutions.md
source_hash: "d42a4d23"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:isp-space
1. Lấy $P = (1, 1, 1)$ và $\mathbf{n} = (1, 1, 1)/\sqrt{3}$. Khi đó $\sigma(x, y, z) = (x, y, z) - \tfrac{2}{3}(x + y + z - 3)(1, 1, 1)$.
2. Ma trận của nó đổi chỗ hai cột của $I$, nên định thức của nó là $-1$ và nó là phép nghịch. Nó giữ cố định mỗi điểm của mặt phẳng $x = y$, nên nó là phép phản xạ qua mặt phẳng đó.
3. $x \mapsto (2, 4, 6) - x$. Đó là phép quay một góc $\pi$ quanh đường thẳng qua $C$ song song với trục $z$, rồi tiếp theo là phép phản xạ qua mặt phẳng $z = 3$.
:::

::: answer chk:isp-rotations
1. Vết bằng $1$, nên $\cos\theta = 0$ và $\theta = \pi/2$. Vectơ của @prop:isp-trace-angle là $(0, 0, 2)$, nên trục là trục $z$, và phép quay ngược chiều kim đồng hồ khi nhìn từ $(0, 0, 1)$.
2. Khi đó $\cos\theta = -1$, nên $\theta = \pi$ và ma trận là một phép quay nửa vòng. Bình phương của nó là $I$.
3. Một phép xoắn vít. Ma trận của nó là phép quay một góc $\pi/2$ quanh trục $z$, và phép tịnh tiến $(0, 0, 1)$ dọc theo trục này.
:::

::: answer chk:isp-platonic
1. $1/3 + 1/5 = 8/15 = 1/2 + 1/30$, nên $E = 30$.
2. $\{3, 5\}$, khối hai mươi mặt đều.
3. Với $p = 6$, bất đẳng thức $(p - 2)(q - 2) < 4$ cho $q < 3$. Theo góc, ba lục giác tại một đỉnh đã lấp đầy $2\pi$.
:::

::: answer chk:isp-solid-groups
1. $24$. Theo @prop:isp-dual-group, khối bát diện đều có nhóm quay của khối lập phương, là nhóm bát diện $\mathcal{O} \cong S_4$.
2. Cấp của nó là $3$. Nhóm con ổn định của một đỉnh có $12 / 4 = 3$ phần tử theo @thm:act-orbit-stabilizer.
3. Một phép quay nửa vòng của $\mathcal{I}$ là một phép quay cấp $2$, và danh sách trong chứng minh của @thm:isp-icosahedral chỉ có các phép quay nửa vòng quanh các trục qua trung điểm của các cạnh đối nhau. $30$ cạnh cho $15$ trục như vậy.
:::

::: answer chk:isp-finite-subgroups
1. Vế trái là $2(1 - 1/12) = 11/6$, và vế phải là $1/2 + 2/3 + 2/3 = 11/6$.
2. Các quỹ đạo có $12$, $8$ và $6$ cực, nên có $26$ cực.
3. $D_1$ gồm phép đồng nhất và một phép quay nửa vòng. Nó là một nhóm cyclic cấp $2$, liên hợp với $C_2$.
:::

::: answer chk:isp-finite-o3
1. $C_1 \times \{\pm I\}$.
2. Nhóm quay của hình hộp là $D_2$, nên nhóm đầy đủ của nó là $D_2 \times \{\pm I\}$, cấp $8$.
3. Tâm của $\mathcal{I} \times \{\pm I\}$ chứa $-I$, còn tâm của $S_5$ là tầm thường.
:::

::: answer chk:isp-generate
1. Vết bằng $-1$, nên $c = -1$ và bước 3 được áp dụng. Ma trận $A + I$ là $\operatorname{diag}(0, 0, 2)$, với cột khác không $(0, 0, 2)$. Vậy phép quay là phép quay nửa vòng quanh trục $z$.
2. Nhóm cyclic $\{I, C, C^2\}$ cấp $3$.
3. Trong một nhóm hữu hạn, một phần tử sinh $s$ cấp $k$ có $s^{-1} = s^{k - 1}$, là một tích của các phần tử sinh.
:::

## Bài tập

::: solution exr:isp-permutation-axis
1. Ánh xạ là $(x, y, z) \mapsto (y, z, x)$. Vết bằng $0$, nên $\theta = 2\pi/3$. Vectơ của @prop:isp-trace-angle là $(0 - 1, 0 - 1, 0 - 1) = (-1, -1, -1)$. Vậy trục là đường thẳng qua $(1, 1, 1)$, và ánh xạ là phép quay một góc $2\pi/3$ quanh $-(1, 1, 1)/\sqrt{3}$. Nó là $C^2 = C^{-1}$.
2. Định thức bằng $1$ và vết bằng $-1$, nên ánh xạ là một phép quay nửa vòng. Ma trận $A + I$ có các hàng $(1, 1, 0)$, $(1, 1, 0)$, $(0, 0, 0)$, nên trục là đường thẳng qua $(1, 1, 0)$.
:::

::: solution exr:isp-tetra-dual
Mặt đối diện với $v_1$ có các đỉnh $v_2$, $v_3$, $v_4$, và tâm của nó là $(v_2 + v_3 + v_4)/3 = -v_1/3$, vì tổng của bốn đỉnh bằng $0$. Tương tự, các tâm là $-v_i/3$ với $i = 1, \ldots, 4$. Vậy ánh xạ $x \mapsto -x/3$ biến khối tứ diện đều thành khối mới: hệ số là $1/3$ và ma trận là phép đối xứng tâm $-I$. Ảnh của một khối tứ diện đều qua một phép đồng dạng là một khối tứ diện đều.
:::

::: solution exr:isp-icosahedron-edges
Lấy $a = (0, 1, \varphi)$ và dùng $\varphi^2 = \varphi + 1$. Bình phương khoảng cách từ $a$ là $4$ đến $(0, -1, \varphi)$, $(\pm 1, \varphi, 0)$ và $(\pm\varphi, 0, 1)$; là $4\varphi^2$ đến $(0, 1, -\varphi)$, $(\pm 1, -\varphi, 0)$ và $(\pm\varphi, 0, -1)$; và là $4\varphi^2 + 4$ đến $(0, -1, -\varphi)$. Ma trận $C$ và các phép đổi dấu biến tập các đỉnh thành chính nó và đưa $a$ đến mỗi đỉnh, nên mỗi đỉnh có cùng các khoảng cách. Các cạnh nối các đỉnh ở khoảng cách $2$, nên $E = 12 \cdot 5/2 = 30$. Năm đỉnh kề của $a$ tạo thành một chu trình với các bước dài $2$, chẳng hạn $(1, \varphi, 0)$ và $(\varphi, 0, 1)$, nên năm tam giác gặp nhau tại $a$. Mỗi mặt là một tam giác và mỗi cạnh nằm trên hai mặt, nên $F = 2E/3 = 20$. Khi đó $V - E + F = 12 - 30 + 20 = 2$.
:::

::: solution exr:isp-two-reflections
Đặt $\sigma_1(x, y, z) = (x, -y, z)$, phép phản xạ qua mặt phẳng $y = 0$, và $\sigma_2(x, y, z) = (y, x, z)$, phép phản xạ qua mặt phẳng $x = y$. Hai mặt phẳng cắt nhau theo trục $z$ dưới góc $\pi/4$, và $\sigma_2\sigma_1(x, y, z) = \sigma_2(x, -y, z) = (-y, x, z)$.

Đặt $\sigma_3$ và $\sigma_4$ là các phép phản xạ qua các mặt phẳng $z = 0$ và $z = 1$. Khi đó $\sigma_4\sigma_3(x, y, z) = (x, y, z + 2)$, nên phép xoắn vít là $\sigma_4 \sigma_3 \sigma_2 \sigma_1$. Ba phép phản xạ cho một phép đẳng cự nghịch, còn phép xoắn vít là phép thuận. Hai phép phản xạ cho một phép quay hoặc một phép tịnh tiến theo @prop:isp-two-reflections. Phép xoắn vít tăng $z$ thêm $2$, nên nó không có điểm bất động, và nó không phải là một phép tịnh tiến. Vậy bốn là số nhỏ nhất.
:::

::: solution exr:isp-types
1. Ma trận là $C$, phép quay một góc $2\pi/3$ quanh $(1, 1, 1)$, và $b = (1, 1, 1)$ nằm dọc theo trục. Vậy ánh xạ là một phép xoắn vít với trục qua $0$ và $(1, 1, 1)$, góc $2\pi/3$ và phép tịnh tiến $(1, 1, 1)$.
2. Ma trận là $-I$, nên ánh xạ là phép đối xứng tâm $x \mapsto 2c - x$ với $c = (1, 0, 0)$.
3. Phép phản xạ qua mặt phẳng $z = 0$, rồi tiếp theo là phép tịnh tiến theo $(1, 0, 0)$ song song với mặt phẳng đó. Đó là một phép đối xứng trượt.
4. Phép quay một góc $\pi/2$ quanh trục $z$, rồi tiếp theo là phép phản xạ qua mặt phẳng $z = 0$. Đó là một phép quay phản xạ với tâm $0$.
:::

::: solution exr:isp-prism
Đặt tâm của hình hộp tại $0$ và các cạnh dài của nó song song với trục $z$. Một phép quay của hình hộp biến hai mặt vuông thành chính chúng hoặc đổi chỗ chúng. Các phép quay là các phép quay một góc $0$, $\pi/2$, $\pi$, $3\pi/2$ quanh trục $z$ và bốn phép quay nửa vòng quanh các đường thẳng nằm ngang. Hai trong các đường thẳng này đi qua tâm của các mặt bên đối nhau, và hai đường đi qua trung điểm của các cạnh thẳng đứng đối nhau. Đây là $D_4$ với $8$ phần tử. Phép đối xứng tâm $-I$ biến hình hộp thành chính nó, nên nhóm đầy đủ là $D_4 \times \{\pm I\}$ với $16$ phần tử. Nhóm thứ nhất thuộc loại 1 trong @thm:isp-finite-o3 và nhóm thứ hai thuộc loại 2.
:::

::: solution exr:isp-octahedral-classes
Theo @lem:isp-conjugate, một liên hợp của $R_{\mathbf{u}, \theta}$ là $R_{g\mathbf{u}, \theta}$. Nhóm $\mathcal{O}$ đưa mỗi tâm mặt, mỗi đỉnh và mỗi trung điểm cạnh đến mọi điểm khác cùng loại, và trong mỗi trường hợp nó biến $\mathbf{u}$ thành $-\mathbf{u}$. Vậy các lớp là $\{I\}$, $3$ phép quay nửa vòng quanh các trục qua tâm mặt và $6$ phép quay một góc $\pm\pi/2$ quanh các trục qua tâm mặt. Hai lớp còn lại là $8$ phép quay một góc $\pm 2\pi/3$ quanh các đường chéo và $6$ phép quay nửa vòng quanh các trục qua trung điểm cạnh. Một phép quay nửa vòng quanh trục qua tâm mặt và một phép quay nửa vòng quanh trục qua trung điểm cạnh không liên hợp, vì $\mathcal{O}$ không biến một trục qua tâm mặt thành một trục qua trung điểm cạnh. Qua $\mathcal{O} \cong S_4$, các lớp này là phép đồng nhất, $3$ tích của hai chuyển vị, $6$ chu trình độ dài bốn, $8$ chu trình độ dài ba và $6$ chuyển vị. Chẳng hạn, phép quay nửa vòng quanh trục qua trung điểm cạnh theo $(1, -1, 0)$ đổi chỗ các đường chéo qua $v_2$ và $v_3$ và giữ cố định hai đường chéo kia.
:::

::: solution exr:isp-rodrigues-111
Đặt $N$ là ma trận có các hàng $(0, -1, 1)$, $(1, 0, -1)$, $(-1, 1, 0)$, và $J$ là ma trận có mọi phần tử bằng $1$. Khi đó $K = N/\sqrt{3}$ và $K^2 = \mathbf{u}\mathbf{u}^{\mathsf{T}} - I = J/3 - I$. Với $\sin\theta = \sqrt{3}/2$ và $1 - \cos\theta = 3/2$,
$$R = I + \tfrac{1}{2} N + \tfrac{3}{2}\Bigl(\tfrac{1}{3} J - I\Bigr) = \tfrac{1}{2}(J + N - I).$$
Các hàng là $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$, nên $R = C$. Phép quay một góc $-2\pi/3$ là $C^{-1} = C^2 = C^{\mathsf{T}}$.
:::

::: solution exr:isp-cube-48
Một phép đối xứng của khối lập phương giữ cố định tâm $0$, nên nhóm $G$ là một nhóm con của $O(3)$ với $H = G \cap SO(3) = \mathcal{O}$. Phép đối xứng tâm $-I$ biến $(\pm 1, \pm 1, \pm 1)$ thành chính nó. Theo @thm:isp-finite-o3, $G = \mathcal{O} \cup (-\mathcal{O}) \cong \mathcal{O} \times \{\pm I\}$, với $48$ phần tử. Các phần tử nghịch là $-g$ với $g$ thuộc $\mathcal{O}$. Nếu $g$ là một phép quay nửa vòng thì $-g$ là phép phản xạ qua mặt phẳng vuông góc với trục của nó. Điều này cho $3 + 6 = 9$ phép phản xạ, qua các mặt phẳng $x = 0$, $y = 0$, $z = 0$ và $x = \pm y$, $y = \pm z$, $x = \pm z$. $15$ phần tử nghịch còn lại là các phép quay phản xạ: $-I$, $6$ phần tử $-g$ với $g$ là các phép quay một phần tư vòng, và $8$ phần tử $-g$ với $g$ là các phép quay cấp $3$.
:::

::: hint exr:isp-euler-eigen
Nếu $A\mathbf{z} = \lambda\mathbf{z}$ với một vectơ phức $\mathbf{z} \ne 0$, thì $|\lambda|^2\, \overline{\mathbf{z}}^{\mathsf{T}}\mathbf{z} = \overline{(A\mathbf{z})}^{\mathsf{T}} A\mathbf{z} = \overline{\mathbf{z}}^{\mathsf{T}} \mathbf{z}$, nên $|\lambda| = 1$. Một đa thức bậc ba thực có một nghiệm thực, và các nghiệm không thực đi theo cặp $\mu$, $\overline{\mu}$. Tích của các trị riêng là $\det A = 1$ theo @thm:trace-det-eigenvalues. Nếu các nghiệm là $\lambda$, $\mu$, $\overline{\mu}$ thì $\lambda |\mu|^2 = \lambda = 1$. Nếu cả ba đều thực, chúng bằng $\pm 1$ với tích bằng $1$, nên ít nhất một nghiệm bằng $1$.
:::

::: hint exr:isp-five-solids-unique
Tại một đỉnh $v$, $q$ cạnh có độ dài $1$, hai cạnh liên tiếp tạo thành góc $(1 - 2/p)\pi$, và các góc nhị diện bằng nhau. Chứng tỏ rằng các dữ kiện này xác định $q$ cạnh và $q$ mặt tại $v$ sai khác một phép đẳng cự. Đặt $f$ là phép đẳng cự biến hình sao này của khối thứ nhất thành hình sao của một đỉnh của khối thứ hai. Nếu $f$ biến một mặt $F$ thành một mặt, thì nó biến mỗi mặt kề với $F$ thành một mặt, vì góc nhị diện và mặt đã được xác định. Các mặt được nối với nhau qua các cạnh, nên $f$ biến mỗi mặt thành một mặt.
:::

::: hint exr:isp-pole-icosahedron
Đặt $r$ là một phép quay cấp $5$ quanh $p$. Các điểm khác $\pm p$ có quỹ đạo cỡ $5$ dưới $\langle r \rangle$, và $12 = 1 + 1 + 5 + 5$. Vậy $-p$ thuộc $\Omega$, và mười điểm còn lại tạo thành hai ngũ giác đều trong các mặt phẳng $x \cdot p = h_1$ và $x \cdot p = h_2$. Vì $-\Omega = \Omega$ nên $h_2 = -h_1$. Đặt $h = h_1 > 0$. Mỗi điểm của $\Omega$ có cùng các khoảng cách đến các điểm khác, vì $G$ đưa nó đến mọi điểm khác. So sánh năm điểm gần nhất của $p$ với năm điểm gần nhất của một điểm thuộc ngũ giác trên, và chứng tỏ rằng $h = 1/\sqrt{5}$ và hai ngũ giác lệch nhau một góc $\pi/5$. Khối hai mươi mặt đều có một đỉnh tại $p$ có hình dạng này.
:::

::: hint exr:isp-trace-class
Vết xác định góc $\theta$ trong $[0, \pi]$ theo @prop:isp-trace-angle. Với hai phép quay $R_{\mathbf{u}, \theta}$ và $R_{\mathbf{u}', \theta}$, chọn $g$ thuộc $SO(3)$ với $g\mathbf{u} = \mathbf{u}'$ và dùng @lem:isp-conjugate. Trong $\mathcal{O}$, một phép quay nửa vòng quanh trục qua tâm mặt và một phép quay nửa vòng quanh trục qua trung điểm cạnh đều có vết $-1$ nhưng không liên hợp. Trong $\mathcal{I}$, vết xác định lớp, theo bảng của @sec:isp-generate.
:::

::: hint exr:isp-full-groups
`Generate` chỉ cần một nhóm hữu hạn, nên nó dùng được cho các ma trận trong $O(3)$. Thêm `Ints` của $-I$ vào các phần tử sinh của @sec:isp-generate. Một phần tử nghịch có vết $1$ có các trị riêng $-1$, $1$, $1$, nên nó là một phép phản xạ, và một cột khác không của $I - A$ là pháp tuyến của gương của nó. $15$ gương của $\mathcal{I} \times \{\pm I\}$ vuông góc với $15$ trục của các phép quay nửa vòng.
:::

::: hint exr:isp-euler-sphere
Nếu $A = B$ thì đường kính qua $A$ giữ nguyên. Nếu không, mặt phẳng chia đôi dây cung $AB$ và mặt phẳng chia đôi $BC$ đi qua tâm $O$. Nếu chúng khác nhau, chúng cắt nhau theo một đường kính. Đặt $P$ là một đầu mút của nó, nên $|PA| = |PB| = |PC|$. Ảnh của $P$ có khoảng cách $|PA|$ đến $B$ và $|PB|$ đến $C$, như $P$. Có hai điểm của mặt cầu có các khoảng cách này, và chúng đối xứng với nhau qua mặt phẳng $OBC$. Một chuyển động giữ nguyên hướng của tam giác $PAB$, nên ảnh là $P$. Hãy xét riêng trường hợp hai mặt phẳng trùng nhau.
:::

::: hint exr:isp-klein-vertices
Đặt một đỉnh tại $(0, 0, 1)$. Năm đỉnh kề nằm ở độ cao $1/\sqrt{5}$, và năm đỉnh tiếp theo ở độ cao $-1/\sqrt{5}$, lệch đi một góc $\pi/5$. Phép chiếu nổi từ $(0, 0, 1)$ biến một điểm ở độ cao $h$ và kinh độ $\alpha$ thành $\sqrt{(1 + h)/(1 - h)}\, e^{i\alpha}$. Hai bán kính là $\varphi$ và $1/\varphi$. Bây giờ dùng $\varepsilon + \varepsilon^4 = 2\cos(2\pi/5) = 1/\varphi$ và $\varepsilon^2 + \varepsilon^3 = 2\cos(4\pi/5) = -\varphi$.
:::

::: hint exr:isp-dihedral-angle
Lấy các cạnh có độ dài $1$. Đặt $w_1, \ldots, w_q$ là các đỉnh kề của một đỉnh $v$ theo thứ tự vòng. Hai đỉnh kề liên tiếp nằm trên một mặt, ở khoảng cách $2\cos(\pi/p)$, nên chúng tạo thành một $q$-giác đều với cạnh này. Xét cạnh $v w_2$ và các mặt qua $w_1$ và $w_3$. Các đường vuông góc hạ từ $w_1$ và $w_3$ xuống đường thẳng $v w_2$ có cùng chân và độ dài $\sin(2\pi/p)$, và chúng tạo thành góc $\delta$. Vậy $|w_1 w_3| = 2\sin(2\pi/p)\sin(\delta/2)$. Một đường chéo của $q$-giác cho $|w_1 w_3| = 4\cos(\pi/p)\cos(\pi/q)$. Các góc xấp xỉ $70.53^\circ$, $90^\circ$, $109.47^\circ$, $116.57^\circ$ và $138.19^\circ$ cho $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ và $\{3, 5\}$.
:::
