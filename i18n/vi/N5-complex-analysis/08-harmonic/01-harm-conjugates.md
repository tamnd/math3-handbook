---
title: Liên hợp điều hòa
source: content/N5-complex-analysis/08-harmonic/01-harm-conjugates.md
source_hash: "b61ffcb0"
translator: agent
reviewed_by: ""
---

Trong N2, một hàm $u$ lớp $C^2$ trên một tập mở $U \subseteq \mathbb{R}^2$ là điều hòa khi $\Delta u = u_{xx} + u_{yy} = 0$ (@def:harmonic). Ta đồng nhất $\mathbb{R}^2$ với $\mathbb{C}$ và viết $u(z) = u(x, y)$ với $z = x + iy$. Trong chương này các hàm điều hòa nhận giá trị thực.

Chương 1 đã tìm thấy các hàm điều hòa trong số các phần của hàm chỉnh hình (@cor:hol-harmonic-parts). Mục này đặt câu hỏi theo chiều ngược lại: những hàm điều hòa nào là phần thực?

## Phần thực là hàm điều hòa

::: definition def:harm-conjugate (Liên hợp điều hòa)
Cho $u$ điều hòa trên một tập mở $U$. Một hàm điều hòa $v$ trên $U$ là một **liên hợp điều hòa** của $u$ khi $u + iv$ chỉnh hình trên $U$.
:::

::: lean def:harm-conjugate
:::

Theo phương trình Cauchy-Riemann, $v$ là một liên hợp điều hòa của $u$ đúng khi $u_x = v_y$ và $u_y = -v_x$ trên $U$.

::: theorem thm:harm-real-part (Phần thực và phần ảo)
Cho $f = u + iv$ chỉnh hình trên một tập mở $U$. Khi đó $u$ và $v$ điều hòa trên $U$, $v$ là một liên hợp điều hòa của $u$, và $-u$ là một liên hợp điều hòa của $v$.
:::

::: proof
Theo @thm:cif-analytic, $f$ có đạo hàm mọi cấp, nên $u$ và $v$ thuộc lớp $C^\infty$. Khi đó @cor:hol-harmonic-parts cho thấy chúng điều hòa. Hàm $-if = v - iu$ chỉnh hình, nên $-u$ là một liên hợp điều hòa của $v$.
:::

::: lean thm:harm-real-part
:::

Trên một miền, liên hợp điều hòa là duy nhất sai khác một hằng số cộng thêm. Nếu $v_1$ và $v_2$ là các liên hợp điều hòa của $u$, thì $(u + iv_1) - (u + iv_2) = i(v_1 - v_2)$ chỉnh hình với phần thực bằng $0$, nên nó là hằng theo @prop:hol-modulus-constant.

Phần thực và phần ảo của một hàm chỉnh hình gặp nhau theo góc vuông. Phương trình Cauchy-Riemann cho $\nabla u \cdot \nabla v = u_x v_x + u_y v_y = -u_x u_y + u_y u_x = 0$. Vậy ở nơi $f' \ne 0$, các đường mức của $u$ cắt các đường mức của $v$ theo góc vuông.

## Sự tồn tại trên miền đơn liên

::: theorem thm:harm-conjugate-exists (Sự tồn tại của liên hợp điều hòa) {lean="none: thư viện này chỉ có phát biểu cho một đĩa, chưa có cho một miền đơn liên"}
Cho $U$ là một miền đơn liên và $u$ điều hòa trên $U$. Khi đó $u$ có một liên hợp điều hòa trên $U$. Vậy $u = \operatorname{Re} f$ với một hàm chỉnh hình $f$ trên $U$, và $f$ là duy nhất sai khác một hằng số thuần ảo cộng thêm.
:::

::: proof
Đặt $g = u_x - i u_y$. Phần thực $u_x$ và phần ảo $-u_y$ của nó có các đạo hàm riêng liên tục, và chúng thỏa mãn phương trình Cauchy-Riemann:
$$ (u_x)_x = u_{xx} = -u_{yy} = (-u_y)_y , \qquad (u_x)_y = u_{xy} = u_{yx} = -(-u_y)_x . $$
Theo @thm:hol-cr-sufficient, $g$ chỉnh hình trên $U$. Theo @thm:cint-simply-connected, $g$ có một nguyên hàm $F = U_1 + iV_1$ trên $U$. Phương trình Cauchy-Riemann cho $F$ cho $F' = \partial_x U_1 - i \, \partial_y U_1$. Từ $F' = g$ ta được $\nabla U_1 = \nabla u$, nên $U_1 - u$ là một hằng số $c$ trên miền $U$. Khi đó $f = F - c$ chỉnh hình với $\operatorname{Re} f = u$, và $v = \operatorname{Im} f$ là một liên hợp điều hòa.
:::

Chứng minh là một công thức nấu ăn. Đạo hàm của $f$ cần tìm là $u_x - iu_y$, và $f$ là một nguyên hàm của nó. Trong @ex:hol-find-conjugate ta đã tìm cùng nguyên hàm này bằng cách lấy tích phân theo $x$ và theo $y$.

Một đĩa là hình sao, nên định lý áp dụng được trên mỗi đĩa. Do đó mỗi hàm điều hòa là phần thực của một hàm chỉnh hình gần mỗi điểm. Cùng với @thm:cif-analytic, điều này cho một sự kiện không rõ ràng từ định nghĩa: mỗi hàm điều hòa thuộc lớp $C^\infty$.

::: example ex:harm-conjugate-polynomial (Một đa thức bậc ba)
Cho $u = x^3 - 3xy^2$, nên $\Delta u = 6x - 6x = 0$. Khi đó $g = u_x - iu_y = 3x^2 - 3y^2 + 6ixy = 3z^2$, một nguyên hàm là $z^3$, và $v = 3x^2 y - y^3$. Quả thật $z^3 = (x^3 - 3xy^2) + i(3x^2 y - y^3)$.
:::

## Lôgarit của môđun

Giả thiết về $U$ là cần thiết. Hàm $u = \log |z| = \frac{1}{2} \log(x^2 + y^2)$ điều hòa trên $\mathbb{C} \setminus \{0\}$. Nó là phần thực của lôgarit chính trên mặt phẳng có vết cắt (@def:cps-principal-log). Nhưng nó không có liên hợp điều hòa trên toàn bộ mặt phẳng thủng.

::: example ex:harm-log-modulus (Không có liên hợp cho $\log |z|$)
Giả sử $v$ là một liên hợp điều hòa của $\log |z|$ trên $\mathbb{C} \setminus \{0\}$, và đặt $f = \log |z| + iv$. Như trong chứng minh ở trên,
$$ f'(z) = u_x - iu_y = \frac{x - iy}{x^2 + y^2} = \frac{\bar z}{|z|^2} = \frac{1}{z} . $$
Vậy $f$ là một nguyên hàm của $1/z$ trên mặt phẳng thủng, và $\oint_{|z| = 1} dz/z = 0$. Nhưng tích phân này bằng $2\pi i$ theo @prop:cint-circle-powers. Vậy không có $v$ như vậy.
:::

Trên mỗi mặt phẳng có vết cắt, hàm $\arg z$, với một cách chọn liên tục của acgumen, là một liên hợp điều hòa của $\log |z|$. Quanh gốc tọa độ $\arg z$ tăng thêm $2\pi$, và không có cách chọn liên tục nào trên toàn bộ mặt phẳng thủng. @fig:harm-conjugate cho thấy các đường mức của cả hai hàm.

::: figure fig:harm-conjugate {fig=n5-harm-conjugate width=0.45}
Các đường mức của $\log |z|$, là các đường tròn $|z| = 0.5, 1, 1.5, 2$, và của $\arg z$, là các tia với các góc $k\pi/6$. Chúng cắt nhau theo góc vuông. Trên mặt phẳng có vết cắt bỏ đi trục thực âm, được vẽ nét đứt, $\operatorname{Arg} z$ là một liên hợp điều hòa của $\log |z|$. Qua vết cắt nó nhảy một lượng $2\pi$.
:::

Một liên hợp có thể tồn tại trên một miền không đơn liên. Trên $\mathbb{C} \setminus \{0\}$ hàm $u = x/(x^2 + y^2) = \operatorname{Re}(1/z)$ có liên hợp $-y/(x^2 + y^2)$. Định lý cho một điều kiện đủ, không phải một điều kiện cần.

::: check chk:harm-conjugates
1. Tìm một liên hợp điều hòa của $u = e^x \cos y$ trên $\mathbb{C}$.
2. $u = x^2 + y^2$ có phải là phần thực của một hàm chỉnh hình trên một đĩa không?
3. Chứng tỏ rằng $\log |z - 1| - \log |z + 1|$ có một liên hợp điều hòa trên mặt phẳng bỏ đi đoạn $[-1, 1]$ của trục thực. Gợi ý: $(z - 1)/(z + 1)$ nhận giá trị trong $(-\infty, 0]$ ở đâu?
:::
