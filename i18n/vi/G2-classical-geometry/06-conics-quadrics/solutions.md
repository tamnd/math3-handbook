---
title: Lời giải
source: content/G2-classical-geometry/06-conics-quadrics/solutions.md
source_hash: "f87a31dc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnq-conics
1. $a = 5$, $b = 3$, nên $e = \sqrt{1 - 9/25} = 4/5$. Các tiêu điểm là $(\pm 4, 0)$ và các đường chuẩn là $x = \pm 25/4$.
2. Mặt phẳng ít dốc hơn các đường thẳng của mặt nón, vì $60° > 45°$. Vậy thiết diện là một elip, với $e = \cos 60° / \cos 45° = 1/\sqrt2$.
3. $a = 3$ và $c = 5$, nên $b^2 = 16$ và hypebol là $x^2/9 - y^2/16 = 1$.
:::

::: answer chk:cnq-matrices
1. $\hat A$ có các hàng $(0, 1, -2)$, $(1, 0, 3)$ và $(-2, 3, -1)$.
2. Có: $\det \hat A = -\det A = 0$. Cônic là $(x + 2y - 1)(x + 2y + 1)$, hai đường thẳng song song.
3. Nó không thay đổi, vì ma trận $\hat M$ của một phép tịnh tiến có $\det \hat M = 1$.
:::

::: answer chk:cnq-euclidean
1. $\operatorname{tr} A = 0$, $\det A = -1/4$ và $\det \hat A = 1/4$.
2. $\lambda = \pm 1/2$ và $k = -1$, nên ta được $x^2/2 - y^2/2 - 1$, với $a = b = \sqrt2$.
3. $\operatorname{tr} A = 1$ và $\det \hat A = -1/4$, nên $p^2 = 1/4$ và $p = 1/2$.
:::

::: answer chk:cnq-affine
1. $\det A = -3$ và $\det \hat A = 3 \ne 0$: một hypebol.
2. $\det A = 0$ và $\det \hat A = -1/4 \ne 0$: một parabol.
3. Elip ảo và hai đường thẳng song song ảo không có điểm thực nào. Điểm có đúng một điểm thực.
:::

::: answer chk:cnq-quadrics
1. Nó là $x^2 + y^2 - (z + 1)^2 + 1$, một mặt hyperboloid hai tầng.
2. Các đường thẳng $x = 1$, $z = y$ và $y = 1$, $z = x$.
3. Các hàng 2, 3 và 8, nơi $\hat A$ có một số chẵn trị riêng âm và không có trị riêng nào bằng không.
:::

::: answer chk:cnq-five-points
1. $A P + b = (2, 4)$, nên tiếp tuyến là $2(x - 2) + 4(y - 1) = 0$, hay $x + 2y = 4$.
2. Có, $y(y - 1)$. Không có bốn điểm nào nằm trên một đường thẳng, nên nó là duy nhất. Nó suy biến, vì ba điểm nằm trên $y = 0$.
3. $x(x - 1)$, $y(y - 1)$ và $(x - y)(x + y - 1)$.
:::

::: answer chk:cnq-compute
1. Mọi phần tử đường chéo đều bằng $0$, nên cộng hàng và cột $2$ vào hàng và cột $1$. Ta được các hàng $(2, 1)$ và $(1, 0)$. Phần tử trụ $2$ dương, và khử hàng và cột của nó còn lại $-1/2$. Ký số là $(1, 1)$.
2. $A$ có ký số $(0, 2)$, nên chương trình đổi dấu và tìm được $(2, 0)$ và $(2, 1)$: một elip.
3. $\alpha = 1$, $\beta = 0$, $\gamma = -1$, và $\beta^2 - \alpha \gamma = 1 > 0$. Đường thẳng cắt parabol tại hai điểm $(\pm 1, 1)$.
:::

## Bài tập

::: solution exr:cnq-type-ellipse
$A$ có các hàng $(3, 1)$ và $(1, 3)$, với trị riêng $4$ trên $(1, 1)/\sqrt2$ và $2$ trên $(1, -1)/\sqrt2$. Trong các tọa độ này cônic là $4 s_1^2 + 2 s_2^2 = 1$, một elip có tâm $0$. Các trục của nó là các đường thẳng $y = x$ và $y = -x$, với bán trục $1/2$ dọc theo $y = x$ và $1/\sqrt2$ dọc theo $y = -x$.
:::

::: solution exr:cnq-ecc-axes
$e = \sqrt{1 - b^2/a^2} = \sqrt{1 - 25/169} = 12/13$, và các tiêu điểm $(\pm e a, 0) = (\pm 12, 0)$ cách nhau $24$. $e = 1/2$ khi và chỉ khi $b^2 / a^2 = 3/4$, tức là khi $b = (\sqrt3/2) a$.
:::

::: solution exr:cnq-parabola-matrix
Cônic là $q = x^2 + 2x - y$, nên $A = \operatorname{diag}(1, 0)$, $b = (1, -1/2)$ và $c = 0$. $\hat A$ có các hàng $(1, 0, 1)$, $(0, 0, -1/2)$ và $(1, -1/2, 0)$. $\det A = 0$ và $\det \hat A = -1/4$. $A$ có ký số $(1, 0)$, và $\hat A$ có ký số $(2, 1)$, vì $\det \hat A < 0$ và $a_{11} > 0$. Đây là parabol của bảng.
:::

::: solution exr:cnq-degenerate-family
$\hat A$ có các hàng $(1, 0, 1)$, $(0, -1, 0)$, $(1, 0, t)$, và $\det \hat A = 1 - t$. Vậy cônic suy biến khi $t = 1$, lúc đó nó là $(x + 1)^2 - y^2 = (x + 1 - y)(x + 1 + y)$: các đường thẳng $y = x + 1$ và $y = -x - 1$, cắt nhau tại $(-1, 0)$.
:::

::: solution exr:cnq-normal-form
$A$ có các hàng $(1, 2)$ và $(2, 1)$, với trị riêng $3$ trên $(1, 1)/\sqrt2$ và $-1$ trên $(1, -1)/\sqrt2$. Tâm là nghiệm của $A t = (3, 3)$, nên $t = (1, 1)$, và $q(t) = 2$. Vậy $q = 3 s_1^2 - s_2^2 + 2$. Nhân với $-1/2$ và đổi chỗ hai trục: dạng chuẩn là $x^2/2 - y^2/(2/3) - 1$, một hypebol có tâm $(1, 1)$ và trục tiêu dọc theo $(1, -1)$. Kiểm tra: $\operatorname{tr} A = 2 = 3 - 1$, $\det A = -3$ và $\det \hat A = -6$, nên $k = -6 / -3 = 2$.
:::

::: solution exr:cnq-five-concrete
Viết $q = a x^2 + h xy + a' y^2 + d x + e y + c$. Điểm $(0, 0)$ cho $c = 0$, sau đó $(1, 0)$ cho $d = -a$ và $(0, 1)$ cho $e = -a'$. Các điểm $(2, 1)$ và $(1, 2)$ cho $2a + 2h = 0$ và $2a' + 2h = 0$. Vậy $a = a' = -h$, và với $a = 1$ cônic là $x^2 - xy + y^2 - x - y$. Nó có $\det A = 3/4 > 0$ và $\det \hat A = -3/4$, trái dấu với $a_{11}$, nên nó là một elip.
:::

::: solution exr:cnq-hyperboloid-lines
Ở đây $w = (1, 1)$, $z = 1$ và $J w = (-1, 1)$, nên $u_\pm = ((1, 1) \pm (-1, 1))/2$, tức là $u_+ = (0, 1)$ và $u_- = (1, 0)$. Các đường thẳng là $(1, 1 + t, 1 + t)$ và $(1 + t, 1, 1 + t)$. Trên đường thứ nhất, $1 + (1 + t)^2 - (1 + t)^2 = 1$, và đường thứ hai cũng vậy khi đổi chỗ $x$ và $y$.
:::

::: solution exr:cnq-hyperbola-reflect
Cho $|PF_1| - |PF_2| = 2a$, cho $\ell$ là đường phân giác của góc $F_1 P F_2$, và cho $F_2'$ là ảnh đối xứng của $F_2$ qua $\ell$. Nó nằm trên đoạn $P F_1$, với $|F_1 F_2'| = 2a$. Với $X \in \ell$ và $X \ne P$, bất đẳng thức tam giác cho $|XF_1| - |XF_2| = |XF_1| - |XF_2'| < 2a$. Trong các tọa độ chuẩn, với $F_2 = (c, 0)$, các điểm của nửa mặt phẳng $x > 0$ với $|XF_1| - |XF_2| > 2a$ là các điểm có $g = x^2/a^2 - y^2/b^2 - 1 > 0$, theo @thm:cnq-two-foci. Vậy $g \le 0$ trên $\ell$ gần $P$, và $t = 0$ là một nghiệm kép của $g(P + t v)$ với $v$ dọc theo $\ell$. Vậy $\ell$ là tiếp tuyến tại $P$.
:::

::: hint exr:cnq-two-spheres
Mặt cầu thứ hai tiếp xúc với phía kia của $\Pi$ tại $F_2$ và tiếp xúc với $K$ dọc theo một đường tròn $C_2$. Với $P$ trên elip, $|PF_1| = |PQ_1|$ và $|PF_2| = |PQ_2|$, trong đó $Q_1$, $Q_2$ là các điểm mà đường thẳng $VP$ cắt $C_1$ và $C_2$, vì hai đoạn tiếp tuyến kẻ từ một điểm tới một mặt cầu thì bằng nhau. $P$ nằm giữa $Q_1$ và $Q_2$.
:::

::: hint exr:cnq-invariant-shape
Với elip $x^2/a^2 + y^2/b^2 - 1$, $\det A = 1/(a^2 b^2)$ và $\det \hat A = -1/(a^2 b^2)$. Dùng @prop:cnq-invariants cho tính bất biến. Với @ex:cnq-euclidean, $1296 / 36^{3/2} = 6 = 3 \cdot 2$.
:::

::: hint exr:cnq-ruling-meet
Dùng các đường thẳng đi qua đường tròn thắt: đường thẳng của họ thứ nhất qua $(\cos\varphi, \sin\varphi, 0)$ có phương $(-\sin\varphi, \cos\varphi, 1)$, và đường thẳng của họ thứ hai có phương $(\sin\varphi, -\cos\varphi, 1)$. Giải tìm một điểm chung. Đường thẳng của họ thứ nhất qua góc $\varphi$ và đường thẳng của họ thứ hai qua góc $\varphi + \pi$ thì song song.
:::

::: hint exr:cnq-no-lines
Thay $p + t v$ vào phương trình và xét hệ số của $t^2$. Trên mặt hyperboloid ta có $|z| \ge 1$, nên một đường thẳng với $v_3 \ne 0$ sẽ rời khỏi nó, và một đường thẳng với $v_3 = 0$ cần $v_1^2 + v_2^2 = 0$. Trên mặt paraboloid hệ số $v_1^2 + v_2^2$ phải bằng $0$, nên đường thẳng thẳng đứng.
:::

::: hint exr:cnq-compute-five
Bỏ qua các lần chọn có điểm lặp. Trong một lần chạy, khoảng $63\%$ số lần chọn cho hypebol, $27\%$ cho elip và $8\%$ cho cônic suy biến, chủ yếu vì ba điểm rơi trên một đường thẳng, và không có parabol nào xuất hiện: một parabol cần $\det A = 0$, thêm một phương trình nữa. Tiếp tuyến tại $P_1$ có phương $J(A P_1 + b)$.
:::

::: hint exr:cnq-cylinder
Mỗi mặt cầu bán kính $r$ bên trong mặt trụ tiếp xúc với nó dọc theo một đường tròn nằm ngang. Hai đoạn tiếp tuyến từ $P$ tới các mặt cầu chạy dọc theo đường thẳng của mặt trụ qua $P$, và tổng của chúng là khoảng cách $2r / \sin\beta$ giữa hai đường tròn tiếp xúc. Trục nhỏ nằm ngang, có độ dài $2r$.
:::

::: hint exr:cnq-apollonius
Với elip, đặt $x = X + a$ vào $X^2/a^2 + y^2/b^2 = 1$. Khi đó $y^2 = (2b^2/a) x - (b^2/a^2) x^2$. Các từ Hy Lạp parabolē, elleipsis và hyperbolē nghĩa là đặt kề, thiếu hụt và vượt quá.
:::

::: hint exr:cnq-sylvester
Giả sử $\sum_i d_i y_i^2$ có $r$ hệ số dương và $\sum_i e_i z_i^2$ có $r' < r$. $r'$ phương trình $z_i = 0$ ứng với các $e_i$ dương, cùng với các phương trình $y_j = 0$ ứng với $n - r$ hệ số $d_j \le 0$, có một nghiệm khác không, vì có $r' + n - r < n$ phương trình. Tính giá trị của cả hai dạng tại nghiệm đó.
:::
