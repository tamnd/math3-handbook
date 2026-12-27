---
title: "Định lý Gray"
source: content/G16-symplectic-geometry/08-contact-manifolds/05-cntc-gray.md
source_hash: "406589b3"
translator: agent
reviewed_by: ""
---

Một dạng symplectic trên một đa tạp đóng không thể được biến dạng tùy ý: theo @thm:darb-moser-stability, nó giữ nguyên, sai khác một phép đẳng luân, chừng nào lớp của nó không thay đổi. Một dạng tiếp xúc không đóng, nên nó không có lớp. Ta có được một định lý mạnh hơn không? Với các mặt phẳng thì có. Với các dạng thì không, vì dòng Reeb có thể thay đổi.

## Các mặt phẳng di chuyển

Cho $J$ là một khoảng mở chứa $[0, 1]$. Một *đường trơn các dạng tiếp xúc* trên $N$ là một họ $\alpha_t$, $t \in J$, các dạng tiếp xúc trơn theo $t$ và theo điểm cùng lúc. Khi đó các mặt phẳng $\xi_t = \ker\alpha_t$ là một đường trơn các cấu trúc tiếp xúc.

Ta bắt đầu bằng các dạng hay bằng các mặt phẳng thì cũng như nhau. Cho $\xi_t$ là các siêu phẳng phụ thuộc trơn vào $t$ và vào điểm, và cho $\xi_0 = \ker\alpha$ với một dạng tiếp xúc $\alpha$. Chọn một mêtric Riemann. Vectơ đơn vị $\nu_t(x)$ trực giao với $\xi_t$ được xác định sai khác dấu của nó. Ta chọn dấu với $\alpha(\nu_0) > 0$ tại $t = 0$, và khi đó có đúng một cách chọn liên tục dọc theo $J$. Cách chọn này là trơn, và $\alpha_t = \langle\nu_t, \cdot\rangle$ là một đường trơn với $\ker\alpha_t = \xi_t$. Ở đây $\alpha_0$ là một bội dương của $\alpha$.

::: theorem thm:cntc-gray (Định lý Gray) {lean="none: Mathlib has no flows of time-dependent vector fields on manifolds"}
Cho $\alpha_t$, $t \in J$, là một đường trơn các dạng tiếp xúc trên một đa tạp đóng $N$, với các mặt phẳng $\xi_t$. Khi đó có các vi phôi $\psi_t$ của $N$, trơn theo $t$, với $\psi_0 = \mathrm{id}$, và các hàm dương $f_t$ trên $N$ sao cho
$$ \psi_t^*\alpha_t = f_t\,\alpha_0 , \qquad\text{nên}\qquad d\psi_t(\xi_0) = \xi_t . $$ {#eq:cntc-gray}
:::

Chứng minh là phương pháp Moser với một thay đổi. Đây là kế hoạch.

1. Tìm $\psi_t$ như dòng của một trường $X_t$ phụ thuộc vào thời gian.
2. Lấy đạo hàm của @eq:cntc-gray. Điều này cho một phương trình cho $X_t$ và cho thừa số.
3. Chọn $X_t$ nằm trong $\xi_t$. Khi đó phương trình là tuyến tính, và nó có đúng một nghiệm.
4. Lấy tích phân của trường và của thừa số.

::: proof
*Bước 1: phương trình.* Giả sử $\psi_t$ là dòng của $X_t$, và viết $\alpha_t'$ cho đạo hàm theo $t$. Theo @lem:darb-time-derivative
$$ \frac{d}{dt}\psi_t^*\alpha_t = \psi_t^*\big(\alpha_t' + L_{X_t}\alpha_t\big) . $$ {#eq:cntc-gray-derivative}
Ta muốn đây là một bội của $\psi_t^*\alpha_t$. Vì thế ta tìm một hàm $g_t$ với $\alpha_t' + L_{X_t}\alpha_t = g_t\alpha_t$.

*Bước 2: trường vectơ.* Ta tìm $X_t \in \xi_t$. Khi đó $\alpha_t(X_t) = 0$, và công thức Cartan biến phương trình thành
$$ i_{X_t}d\alpha_t = g_t\,\alpha_t - \alpha_t' . $$ {#eq:cntc-gray-field}
Cho $R_t$ là trường Reeb của $\alpha_t$. Vế trái bằng $0$ trên $R_t$, nên ta phải lấy $g_t = \alpha_t'(R_t)$. Trên $\xi_t$, phương trình là $i_{X_t}d\alpha_t = -\alpha_t'$. Vì $d\alpha_t$ không suy biến trên $\xi_t$, có đúng một $X_t \in \xi_t$ có tính chất này. Khi đó @eq:cntc-gray-field đúng trên $\xi_t$ và trên $R_t$, nên nó đúng. Các trường $R_t$ và $X_t$ là nghiệm của các phương trình tuyến tính có hệ số trơn, nên chúng trơn theo $t$ và theo điểm.

*Bước 3: dòng.* Vì $N$ đóng, trường $X_t$ có một dòng $\psi_t$ với mọi $t \in J$, với $\psi_0 = \mathrm{id}$ (@sec:darb-moser). Theo @eq:cntc-gray-derivative
$$ \frac{d}{dt}\psi_t^*\alpha_t = (g_t \circ \psi_t)\,\psi_t^*\alpha_t . $$
Tại một điểm cố định, đây là một phương trình vi phân tuyến tính. Vậy $\psi_t^*\alpha_t = f_t\alpha_0$ với $f_t = \exp\int_0^t g_s \circ \psi_s \, ds > 0$.
:::

Cách chọn $X_t \in \xi_t$ là bước không có bước tương ứng trong Chương 2. Trong phương pháp Moser, dạng mới phải bằng dạng cũ. Điều này dẫn đến $i_{X_t}\omega_t = -\beta_t$ với $d\beta_t = \omega_t'$, và ở đó lớp của $\omega_t$ có vai trò. Ở đây một thừa số được tự do. Nó hấp thụ phần của $\alpha_t'$ theo hướng của trường Reeb, và không còn lại gì cần một điều kiện.

Tính đóng của $N$ chỉ được dùng cho dòng. Trên một đa tạp mở, một đường cong nghiệm có thể chạy ra vô tận trong một thời gian hữu hạn, và chứng minh không còn dùng được. Nếu mọi $\alpha_t$ trùng nhau ở ngoài một tập compact thì $X_t = 0$ ở đó và chứng minh vẫn dùng được.

::: example ex:cntc-gray-torus (Một đường trên xuyến)
Trên $T^3$ cho $\alpha_t = \cos(2\pi z) \, dx + \sin(2\pi z) \, dy + t \, dz$. Các dạng $dz \wedge d\alpha_t$ và $d(dz)$ bằng $0$, nên $\alpha_t \wedge d\alpha_t = \alpha_0 \wedge d\alpha_0$, và mọi $\alpha_t$ là dạng tiếp xúc. Với $t \ne 0$, các mặt phẳng nghiêng so với trục $z$. Trường Reeb $R_t = \cos(2\pi z) \, \partial_x + \sin(2\pi z) \, \partial_y$ không phụ thuộc vào $t$, và $\alpha_t' = dz$ bằng $0$ trên nó. Vậy $g_t = 0$. Trường của chứng minh là
$$ X_t = \frac{1}{2\pi}\big({-\sin(2\pi z)} \, \partial_x + \cos(2\pi z) \, \partial_y\big) . $$ {#eq:cntc-gray-torus}
Nó là hằng dọc theo các đường dòng của chính nó, nên $\psi_t(x, y, z)$ cộng $\frac{t}{2\pi}(-\sin 2\pi z, \cos 2\pi z)$ vào $(x, y)$. Ở đây $f_t = 1$, và $\psi_t^*\alpha_t = \alpha_0$. @fig:cntc-gray cho thấy các điểm di chuyển như thế nào để các mặt phẳng của chúng khớp nhau.
:::

::: figure fig:cntc-gray {fig=g16-cntc-gray width=0.95}
Đường các dạng của @ex:cntc-gray-torus. (a) Các mặt phẳng của $\xi_0$ dọc theo một đường thẳng có hướng của $z$. Chúng chứa hướng này. (b) Phép đẳng luân $\psi_t$ đưa đường thẳng thành một đường xoắn ốc, và các mặt phẳng của $\xi_t$ tại các điểm của đường xoắn ốc là ảnh của các mặt phẳng trong (a). Chúng chứa tiếp tuyến của đường xoắn ốc.
:::

## Vì sao các dạng không đi theo

Ta có thể bỏ được thừa số $f_t$ không? Một vi phôi với $\psi^*\alpha_1 = \alpha_0$ ánh xạ trường Reeb của $\alpha_0$ thành trường Reeb của $\alpha_1$. Vậy nó ánh xạ các quỹ đạo đóng thành các quỹ đạo đóng có cùng chu kỳ. Điều này cho các bất biến của dạng mà các mặt phẳng không nhìn thấy.

::: example ex:cntc-forms-differ (Các dạng có cùng các mặt phẳng)
Cho $\alpha$ là hạn chế của $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$ lên mặt cầu đơn vị $S^3$. Với $a, b > 0$ cho $H_{a,b}(z) = \pi|z_1|^2/a + \pi|z_2|^2/b$. Ánh xạ $\sigma(z) = H_{a,b}(z)^{-1/2}z$ đưa $S^3$ dọc theo các tia đến $\partial E(a, b)$. Dạng $\beta = i_Z\omega_0$ bằng $0$ trên hướng xuyên tâm và là bậc hai theo $z$. Vậy một thừa số $c$ của $z$ cho thừa số $c^2$, cả khi $c$ là một hàm, và
$$ \sigma^*\beta = \frac{1}{H_{a,b}}\,\alpha . $$ {#eq:cntc-sphere-forms}
Mọi dạng này trên $S^3$ có cùng các mặt phẳng. Các dòng Reeb của chúng là các dòng của các ellipsoid. Với $a = b$, mọi quỹ đạo là đóng, và với $a/b$ vô tỉ thì chỉ có hai quỹ đạo là đóng (@prop:cntc-ellipsoid-orbits).

Bây giờ cho $a = 1$ và $b_t = 1 + t(\sqrt2 - 1)$. Đây là một đường trơn các dạng tiếp xúc với các mặt phẳng không đổi. Định lý Gray cho phép đẳng luân tầm thường $\psi_t = \mathrm{id}$, và mọi thay đổi đều nằm trong $f_t$. Nhưng không có vi phôi nào kéo lùi dạng tại $t = 1$ về dạng tại $t = 0$, ngay cả khi cho phép sai khác một thừa số hằng.
:::

Vậy một thay đổi nhỏ của một dạng tiếp xúc giữ nguyên các mặt phẳng, sai khác một phép đẳng luân, và có thể thay đổi hoàn toàn dòng Reeb. Đó là lý do người ta nghiên cứu một cấu trúc tiếp xúc bằng những tính chất mà mọi dạng của nó đều có. Câu hỏi của @sec:cntc-weinstein, có một quỹ đạo đóng hay không, thuộc loại này.

::: check chk:cntc-gray
1. Kiểm tra rằng @eq:cntc-gray-torus thỏa mãn @eq:cntc-gray-field.
2. Các dạng $\alpha_t = (1 + t)\alpha_0$ có các mặt phẳng không đổi. Trong chứng minh, $X_t$, $g_t$ và $f_t$ là gì?
3. Ở đâu chứng minh dùng việc mỗi $\alpha_t$ là một dạng tiếp xúc, chứ không chỉ việc $\alpha_0$ là một dạng tiếp xúc?
:::
