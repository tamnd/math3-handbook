---
title: "Biến phân thứ nhất của diện tích"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/01-msf-variation.md
source_hash: "ca9e09dd"
translator: agent
reviewed_by: ""
---

Một màng xà phòng trên một khung dây tự co lại cho tới khi diện tích của nó không thể giảm thêm nữa. Mục này tính diện tích của một mảnh mặt thay đổi ra sao khi mảnh đó dịch chuyển dọc theo pháp tuyến của nó. Kết quả chứa độ cong trung bình, và nó cho thấy một mặt là tới hạn đối với diện tích khi và chỉ khi $H = 0$.

## Biến phân pháp tuyến

Cho $\mathbf{x} \colon U \to S$ là một tham số hóa của một mặt chính quy với pháp tuyến đơn vị $N = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$. Ta dịch chuyển các điểm của một miền $\mathbf{x}(D)$ dọc theo $N$ một khoảng phụ thuộc vào điểm.

::: definition def:msf-normal-variation (Biến phân pháp tuyến)
Cho $D \subseteq U$ là một tập mở bị chặn có bao đóng $\overline D$ nằm trong $U$, và cho $\varphi \colon U \to \mathbb{R}$ là một hàm trơn. **Biến phân pháp tuyến** của $\mathbf{x}(\overline D)$ theo $\varphi$ là họ các ánh xạ
$$ \mathbf{x}^t(u, v) = \mathbf{x}(u, v) + t \, \varphi(u, v) \, N(u, v) , \qquad (u, v) \in \overline D , \quad t \in (-\varepsilon, \varepsilon) . $$ {#eq:msf-variation}
Hàm diện tích của nó là
$$ A(t) = \iint_D \lVert \mathbf{x}^t_u \times \mathbf{x}^t_v \rVert \, du \, dv . $$
:::

::: lean def:msf-normal-variation
:::

Với $t = 0$ ánh xạ $\mathbf{x}^0$ là $\mathbf{x}$, và $A(0)$ là diện tích của $\mathbf{x}(D)$ theo @def:ffm-area. Nếu $\varphi = 0$ gần biên của $D$, thì mọi ánh xạ $\mathbf{x}^t$ có cùng một đường cong biên, như với một màng xà phòng có khung dây cố định. Một biến phân loại này được vẽ trong @fig:msf-variation.

::: figure fig:msf-variation {fig=g3-msf-variation width=0.75}
Một mảnh mặt (màu xám) và mặt $\mathbf{x}^t$ của một biến phân pháp tuyến, vẽ bằng một lưới các đường cong, theo một hàm $\varphi$ bằng $0$ trên biên của $D$. Mỗi điểm dịch chuyển dọc theo pháp tuyến $N$ một khoảng $t\varphi$. Các mũi tên chỉ $t\varphi N$ tại một số điểm.
:::

## Đạo hàm của diện tích

Mặt là một [[regular-surface|mặt chính quy]], và độ cong trung bình $H$ của nó được cho từ các hệ số của dạng cơ bản thứ nhất và thứ hai theo @thm:gcv-formulas:
$$ H = \frac{eG - 2fF + gE}{2(EG - F^2)} , \qquad e = -\langle \mathbf{x}_u, N_u \rangle , \quad f = -\langle \mathbf{x}_u, N_v \rangle = -\langle \mathbf{x}_v, N_u \rangle , \quad g = -\langle \mathbf{x}_v, N_v \rangle . $$ {#eq:msf-mean}
Các công thức cho $e$, $f$, $g$ là các công thức của @lem:gmap-second-form-coefficients.

::: theorem thm:msf-first-variation (Biến phân thứ nhất của diện tích) {lean="none: thư viện này chỉ có đạo hàm của phần tử diện tích tại một điểm, chưa có đạo hàm của diện tích"}
Cho $\mathbf{x}^t$ là biến phân pháp tuyến của $\mathbf{x}(\overline D)$ theo $\varphi$. Khi đó $A(t)$ xác định với $\lvert t \rvert$ nhỏ, và
$$ A'(0) = -2 \iint_D H \varphi \sqrt{EG - F^2} \, du \, dv . $$ {#eq:msf-first-variation}
:::

::: proof
**Bước 1: các hệ số của $\mathbf{x}^t$.** Các đạo hàm riêng là
$$ \mathbf{x}^t_u = \mathbf{x}_u + t\varphi N_u + t\varphi_u N , \qquad \mathbf{x}^t_v = \mathbf{x}_v + t\varphi N_v + t\varphi_v N . $$
Vì $\langle \mathbf{x}_u, N \rangle = \langle \mathbf{x}_v, N \rangle = 0$, các số hạng bậc nhất theo $t$ của các tích trong là $2t\varphi\langle \mathbf{x}_u, N_u \rangle$ và các số hạng tương tự. Với @eq:msf-mean ta được
$$ E^t = E - 2t\varphi e + t^2 R_1 , \qquad F^t = F - 2t\varphi f + t^2 R_2 , \qquad G^t = G - 2t\varphi g + t^2 R_3 , $$
trong đó $R_1$, $R_2$, $R_3$ là các đa thức theo $t$ có hệ số là các hàm liên tục trên $\overline D$.

**Bước 2: phần tử diện tích.** Nhân ra và dùng công thức cho $H$:
$$ E^t G^t - (F^t)^2 = EG - F^2 - 2t\varphi(eG - 2fF + gE) + t^2 R = (EG - F^2)(1 - 4t\varphi H) + t^2 R . $$
Ở đây $R$ lại là một đa thức theo $t$ với các hệ số liên tục. Tập $\overline D$ compact, nên $EG - F^2 \ge m > 0$ trên nó, và $\lvert \varphi H \rvert$ cùng các hệ số của $R$ bị chặn trên nó. Vậy có $\varepsilon > 0$ và $C$ sao cho
$$ \frac{E^t G^t - (F^t)^2}{EG - F^2} = 1 + s , \qquad s = -4t\varphi H + t^2 \frac{R}{EG - F^2} , \qquad \lvert s \rvert \le C\lvert t \rvert \le \tfrac12 $$
với $\lvert t \rvert < \varepsilon$. Nói riêng, $\mathbf{x}^t$ chính quy trên $\overline D$ với các $t$ này.

**Bước 3: đạo hàm.** Với $\lvert s \rvert \le \frac12$ ta có $\lvert \sqrt{1 + s} - 1 - s/2 \rvert \le s^2/2$, theo @thm:taylor-lagrange. Với $\lVert \mathbf{x}^t_u \times \mathbf{x}^t_v \rVert = \sqrt{E^t G^t - (F^t)^2}$ từ @eq:ffm-gram, điều này cho
$$ \Big\lvert A(t) - A(0) + 2t \iint_D H \varphi \sqrt{EG - F^2} \, du \, dv \Big\rvert \le C' t^2 $$
với một hằng số $C'$. Chia cho $t$ và cho $t \to 0$.
:::

::: example ex:msf-sphere-variation (Một mặt cầu lớn dần)
Trên mặt cầu bán kính $r$ tâm tại gốc tọa độ, lấy pháp tuyến hướng ra ngoài $N = \mathbf{x}/r$ và $\varphi = 1$. Khi đó $N_u = \mathbf{x}_u / r$, nên $e = -E/r$, $f = -F/r$, $g = -G/r$, và $H = -1/r$. Biến phân $\mathbf{x}^t = (1 + t/r)\mathbf{x}$ là mặt cầu bán kính $r + t$. Công thức cho $A'(0) = -2 \cdot (-1/r) \cdot 4\pi r^2 = 8\pi r$, chính là đạo hàm của $4\pi(r + t)^2$ tại $t = 0$.
:::

Dấu trong @eq:msf-first-variation có một ý nghĩa. Vectơ $HN$ không phụ thuộc vào việc chọn $N$, vì $H$ đổi dấu cùng với $N$. Một lần đẩy theo hướng của $HN$ làm diện tích nhỏ đi. Trên mặt cầu của @ex:msf-sphere-variation, $HN = -\mathbf{x}/r^2$ hướng về tâm.

## Mặt cực tiểu

::: definition def:msf-minimal-surface (Mặt cực tiểu)
Một mặt chính quy là một **mặt cực tiểu** nếu độ cong trung bình của nó bằng $0$ tại mọi điểm. Một tham số hóa $\mathbf{x}$ là cực tiểu nếu $H = 0$ trên miền xác định của nó.
:::

::: lean def:msf-minimal-surface
:::

Điều kiện $H = 0$ không phụ thuộc vào việc chọn pháp tuyến đơn vị, nên nó được định nghĩa trên mọi mặt chính quy, kể cả các mặt không định hướng được. Cái tên đến từ định lý tiếp theo: các mặt cực tiểu là các điểm tới hạn của diện tích. Nhiều mặt trong số đó không có diện tích nhỏ nhất với biên của chúng (@sec:msf-plateau), nên ở đây “cực tiểu” có nghĩa là “tới hạn”.

::: corollary cor:msf-critical (Tới hạn đối với diện tích)
Một tham số hóa $\mathbf{x} \colon U \to S$ là cực tiểu khi và chỉ khi $A'(0) = 0$ với mọi biến phân pháp tuyến của mọi miền $\mathbf{x}(\overline D)$ theo một hàm $\varphi$ bằng $0$ trên biên của $D$.
:::

::: proof
Nếu $H = 0$, thì @eq:msf-first-variation cho $A'(0) = 0$. Giả sử $H(u_0, v_0) \ne 0$. Chọn một đĩa $D$ tâm $(u_0, v_0)$ bán kính $\rho$ với $\overline D \subseteq U$, và đặt $\varphi = H \cdot (\rho^2 - (u - u_0)^2 - (v - v_0)^2)$. Khi đó $\varphi = 0$ trên đường tròn biên, và
$$ A'(0) = -2 \iint_D H^2 \big( \rho^2 - (u - u_0)^2 - (v - v_0)^2 \big) \sqrt{EG - F^2} \, du \, dv < 0 , $$
vì hàm dưới dấu tích phân liên tục, lớn hơn hoặc bằng $0$ trên $D$, và dương gần tâm.
:::

## Đồ thị và phương trình Lagrange

Lagrange tìm đồ thị có diện tích nhỏ nhất trên một miền của mặt phẳng, với các độ cao cho trước trên biên của nó. Diện tích của đồ thị của $h$ trên $D$ là $\iint_D \sqrt{1 + h_x^2 + h_y^2} \, dx \, dy$. Với bản đồ đồ thị, điều kiện $H = 0$ trở thành một phương trình đạo hàm riêng cho $h$.

::: proposition prop:msf-minimal-equation (Phương trình mặt cực tiểu)
Cho $h$ trơn trên một tập mở $V \subseteq \mathbb{R}^2$, và đặt $W = \sqrt{1 + h_x^2 + h_y^2}$. Đồ thị của $h$ có độ cong trung bình
$$ H = \frac{(1 + h_y^2)h_{xx} - 2h_x h_y h_{xy} + (1 + h_x^2)h_{yy}}{2W^3} $$
với pháp tuyến $N = (-h_x, -h_y, 1)/W$. Vậy đồ thị là cực tiểu khi và chỉ khi
$$ (1 + h_y^2) \, h_{xx} - 2 h_x h_y \, h_{xy} + (1 + h_x^2) \, h_{yy} = 0 . $$ {#eq:msf-minimal-equation}
:::

::: proof
Bản đồ $\mathbf{x}(x, y) = (x, y, h)$ có $\mathbf{x}_x = (1, 0, h_x)$ và $\mathbf{x}_y = (0, 1, h_y)$. Vậy $E = 1 + h_x^2$, $F = h_x h_y$, $G = 1 + h_y^2$ và $EG - F^2 = W^2$, và $\mathbf{x}_x \times \mathbf{x}_y = (-h_x, -h_y, 1)$ cho $N$. Các đạo hàm cấp hai là $(0, 0, h_{xx})$, $(0, 0, h_{xy})$ và $(0, 0, h_{yy})$, nên $e = h_{xx}/W$, $f = h_{xy}/W$ và $g = h_{yy}/W$ theo @lem:gmap-second-form-coefficients. Đặt các giá trị này vào @eq:msf-mean.
:::

::: lean prop:msf-minimal-equation
:::

Phương trình @eq:msf-minimal-equation là **phương trình mặt cực tiểu**. Vế trái $M$ của nó cũng bằng $W^3 \operatorname{div}(\nabla h / W)$, dạng mà Lagrange tìm ra làm điều kiện cho diện tích tới hạn (@exr:msf-graph-equation). Các hàm afin $h = a + bx + cy$ là nghiệm, và đồ thị của chúng là các mặt phẳng. Lagrange không tìm được nghiệm nào khác, và Meusnier tìm ra những nghiệm đầu tiên không phải mặt phẳng: mặt dây xích và mặt đinh ốc của @sec:msf-examples.

::: check chk:msf-variation
1. Với mặt phẳng $z = 0$ với $N = (0, 0, 1)$ và $\varphi = 1$, $\mathbf{x}^t$ là gì, và vì sao $A'(0) = 0$?
2. Trên một mặt trụ bán kính $r$ với pháp tuyến hướng ra ngoài, $H$ bằng bao nhiêu? Dấu nào của $t$ trong một biến phân với $\varphi = 1$ làm diện tích nhỏ đi?
3. Kiểm tra @eq:msf-minimal-equation cho $h = x^2 - y^2$ tại gốc tọa độ và tại $(1, 0)$. Đồ thị có cực tiểu không?
:::
