---
title: "Số giao"
source: content/G7-algebraic-varieties/07-bezout-theorem/02-bzt-number.md
source_hash: "4a2fa237"
translator: agent
reviewed_by: ""
---


## Định nghĩa

Ở gần một điểm chung $p$ hai đường cong $f = 0$ và $g = 0$ có một vành riêng của chúng: vành địa phương của mặt phẳng tại $p$, modulo $f$ và $g$. Với parabol $f = y - x^2$ và đường thẳng $g = y$ vành này là $k[x]/(x^2)$, có số chiều $2$ trên $k$. Với $g = y - x$ nó là $k$, có số chiều $1$. Ta lấy số chiều này làm số cần tìm.

Cho $\mathcal{O}_p = \mathcal{O}_{\mathbb{P}^2, p}$ là vành địa phương của mặt phẳng tại $p$. Một dạng $F$ bậc $d$ không phải là một hàm, nhưng $F/L^d$ nằm trong $\mathcal{O}_p$ nếu $L$ là một dạng tuyến tính với $L(p) \ne 0$. Một cách chọn khác $L'$ nhân $F/L^d$ với phần tử khả nghịch $(L/L')^d$. Vậy với các dạng khác không $F$ và $G$ bậc $d$ và $e$ iđêan
$$ (F, G)_p = \left( \frac{F}{L^d}, \frac{G}{L^e} \right) \subseteq \mathcal{O}_p $$
không phụ thuộc vào $L$.

::: definition def:bzt-number (Số giao)
Cho $F$ và $G$ là các dạng khác không trong $k[x, y, z]$ và $p \in \mathbb{P}^2$. Cho phép các nhân tử bội và các nhân tử chung. Ta định nghĩa **số giao của hai đường cong phẳng** $F$ và $G$ tại $p$ là
$$ i_p(F, G) = \dim_k \mathcal{O}_p/(F, G)_p , $$
một số nguyên $\ge 0$ hoặc $\infty$. Với các đa thức khác không $f, g \in k[x, y]$ và $p \in \mathbb{A}^2$ ta đặt $i_p(f, g) = \dim_k \mathcal{O}_{\mathbb{A}^2, p}/(f, g)$.
:::

::: lean def:bzt-number
:::

Hai cách định nghĩa khớp nhau. Nếu $p = [a : b : 1]$, lấy $L = z$. Khi đó $\mathcal{O}_p$ là địa phương hóa của $k[x, y]$ tại iđêan tối đại của $(a, b)$ (@prop:mrat-local-ring), và $F/z^d$ là khử thuần nhất hóa $f = F(x, y, 1)$. Vậy $i_p(F, G) = i_{(a, b)}(f, g)$, và điều tương tự đúng trong các phần afin khác. Một phép đổi tọa độ $T$ của $\mathbb{P}^2$ cho một đẳng cấu $\mathcal{O}_{T(p)} \to \mathcal{O}_p$, $u \mapsto u \circ T$. Nó đưa $(F, G)_{T(p)}$ đến $(F \circ T, G \circ T)_p$. Vậy số này không phụ thuộc vào tọa độ.

Với một đường thẳng ta đã biết số này. Cho $f = y$ và $p = (a, 0)$. Khi đó $\mathcal{O}_p/(y, g)$ là thương của $k[x]_{(x - a)}$ theo $g(x, 0)$, và do đó
$$ i_{(a, 0)}(y, g) = \text{cấp của không điểm của } g(x, 0) \text{ tại } x = a , $$ {#eq:bzt-line}
bằng $\infty$ nếu $g(x, 0) = 0$. Sau một phép đổi tọa độ, đây là số của @prop:pcrv-lines cho một đường thẳng bất kỳ.

::: proposition prop:bzt-finite (Khi nào số giao bằng không hoặc vô hạn) {lean="none: the Lean files define the intersection number as a dimension over k, but its finiteness needs the Nullstellensatz for the ideal (f, g) in the local ring, which Mathlib does not give as a short proof"}
Cho $F$ và $G$ là các dạng khác không trong $k[x, y, z]$ và $p \in \mathbb{P}^2$.

1. $i_p(F, G) = 0$ khi và chỉ khi $F(p) \ne 0$ hoặc $G(p) \ne 0$.
2. $i_p(F, G)$ hữu hạn khi và chỉ khi $F$ và $G$ không có nhân tử bất khả quy chung nào triệt tiêu tại $p$.
:::

::: proof
Cho $p$ là gốc tọa độ của một phần afin, với $f$ và $g$ là các khử thuần nhất hóa. Đặt $\mathcal{O} = k[x, y]_{(x, y)}$ với iđêan tối đại $\mathfrak{m} = (x, y)\mathcal{O}$. Một nhân tử bất khả quy của $F$ triệt tiêu tại $p$ trở thành một nhân tử bất khả quy của $f$ triệt tiêu tại gốc tọa độ, và ngược lại (@lem:pvar-homogenization).

*Phần 1.* Vành thương bằng $0$ khi và chỉ khi $(f, g) = \mathcal{O}$. Trong một vành địa phương điều này nghĩa là $f$ hoặc $g$ khả nghịch, tức là khác $0$ tại gốc tọa độ.

*Phần 2, có một nhân tử chung.* Cho $h$ là một nhân tử bất khả quy chung với $h(0, 0) = 0$, và giả sử $\mathcal{O}/(f, g)$ có số chiều hữu hạn $N$. Khi đó vành thương $M = \mathcal{O}/(h)$ của nó có số chiều nhiều nhất $N$. Theo bổ đề Nakayama (@thm:jrad-nakayama) xích $M \supseteq \mathfrak{m}M \supseteq \mathfrak{m}^2M \supseteq \cdots$ là ngặt cho đến khi nó đạt tới $0$. Vậy $\mathfrak{m}^NM = 0$, và $x^N$ và $y^N$ nằm trong $h\mathcal{O}$. Nhân với một mẫu chung: $ux^N = ha$ với các đa thức $u$ và $a$, và $u(0, 0) \ne 0$. Đa thức bất khả quy $h$ không chia hết $u$, vậy nó chia hết $x$. Tương tự nó chia hết $y$. Điều này không thể xảy ra.

*Phần 2, không có nhân tử chung.* Viết $f = cf_1$ và $g = cg_1$, trong đó $c$ là một ước chung lớn nhất của $f$ và $g$. Theo giả thiết $c(0, 0) \neq 0$. Vậy $c$ khả nghịch trong $\mathcal{O}$ và $(f, g)\mathcal{O} = (f_1, g_1)\mathcal{O}$. Tập $V(f_1, g_1)$ hữu hạn (@prop:avar-plane-closed). Chọn một đa thức $u$ với $u(0, 0) \neq 0$ triệt tiêu tại các điểm của $V(f_1, g_1)$ khác gốc tọa độ. Khi đó $ux$ và $uy$ triệt tiêu trên $V(f_1, g_1)$. Theo Nullstellensatz (@thm:avar-dictionary) có $N$ với $(ux)^N, (uy)^N \in (f_1, g_1)$. Vì $u$ khả nghịch trong $\mathcal{O}$, cả $x^N$ và $y^N$ đều nằm trong $(f, g)\mathcal{O}$.

Vậy $\mathcal{O}/(f, g)$ là một vành thương của $\mathcal{O}/(x^N, y^N)$. Trong $k[x, y]/(x^N, y^N)$ mỗi đa thức có hạng tử tự do khác không đều khả nghịch, vì nó là một hằng số cộng với một phần tử lũy linh. Do đó vành này đã là $\mathcal{O}/(x^N, y^N)$. Số chiều của nó là $N^2$.
:::

## Đếm các đơn thức

::: example ex:bzt-cusp-node (Một điểm lùi và một điểm nút)
Cho $F = y^2z - x^3$ và $G = y^2z - x^3 - x^2z$. Tại gốc tọa độ ta có $g - f = -x^2$, vậy iđêan là
$$ (y^2 - x^3, x^2) = (y^2, x^2) . $$
Vành thương có cơ sở $1, x, y, xy$, và số giao là $4$.

Tại một điểm chung $x^2z = 0$. Nếu $z = 0$ thì $x = 0$ theo $F = 0$. Vậy điểm chung duy nhất còn lại là $q = [0 : 1 : 0]$. Trong phần $y = 1$ các phương trình là $z = x^3$ và $z = x^3 + x^2z$. Iđêan là $(z - x^3, x^2z) = (z - x^3, x^5)$, và vành thương là $k[x]/(x^5)$. Vậy $i_q(F, G) = 5$, và $4 + 5 = 9 = 3 \cdot 3$. Điều này đúng trong mọi đặc số (@fig:bzt-cusp-node).
:::

::: figure fig:bzt-cusp-node {fig=g7-bzt-cusp-node width=0.95}
Điểm lùi $y^2 = x^3$ và điểm nút $y^2 = x^3 + x^2$ (nét đứt) trong hai phần afin của mặt phẳng. Bên trái là phần $z = 1$ với số $4$ tại gốc tọa độ, bên phải là phần $y = 1$ với số $5$ tại điểm $[0 : 1 : 0]$. Không phần nào cho thấy cả hai điểm.
:::

Nói chung một cơ sở gồm các đơn thức trông giống như một hình bậc thang. Một cặp thứ hai tại gốc tọa độ cho thấy điều đó: $f = y^2 - x^3$ và $g = x^2y$. Ở đây $y^2$ bằng $x^3$, và $x^5 = x^2y^2 = 0$ và $y^3 = x^3y = 0$. Vậy bảy đơn thức
$$ 1, \; x, \; x^2, \; x^3, \; x^4, \; y, \; xy $$
sinh ra vành thương như một không gian vectơ. Trong @sec:bzt-rules ta sẽ thấy rằng số giao là $7$, vậy chúng là một cơ sở (@fig:bzt-stairs).

::: figure fig:bzt-stairs {fig=g7-bzt-stairs width=0.85}
Ô ở cột $a$ và hàng $b$ ứng với $x^ay^b$. Các ô được tô cho một cơ sở của $\mathcal{O}/(f, g)$, bên trái với $(y^2 - x^3, x^2)$ và bên phải với $(y^2 - x^3, x^2y)$. Các đơn thức khác bằng $0$ trong vành thương hoặc bằng một đơn thức trong cơ sở, chẳng hạn $y^2 = x^3$ ở bên phải.
:::

::: check chk:bzt-number
1. Tính $i_p(y - x^2, y - x^3)$ tại $p = (0, 0)$ và tại $p = (1, 1)$.
2. Với những điểm $p$ nào thì $i_p(xy, xz)$ vô hạn?
:::
