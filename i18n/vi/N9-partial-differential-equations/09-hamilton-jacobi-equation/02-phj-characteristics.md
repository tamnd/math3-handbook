---
title: "Các đường đặc trưng mang theo độ dốc"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/02-phj-characteristics.md
source_hash: "e5a25307"
translator: agent
reviewed_by: ""
---

Bây giờ ta xét một phương trình cấp một ở dạng tổng quát nhất,
$$ F(\nabla u, u, x) = 0 , $$ {#eq:phj-general}
trong đó $F(p, z, x)$ là một hàm thực lớp $C^2$ trên một tập mở $W \subseteq \mathbb{R}^n \times \mathbb{R} \times \mathbb{R}^n$. Ta luôn hiểu rằng một nghiệm $u$ thỏa mãn $(\nabla u(x), u(x), x) \in W$. Với phương trình eikonal có tốc độ $c$ thuộc lớp $C^2$, ta có thể lấy $F = \frac12 \big( |p|^2 - c(x)^{-2} \big)$.

Với một phương trình tựa tuyến tính, các hệ số cho ta một hướng. Ở đây thoạt nhìn không thấy hướng nào, nên ta lấy đạo hàm phương trình. Cho $u$ thuộc lớp $C^2$. Đạo hàm của @eq:phj-general theo $x_i$ là
$$ \sum_{j=1}^n F_{p_j} u_{x_j x_i} + F_z u_{x_i} + F_{x_i} = 0 . $$ {#eq:phj-differentiated}
Phương trình này tuyến tính theo các đạo hàm cấp hai, và nó là một phương trình vận chuyển cho $u_{x_i}$ với hướng $D_pF$. Vậy ta đi theo hướng này.

::: proposition prop:phj-characteristics (Hệ đặc trưng) {lean="none: needs the symmetry of the second derivatives along a curve with the chain rule for F(Du, u, x), a long computation not done here"}
Cho $u$ là một nghiệm $C^2$ của @eq:phj-general trên một tập mở $N \subseteq \mathbb{R}^n$, và cho $x(s)$ là một nghiệm trong $N$ của $x' = D_pF(\nabla u(x), u(x), x)$. Khi đó $z(s) = u(x(s))$ và $p(s) = \nabla u(x(s))$, cùng với $x(s)$, thỏa mãn
$$ x' = D_pF , \qquad z' = p \cdot D_pF , \qquad p' = -D_xF - pF_z , $$ {#eq:phj-system}
trong đó các đạo hàm của $F$ được lấy tại $(p(s), z(s), x(s))$.
:::

::: proof
Phương trình thứ nhất đúng theo giả thiết. Quy tắc dây chuyền cho $z' = \nabla u \cdot x' = p \cdot D_pF$ và $p_i' = \sum_j u_{x_i x_j} x_j' = \sum_j u_{x_i x_j} F_{p_j}$. Theo tính đối xứng của các đạo hàm cấp hai và @eq:phj-differentiated, biểu thức này bằng $-F_{x_i} - F_z p_i$.
:::

Hệ @eq:phj-system gồm $2n + 1$ phương trình cho $2n + 1$ hàm, và $u$ không xuất hiện trong đó. Vậy ta có thể giải nó trước khi biết $u$. Hàm $F$ là hằng dọc theo mỗi nghiệm, vì
$$ \frac{d}{ds} F(p, z, x) = D_pF \cdot (-D_xF - pF_z) + F_z \, p \cdot D_pF + D_xF \cdot D_pF = 0 . $$ {#eq:phj-constant}

::: definition def:phj-strip (Dải đặc trưng)
Một nghiệm $(x(s), z(s), p(s))$ của @eq:phj-system với $F(p(s), z(s), x(s)) = 0$ là một **dải đặc trưng** của phương trình @eq:phj-general.
:::

::: lean def:phj-strip
:::

Điểm $(x(s), z(s))$ chạy dọc một đường cong trong $\mathbb{R}^{n+1}$, còn $p(s)$ là độ dốc của một mảnh mặt phẳng nhỏ đi qua điểm này. Phương trình $z' = p \cdot x'$ nói rằng đường cong tiếp xúc với các mảnh mặt phẳng đó. Vậy các mảnh ghép lại với nhau thành một dải hẹp của một mặt, như trong @fig:phj-strip.

::: figure fig:phj-strip {fig=n9-phj-strip width=0.8}
Các dải đặc trưng của $u_x u_y = u$ với $u(0, y) = y^2$. Đường cong đậm là đường cong ban đầu $z = y^2$ trên trục $y$ khi $\frac12 \le y \le \frac32$. Từ bốn điểm của nó xuất phát các đường đặc trưng $x = 2\eta(e^s - 1)$, $y = \frac{\eta}{2}(e^s + 1)$, $z = \eta^2 e^{2s}$, với $\eta = 0.6, 0.9, 1.2, 1.5$ và $0 \le s \le 0.45$. Mỗi mảnh mặt phẳng nhỏ có độ dốc $p(s)$. Trục $z$ được vẽ với hệ số $0.4$.
:::

## Dữ kiện trên một mặt

Như ở @sec:pfo-quasilinear, dữ kiện được cho trên một mặt $x = \gamma(y)$, $y \in V \subseteq \mathbb{R}^{n-1}$, bởi $u(\gamma(y)) = g(y)$. Để khởi động hệ, ta còn cần độ dốc $q(y) = \nabla u(\gamma(y))$. Dữ kiện ràng buộc độ dốc này: đạo hàm của $u(\gamma(y)) = g(y)$ theo $y_j$ và phương trình cho
$$ q(y) \cdot \frac{\partial \gamma}{\partial y_j}(y) = \frac{\partial g}{\partial y_j}(y) \quad (1 \le j \le n - 1) , \qquad F(q(y), g(y), \gamma(y)) = 0 . $$ {#eq:phj-admissible}
Hệ $n$ phương trình này cho $n$ thành phần của $q(y)$ có thể vô nghiệm hoặc có nhiều nghiệm. Với $|\nabla u| = 1$ và $u = 0$ trên một đường thẳng, có hai nghiệm, đó là hai pháp tuyến đơn vị: mặt sóng có thể đi về phía nào cũng được. Vậy độ dốc tại một điểm $y_0$ là một phần của dữ kiện.

::: theorem thm:phj-local (Sự tồn tại và tính duy nhất địa phương) {lean="none: Mathlib has no method of characteristics for a fully nonlinear first-order equation"}
Cho $n \ge 2$, cho $F$ thuộc lớp $C^2$ trên $W$, và cho $\gamma \colon V \to \mathbb{R}^n$ và $g \colon V \to \mathbb{R}$ thuộc lớp $C^2$ trên tập mở $V \subseteq \mathbb{R}^{n-1}$. Cho $y_0 \in V$, và cho $p_0 \in \mathbb{R}^n$ thỏa mãn @eq:phj-admissible tại $y_0$ ở vị trí của $q(y_0)$, với $(p_0, g(y_0), \gamma(y_0)) \in W$. Giả sử ma trận cỡ $n \times n$ có các cột
$$ \frac{\partial \gamma}{\partial y_1}(y_0) , \; \dots , \; \frac{\partial \gamma}{\partial y_{n-1}}(y_0) , \; D_pF\big( p_0, g(y_0), \gamma(y_0) \big) $$ {#eq:phj-noncharacteristic}
là khả nghịch. Khi đó có các tập mở $V_0 \subseteq V$ với $y_0 \in V_0$ và $N \subseteq \mathbb{R}^n$ với $\gamma(V_0) \subseteq N$ sao cho có đúng một hàm $C^2$ $u \colon N \to \mathbb{R}$ thỏa mãn @eq:phj-general trong $N$, $u(\gamma(y)) = g(y)$ với $y \in V_0$, và $\nabla u(\gamma(y_0)) = p_0$.
:::

::: proof
Điểm mới so với @thm:pfo-local là Bước 3.

Bước 1: các độ dốc gần $y_0$. Cho $G(q, y) \in \mathbb{R}^n$ có các thành phần $q \cdot \gamma_{y_j}(y) - g_{y_j}(y)$ với $j < n$ và $F(q, g(y), \gamma(y))$. Hàm này thuộc lớp $C^1$, vì $\gamma$ và $g$ thuộc lớp $C^2$, và $G(p_0, y_0) = 0$. Đạo hàm của $G$ theo $q$ tại $(p_0, y_0)$ là ma trận chuyển vị của ma trận @eq:phj-noncharacteristic, nên nó khả nghịch. Theo @thm:implicit-function, có một hàm $C^1$ $q$ trên một hình cầu mở $V_1 \ni y_0$ với $G(q(y), y) = 0$ và $q(y_0) = p_0$. Ta lấy $V_1$ đủ nhỏ để ma trận @eq:phj-noncharacteristic, lập tại $y$ với $q(y)$, khả nghịch với mọi $y \in V_1$.

Bước 2: hàm $u$ và một trường $p$. Với $y \in V_1$, cho $(X, Z, P)(y, s)$ là nghiệm của @eq:phj-system có giá trị $(\gamma(y), g(y), q(y))$ tại $s = 0$. Vế phải của hệ thuộc lớp $C^1$, vì $F$ thuộc lớp $C^2$. Theo @cor:dep-ck, các hàm $X, Z, P$ thuộc lớp $C^1$ theo $(y, s)$ ở gần $V_1 \times \{0\}$. Đạo hàm của $X$ tại $(y_0, 0)$ là ma trận @eq:phj-noncharacteristic. Theo @thm:inverse-function, có một hình cầu mở $V_0 \subseteq V_1$ quanh $y_0$ và một số $\varepsilon > 0$ sao cho $X$ ánh xạ $B = V_0 \times (-\varepsilon, \varepsilon)$ một đối một lên một tập mở $N$. Đạo hàm khả nghịch tại mỗi điểm của $B$, và ánh xạ ngược thuộc lớp $C^1$. Đặt $u = Z \circ X^{-1}$ và $p = P \circ X^{-1}$ trên $N$. Cả hai đều thuộc lớp $C^1$, và $F(P, Z, X) = 0$ trên $B$ theo @eq:phj-constant.

Bước 3: $p = \nabla u$. Hệ chứa phương trình $Z_s = P \cdot X_s$. Ta khẳng định rằng $r_j = Z_{y_j} - P \cdot X_{y_j}$ cũng bằng $0$ trên $B$ với $j < n$. Tại $s = 0$, đây là phần thứ nhất của @eq:phj-admissible. Theo hệ, các đạo hàm $X_s$ và $Z_s$ là những hàm $C^1$ của $(y, s)$. Vậy $X_{y_j}(y, s) = \gamma_{y_j}(y) + \int_0^s (X_s)_{y_j} \, d\sigma$ (@lem:li-differentiate-under), và $X_{y_j}$ có đạo hàm theo $s$ là $(X_s)_{y_j}$. Điều tương tự đúng với $Z$. Do đó $\partial_s r_j = (P \cdot X_s)_{y_j} - P_s \cdot X_{y_j} - P \cdot (X_s)_{y_j} = P_{y_j} \cdot X_s - P_s \cdot X_{y_j}$. Ta thay $X_s = D_pF$ và $P_s = -D_xF - PF_z$ vào, rồi dùng đạo hàm của $F(P, Z, X) = 0$ theo $y_j$:
$$ \partial_s r_j = P_{y_j} \cdot D_pF + D_xF \cdot X_{y_j} + F_z P \cdot X_{y_j} = -F_z Z_{y_j} + F_z P \cdot X_{y_j} = -F_z r_j . $$
Đây là một phương trình vi phân tuyến tính theo $s$ với giá trị ban đầu $0$, nên $r_j = 0$.

Bây giờ lấy đạo hàm $u(X(y, s)) = Z(y, s)$. Với mỗi tham số trong $n$ tham số, ta được $\nabla u(X) \cdot \partial X = \partial Z = P \cdot \partial X$. Các vectơ $\partial X$, gồm $n$ vectơ, là một cơ sở của $\mathbb{R}^n$, nên $\nabla u(X) = P$, tức là $\nabla u = p$ trên $N$.

Bước 4: $u$ là một nghiệm. Vì $p$ thuộc lớp $C^1$ nên $u$ thuộc lớp $C^2$. Tại $x = X(y, s)$ ta có $F(\nabla u, u, x) = F(P, Z, X) = 0$. Ngoài ra $u(\gamma(y)) = Z(y, 0) = g(y)$ và $\nabla u(\gamma(y_0)) = q(y_0) = p_0$.

Bước 5: tính duy nhất. Cho $v$ là một nghiệm $C^2$ khác trên $N$ có các tính chất này. Các độ dốc $\tilde q(y) = \nabla v(\gamma(y))$ của nó thỏa mãn $G(\tilde q(y), y) = 0$, và $\tilde q(y_0) = p_0$. Tập các $y \in V_0$ với $\tilde q(y) = q(y)$ là đóng trong $V_0$ và khác rỗng. Nó cũng mở: gần một điểm $y_1$ của tập, định lý hàm ẩn tại $(q(y_1), y_1)$ nói rằng $G(\cdot, y) = 0$ chỉ có một nghiệm gần $q(y_1)$. Vì hình cầu $V_0$ liên thông nên $\tilde q = q$. Bây giờ cho $x(s)$ giải $x' = D_pF(\nabla v(x), v(x), x)$ với $x(0) = \gamma(y)$. Theo @prop:phj-characteristics, $(x, v(x), \nabla v(x))$ giải @eq:phj-system, với giá trị ban đầu $(\gamma(y), g(y), q(y))$. Theo tính duy nhất (@lem:exu-uniqueness), nó trùng với $(X, Z, P)(y, s)$ chừng nào nó còn tồn tại. Nó tồn tại khi $|s| < \varepsilon$, vì trên mỗi khoảng nhỏ hơn, $x(s)$ nằm trong một tập con compact của $N$, như ở Bước 4 trong chứng minh của @thm:pfo-local. Vậy $v(X(y, s)) = Z(y, s) = u(X(y, s))$ trên $B$, và $v = u$.
:::

::: example ex:phj-product (Một tích của hai đạo hàm)
Xét $u_x u_y = u$ trong mặt phẳng, với $u(0, y) = y^2$. Ở đây $F = p_1p_2 - z$, và hệ là
$$ x' = p_2 , \quad y' = p_1 , \quad z' = 2p_1p_2 , \quad p_1' = p_1 , \quad p_2' = p_2 . $$
Tại điểm $(0, \eta)$, dữ kiện cho $p_2 = 2\eta$, và phương trình cho $p_1p_2 = \eta^2$, nên $p_1 = \frac{\eta}{2}$ khi $\eta \ne 0$. Ma trận @eq:phj-noncharacteristic có các cột $(0, 1)$ và $(p_2, p_1)$ và định thức $-2\eta \ne 0$. Nghiệm của hệ là
$$ x = 2\eta (e^s - 1) , \qquad y = \tfrac{\eta}{2} (e^s + 1) , \qquad z = \eta^2 e^{2s} . $$
Vì $\frac x2 + 2y = 2\eta e^s$ nên ta được $u = z = \frac{1}{16} (x + 4y)^2$. Kiểm tra: $u_x u_y = \frac{x + 4y}{8} \cdot \frac{x + 4y}{2} = u$.
:::

Với một phương trình tựa tuyến tính, $F = a(x, z) \cdot p - c(x, z)$. Khi đó hai phương trình đầu của @eq:phj-system là $x' = a$ và $z' = c$, không chứa $p$, và ta trở lại @def:pfo-characteristic-system. Ở đó dữ kiện $C^1$ là đủ. Ở đây độ dốc là một phần của giá trị ban đầu và phải thuộc lớp $C^1$ theo $y$, nên dữ kiện phải thuộc lớp $C^2$.

::: check chk:phj-characteristics
1. Hãy viết hệ @eq:phj-system cho $u_{x_1} + (u_{x_2})^2 = 0$.
2. Điều kiện @eq:phj-admissible cho phép những độ dốc $q$ nào với $u_x^2 + u_y^2 = 4$ và $u(x, 0) = x$? Với $u(x, 0) = 3x$ thì sao?
:::
