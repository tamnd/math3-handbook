---
title: Phương trình cấp hai hai biến
source: content/N9-partial-differential-equations/01-examples-classification/03-pcl-two-variables.md
source_hash: "12b4a109"
translator: agent
reviewed_by: ""
---

Mục này nghiên cứu phương trình
$$ a\, u_{xx} + 2b\, u_{xy} + c\, u_{yy} + H(x, y, u, u_x, u_y) = 0 $$ {#eq:pcl-second-order}
trên một tập mở $U \subseteq \mathbb{R}^2$. Các hệ số $a$, $b$, $c$ là các hàm thực liên tục của $(x, y)$ với $(a, b, c) \ne (0, 0, 0)$ tại mỗi điểm. Các nghiệm $u$ thuộc lớp $C^2$, nên $u_{xy} = u_{yx}$ theo @thm:schwarz.

::: definition def:pcl-types (Ba loại)
Tại một điểm của $U$, phương trình @eq:pcl-second-order là

1. một **phương trình hyperbolic** nếu $b^2 - ac > 0$;
2. một **phương trình parabolic** nếu $b^2 - ac = 0$;
3. một **phương trình eliptic** nếu $b^2 - ac < 0$.

Phương trình có một loại trên $U$ nếu nó có loại đó tại mỗi điểm của $U$.
:::

::: lean def:pcl-types
:::

Với $y = t$, phương trình sóng $c^2 u_{xx} - u_{tt} = 0$ có $b^2 - ac = c^2 > 0$: nó là hyperbolic. Phương trình truyền nhiệt $k u_{xx} - u_t = 0$ có $b = c = 0$: nó là parabolic. Phương trình Laplace có $b^2 - ac = -1$: nó là eliptic.

Các tên gọi đến từ các đường cônic. Khi thay $\partial_x$ và $\partial_y$ bằng các số $p$ và $q$, các số hạng cấp $2$ cho [[quadratic-form|dạng toàn phương]]
$$ Q(p, q) = a p^2 + 2b\, pq + c q^2 = \begin{bmatrix} p & q \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} p \\ q \end{bmatrix} . $$ {#eq:pcl-form}
@fig:pcl-conics vẽ các đường cong $Q = 1$ cho ba phương trình mẫu.

::: figure fig:pcl-conics {fig=n9-pcl-conics width=0.95}
Tập mức $Q(p, q) = 1$. (a) $Q = p^2 + q^2$, eliptic: một đường cong đóng. (b) $Q = p^2$, parabolic: hai đường thẳng song song. (c) $Q = p^2 - q^2$, hyperbolic: hai nhánh. Trên các đường nét đứt trong (c), $Q = 0$.
:::

## Tọa độ mới

Một phép đổi biến gần một điểm là một cặp $\xi = \xi(x, y)$, $\eta = \eta(x, y)$ thuộc lớp $C^2$ có [[jacobian-matrix|ma trận Jacobi]] $J = \begin{bmatrix} \xi_x & \xi_y \\ \eta_x & \eta_y \end{bmatrix}$ khả nghịch. Theo @thm:inverse-function, gần điểm đó nó có một ánh xạ ngược thuộc lớp $C^1$, và theo công thức cho đạo hàm của ánh xạ ngược, ánh xạ ngược này thuộc lớp $C^2$. Ta viết $u(x, y) = v(\xi(x, y), \eta(x, y))$. Quy tắc dây chuyền cho $u_x = v_\xi \xi_x + v_\eta \eta_x$, và sau đó
$$ u_{xx} = v_{\xi\xi} \xi_x^2 + 2 v_{\xi\eta} \xi_x \eta_x + v_{\eta\eta} \eta_x^2 + v_\xi \xi_{xx} + v_\eta \eta_{xx} . $$ {#eq:pcl-uxx}
Các đạo hàm $u_{xy}$ và $u_{yy}$ có cùng dạng. Hai số hạng cuối có cấp $1$ theo $v$. Vậy phương trình mới là $A v_{\xi\xi} + 2B v_{\xi\eta} + C v_{\eta\eta} + \dots = 0$, trong đó phần dấu chấm chỉ chứa $\xi$, $\eta$, $v$, $v_\xi$ và $v_\eta$, và
$$ \begin{aligned} A &= a \xi_x^2 + 2b\, \xi_x \xi_y + c \xi_y^2 , \\ B &= a \xi_x \eta_x + b (\xi_x \eta_y + \xi_y \eta_x) + c \xi_y \eta_y , \\ C &= a \eta_x^2 + 2b\, \eta_x \eta_y + c \eta_y^2 . \end{aligned} $$ {#eq:pcl-new-coefficients}
Vậy $A = Q(\nabla \xi)$ và $C = Q(\nabla \eta)$.

::: proposition prop:pcl-invariant (Loại không phụ thuộc vào tọa độ)
Với @eq:pcl-new-coefficients, ta có $B^2 - AC = (\det J)^2 (b^2 - ac)$. Vậy một phép đổi biến bảo toàn loại tại mỗi điểm.
:::

::: proof
Gọi $M$ là ma trận của $Q$ trong @eq:pcl-form. Các hàng của $J$ là $\nabla \xi$ và $\nabla \eta$, nên @eq:pcl-new-coefficients nói rằng ma trận mới là $J M J^{\mathsf T}$. Định thức của nó là $AC - B^2 = (\det J)^2 (ac - b^2)$, và $(\det J)^2 > 0$.
:::

::: lean prop:pcl-invariant
:::

@exr:pcl-invariant yêu cầu một chứng minh thứ hai, không dùng ma trận.

::: example ex:pcl-wave-variables (Phương trình sóng theo các biến $x + ct$ và $x - ct$)
Xét $c^2 u_{xx} - u_{tt} = 0$ trên mặt phẳng, với $c > 0$, và đặt $\xi = x + ct$, $\eta = x - ct$. Các hệ số là $c^2$, $0$ và $-1$, và $\xi_x = \eta_x = 1$, $\xi_t = c$, $\eta_t = -c$. Vậy $A = c^2 - c^2 = 0$, $C = 0$ và $B = c^2 + c^2 = 2c^2$. Các đạo hàm cấp hai của $\xi$ và $\eta$ bằng $0$, và phương trình trở thành $4c^2 v_{\xi\eta} = 0$.

Vậy $(v_\xi)_\eta = 0$, và $v_\xi = \varphi(\xi)$ với một hàm liên tục $\varphi$ nào đó. Gọi $F$ là một nguyên hàm của $\varphi$. Khi đó $(v - F(\xi))_\xi = 0$, nên $v = F(\xi) + G(\eta)$ và
$$ u(x, t) = F(x + ct) + G(x - ct) . $$ {#eq:pcl-two-waves}
Mỗi nghiệm thuộc lớp $C^2$ là tổng của một sóng chạy sang trái và một sóng chạy sang phải. Ngược lại, mọi $F$ và $G$ thuộc lớp $C^2$ đều cho một nghiệm. D'Alembert tìm ra dạng này năm 1747 [@dalembert1747]. @fig:pcl-characteristics vẽ hai họ đường thẳng.
:::

::: figure fig:pcl-characteristics {fig=n9-pcl-characteristics width=0.7}
Các đường đặc trưng của phương trình sóng với $c = 1$. Trong @eq:pcl-two-waves, $F$ không đổi trên mỗi đường nét đứt và $G$ không đổi trên mỗi đường nét liền.
:::

## Các đường cong trên đó $Q = 0$

Phương trình sóng trở nên đơn giản vì $Q(\nabla \xi) = Q(\nabla \eta) = 0$. Ta tìm những hàm như vậy trong trường hợp tổng quát. Cho $a \ne 0$, và cho $\varphi$ thỏa mãn $Q(\nabla \varphi) = 0$ và $\varphi_y \ne 0$. Một đường cong $y = y(x)$ mà trên đó $\varphi$ không đổi thỏa mãn $\varphi_x + \varphi_y y' = 0$. Thế $\varphi_x = -y' \varphi_y$ vào $Q(\nabla \varphi) = 0$ rồi chia cho $\varphi_y^2$:
$$ a\, y'^2 - 2b\, y' + c = 0 , \qquad y' = \frac{b \pm \sqrt{b^2 - ac}}{a} . $$ {#eq:pcl-characteristic-ode}
Các nghiệm của phương trình vi phân thường này được gọi là các đường đặc trưng của @eq:pcl-second-order. Có hai họ trong trường hợp hyperbolic, một họ trong trường hợp parabolic, và không có họ nào trong trường hợp eliptic.

::: pitfall pit:pcl-sign (Dấu của số hạng ở giữa)
Phương trình cho $y'$ có $-2b$. Với $u_{xx} + 2 u_{xy} - 3 u_{yy} = 0$, các hệ số góc là nghiệm của $y'^2 - 2y' - 3 = 0$, nên chúng là $3$ và $-1$, chứ không phải $-3$ và $1$. Để kiểm tra, hàm $\varphi = y - 3x$ có $\nabla \varphi = (-3, 1)$ và $Q(-3, 1) = 9 - 6 - 3 = 0$.
:::

::: lemma lem:pcl-first-integral (Một hàm không đổi trên các đường cong nghiệm) {lean="none: Mathlib has no solution curves of a first-order linear equation in two variables and no first integrals"}
Cho $\lambda$ là một hàm thực thuộc lớp $C^\infty$ gần $(x_0, y_0)$. Khi đó có một hàm $\varphi$ thuộc lớp $C^\infty$ gần $(x_0, y_0)$ với $\varphi_x + \lambda \varphi_y = 0$ và $\varphi_y \ne 0$.
:::

::: proof
Gọi $Y(x; s)$ là nghiệm của $y' = \lambda(x, y)$ với $y(x_0) = s$. Theo @thm:exu-picard-lindelof và @cor:dep-ck, nghiệm này tồn tại và thuộc lớp $C^\infty$ với $(x, s)$ gần $(x_0, y_0)$. Ánh xạ $(x, s) \mapsto (x, Y(x; s))$ có định thức Jacobi tại $(x_0, y_0)$ là $\partial_s Y(x_0; y_0) = 1$. Theo @thm:inverse-function, gần điểm này nó có một ánh xạ ngược $(x, y) \mapsto (x, \varphi(x, y))$, và $\varphi$ thuộc lớp $C^\infty$, theo công thức cho đạo hàm của ánh xạ ngược. Từ $\varphi(x, Y(x; s)) = s$, đạo hàm theo $x$ cho $\varphi_x + \lambda \varphi_y = 0$, và đạo hàm theo $s$ cho $\varphi_y \, \partial_s Y = 1$, nên $\varphi_y \ne 0$.
:::

## Các dạng chính tắc

Một hàm thực là giải tích thực gần một điểm nếu nó là tổng của một chuỗi lũy thừa theo $x - x_0$ và $y - y_0$ hội tụ gần điểm đó. Trong định lý tiếp theo, “số hạng cấp thấp” nghĩa là một hàm của $\xi$, $\eta$, $v$, $v_\xi$ và $v_\eta$.

::: theorem thm:pcl-canonical (Các dạng chính tắc) {lean="none: needs local characteristic coordinates from the inverse function theorem and the change of variables in a second-order operator, which Mathlib does not have"}
Cho $a$, $b$, $c$ thuộc lớp $C^\infty$ gần một điểm $P$ với $(a, b, c) \ne (0, 0, 0)$ tại $P$. Giả sử @eq:pcl-second-order có cùng một loại tại mọi điểm gần $P$. Khi đó có một phép đổi biến thuộc lớp $C^\infty$ gần $P$ sao cho, sau khi chia cho một hàm không có không điểm, phương trình trở thành:

1. $v_{\xi\eta} + \text{số hạng cấp thấp} = 0$ trong trường hợp hyperbolic;
2. $v_{\eta\eta} + \text{số hạng cấp thấp} = 0$ trong trường hợp parabolic;
3. $v_{\xi\xi} + v_{\eta\eta} + \text{số hạng cấp thấp} = 0$ trong trường hợp eliptic, nếu $a$, $b$, $c$ là hằng hoặc giải tích thực gần $P$.
:::

::: proof
Kế hoạch: Bước 1 làm cho $a \ne 0$, và các Bước 2 đến 4 chọn $\xi$ và $\eta$ trong ba trường hợp. Đặt $d = b^2 - ac$ và $P = (x_0, y_0)$.

Bước 1: ta có thể giả sử $a(P) \ne 0$. Nếu $a(P) = 0$ và $c(P) \ne 0$, ta đổi chỗ $x$ và $y$. Nếu $a(P) = c(P) = 0$ thì $b(P) \ne 0$. Theo các biến $x' = x + y$, $y' = y$, hệ số thứ nhất mới là $Q(1, 1) = 2b(P) \ne 0$. Cả hai phép đổi biến đều tuyến tính, nên các hệ số vẫn trơn, hoặc hằng, hoặc giải tích thực, và loại không thay đổi. Ta làm việc gần $P$, nơi $a \ne 0$.

Bước 2: trường hợp hyperbolic. Ở đây $d > 0$, nên $\lambda_\pm = (b \pm \sqrt d)/a$ thuộc lớp $C^\infty$, với $\lambda_+ \ne \lambda_-$ và $a \lambda_\pm^2 - 2b \lambda_\pm + c = 0$. Gọi $\xi$ và $\eta$ là các hàm của @lem:pcl-first-integral ứng với $\lambda_+$ và $\lambda_-$. Khi đó $\xi_x = -\lambda_+ \xi_y$, nên
$$ A = \xi_y^2 (a \lambda_+^2 - 2b \lambda_+ + c) = 0 , $$
và tương tự $C = 0$. Định thức Jacobi là $\xi_x \eta_y - \xi_y \eta_x = (\lambda_- - \lambda_+) \xi_y \eta_y \ne 0$. Theo @prop:pcl-invariant, $B^2 = (\det J)^2 d > 0$, nên ta có thể chia phương trình cho $2B$.

Bước 3: trường hợp parabolic. Ở đây $d = 0$, và $\lambda = b/a$ là nghiệm kép của phương trình cho hệ số góc. Gọi $\xi$ là hàm của @lem:pcl-first-integral ứng với $\lambda$, và đặt $\eta = x$. Khi đó $A = 0$ như ở Bước 2, và $\det J = \xi_x \cdot 0 - \xi_y \cdot 1 \ne 0$. Theo @prop:pcl-invariant, $B^2 - AC = 0$, nên $B = 0$. Cuối cùng, $C = Q(1, 0) = a \ne 0$, và ta chia cho $a$.

Bước 4: trường hợp eliptic. Ở đây $d < 0$. Đặt $\lambda = (b + i\sqrt{-d})/a$, nên lại có $a\lambda^2 - 2b\lambda + c = 0$. Giả sử một hàm phức $\varphi$ thuộc lớp $C^\infty$ gần $P$ thỏa mãn
$$ \varphi_x + \lambda \varphi_y = 0 , \qquad \varphi_y(P) = 1 , $$ {#eq:pcl-complex-first-integral}
và đặt $\xi = \operatorname{Re} \varphi$, $\eta = \operatorname{Im} \varphi$. Phép tính của Bước 2 cho $a \varphi_x^2 + 2b \varphi_x \varphi_y + c \varphi_y^2 = 0$. Thế $\varphi = \xi + i\eta$ vào phương trình này. Theo @eq:pcl-new-coefficients, vế trái là $A - C + 2iB$, nên $A = C$ và $B = 0$. Tại $P$ ta có $\xi_y = 1$ và $\eta_y = 0$, và $\eta_x = -\operatorname{Im} \lambda$. Vậy $\det J = \operatorname{Im} \lambda \ne 0$ tại $P$, và do tính liên tục, nó cũng khác không gần $P$. Theo @prop:pcl-invariant, $A^2 = AC - B^2 > 0$, và ta chia cho $A$.

Còn phải tìm $\varphi$. Nếu $a$, $b$, $c$ là hằng, ta lấy $\varphi = y - \lambda x$. Bây giờ cho chúng là giải tích thực gần $P$. Các chuỗi lũy thừa của chúng cũng hội tụ với $x$ và $y$ phức gần $x_0$ và $y_0$. Vì $a \ne 0$ và $-d > 0$ tại $P$, công thức của $\lambda$ cho một hàm liên tục gần $P$ trong $\mathbb{C}^2$ và chỉnh hình theo từng biến. Cho $|\lambda| \le K$ và $|\lambda_y| \le K$ với $|x - x_0| \le r$, $|y - y_0| \le r$. Chọn $h > 0$ với $h \le r$, $hK \le r/2$ và $hK \le \frac12$. Với $|z - x_0| \le h$ và $|s - y_0| \le r/2$, đặt $Y_0 = s$ và
$$ Y_{k+1}(z; s) = s + \int_{x_0}^z \lambda(\zeta, Y_k(\zeta; s)) \, d\zeta , $$
với tích phân lấy dọc theo đoạn thẳng. Bằng quy nạp, $|Y_k - y_0| \le r$. Mỗi $Y_k$ liên tục, và chỉnh hình theo $z$ và theo $s$ (@prop:cif-integral-holomorphic). Hiệu của hai giá trị của $\lambda$ tại cùng một $\zeta$ không quá $K$ nhân khoảng cách, nên $\sup |Y_{k+1} - Y_k| \le \frac12 \sup |Y_k - Y_{k-1}|$. Vậy $Y_k$ hội tụ đều về một hàm $Y$, chỉnh hình theo $z$ và theo $s$ theo @thm:cif-weierstrass. Giới hạn thỏa mãn $Y_z = \lambda(z, Y)$ và $Y(x_0; s) = s$.

Với $x$ thực, xét ánh xạ $(x, s) \mapsto (x, Y(x; s))$ của $\mathbb{R} \times \mathbb{C} = \mathbb{R}^3$. Ánh xạ này thuộc lớp $C^\infty$: theo công thức Cauchy cho đạo hàm (@thm:cif-derivative-formula), mọi đạo hàm của $Y$ theo $z$ và $s$ đều liên tục, như chứng minh của @lem:pcl-loss chỉ ra. Tại $(x_0, y_0)$ ta có $\partial_s Y = 1$, nên đạo hàm của ánh xạ khả nghịch. Theo @thm:inverse-function, có một ánh xạ ngược trơn $(x, y) \mapsto (x, \varphi(x, y))$ với $(x, y)$ gần $P$ trong $\mathbb{R} \times \mathbb{C}$. Với $x$ cố định, hàm $y \mapsto \varphi(x, y)$ là hàm ngược của một hàm chỉnh hình có đạo hàm khác không, nên nó chỉnh hình (@prop:conf-inverse). Như trong @lem:pcl-first-integral, đạo hàm theo $x$ của $\varphi(x, Y(x; s)) = s$ cho $\varphi_x + \lambda \varphi_y = 0$. Vì $\varphi(x_0, y) = y$, cũng có $\varphi_y(P) = 1$. Cuối cùng, ta thu hẹp $\varphi$ về các $y$ thực.
:::

Nếu $H$ tuyến tính theo $u$, $u_x$ và $u_y$ thì các số hạng cấp thấp cũng tuyến tính, theo @eq:pcl-uxx. Trong trường hợp hyperbolic, các biến $\xi + \eta$ và $\xi - \eta$ cho một dạng thứ hai, $v_{\xi\xi} - v_{\eta\eta} + \text{số hạng cấp thấp} = 0$.

::: remark rem:pcl-smooth-elliptic (Hệ số trơn trong trường hợp eliptic, chỉ phát biểu)
Phần 3 đúng với mọi hệ số thuộc lớp $C^\infty$. Chứng minh ở trên không cho điều này, vì một hàm trơn $\lambda$ không có giá trị tại các điểm phức. Các nghiệm của $A = C$, $B = 0$ được gọi là tọa độ đẳng nhiệt, và Chern chứng minh rằng chúng tồn tại [@chern1955].
:::

## Một phương trình đổi loại

::: example ex:pcl-tricomi (Phương trình Tricomi)
Phương trình Tricomi là $y u_{xx} + u_{yy} = 0$. Ở đây $a = y$, $b = 0$, $c = 1$ và $b^2 - ac = -y$. Vậy nó là hyperbolic khi $y < 0$, parabolic trên đường thẳng $y = 0$ và eliptic khi $y > 0$.

Khi $y < 0$, phương trình @eq:pcl-characteristic-ode là $y\, y'^2 + 1 = 0$, tức là $\frac{dx}{dy} = \pm \sqrt{-y}$. Các nghiệm là
$$ x \pm \tfrac23 (-y)^{3/2} = \text{hằng số} . $$ {#eq:pcl-tricomi-curves}
Tại một điểm $(x_0, 0)$, hai trong các đường cong này gặp nhau với một tiếp tuyến chung thẳng đứng. Với $\xi = x + \frac23 (-y)^{3/2}$, $\eta = x - \frac23 (-y)^{3/2}$ và $s = \sqrt{-y}$, ta có $\xi_y = -s$, $\eta_y = s$, $\xi_{yy} = \frac{1}{2s}$ và $\eta_{yy} = -\frac{1}{2s}$. Vậy $A = C = 0$ và $B = -2s^2$. Phương trình trở thành $-4s^2 v_{\xi\eta} + \frac{1}{2s} (v_\xi - v_\eta) = 0$. Vì $\xi - \eta = \frac43 s^3$, đây là
$$ v_{\xi\eta} = \frac{v_\xi - v_\eta}{6 (\xi - \eta)} . $$
Hệ số không có giới hạn trên đường thẳng $y = 0$, nơi $\xi = \eta$ và loại thay đổi. @fig:pcl-tricomi vẽ các đường cong.
:::

::: figure fig:pcl-tricomi {fig=n9-pcl-tricomi width=0.85}
Phương trình Tricomi. Phía trên đường thẳng $y = 0$, nó không có đường đặc trưng thực nào. Phía dưới, hai họ @eq:pcl-tricomi-curves xuất phát thẳng đứng từ đường thẳng đó.
:::

::: check chk:pcl-two-variables
1. Tìm loại của $u_{xx} + 2x u_{xy} + y u_{yy} = 0$ tại các điểm $(2, 1)$, $(1, 1)$ và $(0, 1)$.
2. Tìm các đường đặc trưng của $u_{xx} - 4 u_{yy} = 0$, và mọi nghiệm thuộc lớp $C^2$ của nó trên mặt phẳng.
3. Vì sao một phép đổi biến không thể đưa phương trình truyền nhiệt về dạng $v_{\xi\xi} + v_{\eta\eta} + \dots = 0$?
:::
