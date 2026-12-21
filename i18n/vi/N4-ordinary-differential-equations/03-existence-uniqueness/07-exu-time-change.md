---
title: Đổi thời gian và tích phân đầu
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/07-exu-time-change.md
source_hash: "8de521ae"
translator: agent
reviewed_by: ""
---

Một quỹ đạo là một đường cong trong $W$, và thời gian là một tham số trên nó. Mục này tách hai thứ đó ra. Nhân trường với một hàm dương làm thay đổi tốc độ nhưng giữ nguyên các quỹ đạo. Một hàm không đổi dọc theo các nghiệm mô tả các quỹ đạo mà hoàn toàn không cần đến thời gian. Kết hợp lại, hai ý tưởng này thường tìm được các quỹ đạo của một hệ phẳng mà không cần giải hệ.

## Đổi tốc độ

::: proposition prop:exu-time-change (Một thừa số dương giữ nguyên các quỹ đạo)
Cho $\mathbf{f} \colon W \to \mathbb{R}^n$ và $g \colon W \to (0, \infty)$ Lipschitz địa phương, và cho $\varphi$ là dòng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. Gọi $\mathbf{y}$ là nghiệm cực đại của
$$ \mathbf{y}' = g(\mathbf{y}) \, \mathbf{f}(\mathbf{y}) , \qquad \mathbf{y}(0) = \boldsymbol{\xi} , $$ {#eq:exu-time-changed}
trên khoảng $J_g$, và đặt $s(t) = \int_0^t g(\mathbf{y}(r)) \, dr$. Khi đó $s$ là một song ánh tăng từ $J_g$ lên $J(\boldsymbol{\xi})$, và $\mathbf{y}(t) = \varphi_{s(t)}(\boldsymbol{\xi})$ với mọi $t \in J_g$. Vậy hai hệ có cùng các quỹ đạo, với cùng chiều chuyển động.
:::

::: proof
Tích $g\mathbf{f}$ Lipschitz địa phương, vì trên một tập compact cả hai thừa số đều bị chặn và Lipschitz, nên nghiệm cực đại $\mathbf{y}$ tồn tại. Hàm $s$ thuộc lớp $C^1$ với $s' = g(\mathbf{y}) > 0$, nên nó tăng ngặt, và nó ánh xạ $J_g$ lên một khoảng mở $I$ chứa $0$. Gọi $\tau \colon I \to J_g$ là nghịch đảo của nó, với $\tau'(\sigma) = 1/g(\mathbf{y}(\tau(\sigma)))$. Theo quy tắc dây chuyền, ánh xạ $\mathbf{z}(\sigma) = \mathbf{y}(\tau(\sigma))$ có
$$ \mathbf{z}'(\sigma) = \mathbf{y}'(\tau(\sigma)) \, \tau'(\sigma) = g(\mathbf{z}) \, \mathbf{f}(\mathbf{z}) \cdot \frac{1}{g(\mathbf{z})} = \mathbf{f}(\mathbf{z}(\sigma)) , $$
và $\mathbf{z}(0) = \boldsymbol{\xi}$. Theo @thm:exu-maximal, $I \subseteq J(\boldsymbol{\xi})$ và $\mathbf{z}(\sigma) = \varphi_\sigma(\boldsymbol{\xi})$. Với $\sigma = s(t)$, đây là $\mathbf{y}(t) = \varphi_{s(t)}(\boldsymbol{\xi})$.

Với bao hàm ngược lại, bắt đầu từ nghiệm $\sigma \mapsto \varphi_\sigma(\boldsymbol{\xi})$ trên $J(\boldsymbol{\xi})$ và đổi thời gian với thừa số $1/g$. Cùng phép tính đó cho một nghiệm của @eq:exu-time-changed đi qua $\boldsymbol{\xi}$ trên một khoảng $I'$. Nó cũng cho một song ánh tăng $\sigma \mapsto t(\sigma)$ từ $J(\boldsymbol{\xi})$ lên $I'$ sao cho nghiệm này tại $t(\sigma)$ là $\varphi_\sigma(\boldsymbol{\xi})$. Theo @thm:exu-maximal, $I' \subseteq J_g$, và nghiệm này là $\mathbf{y}$ ở đó. Khi đó $\frac{d}{d\sigma} s(t(\sigma)) = g(\varphi_\sigma(\boldsymbol{\xi})) \cdot 1/g(\varphi_\sigma(\boldsymbol{\xi})) = 1$, nên $s(t(\sigma)) = \sigma$ và $\sigma \in I$. Vậy $I = J(\boldsymbol{\xi})$.
:::

Thời gian mới $s$ đo nghiệm đã đi được bao xa dọc theo quỹ đạo của hệ cũ. Ở nơi $g$ lớn, hệ mới chạy nhanh, và ở nơi $g$ nhỏ, nó chạy chậm. Các khoảng cực đại thay đổi, nhưng các quỹ đạo thì không.

::: example ex:exu-bounded-speed (Mỗi quỹ đạo thuộc về một dòng toàn cục)
Cho $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ Lipschitz địa phương, và đặt $g = 1/(1 + \lVert \mathbf{f} \rVert)$. Khi đó $g$ dương và Lipschitz địa phương, và $\lVert g\mathbf{f} \rVert < 1$. Theo @prop:exu-linear-growth với $a = 1$ và $b = 0$, mọi nghiệm của $\mathbf{y}' = g(\mathbf{y})\mathbf{f}(\mathbf{y})$ tồn tại với mọi $t \in \mathbb{R}$. Theo mệnh đề, các quỹ đạo là các quỹ đạo của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. Với $x' = x^2$, trường mới là $x^2/(1 + x^2)$. Nghiệm của nó từ $x(0) = 1$ đi dọc theo quỹ đạo $(0, \infty)$ trong mọi thời gian, trong khi nghiệm cũ chạy hết cùng quỹ đạo đó trước $t = 1$.
:::

Vậy một câu hỏi về quỹ đạo, chẳng hạn một quỹ đạo có đóng không hay nó đi về đâu, không phụ thuộc vào tốc độ. Một câu hỏi về thời gian, chẳng hạn thời điểm bùng nổ hay chu kỳ, thì có phụ thuộc. Chương 11 và 12 dùng sự tự do này để đơn giản hóa trường trước khi nghiên cứu các quỹ đạo của nó.

## Tích phân đầu

::: definition def:exu-first-integral (Tích phân đầu)
Một hàm $H \colon W \to \mathbb{R}$ thuộc lớp $C^1$ là một **tích phân đầu** của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ nếu
$$ \nabla H(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x}) = 0 \qquad \text{với mọi } \mathbf{x} \in W . $$ {#eq:exu-first-integral}
:::

::: lean def:exu-first-integral
:::

Với một nghiệm $\mathbf{x}$, quy tắc dây chuyền cho $\frac{d}{dt} H(\mathbf{x}(t)) = \nabla H(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = 0$. Vậy $H$ không đổi dọc theo mỗi nghiệm, và mỗi quỹ đạo nằm trong một tập mức của $H$. Một hàm hằng là một tích phân đầu, và nó không nói lên điều gì. Các tích phân đầu hữu ích là những hàm có tập mức là các đường cong trong mặt phẳng, hoặc các siêu mặt trong $\mathbb{R}^n$. Chương 1 đã gặp ý tưởng này ở @sec:foe-exact: một phương trình vi phân toàn phần có một hàm thế với các tập mức là các nghiệm. Trong cơ học, tích phân đầu thường là năng lượng.

Định nghĩa không thay đổi khi đổi thời gian: nếu $H$ là một tích phân đầu của $\mathbf{f}$ thì nó là một tích phân đầu của $g\mathbf{f}$ với mỗi hàm $g$. Vậy ta có thể tìm một tích phân đầu sau một phép đổi thời gian làm đơn giản trường.

::: example ex:exu-pendulum-energy (Năng lượng của con lắc)
Với con lắc @eq:exu-pendulum, đặt $H(x_1, x_2) = \tfrac12 x_2^2 - \cos x_1$, tức động năng cộng thế năng. Khi đó $\nabla H \cdot \mathbf{f} = (\sin x_1) x_2 + x_2(-\sin x_1) = 0$. Tập mức $H = c$ là tập các điểm với $x_2 = \pm\sqrt{2(c + \cos x_1)}$. @fig:exu-orbits cho thấy ba loại tập mức. Với $-1 < c < 1$, tập mức gồm các đường cong đóng quanh các điểm cân bằng $(2k\pi, 0)$: con lắc đung đưa qua lại. Với $c > 1$, nó gồm hai đường cong ở trên và ở dưới trục, dọc theo đó $x_1$ tăng hoặc giảm mãi mãi: con lắc quay vòng qua đỉnh. Mức $c = 1$ chứa các điểm cân bằng $(\pm\pi, 0)$ ở đỉnh và các đường cong $x_2 = \pm 2\cos(x_1/2)$ nối chúng.
:::

::: figure fig:exu-orbits {fig=n4-exu-orbits width=0.9}
Các quỹ đạo của con lắc $x_1' = x_2$, $x_2' = -\sin x_1$ là các tập mức của $H = \tfrac12 x_2^2 - \cos x_1$. Các quỹ đạo đóng ứng với các mức $c = -0.8, -0.4, 0.2, 0.7$ bao quanh các điểm cân bằng $(0, 0)$ và $(\pm 2\pi, 0)$ (chấm). Mức $c = 1$ (màu nhấn) nối các điểm cân bằng $(\pm\pi, 0)$ (vòng tròn rỗng). Các mức $c = 1.6$ và $c = 3$ là các chuyển động quay ở trên và ở dưới. Các mũi tên chỉ chiều thời gian: sang phải ở nửa mặt phẳng trên.
:::

Một đường cong đóng trong một tập mức chưa cho ngay một nghiệm tuần hoàn. Quỹ đạo nằm trong đường cong, nhưng nó có thể dừng lại trước khi đi hết một vòng. Khi đường cong không chứa điểm cân bằng nào, Chương 11 chứng minh rằng quỹ đạo là toàn bộ đường cong. Khi đó nghiệm quay về điểm xuất phát của nó, và @exr:exu-periodic chỉ ra rằng một nghiệm quay về là tuần hoàn.

::: example ex:exu-lotka-volterra-time-change (Một phép đổi thời gian tìm ra một tích phân đầu)
Hệ $x' = x(1 - y)$, $y' = y(x - 1)$ trên góc phần tư mở $W = \{ x > 0, \, y > 0 \}$ là một mô hình con mồi $x$ và vật săn mồi $y$, mà Chương 11 nghiên cứu. Chia trường cho $xy > 0$, tức một phép đổi thời gian với $g = 1/(xy)$:
$$ x' = \frac{1}{y} - 1 , \qquad y' = 1 - \frac{1}{x} . $$
Trường mới là $(-\partial H/\partial y, \, \partial H/\partial x)$ với
$$ H(x, y) = x - \log x + y - \log y , $$
nên $\nabla H \cdot (g\mathbf{f}) = -H_x H_y + H_y H_x = 0$. Theo nhận xét ở trên, $H$ cũng là một tích phân đầu của hệ ban đầu. Hàm $u - \log u$ đạt giá trị nhỏ nhất $1$ tại $u = 1$ và dần tới $\infty$ khi $u \to 0$ và khi $u \to \infty$. Vậy các tập mức $H = c$ với $c > 2$ là các đường cong đóng quanh điểm cân bằng $(1, 1)$. @fig:exu-time-change cho thấy một quỹ đạo với cả hai tốc độ.
:::

::: figure fig:exu-time-change {fig=n4-exu-time-change panels=2 cols=2 width=1.0}
Quỹ đạo của $(3, 1)$ cho hệ con mồi và vật săn mồi. (a) Nghiệm của $x' = x(1 - y)$, $y' = y(x - 1)$, với một chấm sau mỗi $0.25$ đơn vị thời gian: nó chạy nhanh ở phía trên bên phải và chậm gần các trục. (b) Nghiệm của hệ đã đổi thời gian $x' = 1/y - 1$, $y' = 1 - 1/x$, với một chấm sau mỗi $0.25$ đơn vị thời gian của nó: nó chạy chậm ở phía trên bên phải và nhanh gần các trục. Quỹ đạo là cùng một đường cong đóng, một tập mức của $H$, nhưng các chấm cách nhau theo một cách khác.
:::

Một tích phân đầu với các tập mức compact cho ngay sự tồn tại toàn cục. Nếu mỗi tập mức của $H$ trong $W$ là compact thì quỹ đạo của mỗi điểm nằm trong một tập compact, tập mức đi qua điểm đó. Theo @thm:exu-blowup, áp dụng cho các tập compact $[t_0, T] \times \{ H = c \}$, mọi nghiệm tồn tại với mọi thời gian. Năng lượng $H = \tfrac12 y^2 + \tfrac12 x^2 + \tfrac14 x^4$ của lò xo $x'' = -x - x^3$ là một ví dụ (@exr:exu-hard-spring). Lập luận tương tự vẫn đúng khi $H$ giảm dọc theo các nghiệm thay vì không đổi, và Chương 10 xây dựng lý thuyết ổn định dựa trên điều đó.

::: check chk:exu-time-change
1. Chứng minh rằng $H = x^2 + y^2$ là một tích phân đầu của $x' = -y(1 + x^2)$, $y' = x(1 + x^2)$, và mô tả các quỹ đạo.
2. Các hệ $x' = 1$ và $x' = e^{x}$ trên $\mathbb{R}$ có cùng các quỹ đạo. Hệ nào có mọi nghiệm xác định với mọi thời gian?
3. Chứng minh rằng tập mức $H = 2$ của hàm $H$ trong @ex:exu-lotka-volterra-time-change chỉ gồm một điểm $(1, 1)$.
:::
