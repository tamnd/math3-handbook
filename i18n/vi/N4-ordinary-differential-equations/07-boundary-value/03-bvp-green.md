---
title: "Hàm Green"
source: content/N4-ordinary-differential-equations/07-boundary-value/03-bvp-green.md
source_hash: "1519b0ad"
translator: agent
reviewed_by: ""
---

Trong trường hợp thứ nhất của định lý luân phiên, mỗi vế phải $g$ có đúng một nghiệm $y$, và $y$ phụ thuộc tuyến tính vào $g$. Mục này viết ánh xạ tuyến tính đó thành một toán tử tích phân, với một nhân được dựng từ hai nghiệm của phương trình thuần nhất.

## Cách dựng

Cho $L y = y'' + p y' + q y$ với $p$, $q$ liên tục trên $[a, b]$, và cho các điều kiện là tách và thuần nhất:
$$ B_a y = \alpha_0 \, y(a) + \alpha_1 \, y'(a) = 0 , \qquad B_b y = \beta_0 \, y(b) + \beta_1 \, y'(b) = 0 . $$ {#eq:bvp-homogeneous-conditions}
Dữ kiện khác không $\gamma_a$, $\gamma_b$ không làm mất tính tổng quát: nếu $w$ là một hàm $C^2$ bất kỳ với $B_a w = \gamma_a$ và $B_b w = \gamma_b$, thì $y - w$ là nghiệm của một bài toán với vế phải $g - L w$ và các điều kiện thuần nhất.

::: definition def:bvp-green (Hàm Green)
Giả sử bài toán thuần nhất $L y = 0$ với @eq:bvp-homogeneous-conditions chỉ có nghiệm $y = 0$. Một **hàm Green** của bài toán là một hàm liên tục $G$ trên hình vuông $[a, b] \times [a, b]$ sao cho với mỗi $g$ liên tục, nghiệm của $L y = g$ với @eq:bvp-homogeneous-conditions là
$$ y(t) = \int_a^b G(t, s) \, g(s) \, ds . $$ {#eq:bvp-green-integral}
:::

::: lean def:bvp-green
:::

Có nhiều nhất một hàm $G$ như vậy. Nếu $G_1$ và $G_2$ đều có tính chất này, thì với $t$ cố định, hàm liên tục $H(s) = G_1(t, s) - G_2(t, s)$ có $\int_a^b H g \, ds = 0$ với mỗi $g$ liên tục, và $g = H$ cho $\int_a^b H^2 \, ds = 0$, nên $H = 0$.

Để dựng $G$, cho $u$ là nghiệm của $L u = 0$ với $u(a) = \alpha_1$, $u'(a) = -\alpha_0$, và cho $v$ là nghiệm của $L v = 0$ với $v(b) = \beta_1$, $v'(b) = -\beta_0$. Khi đó $u \ne 0$ thỏa điều kiện tại $a$ và $v \ne 0$ thỏa điều kiện tại $b$. Nếu $u$ và $v$ phụ thuộc tuyến tính, $u$ sẽ thỏa cả hai điều kiện và là nghiệm của bài toán thuần nhất, điều đã bị loại trừ. Vậy định thức Wronski $W = u v' - u' v$ không có không điểm trên $[a, b]$, theo @def:lvar-wronskian và @thm:lvar-abel.

::: theorem thm:bvp-green (Hàm Green của một bài toán tách)
Dưới giả thiết của @def:bvp-green, với $u$, $v$ và $W$ như trên, hàm Green tồn tại và bằng
$$ G(t, s) = \begin{cases} \dfrac{u(t) \, v(s)}{W(s)} , & a \le t \le s \le b , \\[2ex] \dfrac{u(s) \, v(t)}{W(s)} , & a \le s \le t \le b . \end{cases} $$ {#eq:bvp-green-formula}
Với mỗi $s \in (a, b)$, hàm $t \mapsto G(t, s)$ là nghiệm của $L y = 0$ trên $[a, s]$ và trên $[s, b]$, thỏa cả hai điều kiện, liên tục tại $t = s$, và đạo hàm của nó nhảy một lượng $1$ tại đó:
$$ \partial_t G(s^+, s) - \partial_t G(s^-, s) = 1 . $$ {#eq:bvp-green-jump}
:::

::: proof
Hai công thức trùng nhau trên đường chéo, nên $G$ liên tục trên hình vuông. Với một $g$ liên tục, tích phân @eq:bvp-green-integral là
$$ y(t) = v(t) A(t) + u(t) B(t) , \qquad A(t) = \int_a^t \frac{u g}{W} \, ds , \qquad B(t) = \int_t^b \frac{v g}{W} \, ds . $$
Theo định lý cơ bản của giải tích $A' = u g / W$ và $B' = -v g / W$, nên
$$ y' = v' A + u' B + \frac{v u g - u v g}{W} = v' A + u' B . $$
Lấy đạo hàm lần nữa:
$$ y'' = v'' A + u'' B + \frac{v' u g - u' v g}{W} = v'' A + u'' B + g , $$
vì $u v' - u' v = W$. Với $L u = L v = 0$, điều này cho $L y = A \, L v + B \, L u + g = g$. Tại $t = a$ ta có $A(a) = 0$, nên $y(a) = B(a) u(a)$ và $y'(a) = B(a) u'(a)$, và $B_a y = B(a) \, B_a u = 0$. Tương tự, $B(b) = 0$ cho $B_b y = A(b) \, B_b v = 0$. Vậy $y$ là một nghiệm, và theo @thm:bvp-alternative nó là nghiệm duy nhất.

Với $s$ cố định, hàm $t \mapsto G(t, s)$ là một bội của $u$ trên $[a, s]$ và một bội của $v$ trên $[s, b]$, điều này cho phương trình và các điều kiện. Bước nhảy của đạo hàm tại $t = s$ là $\frac{u(s) v'(s) - u'(s) v(s)}{W(s)} = 1$.
:::

Nhân của phép biến thiên hằng số, @eq:lvar-green, bằng không với $s > t$: nghiệm của một bài toán giá trị ban đầu tại thời điểm $t$ chỉ phụ thuộc vào lực trước $t$. Hàm Green của một bài toán biên không bằng không ở phía nào của đường chéo. Một nguồn tại bất kỳ điểm nào của thanh đều làm thay đổi nhiệt độ tại mọi điểm.

Phần cuối của định lý cho một cách hiểu vật lý. Nếu $g$ tập trung gần $s$, với $\int g = 1$, thì $y$ gần với $G(\cdot, s)$. Vậy $G(\cdot, s)$ là đáp ứng với một nguồn đơn vị tại $s$: một nghiệm của phương trình thuần nhất ở cả hai phía của $s$ mà hệ số góc của nó nhảy một lượng $1$ tại $s$. Đây là ý tưởng của Green năm 1828, cho thế điện của một điện tích đơn vị gần một vật dẫn [@green1828].

## Sợi dây và thanh

Các bài toán từ vật lý thường được viết dưới dạng $-y'' + q y = g$, để một nguồn dương cho một nghiệm dương. Với một bài toán ở dạng này, ta cũng gọi $G$ là hàm Green của nó khi @eq:bvp-green-integral cho nghiệm của nó. Nó bằng $-1$ nhân với hàm Green của $y'' - q y$ từ @thm:bvp-green, và bước nhảy trong @eq:bvp-green-jump trở thành $-1$.

::: example ex:bvp-green-tent (Hàm Green của $-y''$)
Xét $-y'' = g$ trên $[0, 1]$ với $y(0) = y(1) = 0$. Với $L y = y''$, cách dựng cho $u = -t$ và $v = 1 - t$. Các thừa số hằng trong $u$ và $v$ không làm thay đổi @eq:bvp-green-formula, nên ta có thể lấy $u = t$ và $v = t - 1$, với định thức Wronski $W = t \cdot 1 - 1 \cdot (t - 1) = 1$. Hàm Green của $-y''$ bằng $-1$ nhân với @eq:bvp-green-formula:
$$ G_0(t, s) = \begin{cases} t (1 - s) , & t \le s , \\ s (1 - t) , & s \le t . \end{cases} $$ {#eq:bvp-green-tent}
Như một hàm của $t$, nó là một cái lều: nó tăng với hệ số góc $1 - s$ từ $0$ lên giá trị $s(1 - s)$ tại $t = s$, rồi giảm với hệ số góc $-s$ về $0$ tại $t = 1$. Với $g = 1$,
$$ \int_0^1 G_0(t, s) \, ds = (1 - t) \int_0^t s \, ds + t \int_t^1 (1 - s) \, ds = \frac{t (1 - t)}{2} , $$
chính là nhiệt độ của @ex:bvp-rod. Trên một khoảng $[a, b]$, hàm Green của $-y''$ là $G_0(t, s) = \frac{(t - a)(b - s)}{b - a}$ với $t \le s$ và $\frac{(s - a)(b - t)}{b - a}$ với $s \le t$, và $\int_a^b G_0(t, s) \, ds = \frac12 (t - a)(b - t)$.
:::

@fig:bvp-green cho thấy ba cái lều, và @fig:bvp-green-3d cho thấy $G_0$ trên toàn bộ hình vuông qua các đường mức của nó. Với thanh, $G_0(t, s)$ là nhiệt độ tại $t$ khi một đơn vị nhiệt đi vào tại điểm $s$. Với một sợi dây có lực căng đơn vị, nó là hình dạng của sợi dây dưới một tải điểm đơn vị tại $s$, điều này giải thích góc nhọn.

::: figure fig:bvp-green {fig=n4-bvp-green width=1.0}
Hàm Green $G_0(t, s)$ của $-y''$ trên $[0, 1]$ với $y(0) = y(1) = 0$, như một hàm của $t$ với $s = 0.2$, $0.5$ và $0.8$. Mỗi đồ thị là một cái lều với góc nhọn tại $t = s$, nơi độ cao của nó là $s(1 - s)$ và hệ số góc của nó giảm đi $1$.
:::

::: figure fig:bvp-green-3d {fig=n4-bvp-green-3d width=0.6}
Các đường mức $G_0(t, s) = c$ trên hình vuông đơn vị với $c = 0.02$, $0.06$, $0.1$, $0.15$, $0.2$ và $0.24$. Mỗi đường gồm hai hyperbol $t(1 - s) = c$ và $s(1 - t) = c$ gặp nhau tạo thành một góc nhọn trên đường chéo $t = s$, nơi $G_0$ có sống của nó. Hình đối xứng qua đường chéo, vì $G_0(t, s) = G_0(s, t)$.
:::

## Tính đối xứng

Nhân $G_0$ đối xứng theo $t$ và $s$. Lý do là dạng của toán tử. Một phương trình cấp hai ở dạng tự liên hợp khi nó được viết là
$$ L y = (P y')' + Q y , $$ {#eq:bvp-self-adjoint}
với $P$ thuộc lớp $C^1$ và $P \ne 0$ trên $[a, b]$, và $Q$ liên tục. Mỗi phương trình $y'' + p y' + q y = g$ có dạng này sau khi nhân với $P = e^{\int p}$. Với $y$ và $z$ thuộc lớp $C^2$, quy tắc tích cho đồng nhất thức Lagrange
$$ (L y) z - y (L z) = \big( P (y' z - y z') \big)' . $$ {#eq:bvp-lagrange}
Nếu $y$ và $z$ đều thỏa điều kiện tách tại $a$, các vectơ $(y(a), y'(a))$ và $(z(a), z'(a))$ phụ thuộc tuyến tính, như trong chứng minh của @prop:bvp-kernel-dimension, nên $y'(a) z(a) - y(a) z'(a) = 0$, và điều tương tự đúng tại $b$. Lấy tích phân @eq:bvp-lagrange cho
$$ \int_a^b (L y) \, z \, dt = \int_a^b y \, (L z) \, dt $$ {#eq:bvp-green-identity}
với mọi $y$, $z$ thỏa @eq:bvp-homogeneous-conditions. Với tích trong $\langle y, z \rangle = \int_a^b y z \, dt$, điều này nói rằng $L$ đối xứng trên không gian hàm này, như một [[symmetric-matrix|ma trận đối xứng]] hay một [[self-adjoint-operator|toán tử tự liên hợp]].

::: proposition prop:bvp-green-symmetric (Hàm Green đối xứng)
Cho $L$ ở dạng tự liên hợp @eq:bvp-self-adjoint, với các điều kiện tách @eq:bvp-homogeneous-conditions, và giả sử bài toán thuần nhất chỉ có nghiệm $y = 0$. Với $u$ và $v$ như trên, $C = P (u v' - u' v)$ là một hằng số khác không, và nghiệm của $L y = g$ với @eq:bvp-homogeneous-conditions là @eq:bvp-green-integral với
$$ G(t, s) = \frac{u\big( \min(t, s) \big) \, v\big( \max(t, s) \big)}{C} . $$
Đặc biệt, $G(t, s) = G(s, t)$.
:::

::: proof
Theo @eq:bvp-lagrange với $y = u$ và $z = v$, hàm $P (u' v - u v')$ có đạo hàm $(L u) v - u (L v) = 0$, nên $C$ là hằng số, và $C \ne 0$ vì $P \ne 0$ và $W \ne 0$. Chia cho $P$, phương trình $L y = g$ trở thành $y'' + \frac{P'}{P} y' + \frac{Q}{P} y = \frac{g}{P}$, phương trình này có cùng $u$, $v$ và $W$. Theo @thm:bvp-green, nghiệm của nó là
$$ y(t) = \int_a^b \frac{u(\min(t, s)) \, v(\max(t, s))}{W(s)} \, \frac{g(s)}{P(s)} \, ds , $$
và $W(s) P(s) = C$.
:::

::: lean prop:bvp-green-symmetric
:::

Ánh xạ $g \mapsto y$ là toán tử tích phân $\mathcal{G} g(t) = \int_a^b G(t, s) g(s) \, ds$ với một nhân liên tục. Theo @thm:asc-integral-operator, nó là một toán tử compact trên $C[a, b]$, và theo mệnh đề trên nó đối xứng: $\langle \mathcal{G} f, g \rangle = \langle f, \mathcal{G} g \rangle$. Như vậy bài toán biên $L y = g$ tương đương với $y = \mathcal{G} g$, và một bài toán $L y + \lambda y = g$ trở thành [[integral-equation|phương trình tích phân]] $y + \lambda \mathcal{G} y = \mathcal{G} g$ thuộc loại trong @def:cmap-integral-equation. Chương 8 xây dựng lý thuyết trị riêng trên toán tử này.

::: check chk:bvp-green
1. Dùng @eq:bvp-green-tent để giải $-y'' = t$ trên $[0, 1]$ với $y(0) = y(1) = 0$, và tìm $y(\frac12)$.
2. Viết hàm Green của $-y''$ trên $[0, 2]$ với các điều kiện Dirichlet, và kiểm tra bước nhảy của nó.
3. Hàm Green của $y'' + t y' = g$ trên $[0, 1]$, $y(0) = y(1) = 0$, có đối xứng không? $P$ bằng bao nhiêu?
:::
