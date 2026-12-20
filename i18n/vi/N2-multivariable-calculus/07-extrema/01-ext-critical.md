---
title: Điểm tới hạn
source: content/N2-multivariable-calculus/07-extrema/01-ext-critical.md
source_hash: "8833178c"
translator: agent
reviewed_by: ""
---

Cho $U \subseteq \mathbb{R}^n$ là tập mở và $f \colon U \to \mathbb{R}$. Các khái niệm của N1 được chuyển sang, với chuẩn thay cho giá trị tuyệt đối (@def:local-maximum, @def:local-minimum). Hàm $f$ có cực đại địa phương tại $\mathbf{a} \in U$ khi có một $\delta > 0$ sao cho $f(\mathbf{x}) \le f(\mathbf{a})$ với mọi $\mathbf{x} \in U$ thỏa mãn $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. Hàm có cực đại địa phương ngặt khi $f(\mathbf{x}) < f(\mathbf{a})$ với các $\mathbf{x} \ne \mathbf{a}$ đó. Cực tiểu địa phương được định nghĩa tương tự với các bất đẳng thức đổi chiều, và một cực trị địa phương là một cực đại địa phương hoặc một cực tiểu địa phương. Một điểm cực đại toàn cục là một điểm $\mathbf{a}$ sao cho $f(\mathbf{x}) \le f(\mathbf{a})$ với mọi $\mathbf{x}$ trong miền xác định.

## Quy tắc Fermat cho nhiều biến

Nếu $f$ có cực đại địa phương tại $\mathbf{a}$, thì hàm một biến $t \mapsto f(\mathbf{a} + t\mathbf{e}_i)$ có cực đại địa phương tại $t = 0$. Khi đó quy tắc Fermat của N1 cho đạo hàm của nó bằng không, và đạo hàm này là một đạo hàm riêng của $f$.

::: theorem thm:fermat-rn (Quy tắc Fermat trong $\mathbb{R}^n$)
Cho $U \subseteq \mathbb{R}^n$ là tập mở, cho $f \colon U \to \mathbb{R}$, và giả sử $f$ có cực trị địa phương tại $\mathbf{a} \in U$.

1. Nếu đạo hàm riêng $\partial_i f(\mathbf{a})$ tồn tại, thì $\partial_i f(\mathbf{a}) = 0$.
2. Nếu $f$ khả vi tại $\mathbf{a}$, thì $\nabla f(\mathbf{a}) = \mathbf{0}$, và đạo hàm theo hướng $D_{\mathbf{u}} f(\mathbf{a})$ bằng không với mọi vectơ đơn vị $\mathbf{u}$.
:::

::: proof
Giả sử $f$ có cực đại địa phương tại $\mathbf{a}$, với số $\delta$. Vì $U$ mở, có một $r > 0$ sao cho $B(\mathbf{a}, r) \subseteq U$, và ta có thể lấy $r \le \delta$. Đặt $g(t) = f(\mathbf{a} + t\mathbf{e}_i)$ với $|t| < r$. Điểm $\mathbf{a} + t\mathbf{e}_i$ cách $\mathbf{a}$ một khoảng $|t|$, nên $g(t) \le g(0)$ với $|t| < r$. Vậy $g$ có cực đại địa phương tại điểm trong 0 của khoảng xác định của nó. Đạo hàm $g'(0)$ là giới hạn của $\big(f(\mathbf{a} + t\mathbf{e}_i) - f(\mathbf{a})\big)/t$, tức là $\partial_i f(\mathbf{a})$ (@def:partial-derivative). Theo quy tắc Fermat (@thm:fermat-extremum), $g'(0) = 0$. Đó là phần 1.

Nếu $f$ khả vi tại $\mathbf{a}$, mọi đạo hàm riêng đều tồn tại tại đó, và chúng là các thành phần của $\nabla f(\mathbf{a})$ (@def:gradient). Theo phần 1, chúng đều bằng không. Khi đó $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = 0$. Tại một cực tiểu địa phương, áp dụng cùng lập luận cho $-f$.
:::

::: lean thm:fermat-rn
:::

Định lý cho một danh sách ngắn các ứng viên cho cực trị địa phương. Ta đặt tên cho các điểm đó, như trong N1.

::: definition def:critical-point (Điểm tới hạn)
Cho $U \subseteq \mathbb{R}^n$ là tập mở, và cho $f \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a} \in U$. Điểm $\mathbf{a}$ là một **điểm tới hạn** của $f$ khi $\nabla f(\mathbf{a}) = \mathbf{0}$. Khi đó giá trị $f(\mathbf{a})$ là một giá trị tới hạn của $f$.
:::

Vậy một điểm tại đó $f$ khả vi và có cực trị địa phương là một điểm tới hạn. Để tìm các điểm tới hạn, bạn giải hệ $n$ phương trình $\partial_1 f = 0, \dots, \partial_n f = 0$ với $n$ ẩn. Hệ này thường không tuyến tính, và không có phương pháp tổng quát. Hãy phân tích thành nhân tử khi có thể, và dùng một phương trình để khử một ẩn khỏi các phương trình còn lại.

::: example ex:ext-four-critical (Bốn điểm tới hạn)
Cho $f(x, y) = x^3 - 3x + y^3 - 3y$ trên $\mathbb{R}^2$. Khi đó
$$ \nabla f(x, y) = (3x^2 - 3, \ 3y^2 - 3) , $$
và gradient này bằng không khi và chỉ khi $x = \pm 1$ và $y = \pm 1$. Vậy $f$ có bốn điểm tới hạn, với các giá trị
$$ f(1, 1) = -4, \qquad f(-1, -1) = 4, \qquad f(1, -1) = f(-1, 1) = 0 . $$
Ở đây $f(x, y) = g(x) + g(y)$ với $g(t) = t^3 - 3t$, và $g$ có cực tiểu địa phương $-2$ tại $t = 1$ và cực đại địa phương $2$ tại $t = -1$. Gần $(1, 1)$ cả hai số hạng đều không nhỏ hơn $-2$, nên $f$ có cực tiểu địa phương $-4$ tại đó. Tương tự, $f$ có cực đại địa phương $4$ tại $(-1, -1)$. Tại $(1, -1)$, hàm $f(x, -1) = g(x) + 2$ có cực tiểu địa phương tại $x = 1$, nhưng $f(1, y) = -2 + g(y)$ có cực đại địa phương tại $y = -1$. Vậy gần $(1, -1)$ có những giá trị lớn hơn và những giá trị nhỏ hơn $f(1, -1)$, và $f$ không có cực trị địa phương tại đó. Điều tương tự đúng tại $(-1, 1)$. @fig:ext-critical-points cho thấy đồ thị và các đường mức.

Không điểm nào trong bốn điểm này là cực trị toàn cục: $f(x, 0) = x^3 - 3x$ dần tới $\infty$ khi $x \to \infty$ và dần tới $-\infty$ khi $x \to -\infty$.
:::

Các đường mức giúp phân biệt các loại điểm tới hạn. Gần một cực tiểu hay cực đại địa phương, chúng là những đường cong đóng nhỏ bao quanh điểm đó. Gần hai điểm còn lại, đường mức đi qua điểm đó tự cắt, và bốn miền giữa các nhánh của nó lần lượt nằm trên và dưới giá trị tới hạn.

::: example ex:ext-box (Chiếc hộp có diện tích bề mặt nhỏ nhất)
Một chiếc hộp hở, không có nắp, có thể tích 32. Đáy của nó có kích thước $x$ nhân $y$, và chiều cao của nó là $z = 32/(xy)$. Diện tích của đáy và bốn mặt bên là
$$ S(x, y) = xy + 2xz + 2yz = xy + \frac{64}{x} + \frac{64}{y} , \qquad x, y > 0 . $$
Các điểm tới hạn là nghiệm của
$$ \frac{\partial S}{\partial x} = y - \frac{64}{x^2} = 0, \qquad \frac{\partial S}{\partial y} = x - \frac{64}{y^2} = 0 . $$
Phương trình thứ nhất cho $y = 64/x^2$. Thế vào phương trình thứ hai: $x = 64 x^4 / 4096 = x^4/64$, nên $x^3 = 64$ và $x = 4$. Khi đó $y = 4$ và $z = 2$, và $S(4, 4) = 16 + 16 + 16 = 48$. Vậy $(4, 4)$ là điểm tới hạn duy nhất. @sec:ext-second-test chứng tỏ đó là một cực tiểu địa phương, và @sec:ext-compact chứng tỏ đó là cực tiểu toàn cục.
:::

::: pitfall pit:ext-critical-not-extremum
Quy tắc Fermat chỉ đi theo một chiều. Một điểm tới hạn không nhất thiết là một cực trị: các điểm $(1, -1)$ và $(-1, 1)$ của @ex:ext-four-critical là điểm tới hạn, và $f$ không có cực trị địa phương tại đó. Ngoài ra, một cực trị không nhất thiết là một điểm tới hạn, trong hai trường hợp. Thứ nhất, $f$ có thể không khả vi tại đó: $\lVert \mathbf{x} \rVert$ đạt cực tiểu tại $\mathbf{0}$, nơi nó không có đạo hàm riêng. Thứ hai, điểm đó có thể nằm trên biên của miền xác định: trên hình tròn đơn vị đóng, $f(x, y) = x$ đạt cực đại tại $(1, 0)$, nhưng tại đó $\nabla f = (1, 0)$. Định lý cần một tập mở $U$, để có thể kiểm tra $f$ ở cả hai phía của $\mathbf{a}$ dọc theo mỗi trục.
:::

::: check chk:ext-critical
1. Tìm các điểm tới hạn của $f(x, y) = x^2 + xy + y^2 - 3y$, và giá trị của $f$ tại đó.
2. Vì sao $f(x, y) = 2x - y + 5$ không có cực trị địa phương trên $\mathbb{R}^2$?
:::
