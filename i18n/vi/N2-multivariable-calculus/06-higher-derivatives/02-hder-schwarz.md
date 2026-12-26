---
title: Định lý Schwarz
source: content/N2-multivariable-calculus/06-higher-derivatives/02-hder-schwarz.md
source_hash: "0eeb2d7a"
translator: agent
reviewed_by: ""
---

Vì sao $f_{xy}$ và $f_{yx}$ lại phải bằng nhau? Cả hai đều đo xem hệ số góc theo một hướng thay đổi thế nào khi ta di chuyển theo hướng kia. Một đại lượng duy nhất chứa cả hai. Cố định một điểm $(a, b)$ và các số nhỏ $h, k \ne 0$, và đặt
$$ S(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b) . $$ {#eq:hder-double-difference}
Đây là tổng các giá trị của $f$ tại bốn đỉnh của một hình chữ nhật với các dấu $+$ và $-$ luân phiên, như trong @fig:hder-mixed-partials.

::: figure fig:hder-mixed-partials {fig=n2-mixed-partials width=0.55}
Sai phân kép $S(h, k)$. Các giá trị của $f$ tại các đỉnh $(a + h, b + k)$ và $(a, b)$ mang dấu $+$, các giá trị tại hai đỉnh còn lại mang dấu $-$. Nhóm các đỉnh theo cột cho một sai phân theo $x$ của các sai phân theo $y$, và nhóm chúng theo hàng cho một sai phân theo $y$ của các sai phân theo $x$.
:::

Nhóm bốn số hạng theo cột. Với $g(x) = f(x, b + k) - f(x, b)$ ta được $S(h, k) = g(a + h) - g(a)$, một sai phân theo $x$ của một sai phân theo $y$. Nhóm chúng theo hàng. Với $q(y) = f(a + h, y) - f(a, y)$ ta được $S(h, k) = q(b + k) - q(b)$, một sai phân theo $y$ của một sai phân theo $x$. Khi chia cho $hk$, dạng thứ nhất dần tới $f_{xy}$ và dạng thứ hai dần tới $f_{yx}$, nếu các giới hạn hành xử tốt. Định lý cho biết khi nào điều đó xảy ra.

::: theorem thm:schwarz (Định lý Schwarz) {lean="none: thư viện này chỉ có kết quả cho hàm có đạo hàm khả vi tại điểm đó, là một điều kiện mạnh hơn"}
Cho $U \subseteq \mathbb{R}^2$ mở, $f \colon U \to \mathbb{R}$, và $(a, b) \in U$. Giả sử $f_x$, $f_y$, $f_{xy}$ và $f_{yx}$ tồn tại trên $U$ và $f_{xy}$ và $f_{yx}$ liên tục tại $(a, b)$. Khi đó
$$ f_{xy}(a, b) = f_{yx}(a, b) . $$
:::

::: proof
Chọn $r > 0$ sao cho hình vuông $[a - r, a + r] \times [b - r, b + r]$ nằm trong $U$, và cho $0 < |h|, |k| < r$.

Xét cách nhóm thứ nhất, $S(h, k) = g(a + h) - g(a)$ với $g(x) = f(x, b + k) - f(x, b)$. Hàm $g$ khả vi giữa $a$ và $a + h$ với $g'(x) = f_x(x, b + k) - f_x(x, b)$. Theo định lý giá trị trung bình (@thm:mean-value) tồn tại $\xi$ nằm giữa $a$ và $a + h$ sao cho
$$ S(h, k) = h \, \big( f_x(\xi, b + k) - f_x(\xi, b) \big) . $$
Hàm $y \mapsto f_x(\xi, y)$ có đạo hàm $f_{xy}(\xi, y)$. Lại theo định lý giá trị trung bình, tồn tại $\eta$ nằm giữa $b$ và $b + k$ sao cho
$$ S(h, k) = hk \, f_{xy}(\xi, \eta) . $$
Cách nhóm thứ hai cho, theo cùng cách đó, một điểm $(\xi', \eta')$ của hình chữ nhật với $S(h, k) = hk \, f_{yx}(\xi', \eta')$. Vậy
$$ f_{xy}(\xi, \eta) = f_{yx}(\xi', \eta') . $$
Bây giờ cho $h = k \to 0$. Cả hai điểm dần tới $(a, b)$, vì chúng nằm trong hình chữ nhật có các đỉnh $(a, b)$ và $(a + h, b + k)$. Do tính liên tục của $f_{xy}$ và $f_{yx}$ tại $(a, b)$, vế trái dần tới $f_{xy}(a, b)$ và vế phải dần tới $f_{yx}(a, b)$. Vậy hai giới hạn bằng nhau.
:::

Với $n$ biến, hai trong các tọa độ đóng vai trò của $x$ và $y$ và các tọa độ còn lại được giữ cố định. Vậy định lý cho $\partial_j \partial_i f(\mathbf{a}) = \partial_i \partial_j f(\mathbf{a})$ mỗi khi cả hai đạo hàm riêng hỗn hợp liên tục tại $\mathbf{a}$.

::: proposition prop:hessian-symmetric (Ma trận Hesse đối xứng)
Cho $U \subseteq \mathbb{R}^n$ mở và $f \colon U \to \mathbb{R}$ có các đạo hàm riêng cấp hai liên tục trên $U$. Khi đó $H_f(\mathbf{a})$ là một ma trận đối xứng với mỗi $\mathbf{a} \in U$.
:::

::: proof
Phần tử $(i, j)$ là $\partial_j \partial_i f(\mathbf{a})$ và phần tử $(j, i)$ là $\partial_i \partial_j f(\mathbf{a})$. Áp dụng @thm:schwarz cho hàm của $x_i$ và $x_j$ nhận được từ $f$ khi các tọa độ còn lại được cố định bằng các tọa độ của $\mathbf{a}$.
:::

::: lean prop:hessian-symmetric
:::

Không thể bỏ điều kiện liên tục. Ví dụ sau đây là của Peano.

::: example ex:hder-peano-counterexample (Các đạo hàm riêng hỗn hợp khác nhau)
Cho
$$ f(x, y) = \frac{xy(x^2 - y^2)}{x^2 + y^2} \quad \text{với } (x, y) \ne (0, 0), \qquad f(0, 0) = 0 . $$
Với $(x, y) \ne (0, 0)$ quy tắc đạo hàm thương cho
$$ f_x(x, y) = \frac{y(x^4 + 4x^2 y^2 - y^4)}{(x^2 + y^2)^2} , \qquad f_y(x, y) = \frac{x(x^4 - 4x^2 y^2 - y^4)}{(x^2 + y^2)^2} . $$
Tại gốc tọa độ $f(x, 0) = 0$ và $f(0, y) = 0$, nên $f_x(0, 0) = f_y(0, 0) = 0$. Khi đó các công thức cho $f_x(0, y) = -y$ với mọi $y$ và $f_y(x, 0) = x$ với mọi $x$. Vậy
$$ f_{xy}(0, 0) = \frac{d}{dy} (-y) = -1 , \qquad f_{yx}(0, 0) = \frac{d}{dx} \, x = 1 . $$
Hàm này thuộc lớp $C^1$: vì $|x^4 + 4x^2y^2 - y^4| \le 3(x^2 + y^2)^2$, ta có $|f_x(x, y)| \le 3|y|$, và tương tự $|f_y(x, y)| \le 3|x|$, nên cả hai đạo hàm riêng đều liên tục tại gốc tọa độ. Ngoài gốc tọa độ, một phép tính dài hơn cho
$$ f_{xy}(x, y) = f_{yx}(x, y) = \frac{(x^2 - y^2)(x^4 + 10x^2y^2 + y^4)}{(x^2 + y^2)^3} . $$
Biểu thức này bằng $1$ trên trục $x$ và $-1$ trên trục $y$, nên nó không có giới hạn tại gốc tọa độ. @thm:schwarz không áp dụng được, và kết luận của nó không đúng. @fig:hder-schwarz-counterexample vẽ đồ thị và hai hệ số góc.
:::

::: figure fig:hder-schwarz-counterexample {fig=n2-schwarz-counterexample width=0.95}
Ví dụ của Peano. (a) Đồ thị của $f(x, y) = xy(x^2 - y^2)/(x^2 + y^2)$ trên một hình vuông quanh gốc tọa độ; nó phẳng đến cấp một tại gốc tọa độ. (b) Hai hàm đứng sau các đạo hàm riêng hỗn hợp: $f_x(0, y) = -y$ có hệ số góc $-1$, nên $f_{xy}(0, 0) = -1$, còn $f_y(x, 0) = x$ có hệ số góc $1$, nên $f_{yx}(0, 0) = 1$.
:::

::: check chk:hder-schwarz
1. Tính $S(h, k)$ cho $f(x, y) = xy$ tại $(0, 0)$ và chia cho $hk$.
2. Trong @ex:hder-peano-counterexample, kiểm tra công thức $f_x(0, y) = -y$ từ định nghĩa của đạo hàm riêng, không dùng công thức tổng quát của $f_x$.
:::
