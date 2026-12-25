---
title: "Lược đồ con đóng và phần tử lũy linh"
source: content/G13-schemes/02-spectrum-of-a-ring/05-aff-nilpotents.md
source_hash: "03cee3d8"
translator: agent
reviewed_by: ""
---

## Một iđêan cho một mảnh đóng

Một tập đóng của $\operatorname{Spec} A$ là $V(I)$ với một iđêan $I$ nào đó, và nhiều iđêan cho cùng một tập. Với điểm $0$ trên đường thẳng trên $k$, ta có thể lấy $(x)$, $(x^2)$ hoặc $(x^3)$. Xem như các vành, $k[x]/(x)$, $k[x]/(x^2)$ và $k[x]/(x^3)$ khác nhau. Vậy $\operatorname{Spec} A/I$ là một đối tượng mịn hơn tập đóng. Theo @cor:aff-duality, ánh xạ thương $A \to A/I$ cho một cấu xạ $i : \operatorname{Spec} A/I \to \operatorname{Spec} A$. Ta gọi $\operatorname{Spec} A/I$ cùng với cấu xạ này là *lược đồ con đóng của $\operatorname{Spec} A$ ứng với iđêan $I$*. Chương 4 đưa ra định nghĩa cho mọi lược đồ.

::: proposition prop:aff-closed (Lược đồ con đóng của một iđêan) {lean="none: thư viện này có tập đóng của phần 1, nhưng chưa có ánh xạ bó và tính chất phổ dụng"}
Cho $I$ là một iđêan của $A$, cho $X = \operatorname{Spec} A$, $Z = \operatorname{Spec} A/I$, và cho $i : Z \to X$ là cấu xạ của $A \to A/I$.

1. Ánh xạ $i$ là một phép đồng phôi từ $Z$ lên tập đóng $V(I)$.
2. Cấu xạ $i^\flat : \mathcal{O}_X \to i_\ast\mathcal{O}_Z$ là một toàn cấu các bó. Trên $D(a)$ nó là toàn ánh $A_a \to A_a/IA_a$.
3. Cho $T$ là một không gian vành địa phương, và cho $g : T \to X$ là cấu xạ của $\varphi : A \to \Gamma(T, \mathcal{O}_T)$. Khi đó $g$ phân tích được thành $i \circ h$ khi và chỉ khi $\varphi(I) = 0$, và trong trường hợp này $h$ là duy nhất.
4. Với các iđêan $I$ và $J$, cấu xạ $\operatorname{Spec} A/J \to X$ phân tích qua $\operatorname{Spec} A/I$ khi và chỉ khi $I \subseteq J$.
:::

::: proof
Phần 1 là phần 2 của @prop:prsp-functorial. Với phần 2, đồng cấu trên $D(a)$ là $A_a \to (A/I)_{\bar a}$ theo @cor:aff-duality, và $(A/I)_{\bar a} = A_a/IA_a$ theo @prop:lclz-operations. Nó là toàn ánh. Một cấu xạ các bó là toàn ánh trên mọi tập của một cơ sở thì là toàn ánh trên các thớ của bó. Với phần 3, ta dùng @thm:aff-adjunction cho $X$ và cho $Z$. Các cách phân tích $g$ qua $i$ là các cách phân tích $\varphi$ qua $A \to A/I$. Có một cách nếu $\varphi(I) = 0$, và không có cách nào trong trường hợp còn lại. Phần 4 là phần 3 với $T = \operatorname{Spec} A/J$, ở đó $\varphi : A \to A/J$ có hạt nhân $J$.
:::

Vậy các lược đồ con đóng của $\operatorname{Spec} A$ giữ lại iđêan, chứ không chỉ căn của nó. Iđêan càng lớn thì lược đồ con càng nhỏ. Trong số các lược đồ con đóng có tập điểm $V(I)$, có một lược đồ con nhỏ nhất. Nó ứng với iđêan $\operatorname{rad}(I)$, và nó là lược đồ con duy nhất có vành không chứa phần tử lũy linh nào ngoài $0$.

## Các điểm có hướng

::: definition def:aff-thickening (Số đối ngẫu và phép làm dày vô cùng bé)
Vành **các số đối ngẫu** trên một vành $R$ là $R[\varepsilon] = R[x]/(x^2)$, trong đó $\varepsilon$ là lớp của $x$. Vậy $\varepsilon^2 = 0$, và mỗi phần tử là $a + b\varepsilon$ với $a, b \in R$ duy nhất.

Cho $I$ là một iđêan lũy linh của một vành $A$, tức là $I^n = 0$ với một $n \ge 1$ nào đó. Khi đó $\operatorname{Spec} A$ là một **phép làm dày vô cùng bé** của lược đồ con đóng $\operatorname{Spec} A/I$ của nó. Nó là một phép làm dày *cấp một* nếu $I^2 = 0$.
:::

::: lean def:aff-thickening
:::

Một iđêan lũy linh nằm trong mỗi iđêan nguyên tố, nên $V(I) = \operatorname{Spec} A$. Một lược đồ con đóng và phép làm dày của nó có cùng các điểm và cùng các tập mở, và chúng chỉ khác nhau ở các hàm. Các lược đồ $\operatorname{Spec} k[\varepsilon]$ và $\operatorname{Spec}\mathbb{Z}/9$ là các phép làm dày cấp một của $\operatorname{Spec} k$ và $\operatorname{Spec}\mathbb{F}_3$, với các iđêan $(\varepsilon)$ và $(3)$. Vành $\mathbb{Z}/9$ không có dạng $k[\varepsilon]$. Nếu có thì trường $k$ phải là trường thặng dư $\mathbb{F}_3$, và khi đó $3 = 0$ trong $k[\varepsilon]$. Nhưng $3 \ne 0$ trong $\mathbb{Z}/9$.

::: example ex:aff-thickenings (Các phép làm dày của một điểm)
1. *Trên đường thẳng.* Lược đồ con đóng $\operatorname{Spec} k[x]/(x^n)$ của đường thẳng có một điểm. Thu hẹp của một đa thức $c_0 + c_1x + c_2x^2 + \dots$ lên nó là $c_0 + \dots + c_{n - 1}x^{n - 1}$. Đây là đa thức Taylor có bậc nhiều nhất $n - 1$.
2. *Trong mặt phẳng.* Cho $\mathfrak{m} = (x, y) \subseteq k[x, y]$. Vành $k[x, y]/\mathfrak{m}^2$ có cơ sở $1, x, y$, và thu hẹp của $F$ lên phổ của vành này là
$$ F(0, 0) + F_x(0, 0) \, x + F_y(0, 0) \, y . $$
Phép làm dày này nhớ giá trị tại gốc tọa độ và mọi đạo hàm cấp một.
3. *Một hướng.* Cho $(u, v) \ne (0, 0)$ trong $k^2$. Đồng cấu $k[x, y] \to k[\varepsilon]$ với $x \mapsto u\varepsilon$, $y \mapsto v\varepsilon$ là toàn ánh. Hạt nhân của nó chứa $\mathfrak{m}^2$ và dạng tuyến tính $vx - uy$. Vậy nó cho một lược đồ con đóng $\operatorname{Spec} k[\varepsilon]$ bên trong phép làm dày ở phần 2. Thu hẹp của $F$ lên đó là $F(0, 0) + (uF_x(0, 0) + vF_y(0, 0)) \varepsilon$, gồm một giá trị và một đạo hàm theo hướng $(u, v)$. Phép làm dày ở phần 2 chứa một lược đồ con như vậy cho mỗi đường thẳng qua gốc tọa độ (@fig:aff-thickening).
:::

::: figure fig:aff-thickening {fig=g13-aff-thickening width=0.95}
Trái: điểm $0$ trên đường thẳng và hai phép làm dày của nó, cùng với các vành. Phải: một điểm trong mặt phẳng, phép làm dày cấp một của nó, và ba lược đồ con đóng $\operatorname{Spec} k[\varepsilon]$ trong đó. Mọi lược đồ ở bên trái có cùng một không gian, nên kích thước của một thanh biểu thị vành.
:::

Vậy một cấu xạ từ $\operatorname{Spec} k[\varepsilon]$ đến một lược đồ chắc hẳn là một điểm cùng với một vectơ tiếp xúc. Với đường thẳng afin trên một trường đóng đại số $k$, điều này được chứng tỏ trong @ex:lrs-tangent cho các cấu xạ $k$-tuyến tính.

## Một đường thẳng với một điểm nhúng

Các hàm lũy linh có thể chỉ sống trên một phần của một không gian.

::: example ex:aff-embedded (Ba iđêan với cùng một tập không điểm)
Trong mặt phẳng trên $k$, xét các iđêan
$$ (x^2) \subseteq (x^2, xy) \subseteq (x) . $$
Một iđêan nguyên tố chứa $x^2$ thì chứa $x$, nên cả ba tập đóng đều là đường thẳng $x = 0$. Các lược đồ con đóng thì khác nhau (@fig:aff-embedded).

1. Vành $k[x, y]/(x) = k[y]$ là vành của đường thẳng.
2. Vành $k[x, y]/(x^2)$ có cơ sở $y^j, xy^j$ với $j \ge 0$. Một hàm $F$ thu hẹp thành $F(0, y) + F_x(0, y) \, x$. Đây là một đường thẳng với một hướng tại mỗi điểm.
3. Vành $A = k[x, y]/(x^2, xy)$ có cơ sở $x, 1, y, y^2, \dots$. Một hàm thu hẹp thành $F(0, y) + F_x(0, 0) \, x$. Vậy chỉ tại gốc tọa độ ta mới thấy hướng.

Trong $A$ hàm $x$ khác $0$, nhưng $xy = 0$. Trên $D(y)$ phần tử $y$ là một phần tử khả nghịch, nên $x$ là $0$ trong $A_y$. Do đó $x$ là $0$ trên đường thẳng bỏ đi gốc tọa độ. Giá của $x$ (@prop:lrs-support) là gốc tọa độ, và $\operatorname{Spec} A$ là đường thẳng với một điểm được làm dày trên đó. Bên ngoài điểm này, mọi hàm lũy linh đều bằng không: $A_y = k[y]_y$.
:::

::: figure fig:aff-embedded {fig=g13-aff-embedded width=0.95}
Ba lược đồ con đóng của mặt phẳng có cùng các điểm, đó là đường thẳng $x = 0$. Trái: đường thẳng. Giữa: iđêan $(x^2, xy)$ cho đường thẳng với một điểm được làm dày. Phải: iđêan $(x^2)$ làm dày đường thẳng tại mọi điểm. Một mũi tên biểu thị một đạo hàm mà một hàm trên lược đồ con nhớ được.
:::

## Giao nhớ sự tiếp xúc

Với hai tập đóng ta có $V(I) \cap V(J) = V(I + J)$. Vậy iđêan $I + J$ là ứng viên tự nhiên cho giao của hai lược đồ con đóng. Phần 3 của @prop:aff-closed khẳng định điều này. Một cấu xạ đến $X$ phân tích qua cả hai lược đồ con khi và chỉ khi $\varphi(I) = 0$ và $\varphi(J) = 0$, tức là khi $\varphi(I + J) = 0$. Ta gọi $\operatorname{Spec} A/(I + J)$ là *giao theo nghĩa lược đồ* của hai lược đồ con đó.

::: example ex:aff-tangent-line (Một parabol và các đường thẳng của nó)
Cho $k$ là một trường, cho $I = (y - x^2)$, và cho $J = (y - mx)$ là iđêan của một đường thẳng qua gốc tọa độ với hệ số góc $m \in k$. Khi đó
$$ k[x, y]/(I + J) = k[x]/(x^2 - mx) = k[x]/\big( x(x - m) \big) . $$
Nếu $m \ne 0$ thì vành này là $k \times k$ theo @thm:rcrt-crt, và giao gồm hai điểm $(0, 0)$ và $(m, m^2)$. Nếu $m = 0$ thì nó là $k[\varepsilon]$, một điểm có một hướng. Xem như các tập, các giao khác nhau. Xem như các lược đồ, chúng tạo thành một họ: số chiều trên $k$ là $2$ với mỗi $m$.

Thu hẹp của một hàm $F$ lên giao ứng với $m = 0$ là $F(0, 0) + F_x(0, 0)\varepsilon$. Vậy lược đồ nhớ hướng $(1, 0)$ của tiếp tuyến chung.
:::

Điều tương tự đúng trên $\mathbb{Z}$. Giao của các đường cong $x^2 + 1 = 0$ và $2x - 1 = 0$ trong đường thẳng afin trên $\mathbb{Z}$ có vành $\mathbb{Z}[x]/(x^2 + 1, 2x - 1)$. Trong vành này $5 = 4(x^2 + 1) - (2x + 1)(2x - 1) = 0$, và khi đó $x = 6x = 3 \cdot 2x = 3$. Vậy vành là $\mathbb{Z}/5$, và các đường cong gặp nhau tại đúng một điểm $(5, x - 3)$, không tiếp xúc.

::: check chk:aff-nilpotents
1. Sắp thứ tự theo bao hàm các lược đồ con đóng của $\operatorname{Spec}\mathbb{Z}$ ứng với $(4)$, $(6)$, $(12)$ và $(2)$.
2. Những đa thức $F \in k[x, y]$ nào thu hẹp thành $0$ trên $\operatorname{Spec} k[x, y]/(x^2, xy)$?
3. Tìm giao của đường tròn $x^2 + y^2 = 1$ với đường thẳng $y = 1$ như một lược đồ, trên một trường $k$.
4. Lược đồ $\operatorname{Spec}\mathbb{Z}/12$ có phải là một phép làm dày vô cùng bé của $\operatorname{Spec}\mathbb{Z}/6$ không? Nó có phải là một phép làm dày vô cùng bé của $\operatorname{Spec}\mathbb{Z}/4$ không?
:::
