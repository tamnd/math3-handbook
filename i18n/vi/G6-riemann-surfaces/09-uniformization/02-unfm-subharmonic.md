---
title: "Hàm điều hòa dưới"
source: content/G6-riemann-surfaces/09-uniformization/02-unfm-subharmonic.md
source_hash: "b7dc8b4d"
translator: agent
reviewed_by: ""
---

Một hàm liên tục của một biến thực là lồi nếu đồ thị của nó nằm dưới mỗi dây cung. Các dây cung là đồ thị của các nghiệm của $u'' = 0$. Trong hai chiều, các hàm điều hòa thay cho các hàm tuyến tính, và các đĩa thay cho các khoảng.

## Định nghĩa

Cho $X$ là một mặt Riemann. Một *đĩa tọa độ đóng* trong $X$ là một tập $B$ mà một bản đồ $z$, xác định trên một lân cận của $B$, ánh xạ lên một đĩa đóng $\{ |z| \leq \rho \}$. Ta viết $\operatorname{int} B$ cho $\{ |z| < \rho \}$ và $\partial B$ cho đường tròn $\{ |z| = \rho \}$. Cho $u$ là một hàm thực liên tục trên $\partial B$. Theo @thm:harm-dirichlet-disc, có đúng một hàm liên tục trên $B$ điều hòa trên $\operatorname{int} B$ và bằng $u$ trên $\partial B$. Ta gọi hàm đó là $u_B$. Tại tâm,
$$ u_B(0) = \frac{1}{2 \pi} \int_0^{2 \pi} u(\rho e^{it}) \, dt , $$ {#eq:unfm-mean}
trong đó $u(\rho e^{it})$ là giá trị tại điểm có $z = \rho e^{it}$.

::: definition def:unfm-subharmonic (Hàm điều hòa dưới trên một mặt Riemann)
Cho $W \subseteq X$ là một tập mở. Một **hàm điều hòa dưới trên một mặt Riemann** là một hàm liên tục $u \colon W \to \mathbb{R}$ thỏa mãn $u \leq u_B$ trên $B$ với mỗi đĩa tọa độ đóng $B \subset W$.
:::

::: lean def:unfm-subharmonic
:::

Một hàm điều hòa $u$ thỏa mãn $u_B = u$, nên nó điều hòa dưới, và một hàm $u$ điều hòa đúng khi cả $u$ lẫn $-u$ đều điều hòa dưới. Định nghĩa không nhắc tới một bản đồ cụ thể nào. Kết quả tiếp theo chứng tỏ rằng chỉ cần kiểm tra với một bản đồ tại mỗi điểm.

::: proposition prop:unfm-maximum (Phép thử địa phương và nguyên lý cực đại) {lean="none: chứng minh so sánh hàm với các tích phân Poisson trên mỗi đĩa bằng một nguyên lý cực đại, một lập luận dài không có trong Mathlib"}
Cho $u$ là một hàm thực liên tục trên một tập mở $W \subseteq X$. Giả sử với mỗi $p \in W$ có một bản đồ $z$ với $z(p) = 0$ sao cho với mọi $\rho > 0$ đủ nhỏ
$$ u(p) \leq \frac{1}{2 \pi} \int_0^{2 \pi} u(\rho e^{it}) \, dt . $$ {#eq:unfm-local-test}

1. Nếu $W$ liên thông và $u$ đạt cực đại trên $W$ thì $u$ là hằng.
2. Hàm $u$ điều hòa dưới. Ngược lại, mỗi hàm điều hòa dưới trên $W$ thỏa mãn @eq:unfm-local-test.
3. Giả sử $W$ có bao đóng compact, $W \neq X$, và cho $h$ là một hàm điều hòa trên $W$. Nếu $\limsup_{x \to y} (u(x) - h(x)) \leq 0$ với mỗi $y \in \partial W$ thì $u \leq h$ trên $W$.
:::

::: proof
1. Cho $m$ là giá trị cực đại. Tập $\{ u = m \}$ đóng trong $W$. Cho $p$ là một điểm của tập này. Trong @eq:unfm-local-test, vế phải không lớn hơn $m$, và nhỏ hơn $m$ nếu $u < m$ tại một điểm nào đó trên đường tròn. Vậy $u = m$ trên mọi đường tròn nhỏ quanh $p$, và $\{ u = m \}$ mở. Vì $W$ liên thông nên $u = m$ trên $W$.
2. Cho $B \subset W$ là một đĩa tọa độ đóng và $v = u - u_B$ trên $B$. Hàm điều hòa $u_B$ có tính chất giá trị trung bình trong mỗi bản đồ (@thm:harm-mean-value). Vậy $v$ thỏa mãn @eq:unfm-local-test trên $\operatorname{int} B$, và $v = 0$ trên $\partial B$. Giả sử $v$ đạt cực đại $m > 0$ trên $B$. Giá trị này đạt được trong $\operatorname{int} B$, nên $v = m$ trên $\operatorname{int} B$ theo phần 1. Do tính liên tục, $v = m$ trên $\partial B$, mâu thuẫn. Vậy $u \leq u_B$. Chiều ngược lại chính là @eq:unfm-mean.
3. Đặt $v = u - h$, và giả sử $m = \sup_W v > 0$. Lấy $x_n \in W$ với $v(x_n) \to m$. Bao đóng của $W$ compact, nên ta có thể giả sử $x_n \to x$. Theo giả thiết, $x \notin \partial W$, nên $x \in W$, và $m = v(x)$ là một giá trị cực đại. Theo phần 1, $v = m$ trên thành phần liên thông $W'$ của $W$ chứa $x$. Vì $X$ liên thông và $W' \neq X$ nên có một điểm $y \in \partial W'$, và $y \in \partial W$. Tại $y$ giả thiết không được thỏa mãn.
:::

Ta gọi phần 3 là *nguyên lý so sánh*. Với một hàm điều hòa $u$, ta có thể áp dụng phần 1 cho $-u$, nên một hàm điều hòa đạt cực tiểu trên một tập liên thông $W$ là hằng.

Trên một mặt compact, mỗi hàm liên tục đều đạt cực đại, nên mỗi hàm điều hòa dưới trên mặt đó là hằng.

## Các hàm điều hòa dưới mới từ các hàm cũ

::: proposition prop:unfm-max-subharmonic (Cực đại và tổng)
Cho $u$ và $v$ là các hàm điều hòa dưới trên $W$, cho $h$ là một hàm điều hòa trên $W$, và cho $c \geq 0$. Khi đó $\max(u, v)$, $u + v$, $c u$ và $u + h$ điều hòa dưới trên $W$.
:::

::: proof
Ta dùng phép thử địa phương. Cho $p \in W$, chẳng hạn với $\max(u, v)(p) = u(p)$. Khi đó $u(p)$ không lớn hơn trung bình của $u$ trên một đường tròn nhỏ, và trung bình này không lớn hơn trung bình của $\max(u, v)$. Các trường hợp còn lại suy ra từ tính tuyến tính của phép lấy trung bình.
:::

::: lean prop:unfm-max-subharmonic
:::

Vậy $\max(x, -x) = |x|$ điều hòa dưới trên $\mathbb{C}$, và hàm $\max(0, \log(R/|z|))$ trên $\mathbb{C} \setminus \{ 0 \}$ cũng vậy. Cực tiểu của hai hàm điều hòa dưới không nhất thiết điều hòa dưới: hàm $\min(x, -x) = - |x|$ có giá trị $0$ tại $0$ và có trung bình âm trên mỗi đường tròn quanh $0$.

::: proposition prop:unfm-poisson-modification (Hiệu chỉnh Poisson) {lean="none: chứng minh cần sự kiện tích phân Poisson của giá trị biên liên tục là điều hòa và liên tục tới đường tròn, mà Mathlib không có"}
Cho $u$ là một hàm điều hòa dưới trên $W$ và $B \subset W$ là một đĩa tọa độ đóng. Mở rộng $u_B$ lên $W$ bằng cách đặt $u_B = u$ bên ngoài $B$. Khi đó $u_B$ điều hòa dưới trên $W$, điều hòa trên $\operatorname{int} B$, và $u_B \geq u$. Nếu $v$ cũng điều hòa dưới trên $W$ và $u \leq v$ thì $u_B \leq v_B$.
:::

::: proof
Hàm $u_B$ liên tục, vì hai định nghĩa trùng nhau trên $\partial B$. Theo @def:unfm-subharmonic, $u \leq u_B$. Tại một điểm của $\operatorname{int} B$, @eq:unfm-local-test đúng cho $u_B$ với dấu bằng. Tại một điểm $p \in W \setminus \operatorname{int} B$, giá trị $u_B(p) = u(p)$ không lớn hơn trung bình của $u$ trên một đường tròn nhỏ, nên không lớn hơn trung bình của $u_B$. Vậy $u_B$ điều hòa dưới theo @prop:unfm-maximum. Hàm $u_B - v_B$ điều hòa trên $\operatorname{int} B$ và không lớn hơn $0$ trên $\partial B$. Theo nguyên lý so sánh, nó không lớn hơn $0$ trên $B$.
:::

Hàm $u_B$ là *hiệu chỉnh Poisson* của $u$ trong $B$. @fig:unfm-poisson vẽ hàm này với $u = |x|$ và đĩa đơn vị.

::: figure fig:unfm-poisson {fig=g6-unfm-poisson width=0.95}
Hiệu chỉnh Poisson của $u = |x|$ trong đĩa $B = \{ |z| \leq 1 \}$. (a) Các giá trị trên trục thực: bên trong $B$, hàm $u$ được vẽ nét đứt, còn $u_B$ là đường cong liền nét. (b) Các đường mức của $u_B$. Bên ngoài $B$, chúng là các đường thẳng đứng của $u$.
:::

::: example ex:unfm-abs-x (Hiệu chỉnh của $|x|$)
Trên đường tròn đơn vị, $|x| = |\cos \theta|$. Hàm này có chuỗi Fourier $\frac{2}{\pi} + \frac{4}{\pi} \sum_{k \geq 1} \frac{(-1)^{k + 1}}{4 k^2 - 1} \cos 2 k \theta$. Vậy
$$ u_B(r e^{i \theta}) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \geq 1} \frac{(-1)^{k + 1}}{4 k^2 - 1} \, r^{2k} \cos 2 k \theta . $$
Tại tâm, $u = 0$ và $u_B = \frac{2}{\pi} \approx 0.637$. Phép hiệu chỉnh đã xóa nếp gãy của $|x|$ bên trong $B$ và tạo ra một nếp gãy mới trên đường tròn.
:::

::: check chk:unfm-subharmonic
1. Chứng minh rằng $u = |z|^2$ điều hòa dưới trên $\mathbb{C}$, và tìm $u_B$ với $B = \{ |z| \leq \rho \}$.
2. Cho $f$ là một hàm chỉnh hình trên $X$. Chứng minh rằng $|f|$ điều hòa dưới.
3. Chứng minh phần 3 của @prop:unfm-maximum dùng giả thiết $W \neq X$ ở đâu?
:::
