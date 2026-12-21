---
title: Đồ thị và tập mức
source: content/G3-curves-and-surfaces/03-regular-surfaces/02-rsf-graphs-levels.md
source_hash: "c6a68ba9"
translator: agent
reviewed_by: ""
---

Kiểm tra ba điều kiện cho từng bản đồ một thì chậm. Hai định lý cho ngay phần lớn các mặt của cuốn sách này: một đồ thị là một mặt chính quy, và tập hợp nơi một hàm nhận một giá trị chính quy cũng vậy. Ngược lại, mọi mặt chính quy là một đồ thị gần mỗi điểm của nó. Điều này cho một phép kiểm tra chứng tỏ rằng mặt nón không phải là mặt chính quy tại đỉnh của nó.

## Đồ thị

::: theorem thm:rsf-graph (Đồ thị là mặt chính quy)
Cho $U \subseteq \mathbb{R}^2$ mở và cho $f \colon U \to \mathbb{R}$ trơn. Khi đó đồ thị $\{ (x, y, f(x, y)) : (x, y) \in U \}$ là một mặt chính quy, với một tham số hóa duy nhất $\mathbf{x}(u, v) = (u, v, f(u, v))$.
:::

::: proof
Đồ thị là $V \cap S$ với tập mở $V = U \times \mathbb{R}$ của $\mathbb{R}^3$, và $\mathbf{x}$ ánh xạ $U$ lên nó. Ánh xạ $\mathbf{x}$ trơn. Phép chiếu $\mathbf{g}(x, y, z) = (x, y)$ liên tục trên $V$ và đảo ngược $\mathbf{x}$, nên @lem:rsf-continuous-inverse cho điều kiện 2. Cuối cùng $\mathbf{x}_u = (1, 0, f_u)$ và $\mathbf{x}_v = (0, 1, f_v)$ độc lập, vì hai tọa độ đầu của chúng độc lập.
:::

::: lean thm:rsf-graph
:::

Điều tương tự đúng cho các đồ thị $x = f(y, z)$ và $y = f(x, z)$ trên các mặt phẳng tọa độ còn lại. Paraboloid $z = x^2 + y^2$ và mặt yên ngựa $z = xy$ là các mặt chính quy với một bản đồ.

## Tập mức

::: theorem thm:rsf-level-set (Tập mức của giá trị chính quy)
Cho $W \subseteq \mathbb{R}^3$ mở, cho $F \colon W \to \mathbb{R}$ trơn và cho $c$ là một [[regular-value|giá trị chính quy]] của $F$. Nếu tập $S = F^{-1}(c)$ khác rỗng thì nó là một mặt chính quy.
:::

::: proof
Cho $\mathbf{p} \in S$. Vì $c$ là một giá trị chính quy, $\nabla F(\mathbf{p}) \ne \mathbf{0}$. Giả sử $F_z(\mathbf{p}) \ne 0$; các trường hợp khác giống hệt sau khi đổi tên các tọa độ. Viết $\mathbf{p} = (a, b, d)$. Định lý hàm ẩn (@thm:implicit-function) với $n = 3$ và $m = 1$ cho một tập mở $U \ni (a, b)$ của $\mathbb{R}^2$, một tập mở $V \ni \mathbf{p}$ của $\mathbb{R}^3$ và một hàm trơn $\varphi \colon U \to \mathbb{R}$ với
$$ V \cap S = \{ (u, v, \varphi(u, v)) : (u, v) \in U \} . $$
Vậy $V \cap S$ là một đồ thị, và theo @thm:rsf-graph, ánh xạ $(u, v, \varphi(u, v))$ thỏa mãn ba điều kiện trên nó. Vì $V \cap S$ mở trong $S$, đây là một bản đồ của $S$ tại $\mathbf{p}$.
:::

::: example ex:rsf-quadrics (Ellipsoid và hyperboloid)
Với $a, b, c > 0$, ellipsoid
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1 $$
là $F^{-1}(1)$ với $F$ là đa thức ở vế trái. Gradient $2(x/a^2, y/b^2, z/c^2)$ của nó chỉ bằng $\mathbf{0}$ tại gốc tọa độ, nơi $F = 0$. Vậy $1$ là một giá trị chính quy, và ellipsoid là một mặt chính quy. Hyperboloid một tầng $x^2 + y^2 - z^2 = 1$ và hyperboloid hai tầng $-x^2 - y^2 + z^2 = 1$ là các mặt chính quy vì cùng lý do, với gradient $2(x, y, -z)$ hoặc số đối của nó. @fig:rsf-level-sets cho thấy ba mặt này.
:::

::: figure fig:rsf-level-sets {fig=g3-rsf-level-sets width=1.0}
Ba tập mức của các giá trị chính quy: ellipsoid $x^2/4 + y^2 + z^2/0.64 = 1$, hyperboloid một tầng $x^2 + y^2 - z^2 = 1$ và hyperboloid hai tầng $-x^2 - y^2 + z^2 = 1$.
:::

::: example ex:rsf-torus-level (Mặt xuyến)
Cho $0 < r < a$. [[torus|Mặt xuyến]] của cuốn N2 là tập các điểm cách một khoảng $r$ tới đường tròn bán kính $a$ quanh trục $z$ trong mặt phẳng $z = 0$. Với $\rho = \sqrt{x^2 + y^2}$, nó là tập mức $F = r^2$ của
$$ F(x, y, z) = (\rho - a)^2 + z^2 , $$
trên tập mở $W = \{ \rho > 0 \}$, nơi $F$ trơn. Gradient của nó là $2\big( (\rho - a)x/\rho, \ (\rho - a)y/\rho, \ z \big)$. Nó chỉ bằng $\mathbf{0}$ nơi $z = 0$ và $\rho = a$, tức là trên chính đường tròn đó, nơi $F = 0 \ne r^2$. Vậy mặt xuyến là một mặt chính quy. Mặt xuyến nằm trong $W$, vì các điểm của nó có $\rho \ge a - r > 0$.
:::

## Mọi mặt địa phương là một đồ thị

Điều ngược lại của @thm:rsf-graph đúng gần mỗi điểm.

::: proposition prop:rsf-local-graph (Mặt chính quy địa phương là đồ thị)
Cho $S$ là một mặt chính quy và $\mathbf{p} \in S$. Khi đó có một tập mở $V$ của $\mathbb{R}^3$ với $\mathbf{p} \in V$ sao cho $V \cap S$ là đồ thị của một hàm trơn trên một tập mở của một mặt phẳng tọa độ: $z = f(x, y)$, $y = f(x, z)$ hoặc $x = f(y, z)$.
:::

::: proof
Cho $\mathbf{x} = (x, y, z) \colon U \to S$ là một bản đồ với $\mathbf{x}(\mathbf{q}) = \mathbf{p}$. Ma trận $3 \times 2$ của $d\mathbf{x}_{\mathbf{q}}$ có hạng $2$, nên có hai hàng của nó tạo thành một ma trận $2 \times 2$ khả nghịch. Giả sử đó là các hàng của $x$ và $y$, để định thức Jacobi $\partial(x, y)/\partial(u, v)$ khác $0$ tại $\mathbf{q}$. Đặt $\pi(x, y, z) = (x, y)$. Theo định lý hàm ngược (@thm:inverse-function), ánh xạ $\pi \circ \mathbf{x}$ là một vi phôi từ một tập mở $U_1 \ni \mathbf{q}$ lên một tập mở $D \ni \pi(\mathbf{p})$ của $\mathbb{R}^2$, với nghịch đảo trơn $\mathbf{h} \colon D \to U_1$ (@rem:inv-ck).

Theo điều kiện 2, $\mathbf{x}(U_1)$ mở trong $S$, nên $\mathbf{x}(U_1) = V \cap S$ với một tập mở $V$ của $\mathbb{R}^3$. Với $(x, y) \in D$, điểm $\mathbf{x}(\mathbf{h}(x, y))$ nằm trong $V \cap S$, và hai tọa độ đầu của nó là $(x, y)$. Vậy nó là $(x, y, f(x, y))$ với $f = z \circ \mathbf{h}$, là một hàm trơn. Mỗi điểm của $V \cap S$ là $\mathbf{x}(\mathbf{w})$ với một $\mathbf{w} \in U_1$ nào đó, và khi đó $\mathbf{w} = \mathbf{h}(\pi(\mathbf{x}(\mathbf{w})))$. Vậy $V \cap S$ là đồ thị của $f$ trên $D$. Các cách chọn hai hàng khác cho hai mặt phẳng tọa độ còn lại.
:::

## Mặt nón

Mặt nón kép $x^2 + y^2 = z^2$ là tập mức $F = 0$ của $F = x^2 + y^2 - z^2$. Gradient $2(x, y, -z)$ của nó bằng $\mathbf{0}$ tại đỉnh, nên @thm:rsf-level-set không áp dụng được ở đó. Định lý không áp dụng được, nhưng điều này không chứng minh rằng mặt nón không chính quy. Mặt phẳng $z = 0$ là tập mức $z^2 = 0$, và gradient $(0, 0, 2z)$ bằng $\mathbf{0}$ trên toàn bộ mặt phẳng đó. Phép kiểm tra của @prop:rsf-local-graph giải quyết câu hỏi.

::: proposition prop:rsf-cone (Mặt nón không chính quy tại đỉnh)
Cho $C = \{ x^2 + y^2 = z^2 \}$. Khi đó $C \setminus \{\mathbf{0}\}$ là một mặt chính quy, nhưng $C$ thì không. Một tầng $C_+ = \{ z = \sqrt{x^2 + y^2} \}$ cũng không phải là một mặt chính quy.
:::

::: proof
Trên tập mở $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, gradient của $F$ không bao giờ bằng $\mathbf{0}$, nên $C \setminus \{\mathbf{0}\}$ là một mặt chính quy theo @thm:rsf-level-set.

Giả sử $C$ là một mặt chính quy. Theo @prop:rsf-local-graph, có một tập mở $V \ni \mathbf{0}$ sao cho $V \cap C$ là một đồ thị trên một trong các mặt phẳng tọa độ. Lấy $\varepsilon > 0$ sao cho hình cầu bán kính $2\varepsilon$ tâm $\mathbf{0}$ nằm trong $V$. Các điểm $(\varepsilon, 0, \pm\varepsilon)$ của $C$ nằm trong $V$ và có cùng $x$ và $y$. Vậy $V \cap C$ không phải là một đồ thị $z = f(x, y)$. Các điểm $(0, \pm\varepsilon, \varepsilon)$ có cùng $x$ và $z$, và $(\pm\varepsilon, 0, \varepsilon)$ có cùng $y$ và $z$. Vậy $V \cap C$ không phải là đồ thị nào cả, mâu thuẫn.

Với $C_+$, cùng các cặp điểm đó loại trừ các đồ thị trên mặt phẳng $xz$ và mặt phẳng $yz$. Một đồ thị trên mặt phẳng $xy$ sẽ là đồ thị của $\sqrt{x^2 + y^2}$ gần $(0, 0)$, vì $C_+$ là đồ thị đó. Hàm này không có đạo hàm riêng theo $x$ tại $(0, 0)$, vì $\lvert x \rvert$ không có đạo hàm tại $0$. Vậy nó không trơn, mâu thuẫn.
:::

@fig:rsf-cone cho thấy hai lập luận. Gauss lấy đỉnh của một mặt nón làm ví dụ cho một điểm tại đó mặt không có mặt phẳng tiếp xúc [@gauss1827, Article 3].

::: figure fig:rsf-cone {fig=g3-rsf-cone width=1.0}
Bên trái: mặt nón kép $x^2 + y^2 = z^2$. Đường thẳng đứng qua $(\varepsilon, 0, 0)$ gặp nó hai lần gần đỉnh, nên gần đỉnh nó không phải là một đồ thị trên mặt phẳng $xy$. Bên phải: thiết diện của nó với mặt phẳng $y = 0$, là hai đường thẳng $z = \pm x$. Các điểm $(\varepsilon, \pm\varepsilon)$ có cùng $x$, và các điểm $(\pm\varepsilon, \varepsilon)$ có cùng $z$.
:::

::: check chk:rsf-graphs-levels
1. $1$ có phải là một giá trị chính quy của $F = x^2 + y^2$ trên $\mathbb{R}^3$ không? Tập mức là gì?
2. Chứng tỏ rằng tập $z^3 = x$ là một mặt chính quy theo hai cách: như một đồ thị và như một tập mức.
3. Với những giá trị nào của $c$ thì tập mức $x^2 + y^2 - z^2 = c$ là một mặt chính quy theo @thm:rsf-level-set?
:::
