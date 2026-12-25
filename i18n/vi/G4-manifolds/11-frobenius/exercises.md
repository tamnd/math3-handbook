---
title: Bài tập
source: content/G4-manifolds/11-frobenius/exercises.md
source_hash: "1d469a5c"
translator: agent
reviewed_by: ""
---

::: exercise exr:frb-contact-forms {level=1}
Tính $\theta \wedge d\theta$ cho $\theta = dz - x \, dy + y \, dx$ và cho $\theta = dz - \frac{1}{2}(x \, dy - y \, dx)$. Dạng nào trong số đó là dạng tiếp xúc? Chứng minh rằng dạng thứ hai không thay đổi dưới các phép quay quanh trục $z$.
:::

::: exercise exr:frb-sphere-rank {level=1}
Cho $\mathcal{D}_p = p^\perp$ trên $\mathbb{R}^n \setminus \{0\}$. Tìm hạng của nó, và cho một khung địa phương gần $(0, \dots, 0, 1)$ bằng @eq:frb-kernel-frame.
:::

::: exercise exr:frb-which-involutive {level=1}
Trong các phân bố $\ker dz$, $\ker(dz + x \, dx)$ và $\ker(dz + x \, dy)$ trên $\mathbb{R}^3$, phân bố nào đối hợp? Tìm các mặt tích phân của những phân bố đối hợp.
:::

::: exercise exr:frb-graph-frame {level=2}
Cho $h$ trơn trên $\mathbb{R}^2$, và cho $\mathcal{D}$ là trường mặt phẳng gồm các mặt phẳng tiếp xúc của các mặt $z = h(x, y) + c$.

1. Chứng minh rằng $X = \partial/\partial x + h_x \, \partial/\partial z$ và $Y = \partial/\partial y + h_y \, \partial/\partial z$ là một khung của $\mathcal{D}$ với $[X, Y] = 0$.
2. Khung $L_x, L_y$ của các mặt phẳng $p^\perp$ gần $(0, 0, 1)$ không giao hoán. Giải thích vì sao móc của nó vẫn nằm trong các mặt phẳng, bằng @thm:frb-integrable-involutive.
:::

::: exercise exr:frb-radial-planes {level=2}
1. Chứng minh rằng các mặt phẳng trực giao với trường xuyên tâm $x \, \partial/\partial x + y \, \partial/\partial y + z \, \partial/\partial z$ trên $\mathbb{R}^3 \setminus \{0\}$ là đối hợp, bằng @prop:frb-form-criterion.
2. Các mặt phẳng trực giao với $-y \, \partial/\partial x + x \, \partial/\partial y + \partial/\partial z$ trên $\mathbb{R}^3$ có đối hợp không?
:::

::: exercise exr:frb-steering {level=2}
Một chiếc ô tô với góc lái $\psi$ có các cấu hình $(x, y, \varphi, \psi)$ với $\lvert \psi \rvert < \pi/2$. Với khoảng cách trục $\ell > 0$, các trường lái thẳng và xoay bánh của nó là
$$ V = \cos\varphi \, \frac{\partial}{\partial x} + \sin\varphi \, \frac{\partial}{\partial y} + \frac{\tan\psi}{\ell} \frac{\partial}{\partial \varphi} , \qquad S = \frac{\partial}{\partial \psi} . $$
Tính $[V, S]$ và $[V, [V, S]]$, và chứng minh rằng $V$, $S$ và hai móc này sinh ra không gian tiếp xúc tại mỗi điểm. @thm:frb-chow nói gì?
:::

::: exercise exr:frb-compat-exp {level=2}
Chứng minh rằng $u_x = u$, $u_y = u$ thỏa mãn @eq:frb-compatibility, và tìm nghiệm đi qua $(0, 0, c)$ bằng phương pháp của @prop:frb-total-equation. Hệ $u_x = u$, $u_y = 2u$ có tương thích không?
:::

::: exercise exr:frb-rank-two {level=3}
Hãy cho một chứng minh trực tiếp của @thm:frb-frobenius cho một trường mặt phẳng đối hợp $\mathcal{D}$ gần $0$ trong $\mathbb{R}^3$.

1. Dùng @thm:vff-flow-box để có các tọa độ với một trường $\partial/\partial y^1$ trong $\mathcal{D}$, và một trường thứ hai $Y = a \, \partial/\partial y^2 + b \, \partial/\partial y^3$ trong $\mathcal{D}$ với $(a, b) \ne 0$.
2. Chứng minh rằng $[\partial/\partial y^1, Y]$ là một bội của $Y$, và suy ra rằng đường thẳng sinh bởi $(a, b)$ không phụ thuộc vào $y^1$.
3. Nắn thẳng trường $a \, \partial/\partial y^2 + b \, \partial/\partial y^3$ tại $y^1 = 0$ trong mặt phẳng $(y^2, y^3)$, và hoàn tất chứng minh.
:::

::: exercise exr:frb-two-forms {level=3}
Cho $\theta^1$ và $\theta^2$ là các $1$-dạng trên $M$ độc lập tại mỗi điểm, và cho $\mathcal{D} = \ker\theta^1 \cap \ker\theta^2$. Chứng minh rằng $\mathcal{D}$ đối hợp khi và chỉ khi $d\theta^a \wedge \theta^1 \wedge \theta^2 = 0$ với $a = 1, 2$. Chứng minh rằng đây là @eq:frb-differential-ideal cho hai dạng.
:::

::: exercise exr:frb-leaf-space {level=3}
Cho $\mathcal{D}$ là phân bố Kronecker của @prop:frb-kronecker-leaves, và cho $T^2/\mathcal{D}$ là tập các lá của nó, với tôpô thương.

1. Với $\alpha$ hữu tỉ, chứng minh rằng $T^2/\mathcal{D}$ đồng phôi với một đường tròn.
2. Với $\alpha$ vô tỉ, chứng minh rằng các tập mở duy nhất của $T^2/\mathcal{D}$ là tập rỗng và toàn bộ không gian.
3. Chứng minh rằng với $\alpha$ vô tỉ, không có hàm trơn nào trên $T^2$ hằng trên mỗi lá, ngoài các hàm hằng.
:::

::: exercise exr:frb-frobenius1877 {level=4 source=frobenius1877}
Frobenius đã xử lý bài toán Pfaff: viết một $1$-dạng với càng ít hàm càng tốt [@frobenius1877].

1. Chứng minh rằng nếu $\theta = g \, dh$ với $g \ne 0$, thì $\theta \wedge d\theta = 0$.
2. Ngược lại, cho $\theta$ không triệt tiêu ở đâu và $\theta \wedge d\theta = 0$. Chứng minh rằng $\theta = g \, dh$ gần mỗi điểm, bằng một bản đồ phẳng của $\ker\theta$.
3. Chứng minh rằng $dz - y \, dx$ không có dạng $g \, dh$ gần bất kỳ điểm nào, nhưng nó có dạng $dh_1 - h_2 \, dh_3$.
:::

::: exercise exr:frb-deahna1840 {level=4 source=deahna1840}
Deahna đã đưa ra chứng minh đầu tiên rằng một phương trình Pfaff với các điều kiện thích hợp có các đa tạp tích phân [@deahna1840]. Trong $\mathbb{R}^3$, người ta đã biết rằng phương trình $a \, dx + b \, dy + c \, dz = 0$ có các mặt tích phân khi nó có một thừa số tích phân.

1. Chứng minh rằng $\theta \wedge d\theta = 0$ với $\theta = a \, dx + b \, dy + c \, dz$ nói rằng $F \cdot \operatorname{curl} F = 0$ với $F = (a, b, c)$.
2. Kiểm tra điều kiện này cho $\theta = yz \, dx + 2xz \, dy + 3xy \, dz$, và tìm một hàm $\mu$ sao cho $\mu\theta$ khớp tại những nơi $xyz \ne 0$. Các mặt tích phân là gì?
3. Chứng minh rằng một $\theta$ không triệt tiêu ở đâu với $\theta \wedge d\theta = 0$ có một thừa số tích phân gần mỗi điểm, bằng @exr:frb-frobenius1877.
:::

::: exercise exr:frb-reeb1952 {level=4 source=reeb1952}
Reeb đã nghiên cứu các lá gần một lá compact [@reeb1952]. Định lý ổn định của ông nói rằng một lá compact có nhóm cơ bản hữu hạn có một lân cận là hợp của các lá compact.

1. Trong phân lá Reeb của xuyến đặc, chứng minh rằng mỗi lá bên trong là ảnh của một phép dìm đơn ánh của đĩa mở mà bao đóng chứa mặt xuyến biên.
2. Lấy cung $x \in [0, 1]$, $y = 0$, $z = 0$, hoành với các lá. Đi theo một lá từ điểm $(x_0, 0, 0)$ một vòng quanh xuyến, và tìm nơi nó gặp lại cung lần tiếp theo.
3. Giải thích vì sao lá mặt xuyến không mâu thuẫn với định lý ổn định.
:::

::: exercise exr:frb-chow1939 {level=4 source=chow1939}
Chow đã chứng minh @thm:frb-chow cho các hệ phương trình đạo hàm riêng tuyến tính [@chow1939]. Hãy chứng minh nó bằng tay cho các mặt phẳng của cấu trúc tiếp xúc.

1. Chứng minh rằng một đường cong tiếp xúc với $\ker(dz - y \, dx)$ xuất phát từ $(0, 0, 0)$ đi tới mọi điểm $(a, b, c)$. Dùng một đoạn của bóng từ $(0, 0)$ đến $(a, b)$ và một vòng có diện tích thích hợp.
2. Chứng minh rằng với một $\mathcal{D}$ đối hợp, các điểm đạt được từ $p$ bởi các đường cong tiếp xúc với $\mathcal{D}$ nằm trong lá đi qua $p$.
3. Trên $\mathbb{R}^3$, tìm một phân bố hạng $2$ không đối hợp và cũng không sinh bởi móc tại mọi điểm.
:::

::: exercise exr:frb-compute-surface {level=2 compute=true}
Dùng `SolveXY` và `SolveYX` của gói `examples/G4/frobenius`.

1. Với $u_x = yu$, $u_y = xu$, $u(0, 0) = 1$, so sánh hai thứ tự với $e^{ab}$ trên một lưới các điểm $(a, b)$ trong $[-1, 1]^2$. Sai số thay đổi thế nào theo số bước?
2. Với các mặt phẳng của cấu trúc tiếp xúc $z_x = y$, $z_y = 0$, lập bảng hiệu của hai thứ tự tại $(a, b)$, và so sánh nó với $ab$.
3. Với $u_x = u$, $u_y = x$, hệ không tương thích, tính hiệu của hai thứ tự tại $(a, b)$ với $a$ và $b$ nhỏ. Chứng minh rằng `SolveXY` trừ `SolveYX` bằng $-ab$ nhân với độ lệch $f_y + f_u g - g_x - g_u f$ tại $0$, sai khác các số hạng bậc cao hơn, và kiểm tra cùng quy tắc đó trong phần 2.
:::

::: exercise exr:frb-lean {level=2 lean=true}
Đồng nhất thức Jacobi @eq:vff-jacobi, ở dạng $[U, [V, W]] = [[U, V], W] + [V, [U, W]]$, nói rằng lấy móc với $U$ là một phép lấy đạo hàm của móc. Trong Mathlib đây là `VectorField.leibniz_identity_lieBracket`, cho các trường $E \to E$ trên một không gian định chuẩn. Hãy chứng minh mệnh đề dưới đây bằng nó, trong một tệp mở không gian tên `VectorField`.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {U V W : E → E} {x : E}
    (hU : ContDiffAt ℝ 2 U x) (hV : ContDiffAt ℝ 2 V x) (hW : ContDiffAt ℝ 2 W x) :
    lieBracket ℝ U (lieBracket ℝ V W) x =
      lieBracket ℝ (lieBracket ℝ U V) W x + lieBracket ℝ V (lieBracket ℝ U W) x := by
  sorry
```
:::

::: lean exr:frb-lean
:::
