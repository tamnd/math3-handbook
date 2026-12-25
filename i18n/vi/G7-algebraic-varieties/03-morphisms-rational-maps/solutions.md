---
title: "Lời giải"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/solutions.md
source_hash: "37593c96"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mrat-opening
1. Điểm đó là $(\tfrac{7}{25}, \tfrac{24}{25})$, và bộ ba là $(7, 24, 25)$.
2. $\varphi(1, 0) = [2 : 0] = [1 : 0]$ theo biểu thức thứ nhất, và biểu thức thứ hai là $[0 : 0]$. $\varphi(0, 1) = [1 : 1]$ theo cả hai.
3. Với $t = \pm i$. Khi đó $1 + t^2 = 0$, và nhân tử thứ hai là hằng số $-(1 - t^2) = -2$.
:::

::: answer chk:mrat-regular
1. Theo @eq:mrat-two-formulas, $f = y/(x + 1)$ ở nơi cả hai xác định. Mẫu là $2 \ne 0$ tại $(1, 0)$, và $f(1, 0) = 0$.
2. Tập đó là $D(t(t - 1))$. Theo @thm:mrat-affine-regular các hàm là $g(t)/(t(t - 1))^m$ với $g \in k[t]$ và $m \ge 0$.
3. Tập $D(x)$ là một lân cận mở của $p$ trong $X$. Trên đó $xy = 0$ cho $y = 0$.
:::

::: answer chk:mrat-morphisms
1. Không, cả hai dạng bằng $0$ tại $[0 : 1]$. Với $x \ne 0$ ánh xạ là $[x^2 : xy] = [x : y]$, là hạn chế của ánh xạ đồng nhất của $\mathbb{P}^1$.
2. Các dạng $y$ và $x$ có cùng bậc, và không điểm chung duy nhất của chúng là $[0 : 0 : 1]$. Dùng phần 1 của @prop:mrat-forms.
3. Ánh xạ $t \mapsto (t, 1/t)$. Nghịch đảo của nó là phép chiếu $(x, y) \mapsto x$, một cấu xạ.
:::

::: answer chk:mrat-products
1. Trong $\mathbb{P}^5$. Ma trận cỡ $3 \times 2$ có ba định thức con cỡ $2 \times 2$, nên có ba phương trình.
2. Điểm đó là $\sigma([1 : 1], [1 : 1])$. Các đường thẳng là $z = x$, $w = y$ và $y = x$, $w = z$.
3. Có, vì đa thức $x_0y_0^2 - x_1y_1^2$ là song thuần nhất bậc $(1, 2)$. Với $y_1 = 0$ ta được $y_0 \ne 0$ và $x_0 = 0$, nên điểm duy nhất là $([0 : 1], [1 : 0])$.
:::

::: answer chk:mrat-complete
1. Toàn bộ $\mathbb{A}^1$, vì $([y : 1], y)$ nằm trong tập đó với mỗi $y$.
2. Với $ae - bc = 0$. Ma trận $A_1$ có các hàng $(a, b)$ và $(c, e)$, và định thức của nó là $ae - bc$. Ở đây bậc $d = 1$ là đủ.
3. Hàm có giá trị $0$ tại $[1 : 0]$ và $1$ tại $[0 : 1]$. Mỗi điểm trong hai điểm là mở trong tập đó, và hàm là hằng gần mỗi điểm. Đa tạp này không liên thông.
:::

::: answer chk:mrat-veronese
1. $N = \binom{5}{2} - 1 = 9$, và các đường cong bậc $3$ trở thành các thiết diện siêu phẳng.
2. Siêu phẳng mà trên đó tọa độ của $x^2$ bằng $0$, vì $x^2 = 0$ và $x = 0$ có cùng các điểm.
3. Ba, vì $s^3 = t^3$ có ba nghiệm $[s : t]$.
:::

::: answer chk:mrat-rational
1. Miền xác định của $x/y$ là $D(y)$. Tại $(a, 0)$ với $a \ne 0$ hàm $y/x$ là chính quy với giá trị $0$, nên $x/y$ không chính quy. Gốc tọa độ nằm trong bao đóng của các điểm này. Miền xác định của $[x : y]$ là $\mathbb{A}^2 \setminus \{ (0, 0) \}$. Trên mỗi đường thẳng đi qua gốc tọa độ ánh xạ là hằng, và các đường thẳng khác nhau cho các giá trị khác nhau, nên không thể có giá trị nào tại gốc tọa độ.
2. Ánh xạ $t \mapsto t + 1/t$.
3. Ảnh là đường thẳng $y = 0$, nằm ngoài miền xác định $D(y)$ của $x/y$. Ánh xạ này không trội.
:::

::: answer chk:mrat-rational-varieties
1. $[x : y : z : w] \mapsto [y : z : w]$ với nghịch đảo $[u : v : w] \mapsto [u^2 : uv : v^2 : vw]$. Chúng là nghịch đảo của nhau ở nơi $z \ne 0$ và $v \ne 0$.
2. $\kappa([1 : 2 : 3]) = [6 : 3 : 2]$ và $\kappa([0 : 1 : 1]) = [1 : 0 : 0]$.
3. Phương trình @eq:mrat-descent trở thành $r^2q^3 = s^2p^2(p + q)$. Nó cho biết $q$ và $p + q$ là các bình phương, nhưng không cho biết gì về $p$ và $p - q$. Bổ đề cần bốn bình phương.
:::

## Bài tập

::: solution exr:mrat-conic
Ba dạng $s^2, st, t^2$ không có không điểm chung, nên ánh xạ $\psi$ là một cấu xạ, và $s^2 \cdot t^2 = (st)^2$. Ánh xạ ngược là
$$ \varphi([x : y : z]) = [x : y] = [y : z] . $$
Trên đường conic $xz = y^2$, nên hai biểu thức bằng nhau ở nơi cả hai có nghĩa. Nếu $x = y = 0$ và $y = z = 0$ thì không còn điểm nào. Vậy $\varphi$ là một cấu xạ. Ta có $\varphi(\psi([s : t])) = [s^2 : st] = [st : t^2] = [s : t]$. Nếu $x \ne 0$ thì $\psi([x : y]) = [x^2 : xy : y^2] = [x^2 : xy : xz] = [x : y : z]$, và tương tự với $z \ne 0$. Nếu $x = z = 0$ thì $y = 0$, nên đó là mọi trường hợp.

Biểu thức thứ nhất hỏng tại $[0 : 0 : 1]$ và biểu thức thứ hai tại $[1 : 0 : 0]$. Vậy không biểu thức nào xác định ánh xạ ngược trên toàn bộ đường conic.
:::

::: solution exr:mrat-cusp-domain
Ở nơi $x \ne 0$ hàm là chính quy. Điểm khác duy nhất của $Y$ là $(0, 0)$. Theo @ex:avar-cusp vành $k[Y]$ là vành $k[t^2, t^3]$ gồm các đa thức theo $t$ không có số hạng bậc $1$, với $x = t^2$, $y = t^3$ và $y/x = t$. Giả sử $y/x$ là chính quy tại $(0, 0)$. Khi đó $t = g/h$ với $g, h \in k[t^2, t^3]$ và $h(0) \ne 0$ (@prop:mrat-local-ring). Trong $g = th$ hệ số của $t$ là $h(0) \ne 0$, mâu thuẫn. Vậy miền xác định là $Y \setminus \{ (0, 0) \}$.

Hàm $(y/x)^2 = x^3/x^2 = x$ xác định trên toàn bộ $Y$.
:::

::: solution exr:mrat-segre-image
Với $a = [a_0 : a_1]$ và $b = [b_0 : b_1]$ các tọa độ là $x = a_0b_0$, $y = a_0b_1$, $z = a_1b_0$ và $w = a_1b_1$. Với $a = [1 : 2]$ ta được $z = 2x$ và $w = 2y$, một đường thẳng. Với $b = [1 : 2]$ ta được $y = 2x$ và $w = 2z$, một đường thẳng. Với $a = b$ ta được $y = z$, và các điểm $[a_0^2 : a_0a_1 : a_0a_1 : a_1^2]$. Đó là đường conic $xw = y^2$ trong mặt phẳng $y = z$, theo @exr:mrat-conic. Nó không là một đường thẳng, vì nó chứa $[1 : 0 : 0 : 0]$, $[0 : 0 : 0 : 1]$ và $[1 : 1 : 1 : 1]$.
:::

::: solution exr:mrat-node-inverse
Nghịch đảo là hàm hữu tỉ $f = y/x$. Với $t \ne \pm 1$ ta có $f(\varphi(t)) = (t^3 - t)/(t^2 - 1) = t$. Với một điểm của $C$ có $x \ne 0$ và $t = y/x$ phương trình cho $t^2 = x + 1$. Vậy $\varphi(t) = (x, tx) = (x, y)$.

Giả sử $f$ là chính quy trên một lân cận $U$ của $(0, 0)$. Khi đó $f \circ \varphi$ là chính quy trên tập mở $\varphi^{-1}(U)$, chứa $1$ và $-1$. Nó bằng $t$ có thể trừ tại $\pm 1$, nên nó bằng $t$ ở mọi nơi (@lem:mrat-continuous). Do đó $f(0, 0) = f(\varphi(1)) = 1$ và $f(0, 0) = f(\varphi(-1)) = -1$. Điều này không thể xảy ra, vì $1 \ne -1$ trong $k$.
:::

::: solution exr:mrat-line-minus-point
Tập đó là $D(t)$, nên nó là afin theo @prop:mrat-affine-basis, với vành $k[t, t^{-1}]$. Phần tử khả nghịch $t$ của vành này không là hằng. Các phần tử khả nghịch của $k[t]$ là các hằng số khác không. Vậy các vành không đẳng cấu với tư cách các $k$-đại số, và các đa tạp không đẳng cấu.

Các đẳng cấu tương ứng với các tự đẳng cấu $\alpha$ của $k$-đại số $k[t, t^{-1}]$. Một $\alpha$ như vậy chuyển $t$ thành một phần tử khả nghịch. Cho $fg = 1$, và viết $f = t^if_0$ và $g = t^jg_0$ với các đa thức $f_0, g_0$ khác $0$ tại $0$. Khi đó $f_0g_0 = t^{-i - j}$. Vế trái là một đa thức khác $0$ tại $0$, nên nó là $1$, và $f_0$ là hằng. Vậy $\alpha(t) = ct^i$ với $c \ne 0$. Ảnh của $\alpha$ là $k[t^i, t^{-i}]$. Nó chứa $t$ chỉ với $i = \pm 1$. Do đó các đẳng cấu là $t \mapsto ct$ và $t \mapsto c/t$ với $c \ne 0$.
:::

::: solution exr:mrat-line-to-affine
1. Cho $f$ là chính quy trên $\mathbb{P}^1$, và $t = x_1/x_0$. Trên $x_0 \ne 0$ nó là một đa thức $g(t)$, và trên $x_1 \ne 0$ là một đa thức $h(1/t)$, theo @thm:mrat-affine-regular. Với mọi $t \ne 0$ ta có $g(t) = h(1/t)$. Nhân với $t^m$ trong đó $m = \deg h$. Khi đó $t^mg(t) = t^mh(1/t)$, với vế phải là một đa thức có bậc nhiều nhất là $m$. Vậy $\deg g = 0$ hoặc $g = 0$, và $f$ là hằng trên một tập trù mật và vì vậy trên $\mathbb{P}^1$.
2. Ta có thể giả sử rằng đích là một tập con đóng của $\mathbb{A}^m$. Các tọa độ của cấu xạ là các hàm chính quy trên $\mathbb{P}^1$ theo @prop:mrat-to-affine, nên chúng là hằng.
3. Cho $p \ne q$ là các điểm của $\mathbb{P}^n$. Đường thẳng đi qua chúng là ảnh của một cấu xạ $\mathbb{P}^1 \to \mathbb{P}^n$, $[s : t] \mapsto [sa + tb]$ với $p = [a]$ và $q = [b]$. Theo phần 2 cấu xạ đã cho là hằng trên đường thẳng này, nên nó có cùng một giá trị tại $p$ và $q$.
:::

::: solution exr:mrat-graph
1. Cho $Y \subseteq \mathbb{P}^m$. Các điểm $([a], [b])$ của $\mathbb{P}^m \times \mathbb{P}^m$ với $a_ib_j = a_jb_i$ với mọi $i, j$ là các điểm mà $a$ và $b$ phụ thuộc tuyến tính, tức là $[a] = [b]$. Các phương trình này là song thuần nhất. Vậy đường chéo của $\mathbb{P}^m$ là đóng, và $\Delta_Y$ là giao của nó với $Y \times Y$.
2. Ánh xạ $X \times Y \to Y \times Y$, $(p, q) \mapsto (\varphi(p), q)$, là một cấu xạ theo phần 3 của @prop:mrat-product, vì các thành phần của nó là các cấu xạ. Vậy nó liên tục, và $\Gamma_\varphi$ là nghịch ảnh của $\Delta_Y$. Ánh xạ $X \to \Gamma_\varphi$, $p \mapsto (p, \varphi(p))$, là một cấu xạ theo cùng mệnh đề đó, và phép chiếu đến $X$ là nghịch đảo của nó.
3. Ánh xạ $X \to Y \times Y$, $p \mapsto (\varphi(p), \psi(p))$, là một cấu xạ, và nghịch ảnh của $\Delta_Y$ là tập mà $\varphi = \psi$. Vậy tập này là đóng. Nếu nó chứa một tập trù mật thì nó là $X$.
:::

::: solution exr:mrat-cremona-line
*Mọi số $a, b, c$ khác không.* Khi đó $L$ không chứa đỉnh nào và nằm trong miền xác định. Với $xyz \ne 0$ điểm $\kappa([x : y : z]) = [u : v : w]$ thỏa mãn $x : y : z = vw : uw : uv$. Vậy $\kappa$ cho một song ánh từ các điểm của $L$ với $xyz \ne 0$ đến các điểm với $uvw \ne 0$ của đường conic $\Gamma$ có phương trình $avw + buw + cuv = 0$. Các điểm khác của $L$ là $[0 : c : -b]$, $[c : 0 : -a]$ và $[b : -a : 0]$. Chúng được chuyển thành ba đỉnh. Đường conic $\Gamma$ gặp các cạnh của tam giác chỉ tại các đỉnh: với $u = 0$ ta được $vw = 0$. Vậy $\kappa(L) = \Gamma$, là một tập đóng. Nó không là một đường thẳng, vì ba đỉnh không nằm trên một đường thẳng.

*Một trong chúng bằng không*, chẳng hạn $a = 0$. Khi đó $L$ đi qua đỉnh $[1 : 0 : 0]$, và các điểm của nó là $[u : cr : -br]$. Với $r \ne 0$ ảnh là $[-bcr^2 : -bur : cur] = [-bcr : -bu : cu]$. Đó là các điểm của đường thẳng $cy + bz = 0$ trừ $[0 : -b : c]$. Bao đóng là đường thẳng này, đi qua cùng đỉnh đó.

*Hai trong chúng bằng không*, chẳng hạn $b = c = 0$. Khi đó $L$ là cạnh $x = 0$, và các điểm của nó trong miền xác định có $yz \ne 0$. Tất cả chúng được chuyển thành $[1 : 0 : 0]$. Ảnh là một điểm, và nó đóng.

Vậy bao đóng của ảnh là một đường thẳng khi và chỉ khi đường thẳng đã cho đi qua đúng một đỉnh.
:::

::: solution exr:mrat-complement
1. Đặt tên các tọa độ của $\mathbb{P}^5$ theo các đơn thức của chúng. Siêu phẳng $H_F$ là $z_{xy} - z_{zz} = 0$. Ngoài nó ta chia cho $z_{xy} - z_{zz}$ và lấy các tọa độ $a, b, c, u, v$ của $\mathbb{A}^5$ mà trên $X$ là các hàm
$$ a = \frac{x^2}{F} , \quad b = \frac{y^2}{F} , \quad c = \frac{z^2}{F} , \quad u = \frac{xz}{F} , \quad v = \frac{yz}{F} . $$
Thương thứ sáu là $xy/F = c + 1$, vì $xy = F + z^2$. Các phương trình @eq:mrat-veronese-equations nói rằng ma trận đối xứng với các hàng $(a, c + 1, u)$, $(c + 1, b, v)$ và $(u, v, c)$ có mọi định thức con cỡ $2 \times 2$ bằng $0$:
$$ ab = (c + 1)^2 , \quad ac = u^2 , \quad bc = v^2 , \quad av = (c + 1)u , \quad bu = (c + 1)v , \quad uv = c(c + 1) . $$
Sáu phương trình này xác định tập con đóng của $\mathbb{A}^5$, và theo @prop:mrat-veronese nó đẳng cấu với $X$. Chẳng hạn $[1 : 1 : 0]$ được chuyển thành $(1, 1, 0, 0, 0)$.
2. Một thương $G/F^m$ có dạng này là chính quy trên $X$, vì $F$ không có không điểm nào ở đó. Ngược lại, cho $\ell = \sum c_\alpha z_\alpha$ là dạng tuyến tính của $H_F$. Các hàm tọa độ của $\mathbb{P}^N \setminus H_F \cong \mathbb{A}^N$ là các tổ hợp tuyến tính của các hàm $z_\alpha/\ell$. Theo @thm:mrat-affine-regular mọi hàm chính quy trên $\nu_d(X)$ là một đa thức theo chúng. Kéo lùi của $z_\alpha/\ell$ là $x^\alpha/F$. Vậy mọi hàm chính quy trên $X$ là một đa thức theo các hàm $x^\alpha/F$ với $|\alpha| = d$. Với một mẫu chung $F^m$ nó là $G/F^m$, trong đó $G$ là một dạng bậc $md$.
3. Hàm $x_0/x_1 = x_0^2/F$ là chính quy trên $X$, và nghịch đảo $x_1/x_0 = x_1^2/F$ của nó cũng vậy. Nó không là hằng, vì nó có giá trị $1/\lambda$ tại $[1 : \lambda : 0 : \dots : 0]$ với $\lambda \ne 0$. Vậy $\mathcal{O}_X(X)$ có một phần tử khả nghịch không là hằng. Mọi phần tử khả nghịch của $k[x_1, \dots, x_n]$ là hằng. Vậy các vành hàm chính quy không đẳng cấu với tư cách các $k$-đại số, và $X$ không đẳng cấu với $\mathbb{A}^n$.
:::

::: solution exr:mrat-quadric-plane
1. Giả sử $V(F, G) = \emptyset$. Theo @thm:pvar-nullstellensatz iđêan $(F, G)$ chứa $S_d$ với mọi $d$ đủ lớn, trong đó $S = k[x, y, z]$. Cho $D(e) = \dim S_e = \binom{e + 2}{2}$ với $e \ge 0$, và lấy $d \ge m + n$. Phần bậc $d$ của iđêan là ảnh của
$$ S_{d - m} \times S_{d - n} \to S_d , \qquad (A, B) \mapsto AF + BG . $$
Hạt nhân chứa các cặp $(GC, -FC)$ với $C \in S_{d - m - n}$. Chúng lập thành một không gian có số chiều $D(d - m - n)$, vì $S$ là một miền nguyên. Vậy số chiều của ảnh nhiều nhất là
$$ D(d - m) + D(d - n) - D(d - m - n) = D(d) - mn . $$
Để thấy đẳng thức cuối cùng, hãy thay $D(e) = \tfrac12(e + 1)(e + 2)$ vào. Trong $D(d) - D(d - m) - D(d - n) + D(d - m - n)$ các số hạng hằng và tuyến tính triệt tiêu nhau, và còn lại $\tfrac12\bigl( d^2 - (d - m)^2 - (d - n)^2 + (d - m - n)^2 \bigr) = mn$. Vì $mn > 0$, ảnh không là $S_d$, mâu thuẫn.
2. Tập mở $U_0 \times U_0$ của $\mathbb{P}^1 \times \mathbb{P}^1$ đẳng cấu với $\mathbb{A}^2$, theo @prop:mrat-product, và một tập mở của $\mathbb{P}^2$ cũng vậy. Hơn nữa $\mathbb{P}^1 \times \mathbb{P}^1$ bất khả quy: bốn tập $U_i \times U_j$ bất khả quy, và mỗi tập trong số chúng gặp $U_0 \times U_0$. Vậy $U_0 \times U_0$ trù mật, và nó bất khả quy. Bây giờ hãy dùng @cor:mrat-birational.
3. Cho $\varphi : \mathbb{P}^1 \times \mathbb{P}^1 \to \mathbb{P}^2$ là một đẳng cấu. Các tập $A = \{ [1 : 0] \} \times \mathbb{P}^1$ và $B = \{ [0 : 1] \} \times \mathbb{P}^1$ là đóng, vô hạn và rời nhau. Vậy $\varphi(A)$ và $\varphi(B)$ là đóng, vô hạn và rời nhau, và không tập nào là $\mathbb{P}^2$. Ta khẳng định rằng một tập đóng vô hạn $Z \ne \mathbb{P}^2$ chứa một đường cong $V(F)$ với một dạng $F$ có bậc dương. Một trong các mảnh, chẳng hạn $U_0 \cong \mathbb{A}^2$, chứa vô hạn điểm của $Z$. Nó không nằm trong $Z$, vì nó trù mật. Theo @prop:avar-plane-closed một tập con đóng thực sự của $\mathbb{A}^2$ là hợp của một tập hữu hạn và một tập $V(f)$, và ở đây $f$ không là hằng. Vậy $Z$ chứa bao đóng của $V(f)$ trong $\mathbb{P}^2$. Theo @cor:pvar-hypersurface-closure đó là $V(F)$ với thuần nhất hóa $F$ của $f$. Do đó $\varphi(A)$ và $\varphi(B)$ chứa các đường cong $V(F)$ và $V(G)$. Theo phần 1 chúng có một điểm chung, mâu thuẫn.
:::

::: solution exr:mrat-to-affine
Cho $y_1, \dots, y_m$ là các hàm tọa độ trên $Y$, sao cho $\varphi_i = y_i \circ \varphi$.

1. Các $y_i$ là chính quy trên $Y$. Vậy nếu $\varphi$ là một cấu xạ thì các $\varphi_i$ là chính quy. Ngược lại cho mọi $\varphi_i$ là chính quy. Với một đa thức $g$ theo $m$ biến hàm $g \circ \varphi = g(\varphi_1, \dots, \varphi_m)$ là một tổng của các tích của các hàm chính quy, nên nó là chính quy. Nghịch ảnh của $V(g) \cap Y$ là tập không điểm của nó, là một tập đóng theo @lem:mrat-continuous. Mọi tập con đóng của $Y$ là một giao của các tập như vậy, nên $\varphi$ liên tục. Bây giờ cho $V \subseteq Y$ là mở, $f \in \mathcal{O}_Y(V)$ và $p \in \varphi^{-1}(V)$. Trên một lân cận $V'$ của $\varphi(p)$ ta có $f = g/h$ với các đa thức $g, h$, và $h$ không có không điểm nào trong $V'$. Khi đó trên tập mở $\varphi^{-1}(V')$ hàm $f \circ \varphi = (g \circ \varphi)/(h \circ \varphi)$ là một thương của các hàm chính quy, và mẫu không có không điểm nào. Vậy $f \circ \varphi$ là chính quy gần $p$.
2. Kéo lùi $\varphi^* : k[Y] \to \mathcal{O}_X(X)$ xác định các tọa độ $\varphi_i = \varphi^*y_i$, nên nó xác định $\varphi$. Cho $\alpha : k[Y] \to \mathcal{O}_X(X)$ là một đồng cấu $k$-đại số. Đặt $\varphi_i = \alpha(y_i)$, và cho $\varphi : X \to \mathbb{A}^m$ là ánh xạ với các tọa độ này. Với $G \in I(Y)$ ta có $G(\varphi_1, \dots, \varphi_m) = \alpha(G(y_1, \dots, y_m)) = 0$. Vậy $\varphi(X) \subseteq V(I(Y)) = Y$. Theo phần 1, $\varphi$ là một cấu xạ đến $Y$. Các đồng cấu $\varphi^*$ và $\alpha$ bằng nhau trên các phần tử sinh $y_i$ của $k[Y]$, nên chúng bằng nhau.
:::

::: solution exr:mrat-curve-extend
1. Theo @prop:mrat-forms ánh xạ $\varphi$ được cho trên một tập mở khác rỗng $U \subseteq \mathbb{P}^1$ bởi các dạng hai biến $F_0, \dots, F_m$ cùng bậc. Chúng không cùng bằng $0$. Hãy chia chúng cho ước chung lớn nhất của chúng. Ánh xạ trên $U$, hoặc trên một tập mở khác rỗng nhỏ hơn, không thay đổi. Một không điểm chung $[a : b]$ của các dạng mới sẽ cho nhân tử chung $bs - at$. Vậy chúng không có không điểm chung, và chúng xác định một cấu xạ $\psi : \mathbb{P}^1 \to \mathbb{P}^m$. Nghịch ảnh $\psi^{-1}(X)$ là đóng và chứa một tập mở khác rỗng, nên nó là $\mathbb{P}^1$. Như vậy $\psi$ là một cấu xạ đến $X$ đại diện cho $\varphi$.
2. Phép biến đổi Cremona bậc hai $\mathbb{P}^2 \dashrightarrow \mathbb{P}^2$ không xác định tại ba điểm (@prop:mrat-cremona). Hàm hữu tỉ $x_1/x_0 : \mathbb{P}^1 \dashrightarrow \mathbb{A}^1$ không là hằng. Theo @cor:mrat-constant nó không chính quy trên $\mathbb{P}^1$.
:::

::: solution exr:mrat-pgl2
Cho $\varphi$ là một đẳng cấu của $\mathbb{P}^1$, và cho $\infty = [1 : 0]$. Theo @prop:pvar-frames có một ánh xạ xạ ảnh $\alpha$ với $\alpha(\varphi(\infty)) = \infty$. Khi đó $\alpha \circ \varphi$ là một đẳng cấu chuyển $\infty$ thành $\infty$. Vậy nó hạn chế thành một đẳng cấu của $\mathbb{P}^1 \setminus \{ \infty \} = \mathbb{A}^1$ với tọa độ $s/t$. Hạn chế này là một đa thức $g$, và ánh xạ ngược của nó là một đa thức $h$, với $h(g(x)) = x$. Vậy $\deg g \cdot \deg h = 1$ và $g(x) = \lambda x + \mu$ với $\lambda \ne 0$. Do đó $\alpha \circ \varphi$ trùng với ánh xạ xạ ảnh $\beta : [s : t] \mapsto [\lambda s + \mu t : t]$ trên $\mathbb{A}^1$, và nó cũng trùng tại $\infty$. Vậy $\varphi = \alpha^{-1} \circ \beta$ là một ánh xạ xạ ảnh, được cho bởi một ma trận khả nghịch.
:::

::: solution exr:mrat-resultant
1. Tập $Z = \{ (p, F, G) : F(p) = G(p) = 0 \}$ trong $\mathbb{P}^1 \times \mathbb{A}^{m + n + 2}$ là đóng theo phần 4 của @prop:mrat-product: hai phương trình của nó là thuần nhất theo $s, t$, với các hệ số là các đa thức theo các tọa độ $a_i, b_j$. Tập $R$ là ảnh của $Z$ trong $\mathbb{A}^{m + n + 2}$. Nó đóng theo @thm:mrat-complete.
2. Không gian nguồn có số chiều $n + m$, và $S_{m + n - 1}$ cũng vậy. Cho $(F, G) \in R$ với một không điểm chung $p$. Khi đó mọi $AF + BG$ bằng $0$ tại $p$. Có một đơn thức bậc $m + n - 1$ khác $0$ tại $p$. Vậy ánh xạ không là toàn ánh, và định thức của nó bằng $0$. Bây giờ cho $(F, G) \notin R$. Khi đó $F \ne 0$ và $G \ne 0$, vì mọi dạng hai biến có bậc dương có một không điểm. Giả sử $AF + BG = 0$. Dạng $F$ là một tích của các dạng tuyến tính, và không dạng nào trong số đó là ước của $G$, vì không có không điểm chung. Vậy $F$ là ước của $B$. Vì $\deg B = m - 1 < m$, ta được $B = 0$, và khi đó $A = 0$. Ánh xạ là đơn ánh, và định thức của nó khác $0$.
3. Đặt $f(x) = F(x, 1) = a_0x^m + \dots + a_m$ và $g(x) = G(x, 1) = b_0x^n + \dots + b_n$. Các hàng của ma trận Sylvester là các hệ số của các tích $x^if$ với $i < n$ và $x^jg$ với $j < m$. Vậy nếu $a_0b_0 \ne 0$ thì $\operatorname{Res}(F, G)$ là định thức Sylvester, và theo A5 nó là kết thức của $f$ và $g$. Các dấu phụ thuộc vào thứ tự của các cơ sở. Trong trường hợp này $[1 : 0]$ không là một không điểm của $F$. Nếu chỉ một trong $a_0, b_0$ bằng $0$ thì $[1 : 0]$ không là một không điểm chung. Với $f$ và $g$ khác không, khi đó $\operatorname{Res}(F, G)$ sai khác dấu là kết thức của $f$ và $g$ nhân với một lũy thừa của số còn lại trong $a_0, b_0$. Vậy không có gì bị bỏ sót. Nếu $a_0 = b_0 = 0$ thì $[1 : 0]$ là một không điểm chung của $F$ và $G$, nhưng $f$ và $g$ có bậc nhỏ hơn $m$ và $n$ và có thể không có không điểm chung. Chẳng hạn $F = st$ và $G = (s + t)t$ có không điểm chung $[1 : 0]$, trong khi $f = x$ và $g = x + 1$ có kết thức $1$. Kết thức của $f$ và $g$ bỏ sót điểm ở vô cực.
:::

::: solution exr:mrat-pgln
1. *Sự tồn tại.* Theo @prop:mrat-forms, $\varphi$ được cho bởi các dạng cùng bậc trên một tập mở khác rỗng. Hãy chia chúng cho ước chung lớn nhất của chúng, là một dạng. Điều này không thay đổi gì ở nơi ước đó khác $0$.

*Một phép chia.* Cho $F_0, \dots, F_m$ là các dạng như vậy không có nhân tử chung, và cho $G_0, \dots, G_m$ là các dạng cùng bậc bất kỳ cho $\varphi$ trên một tập mở khác rỗng. Ta chứng tỏ rằng có một dạng $H$ với $G_i = HF_i$ với mọi $i$. Trên một tập mở khác rỗng các vectơ $F(p)$ và $G(p)$ tỉ lệ với nhau, nên ở đó $F_iG_j = F_jG_i$, và khi đó đẳng thức đúng với tư cách các dạng. Giả sử $F_j \ne 0$, và cho $\pi$ là một nhân tử nguyên tố của $F_j$ với bội $e$. Có một $i$ sao cho $\pi$ không là ước của $F_i$. Từ $F_iG_j = F_jG_i$ ta thấy rằng $\pi^e$ là ước của $G_j$. Vậy $F_j$ là ước của $G_j$, và $G_j = H_jF_j$. Nếu $F_j = 0$ thì $F_iG_j = 0$ với mọi $i$, nên $G_j = 0$. Nếu $F_i$ và $F_j$ đều khác không thì $F_iH_jF_j = F_jH_iF_i$, nên $H_i = H_j$. Đó là $H$.

*Tính duy nhất.* Nếu các $G_i$ cũng không có nhân tử chung thì $H$ là một hằng số.

*Miền xác định.* Ở nơi các $F_i$ không cùng bằng $0$, chúng xác định $\varphi$. Ngược lại cho $p \in \operatorname{dom} \varphi$. Theo @prop:mrat-forms, $\varphi$ được cho gần $p$ bởi các dạng $G_i$ không cùng bằng $0$ tại $p$. Vì $G_i = HF_i$, các $F_i$ không cùng bằng $0$ tại $p$.

2. Với $n = 0$ không có gì phải chứng minh. Cho $n \ge 1$. Cho $\varphi$ là một đẳng cấu của $\mathbb{P}^n$, và cho $F = (F_0, \dots, F_n)$ và $G = (G_0, \dots, G_n)$ là các dạng của phần 1 cho $\varphi$ và $\varphi^{-1}$, có bậc $d$ và $e$. Cả hai ánh xạ xác định ở mọi nơi, nên theo phần 1 các $F_i$ không có không điểm chung, và các $G_i$ cũng không có. Các dạng $G_i(F_0, \dots, F_n)$ bậc $de$ cho ánh xạ đồng nhất, cũng được cho bởi $x_0, \dots, x_n$. Theo phép chia trong phần 1
$$ G_i(F_0, \dots, F_n) = H\,x_i , \qquad i = 0, \dots, n , $$
với một dạng $H$ bậc $de - 1$. Nếu $H$ không là hằng thì nó có một không điểm $p$ trong $\mathbb{P}^n$. Khi đó $F(p)$ là một vectơ khác không và là một không điểm chung của mọi $G_i$, là điều không thể xảy ra. Vậy $H$ là một hằng số, $de = 1$ và $d = 1$. Các $F_i$ là các dạng tuyến tính. Chúng không có không điểm chung, nên ma trận của chúng là khả nghịch. Theo tính duy nhất trong phần 1, hai ma trận cho cùng một ánh xạ khi và chỉ khi ma trận này là một bội của ma trận kia. Đó là nhóm $\mathrm{PGL}_{n + 1}(k)$.
:::

::: solution exr:mrat-cubic-threefold
Ta dùng hai sự kiện. Theo @exr:mrat-quadric-plane, hai dạng có bậc dương trên một mặt phẳng có một không điểm chung. Điều này cũng đúng nếu một trong hai hoặc cả hai là dạng không. Và nếu một dạng là một tổng $G_1H_1 + G_2H_2$ thì nó và mọi đạo hàm riêng của nó triệt tiêu tại mỗi không điểm chung của $G_1, H_1, G_2, H_2$, theo quy tắc đạo hàm của tích.

*Bước 1.* Giả sử $F = GH$ với $\deg G, \deg H > 0$. Các hạn chế của $G$ và $H$ trên một mặt phẳng trong $\mathbb{P}^4$ có một không điểm chung. Theo sự kiện thứ hai với $G_2 = H_2 = 0$, đó là một không điểm chung của $F$ và các đạo hàm của nó. Điều này mâu thuẫn với tính trơn. Vậy $F$ bất khả quy và $X$ bất khả quy. Giả sử $X$ chứa một mặt phẳng, được cho bởi hai dạng tuyến tính $\ell = m = 0$. Khi đó $F = \ell A + mB$ với các dạng $A, B$ bậc $2$. Chúng có một không điểm chung trên mặt phẳng, và ở đó $\ell = m = A = B = 0$. Đây lại là một mâu thuẫn.

*Bước 2.* Vì $F$ triệt tiêu trên $L$, mỗi đơn thức của nó chứa một $y_j$ nào đó. Sắp xếp theo các lũy thừa của $s$ và $t$ ta được @eq:mrat-threefold. Tại $p = [s : t : 0]$ dạng $F$ và các đạo hàm theo $s$ và $t$ bằng $0$. Đạo hàm theo $y_j$ là hệ số của $y_j$ trong $\ell_p$, vì mọi số hạng khác chứa hai nhân tử $y_i$. Vì $X$ trơn, một trong các hệ số này khác $0$.

*Bước 3.* Viết $p = (s, t, 0)$ và $q = (u, v, y)$ dưới dạng các vectơ. Trong $F(\lambda p + \mu q)$ hãy sắp xếp theo các lũy thừa của $\lambda$ và $\mu$:
$$ F(\lambda p + \mu q) = \lambda^2\mu\,\ell_p(y) + \lambda\mu^2 D + \mu^3 F(q) , $$
$$ D = 2su\,a(y) + (sv + tu)\,b(y) + 2tv\,c(y) + s\,d(y) + t\,e(y) . $$
Nếu $\ell_p(y) = 0$ thì biểu thức này là $\mu^2(\lambda D + \mu F(q))$. Vậy $p$, nơi $\mu = 0$, được đếm hai lần, và điểm thứ ba là $Dq - F(q)p$. Nó xác định nếu $D$ và $F(q)$ không cùng bằng $0$, tức là nếu đường thẳng không nằm trong $X$.

Với $p = [1 : t]$ viết $\ell_p(y) = \alpha_1(t)y_1 + \alpha_2(t)y_2 + \alpha_3(t)y_3$ với các đa thức $\alpha_j \in k[t]$. Chúng không cùng bằng $0$, và ta có thể giả sử $\alpha_3 \ne 0$. Với $(t, v, \eta_1, \eta_2) \in \mathbb{A}^4$ đặt
$$ p = (1, t, 0) , \qquad q = (0, v, y) , \qquad y = (\alpha_3(t)\eta_1, \ \alpha_3(t)\eta_2, \ -\alpha_1(t)\eta_1 - \alpha_2(t)\eta_2) . $$
Khi đó $\ell_p(y) = 0$, và $(t, v, \eta_1, \eta_2) \mapsto [Dq - F(q)p]$ được cho bởi các đa thức. Nó là một ánh xạ hữu tỉ $\Phi : \mathbb{A}^4 \dashrightarrow X$, nếu các đa thức không cùng bằng $0$. Bước 5 chứng tỏ rằng điều đó đúng.

*Bước 4.* Với $y \in k^3 \setminus \{ 0 \}$ cho $P_y$ là mặt phẳng gồm các điểm $[s : t : \mu y]$, với các tọa độ $s, t, \mu$. Trên đó $F = \mu Q_y$ với
$$ Q_y = a(y)s^2 + b(y)st + c(y)t^2 + \mu\bigl( d(y)s + e(y)t \bigr) + \mu^2f(y) . $$
Ở đây $\mu = 0$ là $L$, và $Q_y \ne 0$ theo bước 1. Giả sử $Q_y$ là một tích của hai dạng tuyến tính với mọi $y$. Ta suy ra một mâu thuẫn.

*Nhiều đường thẳng đi qua mỗi điểm của $L$.* Cho $p \in L$. Phương trình $\ell_p(y) = 0$ xác định một không gian con $K \subseteq k^3$ có số chiều $2$. Với $y \in K \setminus \{ 0 \}$ ta có $Q_y(p) = \ell_p(y) = 0$. Vậy một trong hai nhân tử tuyến tính của $Q_y$ triệt tiêu tại $p$. Nó xác định một đường thẳng $M_y \subseteq X \cap P_y$ đi qua $p$. Nếu $M_y = L$ thì $\mu$ là ước của $Q_y$, và $a(y) = b(y) = c(y) = 0$. Điều này chỉ có thể xảy ra với hữu hạn $[y] \in \mathbb{P}(K)$. Nếu không, các dạng tuyến tính $a, b, c$ sẽ bằng $0$ trên $K$, nên chúng sẽ là các bội $a_0\ell_p$, $b_0\ell_p$, $c_0\ell_p$. Dạng hai biến $a_0s^2 + b_0st + c_0t^2$ có một không điểm $p'$, và khi đó $\ell_{p'} = 0$, trái với bước 2. Hai mặt phẳng $P_y$ với các $[y]$ khác nhau gặp nhau chỉ theo $L$. Vậy vô hạn đường thẳng của $X$ đi qua $p$.

*Phương trình tại $p$.* Chọn các tọa độ $x_0, \dots, x_4$ của $\mathbb{P}^4$ với $p = [1 : 0 : \dots : 0]$, và viết
$$ F = x_0^2\,\ell + x_0\,q + g $$
với các dạng $\ell, q, g$ có bậc $1, 2, 3$ theo $x_1, \dots, x_4$. Khi đó $\ell \ne 0$, như trong bước 2. Đường thẳng đi qua $p$ và $[0 : x_1 : \dots : x_4]$ nằm trong $X$ khi và chỉ khi $\ell = q = g = 0$ tại điểm này. Vậy trên mặt phẳng $\ell = 0$ trong $\mathbb{P}^3$ với các tọa độ $x_1, \dots, x_4$, các hạn chế $\bar q$ và $\bar g$ có vô hạn không điểm chung. Hai đa thức theo hai biến không có nhân tử chung chỉ có hữu hạn không điểm chung (@prop:avar-plane-closed). Ta áp dụng điều này trong ba mảnh afin của mặt phẳng. Suy ra $\bar q = 0$, hoặc $\bar q \ne 0$ và $\bar g$ có một nhân tử chung.

- Giả sử chúng có một nhân tử tuyến tính chung $\bar m$, trong đó $m$ là một dạng tuyến tính theo $x_1, \dots, x_4$. Khi đó $\ell$, $q$ và $g$ triệt tiêu ở nơi $\ell = m = 0$, và $F$ cũng vậy. Như vậy $X$ chứa một mặt phẳng, trái với bước 1.
- Giả sử $\bar q$ bất khả quy và là ước của $\bar g$. Khi đó $g = \ell r + qm$ với các dạng $r$ bậc $2$ và $m$ bậc $1$, và
$$ F = \ell\,(x_0^2 + r) + q\,(x_0 + m) . $$
Các dạng tuyến tính $\ell$ và $x_0 + m$ độc lập, nên chúng xác định một mặt phẳng trong $\mathbb{P}^4$. Trên đó các dạng $x_0^2 + r$ và $q$ có một không điểm chung. Theo sự kiện thứ hai điều này mâu thuẫn với tính trơn.
- Vậy $\bar q = 0$, tức là $\ell$ là ước của $q$. Điều này đúng với mỗi điểm $p$ của $L$.

*Ba điểm của $L$.* Ta tính $\ell$ và $q$ từ @eq:mrat-threefold. Với $p = [1 : 0]$ lấy $x_0 = s$. Khi đó $\ell = a$ và $q = bt + d$. Vậy $a$ là ước của $b$. Tương tự điểm $[0 : 1]$ cho thấy $c$ là ước của $b$. Với điểm $[1 : 1]$ hãy thế $t + s$ cho $t$. Khi đó $\ell = a + b + c$, và các số hạng của $q$ có $t$ là $(b + 2c)t$. Vậy $a + b + c$ là ước của $b + 2c$. Nếu $a$ và $c$ tỉ lệ với nhau thì $a, b, c$ là các bội của một dạng tuyến tính, và ở trên ta đã thấy điều này không thể xảy ra. Vậy $a$ và $c$ độc lập, và cả hai là ước của dạng tuyến tính $b$. Do đó $b = 0$, và $a + c$ là ước của $2c$. Vì $\operatorname{char} k \ne 2$, điều này mâu thuẫn với tính độc lập.

*Bước 5.* *Một điểm không nằm trên đường thẳng nào của $X$ gặp $L$.* Lấy $y$ từ bước 4 sao cho $Q_y$ bất khả quy. Tập không điểm của nó trong $P_y$ là vô hạn, không chứa đường thẳng nào, và gặp $L$ tại nhiều nhất hai điểm. Vậy nó có một điểm $x \notin L$. Giả sử một đường thẳng $M \subseteq X$ đi qua $x$ và gặp $L$. Khi đó $M \subseteq P_y$ và $M \ne L$, nên $\mu Q_y = 0$ trên $M$ kéo theo $Q_y = 0$ trên $M$, mâu thuẫn.

*Một tập mở gồm các điểm như vậy.* Xét các điểm $(p, x) \in L \times X$ với $x = [q]$ và $q = (u, v, y)$, sao cho $\ell_p(y) = 0$ và $D = 0$. Các phương trình này là song thuần nhất theo $p$ và $q$, nên chúng xác định một tập đóng $T$. Theo công thức của bước 3, với $x \notin L$ cặp đó nằm trong $T$ khi và chỉ khi đường thẳng đi qua $p$ và $x$ nằm trong $X$. Theo @thm:mrat-complete ảnh của $T$ trong $X$ là đóng, và theo phần đầu của bước này nó không là $X$. Vậy phần bù $X_1$ của ảnh là mở và khác rỗng. Với $x \in L$ ta có $y = 0$, nên $(p, x) \in T$. Do đó $X_1$ không chứa điểm nào của $L$.

*Kết thúc.* Cho $p_1, \dots, p_r$ là điểm $[0 : 1]$ và các điểm $[1 : t]$ của $L$ với $\alpha_3(t) = 0$. Cho $X_2$ là tập các $x \in X_1$ với $\ell_{p_i}(y) \ne 0$ với mọi $i$. Siêu mặt bậc ba bất khả quy $X$ không nằm trong một siêu phẳng, nên $X_2$ là mở và khác rỗng. Cho $x = [u : v : y] \in X_2$. Dạng hai biến $a(y)s^2 + b(y)st + c(y)t^2$ có một không điểm $p$. Vậy $\ell_p(y) = 0$, và $p$ không là điểm nào trong các $p_i$. Do đó $p = [1 : t]$ với $\alpha_3(t) \ne 0$. Đường thẳng đi qua $p$ và $x$ không nằm trong $X$, và nó chứa điểm $[0 : v - ut : y]$. Vì $\ell_p(y) = 0$ và $\alpha_3(t) \ne 0$, vectơ $y$ có dạng của bước 3 với $\eta_j = y_j/\alpha_3(t)$ cho $j = 1, 2$. Vậy $\Phi(t, v - ut, \eta_1, \eta_2)$ xác định, và nó là điểm thứ ba của đường thẳng này, tức là $x$.

Như vậy ảnh của $\Phi$ chứa tập mở khác rỗng $X_2$ của đa tạp bất khả quy $X$. Vậy $\Phi$ là trội. Vì $\mathbb{A}^4$ là mở trong $\mathbb{P}^4$, đa tạp $X$ là đơn hữu tỉ.
:::

::: solution exr:mrat-quadric-f7
Chương trình tính cả hai danh sách. Hàm `normal` co giãn một điểm trên $\mathbb{F}_7$ sao cho tọa độ khác không đầu tiên của nó là $1$, và `Second` là @alg:mrat-param.

```go file=examples/G7/maps/maps.go region=census
q := X(0).Mul(X(3)).Sub(X(1).Mul(X(2)))
p := []int{1, 0, 0, 0}
for _, a := range points(3, m) {
    if q.At(a)%m == 0 {
        if u := normal(a[1:], m); u != nil {
            over[[3]int(u)] = append(over[[3]int(u)], a)
        }
    }
}
for _, u := range points(2, m) {
    back[[3]int(u)] = Second(q, p, append([]int{0}, u...), m)
}
```

Với $m = 7$ nó tìm được kết quả sau.

| các điểm $[y : z : w]$ của mặt phẳng | số điểm | số điểm của mặt bậc hai trên mỗi điểm | ảnh qua $\rho$ |
|---|---|---|---|
| $w \ne 0$ | $49$ | $1$ | điểm duy nhất của mặt bậc hai nằm trên nó |
| $[1 : 0 : 0]$ và $[0 : 1 : 0]$ | $2$ | $7$ | không xác định |
| các điểm khác với $w = 0$ | $6$ | $0$ | $p$ |

Bằng tay: với $w \ne 0$ phương trình có một nghiệm $x = yz/w$. Với $w = 0$ nó là $yz = 0$ với $x$ tự do. Vậy trên $[1 : 0 : 0]$ và trên $[0 : 1 : 0]$ có $7$ điểm $[x : 1 : 0 : 0]$ và $[x : 0 : 1 : 0]$, và không có điểm nào trên $6$ điểm khác của đường thẳng $w = 0$. Điểm $p$ không có ảnh. Mặt bậc hai có $49 + 2 \cdot 7 + 1 = 64 = 8^2$ điểm, như trong @ex:mrat-quadric, và mặt phẳng có $49 + 2 + 6 = 57$ điểm. Song ánh hỏng trên hai đường thẳng của mặt bậc hai đi qua $p$, và trên đường thẳng $w = 0$ của mặt phẳng.
:::

::: solution exr:mrat-segre-lean
Vì $b' \ne 0$, có một chỉ số $j$ với $b'_j \ne 0$. Đặt $r = c\,b_j/b'_j$. Khi đó $a'_i = c\,a_ib_j/b'_j = r\,a_i$ với mọi $i$. Nếu $r$ bằng $0$ thì $a'$ sẽ bằng $0$. Vậy $r \ne 0$. Theo tính đối xứng $b'$ là một bội khác không của $b$, và hai cặp cho cùng các điểm. Chứng minh trong Lean đi theo lập luận này. Giả thiết $c \ne 0$ là không cần thiết, vì nó suy ra từ $a' \ne 0$ và $b' \ne 0$.

```lean
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic

example {k : Type*} [Field k] {a a' b b' : Fin 2 → k} (ha' : a' ≠ 0) (hb' : b' ≠ 0)
    {c : k} (h : ∀ i j, a' i * b' j = c * (a i * b j)) :
    ∃ r : k, r ≠ 0 ∧ ∀ i, a' i = r * a i := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hb'
  have hj' : b' j ≠ 0 := by simpa using hj
  have key : ∀ i, a' i = c * b j / b' j * a i := fun i => by
    field_simp
    linear_combination h i j
  refine ⟨c * b j / b' j, fun hr => ha' ?_, key⟩
  funext i
  simp [key i, hr]
```
:::
