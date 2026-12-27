---
title: "Thác triển sang một phía"
source: content/N15-several-complex-variables/11-bergman-kernel/08-berg-lewy-extension.md
source_hash: "2c4557ba"
translator: agent
reviewed_by: ""
---

Trong @thm:berg-bochner, ta cần toàn bộ biên. Nếu dạng Levi khác 0 thì một mảnh nhỏ của siêu mặt là đủ. Ta lại bắt đầu với $M = \{ \operatorname{Im} w = \lvert z \rvert^2 \}$. Với $w = u + iv$ có $v > 0$, đĩa $\{ (z, w) : \lvert z \rvert^2 < v \}$ có đường tròn biên là tập con của $M$. Trên mỗi đĩa, một hàm chỉnh hình ở phía $v > \lvert z \rvert^2$ được xác định bởi các giá trị của hàm đó trên đường tròn này. Khi $v \to 0$, các đĩa co lại thành điểm $(0, u)$ của $M$ (@fig:berg-discs).

::: figure fig:berg-discs {fig=n15-berg-discs width=0.65}
Siêu mặt $\operatorname{Im} w = \lvert z \rvert^2$ trong mặt phẳng $\operatorname{Im} z = \operatorname{Re} w = 0$. Mỗi đoạn thẳng nằm ngang là một đĩa với $w$ cố định. Hai đầu mút của đoạn thẳng thuộc đường tròn biên, và đường tròn này là tập con của $M$.
:::

::: theorem thm:berg-lewy-extension (Định lý thác triển Lewy) {lean="none: thư viện không có định lý này"}
Cho $M \subset \mathbb{C}^2$ là một siêu mặt thực thuộc lớp $C^\infty$ và $p \in M$. Cho $\rho$ là một hàm xác định địa phương thuộc lớp $C^\infty$ của $M$ có dạng Levi dương trên $H_p \setminus \{0\}$. Khi đó mỗi lân cận $U$ của $p$ chứa một lân cận $U'$ của $p$ có tính chất sau. Với mỗi hàm CR $f$ thuộc lớp $C^\infty$ trên $M \cap U$, tồn tại đúng một hàm $F$ liên tục trên $\{ z \in U' : \rho(z) \le 0 \}$, chỉnh hình trên $\{ z \in U' : \rho(z) < 0 \}$ và bằng $f$ trên $M \cap U'$.
:::

Nếu dạng Levi âm, ta lấy $-\rho$. Vậy **định lý thác triển Lewy** áp dụng được nếu dạng Levi khác 0 tại $p$, và dấu của dạng này cho biết phía nào.

::: proof
*Tọa độ.* Các ánh xạ song chỉnh hình đưa các hàm CR thành các hàm CR. Theo @eq:plsh-second-order, ta có thể giả sử $p = 0$ và $\rho = \operatorname{Re}(z_2 + Q) + L_\rho(0; \cdot) + o(\lvert \cdot \rvert^2)$ với một đa thức chỉnh hình thuần nhất $Q$ bậc 2, sau khi áp dụng một ánh xạ unita và nhân $\rho$ với một số dương. Đặt $z = z_1$ và $w = u + iv = -i(z_2 + Q)$. Theo @thm:hsev-inverse, đây là các tọa độ ở gần $0$. Khi đó $\operatorname{Re}(z_2 + Q) = -v$. Sau một phép vị tự theo $z$, số hạng với $\lvert z \rvert^2$ trong dạng Levi có hệ số 1. Ta giải $\rho = 0$ theo $v$. Vậy ở gần $0$
$$ M = \{ v = g(z, u) \} , \qquad \{ \rho < 0 \} = \{ v > g(z, u) \} , \qquad g = \lvert z \rvert^2 + 2 \operatorname{Re}(b z u) + c u^2 + o(\lvert z \rvert^2 + u^2) $$ {#eq:berg-graph}
với một hàm $g$ thuộc lớp $C^\infty$ và các hằng số $b \in \mathbb{C}$, $c \in \mathbb{R}$.

*Các đĩa.* Lấy $r_0, \delta_0, \kappa_0 > 0$ sao cho hộp $B = \{ \lvert z \rvert < r_0, \ \lvert u \rvert < \delta_0, \ \lvert v \rvert < \kappa_0 \}$ là tập con của $U$ và của miền xác định của các tọa độ này, $g$ được xác định với $\lvert z \rvert < r_0$ và $\lvert u \rvert < \delta_0$, và @eq:berg-graph đúng trong $B$. Tại $0$, đạo hàm cấp hai của $g$ theo hai tọa độ thực của $z$ bằng 2 lần ma trận đơn vị. Vậy tồn tại $r < r_0$ và $\delta_1 < \delta_0$ sao cho với $\lvert z \rvert \le r$ và $\lvert u \rvert \le \delta_1$, đạo hàm cấp hai này không nhỏ hơn ma trận đơn vị. Khi đó $g(z, 0) \ge \frac12 r^2$ với $\lvert z \rvert = r$. Đặt $\delta' = \frac18 r^2$. Vì $g(0, 0) = 0$, ta có thể chọn $r$ và $\delta_1$ nhỏ đến mức $\delta' < \kappa_0$, và $\lvert g(z, u) \rvert < \kappa_0$ với $\lvert z \rvert \le r$ và $\lvert u \rvert \le \delta_1$. Theo tính liên tục, tồn tại $\delta \le \delta_1$ sao cho với $\lvert u \rvert < \delta$
$$ g(z, u) > \delta' \ \text{ nếu } \lvert z \rvert = r , \qquad g(z, u) > - \tfrac12 \delta' \ \text{ nếu } \lvert z \rvert \le r . $$ {#eq:berg-discs}
Đặt $V = \{ w : \lvert u \rvert < \delta, \ \lvert v \rvert < \delta' \}$ và $U' = \{ \lvert z \rvert < r \} \times V$. Với $w \in V$, đặt $D_w = \{ z : \lvert z \rvert < r, \ g(z, u) \le v \}$. Đây là một tập compact lồi, và tập này rỗng với $v \le -\frac12 \delta'$. Theo cách chọn hộp, ta có $U' \subset B \subset U$, và với mỗi $(z, w) \in U'$, điểm $(z, u + i g(z, u))$ thuộc $M \cap B$.

Bây giờ cho trước $f$. Khi đó hàm $f(z, u + i g(z, u))$ được xác định và thuộc lớp $C^\infty$ trên $U'$. Hàm này là một thác triển của $f$ không phụ thuộc vào $v$. Nếu ta bắt đầu với thác triển này và với $g - v$ thay cho $\rho$ thì chứng minh của @lem:berg-flat cho ta $f_2$ trên toàn bộ $U'$. Vậy $U'$ không phụ thuộc vào $f$.

*Một phương trình có tham số.* Đặt $\alpha = \bar\partial f_2$ tại các điểm của $U'$ với $v > g(z, u)$, và $\alpha = 0$ tại mọi điểm khác của $\mathbb{C} \times V$. Như trong chứng minh của @thm:berg-bochner, $\alpha = \alpha_1 \, d\bar z + \alpha_2 \, d\bar w$ thuộc lớp $C^1$ với $\bar\partial\alpha = 0$. Với $w$ cố định, dạng này bằng 0 ở ngoài $D_w$. Đặt
$$ u_0(z, w) = \frac1\pi \int_{\mathbb{C}} \frac{\alpha_1(\zeta, w)}{z - \zeta} \, d\lambda(\zeta) . $$ {#eq:berg-u0}
Theo @prop:hart-transform, $u_0$ thuộc lớp $C^1$ trên $\mathbb{C} \times V$ và $\partial u_0 / \partial\bar z = \alpha_1$. Đạo hàm $\partial u_0 / \partial\bar w$ là biến đổi của $\partial\alpha_1 / \partial\bar w = \partial\alpha_2 / \partial\bar z$, và biến đổi này là $\alpha_2$ theo @eq:hart-pompeiu-compact. Vậy $\bar\partial u_0 = \alpha$.

*Nghiệm này bằng 0 trên $M$.* Hàm $u_0$ chỉnh hình trên tập mở liên thông $\{ \lvert z \rvert > r \} \times V$, và bằng 0 với $v < -\frac12 \delta'$. Vậy hàm này bằng 0 trên toàn bộ tập mở đó theo @thm:hsev-identity. Với mỗi $w \in V$, hàm $u_0(\cdot, w)$ chỉnh hình trên $\mathbb{C} \setminus D_w$. Tập này liên thông, vì $D_w$ compact và lồi. Vậy $u_0 = 0$ trên tập này. Cho $(z, w) \in M \cap U'$, tức là $g(z, u) = v$. Một hàm lồi ngặt không có cực đại địa phương, nên $z$ là giới hạn của các điểm ở ngoài $D_w$. Do đó $u_0(z, w) = 0$.

*Kết thúc.* Đặt $F = f_2 - u_0$ với $v \ge g(z, u)$. Hàm này liên tục, $\bar\partial F = \alpha - \alpha = 0$ với $v > g(z, u)$, và $F = f$ trên $M \cap U'$. Nếu $F$ và $\tilde F$ là hai hàm như vậy thì với mỗi $w$, hiệu của chúng chỉnh hình trên phần trong $\{ g(\cdot, u) < v \}$ của $D_w$ và bằng 0 trên biên. Vậy hiệu này bằng 0 theo nguyên lý cực đại.
:::

Chứng minh này cũng dùng được trong $\mathbb{C}^n$ nếu dạng Levi dương trên một vectơ của $H_p$: ta lấy $z_1$ theo hướng này, và lấy mọi tọa độ khác làm tham số. Nếu dạng Levi có một trị riêng dương và một trị riêng âm tại $p$ thì mỗi hàm CR trơn ở gần $p$ thác triển được sang cả hai phía.

Ta không thể bỏ giả thiết về dạng Levi. Trên $M = \{ \operatorname{Im} w = 0 \}$, mỗi hàm trơn của $\operatorname{Re} w$ là một hàm CR, và hầu hết các hàm này không thác triển được sang phía nào (@exr:berg-flat-piece).

Khi không có điều kiện về dạng Levi, ta vẫn có một phép xấp xỉ. Baouendi và Treves [@baouenditreves1981] xét các hàm liên tục thỏa mãn các phương trình tiếp xúc theo nghĩa phân bố. Mỗi điểm của $M$ có một lân cận mà trên đó tất cả các hàm này đều là giới hạn đều của các đa thức chỉnh hình.

::: check chk:berg-lewy-extension
1. Cho $M$ là mặt cầu đơn vị trong $\mathbb{C}^2$. Mọi hàm CR trơn trên một mảnh nhỏ của $M$ thác triển được sang phía nào của $M$? Hãy nêu một hàm CR ở gần một điểm sao cho hàm này không thác triển được sang phía kia.
2. Chứng minh dùng ở chỗ nào việc các đĩa $D_w$ trở thành rỗng với một số $w \in V$?
:::
