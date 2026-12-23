---
title: "Không gian CAT(0)"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/02-catz-definition.md
source_hash: "16e8a5b3"
translator: agent
reviewed_by: ""
---

::: definition def:catz-space (Không gian CAT(0))
Một tam giác trong một không gian trắc địa $X$ là mảnh nếu $d(u, v) \leq |\bar u - \bar v|$ với mọi điểm $u, v$ trên các cạnh của nó và các điểm so sánh $\bar u, \bar v$ của chúng. Một **không gian CAT(0)** là một không gian trắc địa trong đó mỗi tam giác đều mảnh.
:::

Tên gọi này là của Gromov. Các chữ cái viết tắt cho Cartan, Alexandrov và Toponogov, và $0$ là độ cong của mặt phẳng. Tam giác mảnh (thin) không phải là tam giác mỏng (slim) của @def:hypg-slim: ở đây không có hằng số $\delta$ nào, và các tam giác phẳng có kích thước tùy ý đều được phép. Để kiểm tra định nghĩa, chỉ cần một đỉnh và một trung điểm (@fig:catz-cn).

::: figure fig:catz-cn {fig=g17-catz-cn width=0.95}
Một tam giác trong mô hình đĩa của $\mathbb{H}^2$ và tam giác so sánh của nó. Trung tuyến $[p, m]$ ở bên trái ngắn hơn trung tuyến ở bên phải. Bất đẳng thức CN so sánh bình phương của nó với bình phương của các cạnh.
:::

::: proposition prop:catz-cn (Bất đẳng thức CN)
Với một không gian trắc địa $X$, các phát biểu sau là tương đương.

1. Không gian $X$ là một không gian CAT(0).
2. Với mỗi $p \in X$ và mỗi đường trắc địa $c \colon [0, L] \to X$, hàm $s \mapsto d(p, c(s))^2 - s^2$ là lồi.
3. Với mọi $p, x, y \in X$ và mỗi trung điểm $m$ của một đường trắc địa $[x, y]$, ta có
$$ d(p, m)^2 \leq \tfrac12 d(p, x)^2 + \tfrac12 d(p, y)^2 - \tfrac14 d(x, y)^2 . $$ {#eq:catz-cn}
:::

::: proof
Với $s = (1 - t)a + tb$, ta có $s^2 = (1 - t)a^2 + tb^2 - t(1 - t)(a - b)^2$. Vậy phát biểu 2 nói rằng với mỗi điểm $z$ ở tỉ lệ $t$ của một đường trắc địa $[x, y]$, ta có
$$ d(p, z)^2 \leq (1 - t)\, d(p, x)^2 + t\, d(p, y)^2 - t(1 - t)\, d(x, y)^2 . $$ {#eq:catz-fraction}
Theo @eq:catz-stewart, vế phải là $|\bar p - \bar z|^2$. Vậy 1 kéo theo 2, và 2 kéo theo 3 với $t = \frac12$.

*Từ 3 suy ra 2.* Theo 3, hàm $f(s) = d(p, c(s))^2 - s^2$ thỏa mãn $f(\frac{a+b}{2}) \leq \frac12 f(a) + \frac12 f(b)$. Bằng quy nạp theo $k$, ta được $f((1 - t)a + tb) \leq (1 - t)f(a) + tf(b)$ với mọi phân số $t = \frac{j}{2^k}$ trong $[0, 1]$. Vì $f$ liên tục, điều này đúng với mọi $t \in [0, 1]$.

*Từ 2 suy ra 1.* Cho $u$ và $v$ là các điểm trên các cạnh của một tam giác $p, x, y$. Nếu cả hai nằm trên một cạnh, thì $d(u, v) = |\bar u - \bar v|$. Vậy giả sử $u \in [p, x]$ và $v \in [p, y]$, với $u$ ở tỉ lệ $t$. Trước hết, $d(x, v) \leq |\bar x - \bar v|$ theo @eq:catz-fraction cho đỉnh $x$ và cạnh $[p, y]$. Tiếp theo, áp dụng @eq:catz-fraction cho điểm $v$ và đường trắc địa $[p, x]$, ta được
$$ d(u, v)^2 \leq (1 - t)\, d(v, p)^2 + t\, d(v, x)^2 - t(1 - t)\, d(p, x)^2 . $$
Nếu ta thay $d(v, x)$ bằng $|\bar v - \bar x|$, thì vế phải không nhỏ đi, và theo @eq:catz-stewart nó trở thành $|\bar u - \bar v|^2$.
:::

Bất đẳng thức @eq:catz-cn là **bất đẳng thức CN** của Bruhat và Tits. Trong mặt phẳng, nó là một đẳng thức. Chỉ cần tìm, với mọi $x, y$, một trung điểm $m$ thỏa mãn nó với mọi $p$. Thật vậy, nếu $m'$ là một trung điểm khác, thì $p = m'$ cho $d(m', m)^2 \leq 0$, nên $m' = m$.

Hệ quả sau đây thường được dùng. Cho $p, q, r, s \in X$, và cho $m$ là trung điểm của $[p, r]$. Khi đó $d(q, s)^2 \leq (d(q, m) + d(m, s))^2 \leq 2d(q, m)^2 + 2d(m, s)^2$, và khi áp dụng bất đẳng thức CN cho $q$ và cho $s$, ta được
$$ d(p, r)^2 + d(q, s)^2 \leq d(p, q)^2 + d(q, r)^2 + d(r, s)^2 + d(s, p)^2 . $$ {#eq:catz-four-points}
Với một hình bình hành trong mặt phẳng, ta có dấu bằng.

::: proposition prop:catz-geodesics (Đường trắc địa trong không gian CAT(0))
Cho $X$ là một không gian CAT(0).

1. Hai điểm bất kỳ $x, y$ được nối với nhau bởi chỉ một đường trắc địa $[x, y]$.
2. Cho $z$ và $z'$ là các điểm ở tỉ lệ $t$ của $[x, y]$ và của $[x', y']$. Khi đó
$$ d(z, z') \leq (1 - t)\, d(x, x') + t\, d(y, y') . $$ {#eq:catz-convex}
3. Vậy $z$ phụ thuộc liên tục vào $x$, $y$ và $t$, các hình cầu là lồi, và $X$ co rút được.
4. Cho $I$ là một khoảng, và cho $c \colon I \to X$ là một đường trắc địa địa phương: mỗi $s \in I$ có một lân cận trong $I$ mà trên đó $c$ bảo toàn khoảng cách. Khi đó $c$ bảo toàn mọi khoảng cách.
:::

::: proof
1. Cho $c$ và $c'$ là các đường trắc địa từ $x$ đến $y$. Tam giác với đỉnh $p = c'(s)$ và cạnh $c$ có tam giác so sánh là một đoạn thẳng. Trong đó $p$ và $c(s)$ có cùng một điểm so sánh, nên $c'(s) = c(s)$.
2. Với $x = x'$, hai điểm này nằm trên hai cạnh của tam giác $x, y, y'$. Khoảng cách giữa các điểm so sánh của chúng là $t\,d(y, y')$. Trường hợp tổng quát suy ra bằng cách dùng một đường chéo (@exr:catz-convex-distance).
3. Khẳng định đầu tiên suy ra từ @eq:catz-convex. Với $x' = y' = p$, bất đẳng thức này cho $d(z, p) \leq \max(d(x, p), d(y, p))$, nên $B(p, r)$ là lồi. Cố định $o \in X$, và cho $(x, t)$ ứng với điểm ở tỉ lệ $t$ của $[o, x]$. Đây là một phép đồng luân từ một ánh xạ hằng đến ánh xạ đồng nhất.
4. Chỉ cần xét $I = [0, L]$. Cho $b$ là số lớn nhất sao cho $c$ bảo toàn khoảng cách trên $[0, b]$. Giả sử $b < L$. Ta có $b > 0$, và $c$ bảo toàn khoảng cách trên $[b - \epsilon, b + \epsilon]$ với một $\epsilon > 0$ nào đó thỏa mãn $\epsilon < b$ và $b + \epsilon \leq L$. Theo @prop:catz-cn, hàm $f(s) = d(c(0), c(s))^2 - s^2$ là lồi trên khoảng này. Nó bằng $0$ với $s \leq b$, nên $f(s) \geq 0$ với $s > b$. Do đó $d(c(0), c(b + \epsilon)) \geq b + \epsilon$. Với $0 \leq s \leq s' \leq b + \epsilon$, xét ba đoạn của $c$. Khoảng cách giữa hai đầu mút của chúng lần lượt không quá $s$, $s' - s$ và $b + \epsilon - s'$, vì $c$ là một đường trắc địa địa phương. Tổng của ba khoảng cách này ít nhất là $b + \epsilon$, nên cả ba bất đẳng thức đều là đẳng thức, và $d(c(s), c(s')) = s' - s$. Điều này mâu thuẫn với cách chọn $b$.
:::

Một tập $C \subseteq X$ là lồi nếu $[x, y] \subseteq C$ với mọi $x, y \in C$. Theo phần 2, với hai đường trắc địa bất kỳ có cùng một khoảng tham số, hàm $s \mapsto d(c(s), c'(s))$ là lồi.

::: proposition prop:catz-examples (Các ví dụ)
Các không gian sau là CAT(0).

1. Một không gian vectơ thực với một tích trong. Vậy $E^n$ và mỗi không gian Hilbert thực là CAT(0).
2. Một cây với các cạnh có độ dài $1$, kể cả khi có vô hạn cạnh gặp nhau tại một đỉnh.
3. Mặt phẳng hyperbolic $\mathbb{H}^2$.
4. Tích $X \times Y$ của hai không gian CAT(0) với khoảng cách $d((x, y), (x', y'))^2 = d(x, x')^2 + d(y, y')^2$.
:::

::: proof
1. Các đoạn thẳng là các đường trắc địa, và @eq:catz-stewart đúng trong mỗi không gian tích trong với cùng chứng minh đó. Trường hợp $t = \frac12$ của nó là @eq:catz-cn với dấu bằng, cho trung điểm $m = \frac{x + y}{2}$.
2. Hai điểm $x, y$ được nối với nhau bởi đúng một đường đi không quay lui, và đó là đường trắc địa. Cho $o$ là điểm chung cuối cùng của các đường đi từ $p$ đến $x$ và từ $p$ đến $y$. Đặt $a = d(p, o)$, $b = d(x, o)$ và $c = d(y, o)$, với $b \geq c$. Trung điểm $m$ của $[x, y]$ nằm trên $[x, o]$ và cách $o$ một khoảng $\frac{b - c}{2}$. Vậy $d(p, m) = a + \frac{b - c}{2}$, và
$$ \tfrac12(a + b)^2 + \tfrac12(a + c)^2 - \tfrac14(b + c)^2 - \bigl( a + \tfrac{b - c}{2} \bigr)^2 = 2ac \geq 0 . $$
3. Cho một tam giác trong $\mathbb{H}^2$ có các cạnh $a, b, c$ và góc $\gamma$ đối diện với $c$. Ta khẳng định $c^2 \geq a^2 + b^2 - 2ab\cos\gamma$. Hàm $\varphi(w) = \cosh\sqrt w = \sum_{k \geq 0} \frac{w^k}{(2k)!}$ là tăng và lồi với $w \geq 0$. Vậy $h(s) = \varphi(a^2 + b^2 - 2abs)$ là lồi với $s \in [-1, 1]$. Tại hai đầu mút, nó có các giá trị $h(\pm 1) = \cosh(a \mp b) = \cosh a \cosh b \mp \sinh a \sinh b$. Một hàm lồi nằm dưới dây cung của nó. Với $s = \cos\gamma$ và @eq:qiso-cosine, ta có
$$ \varphi(a^2 + b^2 - 2ab\cos\gamma) \leq \cosh a \cosh b - \cos\gamma \sinh a \sinh b = \cosh c = \varphi(c^2) , $$
và từ đó suy ra khẳng định trên, vì $\varphi$ là hàm tăng. Bây giờ cho $m$ là trung điểm của $[x, y]$, và cho $\gamma$ là góc giữa $[m, p]$ và $[m, x]$. Góc giữa $[m, p]$ và $[m, y]$ là $\pi - \gamma$. Ta cộng hai khẳng định cho các tam giác $p, m, x$ và $p, m, y$. Các hạng tử chứa $\cos\gamma$ triệt tiêu, và ta được @eq:catz-cn.
4. Lấy hai đường trắc địa có độ dài $a$ và $b$, chạy với các tốc độ không đổi $\frac{a}{L}$ và $\frac{b}{L}$, trong đó $L = \sqrt{a^2 + b^2} > 0$. Chúng tạo thành một đường trắc địa của $X \times Y$. Vậy các trung điểm $m$ của $[x, x']$ và $n$ của $[y, y']$ cho một trung điểm $(m, n)$. Tổng của các bất đẳng thức CN cho $X$ và cho $Y$ là bất đẳng thức CN cho $(m, n)$.
:::

Vậy tích của hai cây và tích của một cây với một đường thẳng là CAT(0). Một đường tròn, một mặt cầu và mặt phẳng với chuẩn max không phải là CAT(0), vì có những điểm được nối với nhau bởi nhiều hơn một đường trắc địa.

::: check chk:catz-definition
1. Với những điểm $p, x, y$ nào của một cây thì @eq:catz-cn là một đẳng thức?
2. Cho $x, y$ là các điểm của một không gian CAT(0) với $d(x, y) = 2$, và giả sử $d(p, x) \leq 1.1$ và $d(p, y) \leq 1.1$. Điểm $p$ có thể cách trung điểm của $[x, y]$ xa nhất là bao nhiêu?
:::
