---
title: "Phương trình tựa tuyến tính"
source: content/N9-partial-differential-equations/02-transport-characteristics/03-pfo-quasilinear.md
source_hash: "dd0e1ad2"
translator: agent
reviewed_by: ""
---

Bây giờ cho các hệ số cũng phụ thuộc vào hàm chưa biết. Một phương trình tựa tuyến tính cấp một (@def:pcl-order-linear) cho $u(x)$ với $x \in \mathbb{R}^n$ có dạng
$$ \sum_{i=1}^{n} a_i(x, u) \, u_{x_i} = c(x, u) . $$ {#eq:pfo-quasilinear}
Ở đây thời gian không có vai trò đặc biệt; nó có thể là một trong các biến $x_i$. Ta viết $a = (a_1, \dots, a_n)$. Cho $a$ và $c$ thuộc lớp $C^1$ trên một tập mở $W \subseteq \mathbb{R}^n \times \mathbb{R}$.

Hướng $a(x, u)$ chưa được biết trước khi biết $u$. Vì vậy ta đi theo điểm và giá trị cùng một lúc.

::: definition def:pfo-characteristic-system (Hệ đặc trưng)
[Hệ đặc trưng]{.idx} của @eq:pfo-quasilinear là hệ ôtônôm
$$ x' = a(x, z) , \qquad z' = c(x, z) $$ {#eq:pfo-system}
cho $(x(s), z(s)) \in W$.
:::

::: lean def:pfo-characteristic-system
:::

::: lemma lem:pfo-graph (Nghiệm được tạo nên từ các đường đặc trưng)
Cho $u$ là một nghiệm $C^1$ của @eq:pfo-quasilinear trên một tập mở $N \subseteq \mathbb{R}^n$, và cho $x(s)$ là một nghiệm của $x' = a(x, u(x))$ trong $N$. Khi đó $(x(s), u(x(s)))$ là nghiệm của hệ đặc trưng.
:::

::: proof
Đặt $z(s) = u(x(s))$. Khi đó $x' = a(x, z)$, và $z' = \sum_i u_{x_i}(x) \, a_i(x, u(x)) = c(x, u(x)) = c(x, z)$.
:::

::: lean lem:pfo-graph
:::

Về mặt hình học, vectơ $(a, c)$ trong $\mathbb{R}^{n+1}$ tiếp xúc với đồ thị của $u$ tại mỗi điểm của nó. Đồ thị là một mặt được dệt từ các nghiệm của hệ. Để dựng nó, hãy lấy một đường cong gồm các điểm đã biết và để hệ mang nó đi, như trong @fig:pfo-characteristics-3d.

::: figure fig:pfo-characteristics-3d {fig=n9-pfo-characteristics-3d width=0.8}
Đồ thị của nghiệm của $u_t + uu_x = 0$ với $u(x, 0) = \frac{1}{1 + x^2}$ khi $0 \le t \le 1.2$. Đường cong đậm là đường cong ban đầu. Các đường mảnh là các đường đặc trưng: mỗi đường giữ độ cao của nó, và các đường ở cao di chuyển nhanh hơn theo $x$.
:::

## Dữ kiện trên một mặt

Cho các giá trị của $u$ được cho trên một mặt có số chiều $n - 1$. Ta mô tả mặt bằng một ánh xạ $C^1$ $\gamma \colon V \to \mathbb{R}^n$ trên một tập mở $V \subseteq \mathbb{R}^{n-1}$, và các giá trị bằng một hàm $C^1$ $g \colon V \to \mathbb{R}$, với $(\gamma(y), g(y)) \in W$. Ta tìm $u$ sao cho
$$ u(\gamma(y)) = g(y) . $$ {#eq:pfo-data}
Với $n = 2$, đây là một đường cong với một tham số $y$.

::: definition def:pfo-noncharacteristic (Dữ kiện không đặc trưng)
Dữ kiện $(\gamma, g)$ là **không đặc trưng** tại $y_0 \in V$ đối với @eq:pfo-quasilinear nếu ma trận cỡ $n \times n$ có các cột
$$ \frac{\partial \gamma}{\partial y_1}(y_0) , \; \dots , \; \frac{\partial \gamma}{\partial y_{n-1}}(y_0) , \; a\big( \gamma(y_0), g(y_0) \big) $$
là khả nghịch.
:::

::: lean def:pfo-noncharacteristic
:::

Như vậy $n - 1$ cột đầu sinh ra không gian tiếp xúc của mặt, và hướng $a$ chỉ ra ngoài không gian đó. Giá trị $g(y_0)$ là một phần của điều kiện, vì $a$ phụ thuộc vào nó. Với một phương trình tuyến tính cấp một, một mặt đặc trưng theo nghĩa của @def:pcl-characteristic-surface là một mặt mà mọi không gian tiếp xúc của nó đều chứa $a$.

@fig:pfo-noncharacteristic cho thấy điều gì có thể hỏng với $u_x + \frac12 u_y = 0$, phương trình có các nghiệm là hằng trên các đường thẳng hệ số góc $\frac12$. Một đường cong cắt ngang các đường thẳng này cho mỗi đường thẳng một giá trị. Một đường cong chạy dọc một trong các đường thẳng đó cho một đường thẳng nhiều giá trị, và không cho các đường thẳng khác giá trị nào.

::: figure fig:pfo-noncharacteristic {fig=n9-pfo-noncharacteristic width=0.95}
Các đường thẳng đặc trưng của $u_x + \frac12 u_y = 0$. (a) Đường cong đậm cắt mỗi đường thẳng mà nó gặp đúng một lần, theo một hướng khác với hướng của đường thẳng. Vậy các giá trị của nó xác định $u$ trên các đường thẳng này. (b) Đường cong đậm là một trong các đường thẳng. Các giá trị của nó phải là hằng, và chúng không nói gì về $u$ trên các đường thẳng khác.
:::

::: theorem thm:pfo-local (Sự tồn tại và tính duy nhất địa phương) {lean="none: Mathlib has no method of characteristics for a quasilinear first-order equation"}
Cho $n \ge 2$, cho $a$ và $c$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n \times \mathbb{R}$, và cho $\gamma \colon V \to \mathbb{R}^n$ và $g \colon V \to \mathbb{R}$ thuộc lớp $C^1$ trên tập mở $V \subseteq \mathbb{R}^{n-1}$, với $(\gamma(y), g(y)) \in W$ khi $y \in V$. Cho dữ kiện không đặc trưng tại $y_0 \in V$. Khi đó có một tập mở $V_0 \subseteq V$ với $y_0 \in V_0$ và một tập mở $N \subseteq \mathbb{R}^n$ với $\gamma(V_0) \subseteq N$ có tính chất sau. Có đúng một hàm $C^1$ $u \colon N \to \mathbb{R}$ thỏa mãn @eq:pfo-quasilinear trong $N$, với $(x, u(x)) \in W$, và $u(\gamma(y)) = g(y)$ với mọi $y \in V_0$.
:::

::: proof
Chứng minh có bốn bước.

1. Giải hệ đặc trưng từ mỗi điểm dữ kiện.
2. Chứng tỏ rằng các điểm $x$ đạt được theo cách này lấp đầy một lân cận, nhờ định lý hàm ngược.
3. Định nghĩa $u$ ở đó và kiểm tra phương trình.
4. Chứng minh tính duy nhất bằng cách đi theo các đường đặc trưng của một nghiệm thứ hai.

Bước 1. Với $y \in V$, cho $s \mapsto (X(y, s), Z(y, s))$ là nghiệm cực đại của @eq:pfo-system với $X(y, 0) = \gamma(y)$ và $Z(y, 0) = g(y)$. Dòng của một trường $C^1$ thuộc lớp $C^1$ trên miền xác định mở của nó (@cor:dep-ck). Điểm ban đầu $(\gamma(y), g(y))$ là một hàm $C^1$ của $y$. Vậy $X$ và $Z$ thuộc lớp $C^1$ trên một tập mở chứa $V \times \{0\}$.

Bước 2. Vì $X(y, 0) = \gamma(y)$ và $X_s = a(X, Z)$, đạo hàm của $X$ tại $(y_0, 0)$ là ma trận của @def:pfo-noncharacteristic, và ma trận này khả nghịch. Theo @thm:inverse-function, $X$ ánh xạ một tập mở quanh $(y_0, 0)$ một đối một lên một tập mở, với ánh xạ ngược lớp $C^1$. Tập mở này chứa một tích $B = V_0 \times (-\varepsilon, \varepsilon)$ với $V_0$ là một hình cầu mở quanh $y_0$. Đặt $N = X(B)$. Tập này mở, vì ánh xạ ngược liên tục, và nó chứa $\gamma(V_0) = X(V_0 \times \{0\})$.

Bước 3. Với $x \in N$, cho $(y, s) \in B$ là điểm có $X(y, s) = x$, và đặt $u(x) = Z(y, s)$. Khi đó $u$ thuộc lớp $C^1$, $(x, u(x)) \in W$, và $u(\gamma(y)) = Z(y, 0) = g(y)$ với $y \in V_0$. Lấy đạo hàm $u(X(y, s)) = Z(y, s)$ theo $s$:
$$ \sum_i u_{x_i}(X) \, a_i(X, Z) = c(X, Z) , \qquad Z = u(X) . $$
Đây là @eq:pfo-quasilinear tại điểm $X(y, s)$, và mọi điểm của $N$ đều có dạng này.

Bước 4. Cho $v$ là một nghiệm thứ hai có các tính chất của định lý. Cố định $y \in V_0$. Trường $x \mapsto a(x, v(x))$ thuộc lớp $C^1$ trên $N$. Cho $x(s)$ là nghiệm cực đại của $x' = a(x, v(x))$ trong $N$ với $x(0) = \gamma(y)$, trên khoảng $J$. Theo @lem:pfo-graph, $(x(s), v(x(s)))$ là nghiệm của hệ đặc trưng, và tại $s = 0$ nó bằng $(\gamma(y), g(y))$. Theo tính duy nhất (@lem:exu-uniqueness)
$$ x(s) = X(y, s) , \quad v(x(s)) = Z(y, s) \qquad \text{với } s \in J \cap (-\varepsilon, \varepsilon) . $$ {#eq:pfo-second}
Giả sử $J$ kết thúc tại một $s_1$ nào đó với $0 < s_1 < \varepsilon$. Theo @eq:pfo-second, với $0 \le s < s_1$ điểm $x(s)$ ở lại trong tập $X(\{y\} \times [0, s_1])$, một tập con compact của $N$. Điều này mâu thuẫn với @thm:exu-blowup. Đầu kia cũng vậy, nên $J \supseteq (-\varepsilon, \varepsilon)$. Do đó $v(X(y, s)) = Z(y, s) = u(X(y, s))$ với mọi $(y, s) \in B$, tức là $v = u$ trên $N$.
:::

Chứng minh cũng chính là phương pháp: giải hệ, giải $x = X(y, s)$ để tìm $(y, s)$, rồi thế kết quả vào $Z$.

Định lý chỉ có tính địa phương vì hai lý do. Các đường cong có thể rời khỏi $W$ hoặc bùng nổ, và ánh xạ $X$ có thể thôi không còn là một đối một. @sec:pfo-breaking nghiên cứu lý do thứ hai.

::: example ex:pfo-euler (Hàm thuần nhất)
Cho $k$ là một số thực, và xét
$$ xu_x + yu_y = ku , \qquad u(\cos \theta, \sin \theta) = g(\theta) , $$
trong mặt phẳng bỏ đi gốc tọa độ, với $g$ thuộc lớp $C^1$ và tuần hoàn chu kỳ $2\pi$. Hệ đặc trưng là $x' = x$, $y' = y$, $z' = kz$, với nghiệm
$$ (x, y) = e^s (\cos \theta, \sin \theta) , \qquad z = e^{ks} g(\theta) . $$
Dữ kiện không đặc trưng tại mọi $\theta$, vì hướng $(x, y)$ vuông góc với đường tròn. Ở đây $r = e^s$, nên trong tọa độ cực $u = r^k g(\theta)$. Đây là các hàm [[homogeneous-function|thuần nhất]] bậc $k$. Vậy phương trình chính là đồng nhất thức Euler (@prop:euler-homogeneous), và các đường đặc trưng là các tia xuất phát từ gốc tọa độ. Phương pháp cho cùng lúc đồng nhất thức và mệnh đề đảo của nó.
:::

::: example ex:pfo-implicit (Một nghiệm ẩn)
Cho $n = 1$ và xét $u_t + a(u)u_x = 0$ với $u(x, 0) = g(x)$, trong đó $a$ và $g$ thuộc lớp $C^1$ trên $\mathbb{R}$. Trong các biến $(x, t)$, hướng là $(a(u), 1)$, và đường cong dữ kiện là $\gamma(\xi) = (\xi, 0)$. Định thức $\det \begin{pmatrix} 1 & a \\ 0 & 1 \end{pmatrix} = 1$ không bao giờ bằng $0$, nên dữ kiện không đặc trưng tại mọi điểm. Hệ $x' = a(z)$, $t' = 1$, $z' = 0$ cho
$$ x = \xi + a(g(\xi)) t , \qquad u = g(\xi) . $$ {#eq:pfo-lines}
Vì $\xi = x - a(u)t$, nghiệm thỏa mãn phương trình ẩn $u = g(x - a(u)t)$. Với $a(u) = u$ và $g(x) = x$, ta giải được nó: $u = x - ut$, nên $u = \frac{x}{1 + t}$. Với $g(x) = -x$, ta được $u = -\frac{x}{1 - t}$, và đây chỉ là nghiệm khi $t < 1$.
:::

Bây giờ giả sử dữ kiện là đặc trưng tại $y_0$, các cột $\partial\gamma/\partial y_j(y_0)$ độc lập, và có một nghiệm $C^1$ gần $\gamma(y_0)$. Khi đó tại $y_0$ ta có $a = \sum_j \lambda_j \, \partial\gamma/\partial y_j$ với các số $\lambda_j$ nào đó, nên
$$ c = \nabla u \cdot a = \sum_j \lambda_j \, \nabla u \cdot \frac{\partial \gamma}{\partial y_j} = \sum_j \lambda_j \frac{\partial g}{\partial y_j}(y_0) . $$
Đây là một điều kiện đối với dữ kiện. Nếu nó không thỏa mãn, không có nghiệm $C^1$ nào. Nếu dữ kiện là đặc trưng tại mọi điểm và điều kiện thỏa mãn, có thể có vô số nghiệm (@exr:pfo-characteristic-data).

::: check chk:pfo-quasilinear
1. Viết hệ đặc trưng của $u_x + uu_y = -u$, và giải nó.
2. Với $yu_x + xu_y = 0$, dữ kiện không đặc trưng tại những điểm nào của đường thẳng $y = 1$? Tại những điểm nào của đường thẳng $y = x$?
3. Giải $u_x + u_y = u^2$ với $u(x, 0) = 1$. Nghiệm tồn tại ở đâu?
:::
