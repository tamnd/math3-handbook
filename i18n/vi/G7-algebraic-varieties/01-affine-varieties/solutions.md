---
title: "Lời giải"
source: content/G7-algebraic-varieties/01-affine-varieties/solutions.md
source_hash: "189f17fc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:avar-opening
1. Với $(8, -24)$ giá trị là $t = b/a = -3$, và đúng là $t^2 - 1 = 8$ và $t^3 - t = -24$. Với $(-1, 0)$ đó là $t = 0$.
2. Theo phần 3 của @prop:avar-node-ring chỉ phần lẻ $t\,w(t^2)$ là quan trọng. Với bốn đa thức, $w$ là $z$, $z - 1$, $0$ và $z^2 - z$, với $w(1) = 1, 0, 0, 0$. Vậy $t^3 \notin R$, và ba đa thức kia nằm trong $R$.
3. Đường thẳng $y = tx$ cắt $C$ tại gốc tọa độ và tại $\varphi(t)$. Điểm $\varphi(t)$ là gốc tọa độ khi và chỉ khi $t = \pm 1$. Vậy các đường thẳng $y = x$ và $y = -x$ cắt $C$ chỉ tại gốc tọa độ. Đường thẳng đứng $x = 0$ cũng vậy, vì ở đó $y^2 = 0$.
:::

::: answer chk:avar-topology
1. Một đa thức $f(x, y)$ triệt tiêu tại mọi điểm $(0, 1/n)$ cho $f(0, y)$ có vô số nghiệm. Vậy $f(0, y) = 0$, và $f$ triệt tiêu trên đường thẳng $x = 0$. Bao đóng là đường thẳng này.
2. Cho $f \in k[x, y]$. Trên $X$ nó có các giá trị $f(a, a^2)$. Đó là một đa thức theo $a$, nên nó bằng $0$ hoặc có hữu hạn nghiệm. Vậy các tập con đóng là $X$ và các tập con hữu hạn. Mọi tập con hữu hạn là đóng, vì các điểm là đóng.
3. Nó là phần bù của tập đóng $V(xy)$, nên nó mở. Nó khác rỗng, và $\mathbb{A}^2$ là bất khả quy, nên nó trù mật theo @prop:avar-dense.
:::

::: answer chk:avar-dictionary
1. Iđêan $\mathfrak{m}_p$ được sinh bởi các lớp của $x - 1$ và $y - 1$. Trong $k[X]$ ta có $y = x^2$, nên $y - 1 = (x - 1)(x + 1)$. Do đó $\mathfrak{m}_p = (x - 1)$.
2. Không. Ta có $x^2 + y^2 = (x + iy)(x - iy)$, và không nhân tử nào nằm trong iđêan, vì bậc của một phần tử khác không của iđêan ít nhất là $2$. Đa tạp là hợp của hai đường thẳng $x = iy$ và $x = -iy$, nên nó là khả quy.
3. Các tập là $\{0, 1\}$, cả đường thẳng và tập rỗng. Iđêan $(x^3 - x^2)$ không phải là iđêan căn, vì căn của nó là $(x^2 - x)$. Các iđêan $(0)$ và $(1)$ là iđêan căn.
:::

::: answer chk:avar-components
1. Đa thức là $x^2y^2(y - 1)$. Các thành phần là các đường thẳng $x = 0$, $y = 0$ và $y = 1$, và iđêan là $(xy(y - 1))$.
2. Các phương trình là $x(y - 1) = 0$ và $y(y - 1) = 0$. Với $y = 1$ cả hai đều đúng. Với $y \neq 1$ chúng cho $x = 0$ và $y = 0$. Vậy các thành phần là đường thẳng $y = 1$ và điểm $(0, 0)$.
3. Các đa thức $f$ và $g$ không có nhân tử chung nào ngoài các hằng số, nên theo @prop:avar-plane-closed giao là hữu hạn. Nó có thể có một số điểm hữu hạn bất kỳ, ví dụ với $f = y$ và $g = y - (x - a_1) \cdots (x - a_r)$ với các $a_i$ khác nhau. Nó cũng có thể rỗng.
:::

::: answer chk:avar-maps
1. Các tọa độ của $\varphi$ là các kéo lùi của $x$ và $y$, nên $\varphi(t) = (t + 1, t^2)$. Với $t = x - 1$ phương trình là $y = (x - 1)^2$. Mọi điểm thỏa mãn phương trình này nằm trong ảnh, với $t = x - 1$.
2. Ánh xạ ngược là $(x, y) \mapsto (x, y - x^2)$, và nó có các tọa độ là đa thức.
3. Ta có $\varphi^*(y - x^2) = (a + b)^2 - (a + b)^2 = 0$. Với $g \in k[x, y]$, chia cho $y - x^2$ để được $g = h \cdot (y - x^2) + r(x)$. Khi đó $\varphi^*g = r(a + b)$, và nó chỉ bằng $0$ khi $r = 0$. Vậy hạt nhân là $(y - x^2)$, và bao đóng của ảnh là parabol $V(y - x^2)$. Ảnh là cả parabol, vì $a + b$ nhận mọi giá trị.
:::

::: answer chk:avar-products
1. Vành là $k[x, y, z]/(xy)$. Các thành phần của $V(xy)$ là hai trục, nên các thành phần của tích là các mặt phẳng $x = 0$ và $y = 0$ trong $\mathbb{A}^3$.
2. Có. Phần bù là hợp của $(X \setminus Z) \times Y$ và $X \times (Y \setminus W)$, và cả hai là mở trong tôpô tích.
3. Các iđêan $(x^2 - y^3)$ và $(z^2 - w^3)$ là nguyên tố, nên hai vành là các đại số hữu hạn sinh trên $k$ và là các miền nguyên. Theo @cor:avar-tensor-domain tích tensor của chúng là một miền nguyên.
:::

::: answer chk:avar-principal
1. $D(x)$ là tập các điểm $(a, 0)$ với $a \neq 0$. Bao đóng của nó là đường thẳng $y = 0$. Trong $k[X]_x$ hệ thức $xy = 0$ cho $y = 0$, nên $k[X]_x \cong k[x, x^{-1}]$.
2. Nếu $f$ là một phần tử khả nghịch thì $f(p)f^{-1}(p) = 1$, nên $f(p) \neq 0$ với mọi $p$. Ngược lại, cho $D(f) = X$. Khi đó $V(f) = \emptyset$, nên $\operatorname{rad}((f)) = k[X]$ theo @thm:avar-dictionary. Vậy $1 \in (f)$, và $f$ là một phần tử khả nghịch.
3. Với $ad - bc = 1$ nghịch đảo của $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ là $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$. Vậy ánh xạ là $(a, b, c, d) \mapsto (d, -b, -c, a)$.
:::

::: answer chk:avar-computing
1. Cho $s$ là một phần tử với $s^2 = x$. Các nghiệm của $t^2 - x$ là $s$ và $-s$. Công thức tích cho $(s^3 - y)(-s^3 - y) = y^2 - s^6 = y^2 - x^3$.
2. Một đa thức triệt tiêu tại $0$, $1$ và $2$ chia hết cho $x(x - 1)(x - 2) = x^3 - x$. Vậy iđêan là $(x^3 - x)$.
3. Trên $\mathbb{R}$ tập không điểm là gốc tọa độ, và nó là bất khả quy. Trên $\mathbb{C}$ nó là hợp của các đường thẳng $y = ix$ và $y = -ix$, và đó là các thành phần.
:::

## Lời giải

::: solution exr:avar-plane-line
Một điểm $(a, b, c)$ nằm trong tập khi và chỉ khi $a = 0$ hoặc $b = c = 0$. Vậy tập này là hợp của mặt phẳng $V(x)$ và đường thẳng $V(y, z)$. Cả hai đẳng cấu với các không gian afin, nên chúng là bất khả quy, và không tập nào chứa tập kia. Đó là các thành phần. Các iđêan là $(x)$ và $(y, z)$: cả hai là nguyên tố, và theo Nullstellensatz chúng là các iđêan của các tập không điểm của chúng. Điểm chung duy nhất là gốc tọa độ.

Iđêan $(xy, xz)$ nằm trong cả hai iđêan. Cho $f \in (x) \cap (y, z)$ và viết $f = xg$. Iđêan $(y, z)$ là nguyên tố và không chứa $x$, nên $g \in (y, z)$. Do đó $f \in x(y, z) = (xy, xz)$.
:::

::: solution exr:avar-two-points
Cả hai đa thức triệt tiêu tại hai điểm. Ngược lại, cho $f(0, 0) = f(1, 1) = 0$. Modulo $x - y$ ta có thể thay $y$ bằng $x$, nên $f = (x - y)g + h(x)$ với $h(x) = f(x, x)$. Khi đó $h(0) = h(1) = 0$. Vì $0 \neq 1$ trong $k$, đa thức $x(x - 1)$ là ước của $h$. Vậy $f \in (x - y, x^2 - x)$.

Ánh xạ $k[X] \to k \times k$, $f \mapsto (f(0, 0), f(1, 1))$, là một đồng cấu $k$-đại số đơn ánh. Nó là toàn ánh, vì $x \mapsto (0, 1)$ và $1 - x \mapsto (1, 0)$. Vậy $k[X] \cong k \times k$.
:::

::: solution exr:avar-integers-closure
Tập $\mathbb{Z}$ là vô hạn, và các tập con đóng của $\mathbb{A}^1$ là các tập hữu hạn và cả đường thẳng. Vậy bao đóng là $\mathbb{A}^1$.

Cho $f(n, n^2) = 0$ với mọi $n \in \mathbb{Z}$. Khi đó $f(t, t^2)$ là một đa thức theo $t$ có vô số nghiệm, nên nó bằng $0$, và $f$ triệt tiêu trên parabol $V(y - x^2)$. Parabol là đóng và chứa tập này. Vậy nó là bao đóng.

Bao đóng của tập thứ ba là mặt phẳng. Cho $f(n, 2^n) = 0$ với mọi $n \in \mathbb{N}$ và giả sử $f \neq 0$. Viết $f = \sum_{i=0}^{d} f_i(x)y^i$ với $f_d \neq 0$. Với $d = 0$ đa thức $f_0$ có vô số nghiệm, điều này sai. Với $d \geq 1$ chia cho $2^{dn}$:
$$ f_d(n) = -\sum_{i=0}^{d-1} f_i(n)\,2^{-(d - i)n} . $$
Vế phải dần đến $0$ khi $n \to \infty$, vì $2^{-n}$ dần đến $0$ nhanh hơn mức tăng của mọi lũy thừa của $n$. Vế trái là giá trị của một đa thức khác không tại $n$, nên giá trị tuyệt đối của nó ít nhất bằng một hằng số $c > 0$ nào đó với mọi $n$ đủ lớn. Đây là một mâu thuẫn. Vậy chỉ có $f = 0$ triệt tiêu trên tập này.
:::

::: solution exr:avar-pullback-sum
1. $\varphi^*(x + y) = t^2 + t^3$ và $\varphi^*(xy - x) = t^5 - t^2$.
2. Các điểm của đường bậc ba có điểm lùi là các điểm $\varphi(t)$. Một điểm như vậy nằm trên đường thẳng khi và chỉ khi $t^2 + t^3 = t^2(1 + t) = 0$, nên $t = 0$ hoặc $t = -1$. Các điểm là $(0, 0)$ và $(1, -1)$.
3. Lấy $g = x^2y$. Khi đó $\varphi^*g = t^4 \cdot t^3 = t^7$.
:::

::: solution exr:avar-square-irreducible
1. Nếu $g = h^2$ thì $y^2 - g = (y - h)(y + h)$ là khả quy. Ngược lại, cho $y^2 - g = uv$ với các đa thức $u, v$ khác hằng số. Xem chúng là các đa thức theo $y$ trên $K[x]$. Tích của các hệ số cao nhất của chúng là $1$, nên các hệ số này là hằng số, và ta có thể lấy cả hai bằng $1$. Tổng các bậc theo $y$ là $2$. Nếu một trong hai bậc là $0$ thì nhân tử đó bằng hệ số cao nhất $1$ của nó, điều này bị loại trừ. Vậy $u = y + b$ và $v = y + d$ với $b, d \in K[x]$. Khi đó $b + d = 0$ và $bd = -g$, nên $g = b^2$.
2. Ở đây $g$ là $x^3 + x^2$, $x^3$ và $x^3 - x^2$. Chúng có bậc $3$, và một bình phương có bậc chẵn. Vậy không đa thức nào trong số đó là bình phương.
3. Ta có $y^2 - (x^2 - 1)^2 = (y - x^2 + 1)(y + x^2 - 1)$. Cả hai nhân tử có bậc $1$ theo $y$ với hệ số cao nhất $1$, nên chúng là bất khả quy. Nếu đặc số khác $2$, các nhân tử không liên kết với nhau, và các thành phần là hai parabol $y = x^2 - 1$ và $y = 1 - x^2$. Với đặc số $2$ các nhân tử bằng nhau, và đa tạp là một parabol $y = x^2 + 1$, là bất khả quy.
:::

::: solution exr:avar-graph
1. Các ánh xạ $(p, q) \mapsto \varphi(p)$ và $(p, q) \mapsto q$ từ $X \times Y$ đến $Y$ là các ánh xạ đa thức, và $\Gamma$ là tập nơi chúng trùng nhau. Theo @prop:avar-agree nó là đóng. Ánh xạ $X \to \Gamma$, $p \mapsto (p, \varphi(p))$, là một ánh xạ đa thức. Ánh xạ ngược của nó là phép chiếu $(p, q) \mapsto p$, cũng là một ánh xạ đa thức. Vậy $X \cong \Gamma$.
2. Ánh xạ $h$ tồn tại và là duy nhất, vì mọi $a \in k$ có đúng một căn bậc $p$ trong $k$ (@ex:avar-frobenius). Đồ thị là tập các điểm $(a, b)$ với $b^p = a$, nên nó là tập đóng $V(y^p - x)$. Nếu $h$ được cho bởi một đa thức $u \in k[x]$ thì $u(a)^p = a$ với mọi $a \in k$. Vậy $u^p = x$, vì $k$ là vô hạn. Nhưng bậc của $u^p$ là một bội của $p$, còn $1$ thì không.
:::

::: solution exr:avar-pullback-onto
Cho $\varphi$ là một đẳng cấu từ $X$ lên một đa tạp con đóng $Z$ của $Y$. Khi đó $\varphi^*$ là phép hạn chế $k[Y] \to k[Z]$ rồi đến đẳng cấu $k[Z] \to k[X]$. Phép hạn chế là toàn ánh theo phần 4 của @thm:avar-dictionary, nên $\varphi^*$ là toàn ánh.

Ngược lại, cho $\varphi^*$ là toàn ánh. Đặt $J = \ker\varphi^*$ và $Z = V(J) \subseteq Y$. Theo phần 1 của mệnh đề, $\varphi(X) \subseteq Z$, nên $\varphi$ là một ánh xạ đa thức $\varphi_1 : X \to Z$. Iđêan $J$ là iđêan căn, vì $k[X]$ là vành rút gọn. Vậy $I_Y(Z) = J$ và $k[Z] = k[Y]/J$ theo @thm:avar-dictionary. Ánh xạ $\varphi_1^* : k[Y]/J \to k[X]$ được cảm sinh bởi $\varphi^*$, nên nó là đơn ánh và toàn ánh. Theo @thm:avar-pullback, $\varphi_1$ là một đẳng cấu từ $X$ lên $Z$.

Với $t \mapsto (t^2, t^3, t^4)$ ảnh của phép kéo lùi là $k[t^2, t^3, t^4] = k[t^2, t^3]$. Nó không chứa $t$, nên ánh xạ này không phải là một đẳng cấu lên một đa tạp con đóng. Với $t \mapsto (t^2, t^3, t^4 + t)$ phép kéo lùi đưa $z - x^2$ đến $t^4 + t - t^4 = t$. Vậy nó là toàn ánh, và ánh xạ này là một đẳng cấu lên một đa tạp con đóng.
:::

::: solution exr:avar-hyperbola-line
1. Ta có $k[H] = k[x, x^{-1}]$. Các phần tử $cx^n$ với $c \in k$, $c \neq 0$ và $n \in \mathbb{Z}$ là khả nghịch. Ngược lại, cho $fg = 1$ trong $k[x, x^{-1}]$. Chọn $i, j \geq 0$ sao cho $F = x^if$ và $G = x^jg$ là các đa thức. Khi đó $FG = x^{i+j}$, và theo tính phân tích duy nhất trong $k[x]$ ta được $F = cx^m$. Vậy $f = cx^{m-i}$.
2. Cho $\varphi : \mathbb{A}^1 \to H$ là một ánh xạ đa thức. Khi đó $\varphi^*x$ là một phần tử khả nghịch của $k[t]$ với nghịch đảo $\varphi^*y$, nên cả hai là hằng số. Vì thế $\varphi$ là ánh xạ hằng. Một đẳng cấu là song ánh, và $H$ có nhiều hơn một điểm, nên không có đẳng cấu nào.
3. Theo @thm:avar-pullback ta tìm các tự đẳng cấu $\alpha$ của $k$-đại số $k[x, x^{-1}]$. Phần tử $\alpha(x)$ là khả nghịch, nên $\alpha(x) = cx^n$. Ảnh của $\alpha$ là $k[x^n, x^{-n}]$, và nó là cả vành khi và chỉ khi $n = 1$ hoặc $n = -1$. Cả hai trường hợp cho các tự đẳng cấu. Vậy các đẳng cấu là các ánh xạ $(a, a^{-1}) \mapsto (ca, c^{-1}a^{-1})$ và $(a, a^{-1}) \mapsto (ca^{-1}, c^{-1}a)$ với $c \neq 0$.
:::

::: solution exr:avar-sl2
1. Đa thức $f = xw - (yz + 1)$ có bậc $1$ theo $w$. Trong một phân tích $f = uv$ một nhân tử, giả sử là $u$, không chứa $w$. Khi đó $u$ là ước của cả hai hệ số $x$ và $yz + 1$. Một ước của $x$ là một hằng số hoặc một hằng số nhân với $x$, và $x$ không là ước của $yz + 1$. Vậy $u$ là hằng số, và $f$ là bất khả quy. Theo @prop:avar-hypersurface, $\mathrm{SL}_2(k) = V(f)$ là một siêu mặt bất khả quy với iđêan $(f)$.
2. Với $A \in \mathrm{GL}_n(k)$ cho $\varphi(A)$ là ma trận $A$ với hàng đầu được chia cho $\det A$. Định thức của nó là $1$. Các phần tử của $\varphi(A)$ là các đa thức theo các $x_{ij}$ và $1/\det$, nên $\varphi : \mathrm{GL}_n(k) \to \mathrm{SL}_n(k)$ là một ánh xạ đa thức giữa các đa tạp afin. Nó là toàn ánh, vì $\varphi(A) = A$ với $A \in \mathrm{SL}_n(k)$. Đa tạp $\mathrm{GL}_n(k)$ là bất khả quy. Theo @sec:avar-maps bao đóng của ảnh, tức là $\mathrm{SL}_n(k)$, là bất khả quy.
:::

::: solution exr:avar-diagonal
1. Cho $p = (a, b)$ với $a \neq b$. Giả sử đường chéo là đóng. Khi đó có các tập mở $U$ và $W$ của $\mathbb{A}^1$ với $p \in U \times W$ và không có điểm nào của đường chéo trong $U \times W$. Vậy $U \cap W = \emptyset$. Nhưng $U$ và $W$ là các tập con mở khác rỗng của không gian bất khả quy $\mathbb{A}^1$, nên chúng cắt nhau theo @prop:avar-dense. Đây là một mâu thuẫn.
2. Một tập mở khác rỗng của $\mathbb{A}^1$ là phần bù của một tập hữu hạn. Vậy phần bù của một tập $U \times W$, tức là $((\mathbb{A}^1 \setminus U) \times \mathbb{A}^1) \cup (\mathbb{A}^1 \times (\mathbb{A}^1 \setminus W))$, là mặt phẳng hoặc một hợp hữu hạn các đường thẳng đứng và nằm ngang. Một tập đóng của tôpô tích là giao của các tập như vậy. Chúng đóng trong tôpô Zariski, trong đó mọi xích giảm các tập đóng đều dừng. Vậy hữu hạn tập trong số chúng có cùng giao đó. Hai đường thẳng khác nhau thuộc các loại này cắt nhau tại một điểm hoặc không cắt nhau. Vậy một giao hữu hạn các hợp hữu hạn của các đường như vậy là một hợp hữu hạn các đường thẳng và các điểm. Ngược lại, mỗi đường thẳng đứng hay nằm ngang là đóng trong tôpô tích, và mỗi điểm cũng vậy vì là giao của hai đường trong số đó.
3. Nếu $f = 0$ thì $V(f)$ là mặt phẳng. Nếu $f$ là một hằng số khác không thì $V(f) = \emptyset$. Nếu không, các thành phần của $V(f)$ là các tập $V(f_i)$ với các nhân tử bất khả quy $f_i$ của $f$, và không thành phần nào là một điểm, vì iđêan $(x - a, y - b)$ của một điểm không được sinh bởi một phần tử. Theo phần 2, $V(f)$ là đóng khi và chỉ khi mỗi $V(f_i)$ là một đường thẳng đứng hoặc nằm ngang, tức là khi và chỉ khi mỗi $f_i$ là một bội hằng số của một $x - a$ hoặc $y - b$ nào đó. Câu trả lời là $f = 0$ và các tích $f = c\prod_i(x - a_i)\prod_j(y - b_j)$ (các nhân tử có thể lặp lại hoặc không có nhân tử nào).
:::

::: solution exr:avar-product-ring
1. Cho $u \neq 0$ nằm trong hạt nhân, và viết $u = \sum_{i=1}^r f_i \otimes g_i$ với $r$ nhỏ nhất có thể. Khi đó $g_1, \dots, g_r$ độc lập tuyến tính trên $k$: nếu một trong số chúng là tổ hợp tuyến tính của các phần tử khác, hãy thế nó vào và được một tổng ngắn hơn. Với mọi $p \in X$ hàm
$$ q \mapsto \tau(u)(p, q) = \sum_{i=1}^r f_i(p)\,g_i(q) $$
trên $Y$ bằng $0$. Vậy $\sum_i f_i(p)g_i = 0$ trong $k[Y]$, và $f_i(p) = 0$ với mọi $i$. Vì $p$ là tùy ý, mọi $f_i$ bằng $0$, nên $u = 0$, mâu thuẫn.
2. Cho $J$ là iđêan của $k[x, y] = k[x_1, \dots, x_n, y_1, \dots, y_m]$ được sinh bởi $I(X)$ và $I(Y)$. Khi đó $J \subseteq I(X \times Y)$. Các ánh xạ $k[X] \to k[x, y]/J$ và $k[Y] \to k[x, y]/J$ cho một đồng cấu $\sigma : k[X] \otimes_k k[Y] \to k[x, y]/J$. Nó là toàn ánh, vì ảnh của nó chứa các lớp của mọi biến. Cho $\rho : k[x, y]/J \to k[X \times Y]$ là ánh xạ thương. Khi đó $\rho \circ \sigma = \tau$, vì cả hai trùng nhau trên các hàm tọa độ. Cho $\rho(v) = 0$, và viết $v = \sigma(u)$. Khi đó $\tau(u) = 0$, nên $u = 0$ và $v = 0$. Do đó $\rho$ là đơn ánh, nghĩa là $J = I(X \times Y)$.
3. Đa thức $z^p - s$ là bất khả quy trên $\mathbb{F}_p(s)$ theo tiêu chuẩn Eisenstein cho phần tử nguyên tố $s$ của $\mathbb{F}_p[s]$ (A4, @exr:irrt-eisenstein-domain). Vậy $L$ là một trường, với $K$-cơ sở $1, z, \dots, z^{p-1}$. Theo A6, @thm:tnsm-free, các phần tử $z^i \otimes z^j$ với $0 \leq i, j < p$ tạo thành một cơ sở của $L \otimes_K L$. Vậy $w = z \otimes 1 - 1 \otimes z$ khác $0$. Nhưng $w^p = z^p \otimes 1 - 1 \otimes z^p = s \otimes 1 - 1 \otimes s = 0$, vì $s \in K$. Trường $K$ không đóng đại số, và $L$ không là một vành các hàm trên các điểm trên $K$: phương trình $z^p = s$ không có nghiệm trong $K$. Vậy phần 1 không áp dụng được.
:::

::: solution exr:avar-connected
1. Giả sử $X$ không liên thông. Khi đó $X = Y \cup Z$ với các tập con đóng khác rỗng rời nhau $Y$ và $Z$. Iđêan $I_X(Y) + I_X(Z)$ không có không điểm nào, nên theo @thm:avar-dictionary nó chứa $1$. Viết $1 = a + b$ với $a \in I_X(Y)$ và $b \in I_X(Z)$. Tích $ab$ triệt tiêu trên $Y$ và trên $Z$, nên $ab = 0$. Do đó $a = a(a + b) = a^2$. Phần tử lũy đẳng $a$ bằng $0$ trên $Y$ và bằng $1$ trên $Z$, nên nó khác cả $0$ lẫn $1$. Ngược lại, cho $e$ là một phần tử lũy đẳng khác $0$ và $1$. Tại mỗi điểm $e(p)^2 = e(p)$, nên $e(p)$ là $0$ hoặc $1$. Vậy $X$ là hợp rời của các tập đóng $V(e)$ và $V(1 - e)$. Nếu một trong hai tập rỗng thì $e$ là hàm hằng $1$ hoặc $0$, điều này bị loại trừ. Vậy $X$ không liên thông.
2. Phép hạn chế cho một đồng cấu $k[X] \to k[Y] \times k[Z]$. Nó là đơn ánh, vì một hàm bằng $0$ trên $Y$ và trên $Z$ thì bằng $0$. Cho $a$ và $b$ như trong phần 1, và cho $(g, h) \in k[Y] \times k[Z]$ là các hạn chế của $G, H \in k[X]$. Khi đó $bG + aH$ là $G$ trên $Y$ và $H$ trên $Z$. Vậy ánh xạ là toàn ánh. Nếu $Y$ hoặc $Z$ rỗng thì vành của nó là $0$ và khẳng định cũng đúng.
3. Phương trình thứ hai cho $x = 0$ hoặc $x = 1$. Với $x = 0$ phương trình thứ nhất đúng với mọi $y$, và với $x = 1$ nó cho $y = 0$. Vậy $X$ là hợp của đường thẳng $x = 0$ và điểm $(1, 0)$. Hàm $x$ thỏa mãn $x^2 = x$ trên $X$, và nó bằng $0$ trên đường thẳng và bằng $1$ tại điểm.
:::

::: solution exr:avar-real-one-equation
1. Theo định lý cơ sở Hilbert (A4, @cor:noeth-polynomials) iđêan sinh bởi $S$ được sinh bởi hữu hạn đa thức $f_1, \dots, f_r$, và nó có cùng các không điểm như $S$. Lấy $f = f_1^2 + \dots + f_r^2$. Một tổng các bình phương của các số thực bằng $0$ khi và chỉ khi mỗi số bằng $0$.
2. Có một đa thức $g = \sum_{i=0}^{d} c_iu^i \in K[u]$ bậc $d \geq 1$ không có nghiệm trong $K$. Đặt $h(u, v) = \sum_{i=0}^{d} c_iu^iv^{d-i}$. Cho $h(a, b) = 0$ với $a, b \in K$. Nếu $b \neq 0$ thì $h(a, b) = b^dg(a/b) \neq 0$. Vậy $b = 0$, và $h(a, 0) = c_da^d = 0$ cho $a = 0$. Ngược lại $h(0, 0) = 0$. Vậy $V_K(f_1, f_2) = V_K(h(f_1, f_2))$ với hai đa thức $f_1, f_2$. Bằng quy nạp, $V_K(f_1, \dots, f_r)$ là tập không điểm của một đa thức, và định lý cơ sở đưa mọi $S$ về trường hợp này.
3. Cho $K$ đóng đại số, $n \geq 2$ và $S = \{x_1, \dots, x_n\}$, với tập không điểm $\{0\}$. Ta chứng tỏ rằng $V(f)$ khác $\{0\}$ với mọi đa thức $f$. Với $f$ là hằng số, nó là rỗng hoặc là cả $K^n$. Nếu không, một biến nào đó, giả sử là $x_n$, xuất hiện trong $f$. Viết $f = \sum_{i=0}^{d} f_ix_n^i$ với $f_i \in K[x_1, \dots, x_{n-1}]$, $d \geq 1$ và $f_d \neq 0$. Có vô số điểm $a \in K^{n-1}$ với $f_d(a) \neq 0$, theo @prop:avar-dense và vì $K^{n-1}$ là vô hạn. Với mỗi điểm đó $f(a, x_n)$ có một nghiệm. Vậy $V(f)$ là vô hạn.
:::

::: solution exr:avar-space-curve
1. Một điểm $(a, b, c)$ nằm trong ảnh khi và chỉ khi $b = a^2$ và $c = a^3$. Vậy $X = V(y - x^2, z - x^3)$ là đóng. Cho $f \in I(X)$. Modulo $y - x^2$ và $z - x^3$ ta có thể thay $y$ bằng $x^2$ và $z$ bằng $x^3$. Vậy $f$ đồng dư với $h(x) = f(x, x^2, x^3)$. Vì $f$ triệt tiêu trên $X$, $h(t) = 0$ với mọi $t \in k$, nên $h = 0$. Do đó $f \in (y - x^2, z - x^3)$.
2. Ba đa thức triệt tiêu tại $(t^3, t^4, t^5)$: các số mũ ở cả hai vế là $8$, $9$ và $10$. Ngược lại, cho $(a, b, c)$ là một không điểm chung. Nếu $a = 0$ thì $b^2 = 0$ và $c^2 = 0$, và điểm này là ảnh của $t = 0$. Nếu $a \neq 0$, đặt $t = b/a$. Theo phương trình thứ hai $bc = a^3$, và theo phương trình thứ nhất $b^2 = ac$. Vậy $t^3 = b \cdot b^2/a^3 = abc/a^3 = a$. Khi đó $t^4 = ta = b$ và $t^5 = tb = b^2/a = c$.
3. Cho đơn thức $x^iy^jz^l$ trọng số $3i + 4j + 5l$. Ánh xạ $\alpha : k[x, y, z] \to k[t]$ với $x \mapsto t^3$, $y \mapsto t^4$, $z \mapsto t^5$ đưa một đơn thức có trọng số $w$ đến $t^w$. Hạt nhân của nó là $I(Y)$. Vậy một đa thức nằm trong $I(Y)$ khi và chỉ khi với mỗi $w$ các hệ số của các đơn thức có trọng số $w$ của nó có tổng $0$. Nói riêng, phần có trọng số $w$ của nó lại nằm trong $I(Y)$. Không có đơn thức nào có trọng số $1$ hoặc $2$, và có đúng một đơn thức cho mỗi trọng số $0, 3, 4, 5, 6, 7$, đó là $1, x, y, z, x^2, xy$. Với các trọng số $8, 9, 10$ có đúng hai đơn thức, đó là $xz, y^2$, rồi $x^3, yz$, rồi $x^2y, z^2$. Vậy $I(Y)$ không có phần tử khác không nào có trọng số nhỏ hơn $8$, và với các trọng số $8, 9, 10$ các phần tử của nó là các bội của $g_1 = xz - y^2$, $g_2 = x^3 - yz$ và $g_3 = z^2 - x^2y$.

Mọi phần tử của $I(Y)$ là tổng của các phần có trọng số ít nhất $8$ nằm trong $I(Y)$, và mọi biến có trọng số ít nhất $3$. Vậy mọi phần của một phần tử của $\mathfrak{m}I(Y)$ có trọng số ít nhất $11$. Nếu $c_1g_1 + c_2g_2 + c_3g_3 \in \mathfrak{m}I(Y)$ với $c_i \in k$ thì $c_1 = c_2 = c_3 = 0$. Vậy không gian vectơ $I(Y)/\mathfrak{m}I(Y)$ trên $k$ có số chiều ít nhất $3$. Nếu hai phần tử sinh ra $I(Y)$ thì các lớp của chúng sẽ sinh ra không gian này trên $k[x, y, z]/\mathfrak{m} = k$, và số chiều sẽ nhiều nhất là $2$. Vậy hai phần tử không sinh ra $I(Y)$.
:::

::: solution exr:avar-commuting
Các phần tử của $AB - BA$ là các đa thức, nên $C_n$ là một đa tạp afin, và nó chứa $(0, 0)$.

1. Cho $v$ là một vectơ sao cho $v, Bv, \dots, B^{n-1}v$ là một cơ sở. Khi đó $Av = c_0v + c_1Bv + \dots + c_{n-1}B^{n-1}v$ với $c_i \in k$. Đặt $q(B) = \sum_i c_iB^i$, sao cho $Av = q(B)v$. Cả $A$ và $q(B)$ giao hoán với $B$, nên $A(B^iv) = B^iAv = B^iq(B)v = q(B)(B^iv)$ với mỗi $i$. Các ma trận $A$ và $q(B)$ trùng nhau trên một cơ sở, nên $A = q(B)$.
2. Xét ánh xạ đa thức
$$ \psi : \mathbb{A}^n \times \mathbb{A}^{n^2} \to C_n , \qquad (c_0, \dots, c_{n-1}, B) \mapsto \Bigl(\sum_i c_iB^i, \; B\Bigr) . $$
Nguồn của nó là đa tạp bất khả quy $\mathbb{A}^{n + n^2}$. Vậy bao đóng $D$ của ảnh của nó là bất khả quy (@sec:avar-maps). Cho $W$ là tập các cặp $(A, B) \in C_n$ với $B$ cyclic. Theo bước 1, $W$ nằm trong ảnh của $\psi$, nên $\overline{W} \subseteq D$. Về chiều bao hàm kia, cho $E \subseteq \mathbb{A}^{n + n^2}$ là tập các $(c, B)$ với $B$ cyclic. Nó là hợp theo mọi $v$ của các tập mở nơi định thức của ma trận có các cột $v, Bv, \dots, B^{n-1}v$ khác $0$. Vậy $E$ là mở. Nó khác rỗng, vì ma trận đưa mỗi vectơ cơ sở $e_i$ đến $e_{i+1}$ và $e_n$ đến $0$ là cyclic với $v = e_1$. Vậy $E$ trù mật trong $\mathbb{A}^{n + n^2}$. Tập đóng $\psi^{-1}(\overline{W})$ chứa $E$, nên nó là toàn bộ không gian, và $D \subseteq \overline{W}$. Do đó $\overline{W} = D$ là bất khả quy.
3. Theo dạng chuẩn Jordan (A4, @thm:canf-jordan) có một ma trận khả nghịch $P$ sao cho $P^{-1}AP$ có các khối trên đường chéo $\lambda_iI + N_i$, $i = 1, \dots, r$. Ở đây $N_i$ là khối Jordan lũy linh cỡ $n_i$. Vì $k$ là vô hạn, ta có thể chọn các $\mu_1, \dots, \mu_r \in k$ khác nhau. Cho $R'$ là ma trận với các khối trên đường chéo $\mu_iI + N_i$. Nó giao hoán với $P^{-1}AP$, theo từng khối. Vậy $R = PR'P^{-1}$ giao hoán với $A$. Còn phải chứng tỏ rằng $R'$ là cyclic, vì khi đó $R$ cũng là cyclic, với $Pv$ thay cho $v$.

Xem như một môđun trên $k[z]$, trong đó $z$ tác động như $\mu_iI + N_i$, khối cỡ $n_i$ đẳng cấu với $k[z]/((z - \mu_i)^{n_i})$. Các đa thức $(z - \mu_i)^{n_i}$ nguyên tố cùng nhau từng đôi một. Theo định lý phần dư Trung Hoa (A4, @thm:rcrt-crt) môđun $k^n$ với $z$ tác động như $R'$ đẳng cấu với $k[z]/(\prod_i(z - \mu_i)^{n_i})$. Với vectơ $v$ tương ứng với lớp của $1$, các vectơ $v, R'v, \dots, R'^{n-1}v$ tương ứng với các lớp của $1, z, \dots, z^{n-1}$, và các lớp này tạo thành một cơ sở.

4. Cho $(A, B) \in C_n$, và lấy $R$ từ bước 3, với $v, Rv, \dots, R^{n-1}v$ là một cơ sở. Đặt $B_s = (1 - s)B + sR$ với $s \in k$. Cả $B$ và $R$ giao hoán với $A$, nên $AB_s = B_sA$, và $\ell(s) = (A, B_s)$ là một ánh xạ đa thức $\ell : \mathbb{A}^1 \to C_n$. Định thức của ma trận có các cột $v, B_sv, \dots, B_s^{n-1}v$ là một đa thức theo $s$. Tại $s = 1$ nó khác $0$. Vậy $B_s$ là cyclic với mọi $s$ ngoài một tập hữu hạn, và $\ell^{-1}(\overline{W})$ là một tập vô hạn. Nó đóng trong $\mathbb{A}^1$, nên nó là $\mathbb{A}^1$. Với $s = 0$ ta được $(A, B) \in \overline{W}$. Vậy $C_n = \overline{W}$, và tập này là bất khả quy theo bước 2.
:::

::: solution exr:avar-ax
Cho $x = (x_1, \dots, x_n)$, cho $I(X) = (g_1, \dots, g_m)$, và cho $\varphi$ được cho bởi các đa thức $f_1, \dots, f_n \in k[x]$. Giả sử $\varphi$ là đơn ánh và $c = (c_1, \dots, c_n) \in X$ không nằm trong ảnh. Ta viết bốn sự kiện thành các đồng nhất thức.

1. Ánh xạ $\varphi$ đưa $X$ vào $X$, nên $g_j(f_1, \dots, f_n)$ nằm trong $I(X)$ với mỗi $j$. Có các $a_{jl} \in k[x]$ với
$$ g_j(f_1(x), \dots, f_n(x)) = \sum_l a_{jl}(x)\,g_l(x) . $$
2. Điểm $c$ nằm trong $X$, nên $g_j(c) = 0$ với mọi $j$.
3. Cho $y = (y_1, \dots, y_n)$ là các biến mới. Các không điểm chung $(p, q)$ trong $\mathbb{A}^{2n}$ của mọi $g_l(x)$, $g_l(y)$ và $f_i(x) - f_i(y)$ là các cặp điểm của $X$ với $\varphi(p) = \varphi(q)$. Vì $\varphi$ là đơn ánh, mỗi $x_i - y_i$ triệt tiêu tại mọi cặp đó. Theo định lý không điểm mạnh có một $N \geq 1$ và các đa thức $b_{il}, b'_{il}, d_{ij} \in k[x, y]$ với
$$ (x_i - y_i)^N = \sum_l b_{il}\,g_l(x) + \sum_l b'_{il}\,g_l(y) + \sum_j d_{ij}\,(f_j(x) - f_j(y)) \qquad (i = 1, \dots, n) . $$
4. Các đa thức $g_l(x)$ và $f_j(x) - c_j$ không có không điểm chung nào, vì $c$ không nằm trong ảnh. Theo Nullstellensatz có các $u_l, w_j \in k[x]$ với
$$ 1 = \sum_l u_l(x)\,g_l(x) + \sum_j w_j(x)\,(f_j(x) - c_j) . $$

Cho $R \subseteq k$ là vành con được sinh bởi các $c_j$ và bởi các hệ số của mọi đa thức trong các đồng nhất thức này, kể cả của các $f_i$ và $g_l$. Chỉ có hữu hạn hệ số, nên $R$ là hữu hạn sinh như một vành. Bốn đồng nhất thức đúng trong các vành đa thức trên $R$. Cho $\mathfrak{m}$ là một iđêan tối đại của $R$ (A4, @prop:rquo-maximal-exists). Trường $F = R/\mathfrak{m}$ là hữu hạn sinh như một vành, nên nó là hữu hạn (A7, @prop:nlst-z-residue).

Bây giờ thay mỗi hệ số bằng lớp của nó trong $F$. Các đồng nhất thức vẫn đúng, và ta đánh dấu các đa thức mới bằng một dấu gạch ngang ở trên. Đặt
$$ X_F = \{ a \in F^n : \bar{g}_1(a) = \dots = \bar{g}_m(a) = 0 \} , $$
một tập hữu hạn, và $\bar\varphi(a) = (\bar{f}_1(a), \dots, \bar{f}_n(a))$. Theo đồng nhất thức 1, $\bar\varphi$ đưa $X_F$ vào $X_F$. Theo đồng nhất thức 3, $\bar\varphi(a) = \bar\varphi(b)$ với $a, b \in X_F$ kéo theo $(a_i - b_i)^N = 0$ với mọi $i$, nên $a = b$. Do đó $\bar\varphi : X_F \to X_F$ là đơn ánh. Theo đồng nhất thức 2, lớp $\bar{c}$ của $c$ nằm trong $X_F$. Theo đồng nhất thức 4, không có $a \in X_F$ nào có $\bar\varphi(a) = \bar{c}$, vì khi đó vế phải sẽ bằng $0$ tại $a$. Vậy $\bar\varphi$ là đơn ánh và không là toàn ánh. Điều này không thể xảy ra với một tập hữu hạn. Vậy $\varphi$ là toàn ánh.

Điều ngược lại là sai. Ánh xạ $t \mapsto t^2 - t$ từ $\mathbb{A}^1$ đến $\mathbb{A}^1$ là toàn ánh, vì $k$ đóng đại số. Nó đưa $0$ và $1$ đến $0$.
:::

::: solution exr:avar-node-points
1. Chương trình cho $2$ điểm với $p = 2$ và $p - 1$ điểm với $p = 3, 5, 7, 11, 13, 17, 19, 23, 29, 31$. Theo @prop:avar-node-points các điểm trên $\mathbb{F}_p$ là các ảnh của các $t \in \mathbb{F}_p$: với một điểm có tọa độ trong $\mathbb{F}_p$ và $a \neq 0$, giá trị $t = b/a$ nằm trong $\mathbb{F}_p$, và gốc tọa độ đến từ $t = 1$. Chỉ gốc tọa độ đến từ nhiều hơn một $t$, đó là từ $1$ và $-1$. Với $p$ lẻ đây là hai giá trị, nên có $p - 1$ điểm. Với $p = 2$ chúng bằng nhau, và có $2$ điểm.
2. Với $p = 7$ có $6$ điểm khi $c = 1, 2, 4$ và $8$ điểm khi $c = 3, 5, 6$. Với $p = 11$ có $10$ điểm khi $c = 1, 3, 4, 5, 9$ và $12$ điểm khi $c = 2, 6, 7, 8, 10$. Quy tắc cho $p$ lẻ là: $p - 1$ điểm nếu $c$ là một bình phương trong $\mathbb{F}_p$, và $p + 1$ điểm nếu không.

Để chứng minh, cho $(a, b)$ là một điểm với $a \neq 0$, và $t = b/a$. Chia phương trình cho $a^2$, ta được $t^2 = a + c$. Vậy $a = t^2 - c$ và $b = ta$. Ngược lại, mỗi $t \in \mathbb{F}_p$ với $t^2 \neq c$ cho một điểm như vậy. Điểm duy nhất với $a = 0$ là gốc tọa độ. Nếu $c$ là một bình phương khác không thì hai giá trị của $t$ có $t^2 = c$, và có $(p - 2) + 1 = p - 1$ điểm. Nếu $c$ không là một bình phương thì có $p + 1$ điểm.
:::

::: solution exr:avar-lean
```lean
import Mathlib

open MvPolynomial

example (k : Type*) [Field k] :
    zeroLocus k (Ideal.span {(X 0 * X 1 : MvPolynomial (Fin 2) k)}) =
      zeroLocus k (Ideal.span {(X 0 : MvPolynomial (Fin 2) k)}) ∪
      zeroLocus k (Ideal.span {(X 1 : MvPolynomial (Fin 2) k)}) := by
  ext p
  simp [zeroLocus_span, mul_eq_zero]
```

Sau `ext p` mục tiêu là một phát biểu về một điểm. Bổ đề `zeroLocus_span` biến quan hệ thuộc thành các điều kiện $p_0p_1 = 0$ và $p_0 = 0$ hoặc $p_1 = 0$, và `mul_eq_zero` nói rằng chúng tương đương. Chứng minh đúng trên mọi trường.
:::
