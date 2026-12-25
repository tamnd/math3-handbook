---
title: "Các đồng nhất thức Green và hàm Green"
source: content/N9-partial-differential-equations/04-green-poisson/02-pgn-representation.md
source_hash: "c3b4339e"
translator: agent
reviewed_by: ""
---

## Hai đồng nhất thức

Trong phần này, $U$ bị chặn và có biên trơn, để định lý divergence @eq:plp-divergence đúng. Cho $u$ và $v$ thuộc lớp $C^2$ trên một tập mở chứa $\bar U$. Trường $v \nabla u$ có divergence $v \Delta u + \nabla v \cdot \nabla u$. Định lý divergence cho đồng nhất thức Green thứ nhất
$$ \int_U (v \Delta u + \nabla v \cdot \nabla u) \, dx = \int_{\partial U} v \, \partial_\nu u \, dS . $$ {#eq:pgn-green-first}
Đổi vai trò của $u$ và $v$ rồi trừ. Các số hạng chứa hai gradient triệt tiêu nhau, và ta được đồng nhất thức Green thứ hai
$$ \int_U (v \Delta u - u \Delta v) \, dx = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS . $$ {#eq:pgn-green-second}

Trong một chiều, đồng nhất thức thứ hai là $\int_a^b (v u'' - u v'') \, dx = [v u' - u v']_a^b$, đồng nhất thức mà N4 dùng để xây dựng các bài toán biên của mình.

## Công thức biểu diễn

Ta đặt $v(y) = \Phi(y - x)$ vào đồng nhất thức thứ hai. Hàm $v$ này điều hòa trừ tại $y = x$. Vì vậy ta bỏ đi một hình cầu nhỏ quanh $x$, như trong @fig:pgn-excised. Biên của hình cầu này cho giá trị $u(x)$.

::: theorem thm:pgn-representation (Công thức biểu diễn) {lean="none: needs the Green identities on a bounded domain with a C1 boundary, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn trong $\mathbb{R}^n$ có biên trơn, và cho $u$ thuộc lớp $C^2$ trên một tập mở chứa $\bar U$. Khi đó với mỗi $x \in U$
$$ u(x) = \int_U \Phi(y - x) \big( {-\Delta u}(y) \big) \, dy + \int_{\partial U} \Big( \Phi(y - x) \, \partial_\nu u(y) - u(y) \, \partial_\nu \Phi(y - x) \Big) \, dS(y) . $$ {#eq:pgn-representation}
Ở đây $\partial_\nu \Phi(y - x)$ là đạo hàm theo pháp tuyến đối với biến $y$.
:::

::: figure fig:pgn-excised {fig=n9-pgn-excised width=0.6}
Miền $U$ đã bỏ đi một hình cầu nhỏ quanh $x$. Trên mặt cầu nhỏ, pháp tuyến hướng ra ngoài của tập còn lại chỉ vào trong hình cầu. Khi bán kính $\varepsilon$ dần tới $0$, tích phân trên mặt cầu nhỏ dần tới $-u(x)$.
:::

::: proof
*Bước 1: bỏ đi một hình cầu.* Cho $\bar B(x, \varepsilon) \subset U$ và $V_\varepsilon = U \setminus \bar B(x, \varepsilon)$. Tập này có biên trơn, gồm $\partial U$ và mặt cầu nhỏ. Trên một tập mở chứa $\bar V_\varepsilon$, hàm $v(y) = \Phi(y - x)$ thuộc lớp $C^2$, và $\Delta v = 0$. Đồng nhất thức thứ hai trên $V_\varepsilon$ cho
$$ \int_{V_\varepsilon} v \Delta u \, dy = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS + \int_{\partial B(x, \varepsilon)} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS . $$

*Bước 2: mặt cầu nhỏ.* Gọi $M$ là một cận của $|\nabla u|$ trên $\bar U$. Vì $v$ là hằng trên mặt cầu, số hạng thứ nhất ở đó có giá trị tuyệt đối không vượt quá $M |\Phi(\varepsilon e_1)| \, n\omega_n \varepsilon^{n-1}$. Số này dần tới $0$, như trong chứng minh của @thm:pgn-newtonian. Trong số hạng thứ hai, $\nu$ hướng về $x$, nên $\partial_\nu v = \frac{1}{n\omega_n \varepsilon^{n-1}}$ theo @eq:pgn-gradient. Vậy số hạng thứ hai bằng $-M_u(x, \varepsilon)$, và nó dần tới $-u(x)$.

*Bước 3: tích phân khối.* Hàm $\Delta u$ bị chặn trên $\bar U$, và $v$ khả tích trên $U$. Theo định lý hội tụ bị trội, tích phân trên $V_\varepsilon$ dần tới tích phân trên $U$. Vậy
$$ \int_U v \Delta u \, dy = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS - u(x) , $$
và đó là điều cần chứng minh.
:::

Nếu $u$ triệt tiêu gần $\partial U$ thì chỉ còn lại tích phân thứ nhất, và công thức lại trở thành @eq:pgn-delta một lần nữa. Nếu $u$ điều hòa thì chỉ còn lại tích phân thứ hai.

::: pitfall pit:pgn-too-many-data (Công thức không phải là một nghiệm)
Với $u$ điều hòa, công thức cần cả $u$ lẫn $\partial_\nu u$ trên biên. Theo @cor:plp-uniqueness, các giá trị của $u$ đã xác định $u$, nên chúng cũng xác định $\partial_\nu u$. Bây giờ hãy đặt vào vế phải hai hàm không khớp với nhau. Kết quả là một hàm điều hòa trong $U$, nhưng các giá trị của nó và đạo hàm theo pháp tuyến của nó trên biên không đồng thời là các hàm đã cho.
:::

## Hàm Green

Để loại bỏ đại lượng chưa biết $\partial_\nu u$, ta thay $\Phi(y - x)$ bằng một hàm có cùng điểm kỳ dị và bằng $0$ trên biên.

::: definition def:pgn-green (Hàm Green của toán tử Laplace)
Cho $U$ là một tập mở bị chặn. Giả sử với mỗi $x \in U$ có một hàm $h_x$ liên tục trên $\bar U$, điều hòa trên $U$, và bằng $\Phi(y - x)$ với $y \in \partial U$. Khi đó **hàm Green của toán tử Laplace** cho $U$ là
$$ G(x, y) = \Phi(y - x) - h_x(y) , \qquad x \in U , \ y \in \bar U , \ y \ne x . $$ {#eq:pgn-green}
:::

::: lean def:pgn-green
:::

Nói chính xác, đây là hàm Green của $-\Delta$ với giá trị $0$ trên biên. Nó là nhiệt độ tại $y$ do một nguồn đơn vị tại $x$ gây ra, khi biên được giữ ở nhiệt độ $0$. Trong điện học, $\partial U$ là một vật dẫn có thế điện $0$, và $-h_x$ là thế của điện tích mà $x$ hút lên vật dẫn đó. Với mỗi $x$, hàm $h_x$ giải một bài toán Dirichlet với dữ kiện liên tục. Vậy $U$ có hàm Green ngay khi bài toán Dirichlet trên $U$ giải được với mọi dữ kiện liên tục. Ta tìm $G$ cho một hình cầu trong @sec:pgn-ball. @sec:pgn-perron xét các tập tổng quát, và @cor:pgn-green-exists cho điều kiện ở đó.

::: example ex:pgn-interval (Một chiều)
Với $n = 1$ và $U = (0, 1)$, hàm $-\frac12 |y - x|$ đóng vai trò của $\Phi(y - x)$, vì đạo hàm của nó nhảy một lượng $-1$ tại $x$. Các hàm điều hòa là các hàm afin, và $h_x(y) = -\frac12 (x + y) + xy$ có các giá trị đúng tại $y = 0$ và $y = 1$. Vậy
$$ G(x, y) = \tfrac12 (x + y) - \tfrac12 |y - x| - xy = \min(x, y) - xy , $$
và đó là cái lều của N4 (@ex:bvp-green-tent).
:::

Bây giờ cho $\partial U$ trơn, và giả sử $h_x$ thuộc lớp $C^2$ trên một tập mở chứa $\bar U$. Khi đó đồng nhất thức thứ hai cho $u$ và $v = h_x$ là
$$ 0 = -\int_U h_x \Delta u \, dy + \int_{\partial U} (h_x \, \partial_\nu u - u \, \partial_\nu h_x) \, dS . $$
Ta trừ nó khỏi @eq:pgn-representation. Trên $\partial U$, hàm $h_x$ bằng $\Phi(y - x)$, nên các số hạng chứa $\partial_\nu u$ triệt tiêu nhau. Với $-\Delta u = f$ trên $U$ và $u = g$ trên $\partial U$, kết quả là
$$ u(x) = \int_U G(x, y) f(y) \, dy - \int_{\partial U} g(y) \, \partial_\nu G(x, y) \, dS(y) . $$ {#eq:pgn-green-solution}

Công thức này cho biết $u$ phải bằng gì, nếu có một nghiệm $u$ thuộc lớp $C^2$ trên một tập mở quanh $\bar U$. Nó không chứng minh rằng nghiệm đó tồn tại. Với một hình cầu và $f = 0$, ta sẽ chứng minh rằng tích phân thứ hai là một nghiệm với mỗi $g$ liên tục.

::: proposition prop:pgn-symmetry (Các tính chất của hàm Green) {lean="none: needs the Green identities on a bounded domain with a C1 boundary, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn có hàm Green $G$.

1. Tập $U$ chỉ có một hàm Green.
2. Ta có $G(x, y) \ge 0$. Nếu $U$ liên thông thì $G(x, y) > 0$ với mọi $x \ne y$ trong $U$.
3. Cho $\partial U$ trơn, và cho mỗi $h_x$ thuộc lớp $C^2$ trên một tập mở chứa $\bar U$. Khi đó $G(x, y) = G(y, x)$ với mọi $x \ne y$ trong $U$.
:::

@exr:pgn-symmetry yêu cầu chứng minh mệnh đề này. Nếu $U$ không liên thông thì một nguồn trong một thành phần không làm nóng các thành phần khác, và $G(x, y) = 0$ khi $x$ và $y$ nằm trong hai thành phần khác nhau.

Tính đối xứng có một ý nghĩa đáng ngạc nhiên. Một nguồn tại $x$ làm điểm $y$ ấm lên đúng bằng mức mà cùng nguồn đó đặt tại $y$ làm điểm $x$ ấm lên. Điều này đúng cả khi $x$ nằm trong một vịnh hẹp còn $y$ nằm ở giữa miền.

Với $n \ge 3$, hàm $\Phi$ dương trên $\partial U$, nên $h_x \ge 0$ và
$$ 0 \le G(x, y) \le \Phi(y - x) . $$ {#eq:pgn-green-bound}
Một bức tường lạnh chỉ có thể làm nhiệt độ giảm đi.

::: check chk:pgn-representation
1. Đặt $v = 1$ vào @eq:pgn-green-first. Điều này cho điều kiện nào đối với $f$ và $h$, cho bài toán $-\Delta u = f$ trên $U$ và $\partial_\nu u = h$ trên $\partial U$?
2. Cho $u$ điều hòa trên một tập mở chứa $\bar B(x, r)$. Dùng @eq:pgn-representation trên $B(x, r)$ để chứng minh lại tính chất giá trị trung bình.
3. Cho $U_1 \subset U_2$ là các tập bị chặn có các hàm Green $G_1$ và $G_2$. Với $x \ne y$ trong $U_1$, hàm nào lớn hơn?
:::
