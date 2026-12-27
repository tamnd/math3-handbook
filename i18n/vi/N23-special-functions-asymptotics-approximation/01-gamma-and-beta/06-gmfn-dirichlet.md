---
title: "Các tích phân trên một đơn hình"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/06-gmfn-dirichlet.md
source_hash: "2154f297"
translator: agent
reviewed_by: ""
---

## Tích phân Dirichlet

Hàm beta là một tích phân trên khoảng $0 < x < 1$ của tích giữa một lũy thừa của $x$ và một lũy thừa của $1 - x$. Bây giờ ta thay khoảng này bằng đơn hình
$$ S_d = \{ x \in \mathbb{R}^d : x_1 > 0, \dots, x_d > 0 , \; x_1 + \dots + x_d < 1 \} . $$ {#eq:gmfn-simplex}
@fig:gmfn-simplex cho thấy $S_3$. Thiết diện tại độ cao $x_3 = y$ là một tam giác đồng dạng với $S_2$, với tỉ số $1 - y$. Chứng minh dùng sự kiện này.

::: figure fig:gmfn-simplex {fig=n23-gmfn-simplex width=0.6}
Đơn hình $S_3$ với các đỉnh $0$, $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$, và thiết diện tại độ cao $x_3 = y$ với $y = 0.4$ (tô đặc). Thiết diện này là tập $(1 - y) S_2$. Các cạnh của thiết diện trên các mặt phẳng tọa độ có độ dài $1 - y = 0.6$.
:::

::: theorem thm:gmfn-dirichlet (Tích phân Dirichlet) {lean="none: Mathlib không có tích phân thuộc loại này trên một đơn hình"}
Cho $d \ge 1$, và cho $a_0, a_1, \dots, a_d$ là các số phức với $\operatorname{Re} a_i > 0$. Khi đó
$$ \int_{S_d} x_1^{a_1 - 1} \cdots x_d^{a_d - 1} \, (1 - x_1 - \dots - x_d)^{a_0 - 1} \, dx = \frac{\Gamma(a_0) \, \Gamma(a_1) \cdots \Gamma(a_d)}{\Gamma(a_0 + a_1 + \dots + a_d)} , $$ {#eq:gmfn-dirichlet}
và tích phân hội tụ tuyệt đối.
:::

Đây là **tích phân Dirichlet trên đơn hình**. Vế phải không thay đổi khi ta hoán vị $a_0, \dots, a_d$. Số $x_0 = 1 - x_1 - \dots - x_d$ có cùng vai trò như các tọa độ khác.

::: proof
Ta dùng quy nạp theo $d$. Với $d = 1$ công thức là $B(a_1, a_0) = \Gamma(a_1) \Gamma(a_0) / \Gamma(a_1 + a_0)$, và đây là @prop:gz-beta-gamma.

Cho $d \ge 2$, và giả sử định lý đúng với $d - 1$. Trước hết giả sử tất cả các $a_i$ đều thực. Hàm dưới dấu tích phân dương, nên định lý Tonelli (@thm:fub-tonelli) cho phép ta lấy tích phân trước theo $x_1, \dots, x_{d-1}$ rồi theo $x_d = y$. Với $0 < y < 1$, điểm $(x_1, \dots, x_{d-1}, y)$ thuộc $S_d$ khi và chỉ khi $(x_1, \dots, x_{d-1}) = (1 - y) u$ với $u \in S_{d-1}$. Ta đổi biến theo hệ thức này (@prop:lint-translation). Khi đó $1 - x_1 - \dots - x_{d-1} - y = (1 - y)(1 - u_1 - \dots - u_{d-1})$, và $dx_1 \cdots dx_{d-1} = (1 - y)^{d-1} du$. Các lũy thừa của $1 - y$ có các số mũ $a_1 - 1, \dots, a_{d-1} - 1$, $a_0 - 1$ và $d - 1$, và tổng của các số mũ này là $s - 1$ với $s = a_0 + a_1 + \dots + a_{d-1}$. Vậy tích phân bằng
$$ \int_0^1 y^{a_d - 1} (1 - y)^{s - 1} \, dy \; \int_{S_{d-1}} u_1^{a_1 - 1} \cdots u_{d-1}^{a_{d-1} - 1} \, (1 - u_1 - \dots - u_{d-1})^{a_0 - 1} \, du . $$
Tích phân thứ nhất là $B(a_d, s) = \Gamma(a_d) \Gamma(s) / \Gamma(s + a_d)$. Tích phân thứ hai là $\Gamma(a_0) \cdots \Gamma(a_{d-1}) / \Gamma(s)$ theo giả thiết quy nạp. Thừa số $\Gamma(s)$ triệt tiêu, và ta được công thức với $d$. Nói riêng, tích phân hữu hạn.

Bây giờ giả sử các $a_i$ là số phức. Môđun của hàm dưới dấu tích phân chính là hàm đó với $\operatorname{Re} a_i$ thay cho $a_i$, và theo trường hợp thứ nhất tích phân của môđun này hữu hạn. Vậy định lý Fubini (@thm:fub-fubini) thay cho định lý Tonelli, và cùng phép tính ấy vẫn đúng.
:::

::: example ex:gmfn-triangle-moments (Các mômen của một tam giác)
Lấy $d = 2$ và $a_0 = 1$. Với các số nguyên $j, k \ge 0$, @eq:gmfn-dirichlet cho
$$ \int_{S_2} x^j y^k \, dx \, dy = \frac{j! \, k!}{(j + k + 2)!} . $$
Với $j = k = 0$, đây là diện tích $\frac12$. Với $j = 1$ và $k = 0$, giá trị là $\frac16$, nên giá trị trung bình của $x$ trên tam giác là $\frac13$. Với $j = k = 1$, giá trị là $\frac{1}{24}$. Một phép tính trực tiếp cho cùng kết quả: $\int_0^1 x \, \frac{(1 - x)^2}{2} \, dx = \frac12 B(2, 3) = \frac{1}{24}$.
:::

## Thể tích

Tích phân này cũng cho các thể tích. Với $p > 0$ đặt
$$ B_p^d = \{ x \in \mathbb{R}^d : |x_1|^p + \dots + |x_d|^p \le 1 \} . $$ {#eq:gmfn-p-ball}
@fig:gmfn-p-balls cho thấy bốn tập như vậy trong mặt phẳng. Với $p \ge 1$ tập này lồi. Với $p < 1$ và $d \ge 2$ tập này không lồi.

::: figure fig:gmfn-p-balls {fig=n23-gmfn-p-balls width=0.48}
Các đường cong $|x|^p + |y|^p = 1$ với $p = \frac12$, $1$, $2$ và $4$, từ trong ra ngoài. Diện tích của các miền bên trong là $\frac23$, $2$, $\pi$ và $3.7081$. Khi $p \to \infty$ các tập này lấp đầy hình vuông $|x| \le 1$, $|y| \le 1$ có diện tích $4$.
:::

::: corollary cor:gmfn-p-balls (Thể tích) {lean="none: Mathlib chỉ có trường hợp p ít nhất bằng 1"}
Với $p > 0$ và mỗi số nguyên $d \ge 1$, thể tích của $B_p^d$ là
$$ \frac{\big( 2 \, \Gamma(1 + \frac1p) \big)^d}{\Gamma(1 + \frac dp)} . $$ {#eq:gmfn-p-volume}
:::

::: proof
Các mặt phẳng tọa độ có thể tích 0. Tập tất cả các $x$ với $\sum |x_i|^p = 1$ cũng có thể tích 0: với $x_1, \dots, x_{d-1}$ cố định, có nhiều nhất hai giá trị của $x_d$, nên định lý Tonelli cho tích phân bằng 0. Do tính đối xứng, thể tích cần tìm là $2^d$ nhân với thể tích của tập tất cả các $x$ với $x_i > 0$ và $\sum x_i^p < 1$.

Ta viết thể tích sau thành một tích phân lặp theo $x_1, \dots, x_d \in (0, \infty)$ của một hàm chỉ nhận các giá trị 0 và 1. Lần lượt theo từng biến, ta đổi biến $x_i = u_i^{1/p}$ với $dx_i = \frac1p u_i^{1/p - 1} \, du_i$ (@thm:cvar-change-of-variables cho một biến). Định lý Tonelli cho phép lấy tích phân theo mọi thứ tự, vì mọi đại lượng đều dương. Kết quả là
$$ \frac{1}{p^d} \int_{S_d} u_1^{\frac1p - 1} \cdots u_d^{\frac1p - 1} \, du = \frac{1}{p^d} \cdot \frac{\Gamma(\frac1p)^d \, \Gamma(1)}{\Gamma(1 + \frac dp)} , $$
theo @thm:gmfn-dirichlet với $a_0 = 1$ và $a_1 = \dots = a_d = \frac1p$. Ta nhân với $2^d$ và dùng $\frac1p \Gamma(\frac1p) = \Gamma(1 + \frac1p)$.
:::

Với $p = 2$ ta có $2 \Gamma(\frac32) = \sqrt\pi$, và thể tích là $\pi^{d/2} / \Gamma(1 + \frac d2)$. Kết quả này phù hợp với @thm:volume-ball: với $d = 2k$, thể tích là $\pi^k / k!$. Với $d = 2k + 1$, đó là công thức thứ hai trong định lý ấy, vì $\Gamma(k + \frac32) = \frac{1 \cdot 3 \cdots (2k + 1)}{2^{k+1}} \sqrt\pi$. Với $p = 1$ thể tích là $2^d / d!$. Với $d$ cố định và $p \to \infty$, thể tích tiến tới $2^d$, là thể tích của hình lập phương.

::: example ex:gmfn-cubic-ball (Hình cầu ứng với lũy thừa bậc ba)
Tập $|x|^3 + |y|^3 + |z|^3 \le 1$ có $d = p = 3$. Thể tích của nó là
$$ \frac{\big( 2 \, \Gamma(\frac43) \big)^3}{\Gamma(2)} = 8 \cdot 0.8929795116^3 = 5.6965835415 . $$
Số này nằm giữa thể tích của hình cầu ($\frac{4\pi}{3} = 4.1888$) và thể tích của hình lập phương ($8$).
:::

::: check chk:gmfn-dirichlet
1. Từ @thm:gmfn-dirichlet ta được công thức nào cho thể tích của $S_d$?
2. Tính $\int_{S_3} x_1 x_2 x_3 \, dx$.
3. Tính diện tích của tập $\sqrt{|x|} + \sqrt{|y|} \le 1$ từ @cor:gmfn-p-balls và kiểm tra lại bằng một tích phân một biến.
:::
