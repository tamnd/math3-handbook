---
title: "Độ nhạy và giá"
source: content/C4-optimization/04-lagrange-duality/05-ldual-sensitivity.md
source_hash: "5c8dfd31"
translator: agent
reviewed_by: ""
---

Trong N2, một nhân tử là tốc độ thay đổi của giá trị cực trị theo mức của ràng buộc (@prop:lag-multiplier-rate). Đó là một phát biểu địa phương, với một đường cong nghiệm trơn. Đối ngẫu cho một dạng toàn cục, hoàn toàn không cần đạo hàm. Trong N2, nhân tử thỏa mãn $\nabla f = \lambda \nabla g$, và tốc độ là $+\lambda$. Ở đây hàm Lagrange là $f + \lambda g$, nên dấu của nhân tử đổi, và tốc độ là $-\lambda^*$ trong @thm:ldual-sensitivity.

::: definition def:ldual-value-function (Hàm giá trị tối ưu)
**Hàm giá trị tối ưu** của bài toán là
$$ p^*(u, v) = \inf \{ f(x) : x \in D , \ g_i(x) \le u_i \text{ với mọi } i , \ h_j(x) = v_j \text{ với mọi } j \} , \qquad u \in \mathbb{R}^m , \ v \in \mathbb{R}^p , $$
với $p^*(u, v) = +\infty$ khi không có $x$ nào thỏa mãn các ràng buộc. Số $p^*(0, 0)$ là giá trị $p^*$ của bài toán.
:::

::: lean def:ldual-value-function
:::

Một $u_i$ dương nới lỏng ràng buộc $g_i \le 0$, và một $u_i$ âm siết chặt nó. Hàm $p^*$ giảm theo mỗi $u_i$, vì $u$ lớn hơn cho phép nhiều điểm hơn.

::: proposition prop:ldual-value-convex (Hàm giá trị tối ưu là hàm lồi)
Nếu $f$ và các $g_i$ lồi và các $h_j$ là afin, thì $p^*$ là một hàm lồi nhận giá trị trong $\mathbb{R} \cup \{ \pm\infty \}$: tập trên đồ thị của nó lồi.
:::

::: proof
Cho $p^*(u, v) < s$ và $p^*(u', v') < s'$, và cho $0 \le \theta \le 1$. Chọn $x$ với $f(x) < s$ thỏa mãn các ràng buộc ứng với $(u, v)$, và $x'$ với $f(x') < s'$ ứng với $(u', v')$. Điểm $x_\theta = (1 - \theta) x + \theta x'$ thỏa mãn $g_i(x_\theta) \le (1 - \theta) u_i + \theta u'_i$ do tính lồi và $h_j(x_\theta) = (1 - \theta) v_j + \theta v'_j$ vì $h_j$ là afin. Ngoài ra $f(x_\theta) < (1 - \theta) s + \theta s'$. Bây giờ cho $(w, s)$ và $(w', s')$ thuộc tập trên đồ thị, và cho $\varepsilon > 0$. Khi đó $p^*(w) < s + \varepsilon$ và $p^*(w') < s' + \varepsilon$, nên lập luận trên cho $p^*(w_\theta) < (1 - \theta) s + \theta s' + \varepsilon$ với $w_\theta = (1 - \theta) w + \theta w'$. Điều này đúng với mọi $\varepsilon > 0$, nên $p^*(w_\theta) \le (1 - \theta) s + \theta s'$.
:::

::: lean prop:ldual-value-convex
:::

::: theorem thm:ldual-sensitivity (Độ nhạy)
Cho $p^* = p^*(0, 0)$ hữu hạn, và cho $(\lambda^*, \nu^*)$ là một cặp tối ưu đối ngẫu với $q(\lambda^*, \nu^*) = p^*$. Khi đó với mọi $u$ và $v$,
$$ p^*(u, v) \ge p^* - \langle \lambda^*, u \rangle - \langle \nu^*, v \rangle . $$ {#eq:ldual-sensitivity}
Nếu thêm nữa $p^*$ khả vi tại $(0, 0)$, thì
$$ \lambda^*_i = -\frac{\partial p^*}{\partial u_i}(0, 0) , \qquad \nu^*_j = -\frac{\partial p^*}{\partial v_j}(0, 0) . $$
:::

::: proof
Cho $x$ thỏa mãn các ràng buộc ứng với $(u, v)$. Khi đó
$$ p^* = q(\lambda^*, \nu^*) \le f(x) + \sum_i \lambda^*_i g_i(x) + \sum_j \nu^*_j h_j(x) \le f(x) + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle , $$
dùng $\lambda^* \ge 0$ và $g_i(x) \le u_i$. Lấy infimum trên các $x$ như vậy. Phát biểu về đạo hàm là @exr:ldual-sensitivity-proof.
:::

::: lean thm:ldual-sensitivity
:::

Định lý không cần tính lồi, chỉ cần một khe bằng không cùng một cặp tối ưu đối ngẫu. Dưới các giả thiết của @thm:ldual-strong-duality thì cặp đó tồn tại. Bất đẳng thức @eq:ldual-sensitivity nói rằng $-(\lambda^*, \nu^*)$ là một dưới gradient tại $(0, 0)$ của $p^*$, một hàm lồi khi bài toán lồi, theo nghĩa của @def:cvxf-subgradient. Nó cho hai phát biểu toàn cục về một ràng buộc.

- Khi ràng buộc bị siết chặt, $u_i < 0$, giá trị tăng ít nhất $\lambda^*_i \lvert u_i \rvert$. Một nhân tử lớn đánh dấu một ràng buộc tốn kém khi siết chặt.
- Khi ràng buộc được nới lỏng, $u_i > 0$, giá trị giảm nhiều nhất $\lambda^*_i u_i$. Một nhân tử nhỏ đánh dấu một ràng buộc mà việc nới lỏng đem lại ít lợi ích.

Cận chỉ đi theo một chiều. Mức tăng có thể lớn hơn $\lambda^*_i \lvert u_i \rvert$, và mức giảm có thể nhỏ hơn $\lambda^*_i u_i$, vì @eq:ldual-sensitivity là một cận dưới. @fig:ldual-sensitivity vẽ $p^*(u)$ cho ví dụ xuyên suốt.

::: figure fig:ldual-sensitivity {fig=c4-ldual-sensitivity width=0.75}
Giá trị tối ưu của "cực tiểu hóa $x^2 + 1$ với ràng buộc $(x - 2)(x - 4) \le u$". Nó bằng $(3 - \sqrt{1 + u})^2 + 1$ với $-1 \le u \le 8$ và bằng $1$ với $u \ge 8$, một hàm lồi. Tiếp tuyến nét đứt $t = 5 - 2u$ tại $u = 0$ có hệ số góc $-\lambda^* = -2$ và nằm dưới đồ thị. Đồ thị này là bờ dưới của tập $\mathcal{G}$ trong @fig:kkt-slater-separation.
:::

## Giá

Bài toán khẩu phần của Chương 1 cực tiểu hóa chi phí $3x + 2y$ của hai loại thức ăn với các nhu cầu @eq:cvxs-diet,
$$ 2x + y \ge 4 , \qquad x + y \ge 3 , \qquad x + 3y \ge 6 , \qquad x, y \ge 0 . $$
Khẩu phần rẻ nhất là $(1, 2)$, với chi phí $7$, và các nhân tử $(1, 1, 0)$ của ba nhu cầu đã chứng minh điều đó. Theo @eq:ldual-lp-dual, viết cho các bất đẳng thức, bài toán đối ngẫu là
$$ \text{cực đại hóa } 4 y_1 + 3 y_2 + 6 y_3 \quad \text{với ràng buộc} \quad 2 y_1 + y_2 + y_3 \le 3 , \quad y_1 + y_2 + 3 y_3 \le 2 , \quad y \ge 0 , $$
và $y^* = (1, 1, 0)$ có giá trị $7$. Bài toán đối ngẫu có một cách đọc riêng. Một người bán chào bán ba chất dinh dưỡng dưới dạng viên với giá $y_1, y_2, y_3$ mỗi đơn vị. Hai ràng buộc nói rằng số viên thay cho một kilôgam mỗi loại thức ăn có giá không cao hơn thức ăn đó, nên trang trại không có lý do gì để tiếp tục mua thức ăn. Người bán cực đại hóa thu nhập $4 y_1 + 3 y_2 + 6 y_3$ từ nhu cầu của một ngày. Đối ngẫu mạnh nói rằng thu nhập tốt nhất của người bán bằng chi phí nhỏ nhất của trang trại.

Theo @thm:ldual-sensitivity, các giá là các tốc độ. Nếu nhu cầu $N_1$ tăng từ $4$ lên $4 + \varepsilon$, khẩu phần rẻ nhất chuyển tới $(1 + \varepsilon, 2 - \varepsilon)$ và chi phí thành $7 + \varepsilon$, ứng với giá $y^*_1 = 1$. Nhu cầu $N_3$ có giá $0$: khẩu phần rẻ nhất cho $x + 3y = 7$, nhiều $N_3$ hơn $6$ đơn vị cần thiết, và một thay đổi nhỏ của nhu cầu này không tốn gì. Đây là điều kiện bù, đọc theo kinh tế học. Một chất dinh dưỡng dư thừa thì miễn phí. @exr:ldual-diet-range theo dõi giá của $N_1$ khi $\varepsilon$ tăng.

Bài toán danh mục đầu tư của @prop:kkt-markowitz có ràng buộc lợi suất $h_1(w) = \mu^{\mathsf T} w - r = 0$, và phép nhiễu $h_1(w) = v_1$ đòi hỏi lợi suất $r + v_1$. Vậy theo @thm:ldual-sensitivity, nhân tử của nó là $\nu^*_1 = -\frac{d}{dr} \sigma^2(r) = -2(Ar - B)/D$, với các hằng số $A, B, C, D$ của mệnh đề đó, không phải ma trận $A$ và miền xác định $D$ của chương này. Chứng minh ở đó tìm được $\nu_1 = -2\alpha$, cùng một số. Trên biên hiệu quả của @fig:kkt-markowitz, $r > B/A$ và $\nu^*_1 < 0$: mỗi đơn vị lợi suất thêm tốn phương sai $2(Ar - B)/D$.

::: check chk:ldual-sensitivity
Với "cực tiểu hóa $x^2$ với ràng buộc $1 - x \le u$", tính $p^*(u)$ và nhân tử tại $u = 0$, và kiểm tra @eq:ldual-sensitivity tại $u = -1$ và tại $u = 2$.
:::
