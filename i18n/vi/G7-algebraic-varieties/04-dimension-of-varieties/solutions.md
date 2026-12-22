---
title: "Lời giải"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/solutions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vdim-opening
1. Phương trình $z^2 = z$ cho $z = 0$ hoặc $z = 1$. Với $z = 0$ hai phương trình kia đúng, và với $z = 1$ chúng cho $x = y = 0$. Vậy các thành phần là mặt phẳng $z = 0$ và điểm $(0, 0, 1)$. Các số chiều nên là $2$ và $0$.
2. Các đa thức $x$ và $x - 1$ không có không điểm chung. Các đa thức $z$ và $xy(x - y)$ không có nhân tử chung, và các không điểm chung của chúng lập thành ba đường thẳng trong mặt phẳng $z = 0$.
3. Một điểm $[s^3 : s^2t : st^2 : t^3]$ với $s^3 = 0$ có $s = 0$. Vậy chỉ $[0 : 0 : 0 : 1]$ nằm trên cả hai. Trên đường thẳng $x = y = 0$ các dạng $xz - y^2$ và $xw - yz$ triệt tiêu, còn $yw - z^2$ bằng $-z^2$, là dạng không triệt tiêu trên đường thẳng này.
:::

::: answer chk:vdim-definition
1. Gốc tọa độ, đường thẳng $x = y = 0$ và nón lập thành một xích có độ dài $2$. Không thể làm mịn nó: nón là một mặt bất khả quy, nên mọi xích mà không thể thêm tập nào vào có độ dài $2$ theo @thm:vdim-trdeg.
2. Các thành phần của $V(xy, xz)$ là mặt phẳng $x = 0$ và đường thẳng $y = z = 0$. Vậy số chiều là $2$. Tập con mở $x \ne 0$ là đường thẳng bỏ đi gốc tọa độ, và số chiều của nó là $1$.
3. Bao đóng $Y$ của ảnh là bất khả quy. Hạt nhân của $k[y_1, \dots, y_m] \to k[x_1, \dots, x_n]$, $y_i \mapsto f_i$, là $I(Y)$. Vậy $k[Y] \cong k[f_1, \dots, f_m]$, và $k(Y) \cong k(f_1, \dots, f_m)$. Bây giờ hãy dùng @thm:vdim-trdeg.
:::

::: answer chk:vdim-finite
1. Có. Cho $s$ là tọa độ của đích. Khi đó $t$ là một nghiệm của đa thức monic $T^3 - T - s$ trên $k[s]$, nên $k[t]$ được sinh bởi $1, t, t^2$ với tư cách một $k[s]$-môđun.
2. Phép chiếu quên $y$. Vậy ánh xạ là $[s : t] \mapsto [s^2 : t^2]$. Nếu $\operatorname{char} k \ne 2$ thì các thớ trên $[1 : 0]$ và $[0 : 1]$ có một điểm, và mọi thớ khác có hai điểm. Nếu $\operatorname{char} k = 2$ thì mọi thớ có một điểm.
3. Tại $p$ mọi dạng $L_0, \dots, L_{n - 1}$ bằng $0$, nên công thức không có giá trị ở đó. Chứng minh dùng $p \notin X$ để tìm một dạng trong $I(X)$ có số hạng $x_n^d$. Dạng này cho phương trình monic.
:::

::: answer chk:vdim-cutting
1. Tập $V(x)$ là đường thẳng $x = 0$, một thành phần của $X$. Số chiều của nó là $1$, không phải $0$. Đa tạp $X$ không bất khả quy, và $x$ triệt tiêu trên một thành phần của nó.
2. Nó không thể rỗng, vì $m = 2 \le r = 2$ trong @cor:vdim-many-equations. Nó có thể là một đường cong, chẳng hạn nếu $F = G$ và $F$ không triệt tiêu trên $X$.
3. Trong $\mathbb{P}^4$ thì có: các mặt phẳng $x_0 = x_1 = 0$ và $x_2 = x_3 = 0$ chỉ có điểm chung $[0 : 0 : 0 : 0 : 1]$. Trong $\mathbb{P}^3$ thì không: giao khác rỗng, và mỗi thành phần có số chiều ít nhất là $2 + 2 - 3 = 1$.
:::

::: answer chk:vdim-fibres
1. Thớ trên $(a, b)$ là đường cong $xy = a$ trong mặt phẳng $z = b$. Nó có số chiều thuần $1$ với mọi điểm. Với $a \ne 0$ nó là một hypebol bất khả quy, và với $a = 0$ nó gồm hai đường thẳng.
2. Mỗi thành phần của một thớ khác rỗng có số chiều ít nhất là $2 - 1 = 1$. Vậy không thớ nào vừa hữu hạn vừa khác rỗng. Một thớ có thể rỗng, chẳng hạn với phép chiếu của $V(xy - 1) \times \mathbb{A}^1$ đến tọa độ $x$.
3. Không. Ảnh $C$ trù mật trong $\mathbb{A}^2$. Nếu $C$ mở trong một tập đóng thì tập đóng này chứa bao đóng $\mathbb{A}^2$, nên $C$ sẽ mở trong $\mathbb{A}^2$. Nhưng không lân cận nào của gốc tọa độ nằm trong $C$.
:::

::: answer chk:vdim-irreducible
1. Định thức là một phương trình, không là hằng và khác $0$. Vậy số chiều là $n^2 - 1$. Với $m = n$ và $r = n - 1$ công thức cho đối chiều $(n - (n - 1))^2 = 1$.
2. Có. Phép chiếu thứ nhất là đóng và toàn ánh, và mỗi thớ là một điểm. Vậy @thm:vdim-irreducible áp dụng được, và số chiều là $n$. Đa tạp này là đường chéo, đẳng cấu với $\mathbb{P}^n$.
3. Cho $X = (\{ p \} \times \mathbb{P}^1) \cup (\mathbb{P}^1 \times \{ q \})$ với phép chiếu thứ nhất. Thớ trên $p$ là một đường thẳng, và thớ trên mọi điểm khác là một điểm. Mọi thớ bất khả quy, nhưng $X$ có hai thành phần.
:::

::: answer chk:vdim-hypersurface-model
1. Hiệu của hai phương trình là $y^2 - z^2 = 2$. Vậy ảnh nằm trong hypebol $(y - z)(y + z) = 2$, và $x = y^2 - 1$ cho ánh xạ ngược. Vậy phép chiếu là một đẳng cấu lên hypebol này.
2. Đạo hàm của $T^p - a_1$ là $0$, và $k(t)$ không tách được trên $k(a_1)$. Phần tử $a_2$ là một cách chọn tốt: $k(t)$ có bậc $p + 1$ trên $k(a_2)$, và $T^{p + 1} - a_2$ có đạo hàm $T^p$, không có nghiệm chung với nó.
3. Trong định lý phần tử nguyên thủy. Không có một phần tử nguyên thủy ta sẽ cần nhiều hơn một tọa độ mới bên cạnh $t_1, \dots, t_r$.
:::

::: answer chk:vdim-computing
1. Iđêan của một siêu mặt được sinh bởi một dạng, là tích của các nhân tử bất khả quy của phương trình của nó. Vậy câu trả lời thứ nhất là có. Một mặt phẳng và một đường thẳng không nằm trong nó có các số chiều $2$ và $1$, nên hợp của chúng không có số chiều thuần. Nó không là một giao đầy đủ theo nghĩa tập hợp.
2. Một tập tốt không chứa cả hai biến của bất kỳ tích nào trong ba tích. Các tập $\{ x, z \}$, $\{ x, w \}$ và $\{ y, w \}$ là tốt. Trong ba biến luôn có hai biến kề nhau trong danh sách $x, y, z, w$. Vậy số chiều là $2$.
3. Số điểm là $q^{3m} + q^{2m}$, và theo định lý nó là $q^{mr}$ sai khác một hằng số nhân với $q^{m(r - 1/2)}$. Với $m$ lớn điều này chỉ có thể xảy ra nếu $r = 3$.
:::

## Bài tập

::: solution exr:vdim-axes
Nếu hai trong các tọa độ của một điểm khác $0$ thì một trong các tích khác $0$. Vậy $X$ là hợp của ba trục. Đó là các đường thẳng, nên chúng bất khả quy, và không đường nào chứa đường khác. Vậy $X$ có số chiều thuần $1$.

Lấy $xyz$ và $xy + yz + zx$. Cả hai triệt tiêu trên $X$. Ngược lại, cho cả hai triệt tiêu tại một điểm. Một tọa độ bằng $0$, chẳng hạn $x = 0$. Khi đó đa thức thứ hai là $yz$, nên một tọa độ khác cũng bằng $0$, và điểm nằm trên một trục. Các trường hợp khác cũng như vậy theo tính đối xứng.
:::

::: solution exr:vdim-sl
Nhóm này là tập không điểm của hàm $\det - 1$ trên $\mathbb{A}^{n^2}$. Hàm này khác $0$, vì giá trị của nó tại ma trận không là $-1$. Tập không điểm của nó chứa ma trận đơn vị, nên nó khác rỗng. Theo @thm:vdim-hypersurface nó có số chiều thuần $n^2 - 1$.
:::

::: solution exr:vdim-conics
Cho $S_2$ là không gian các dạng bậc $2$ theo $x, y, z$. Số chiều của nó là $6$. Cho $p \ne q$ là hai điểm. Cố định các vectơ tọa độ của $p$ và $q$. Khi đó $F \mapsto F(p)$ và $F \mapsto F(q)$ là các ánh xạ tuyến tính $S_2 \to k$. Vậy điều kiện $F(p) = F(q) = 0$ xác định một không gian con tuyến tính $W$ của $S_2$.

Hai ánh xạ này độc lập tuyến tính. Với một dạng tuyến tính $L$ có $L(p) = 0$ và $L(q) \ne 0$ dạng $L^2$ bằng $0$ tại $p$ và khác không tại $q$. Điều này cũng đúng khi đổi chỗ $p$ và $q$. Vậy $\dim W = 6 - 2 = 4$, và các đường conic đi qua $p$ và $q$ lập thành một không gian con tuyến tính có số chiều $3$.
:::

::: solution exr:vdim-cusp
Vành $k[C] = k[x, y]/(y^2 - x^3)$ được sinh bởi $1$ và $y$ với tư cách một môđun trên $k[x]$, vì $y^2 = x^3$. Nó được sinh bởi $1, x, x^2$ trên $k[y]$, vì $x^3 = y^2$. Tập $C$ và đường thẳng là afin, nên cả hai ánh xạ là hữu hạn.

Với ánh xạ $x$, thớ trên $0$ được cho bởi $y^2 = 0$ và có một điểm. Thớ trên $1$ được cho bởi $y^2 = 1$. Nó có hai điểm nếu $\operatorname{char} k \ne 2$, và một điểm nếu $\operatorname{char} k = 2$. Với ánh xạ $y$, thớ trên $0$ có một điểm. Thớ trên $1$ được cho bởi $x^3 = 1$. Nó có ba điểm nếu $\operatorname{char} k \ne 3$, và một điểm nếu $\operatorname{char} k = 3$, vì khi đó $x^3 - 1 = (x - 1)^3$.
:::

::: solution exr:vdim-proper-subset
1. Nếu $Y = \emptyset$ thì $\dim Y = -1 < \dim X$. Nếu không, cho $Z_0 \subsetneq \dots \subsetneq Z_s$ là một xích gồm các tập con đóng bất khả quy của $Y$ với $s = \dim Y$. Một xích như vậy tồn tại: số chiều của mỗi thành phần của $Y$ là một số hữu hạn theo @thm:vdim-trdeg. Các $Z_i$ là đóng trong $X$, vì $Y$ là đóng. Hơn nữa $Z_s \subseteq Y \subsetneq X$, và $X$ bất khả quy. Vậy $Z_0 \subsetneq \dots \subsetneq Z_s \subsetneq X$ là một xích trong $X$, và $\dim X \ge s + 1$.
2. Cho $X = V(xz, yz) \subseteq \mathbb{A}^3$ và cho $Y$ là mặt phẳng $z = 0$. Khi đó $Y \ne X$ và $\dim Y = 2 = \dim X$.
:::

::: solution exr:vdim-product
*Đưa về trường hợp đơn giản hơn.* Cho $X_i$ và $Y_j$ là các thành phần của $X$ và $Y$. Các tập $X_i \times Y_j$ là đóng và bất khả quy, và chúng phủ $X \times Y$. Vậy $\dim(X \times Y)$ là số lớn nhất trong các số $\dim(X_i \times Y_j)$, và ta có thể giả sử rằng $X$ và $Y$ bất khả quy. Các tập con mở khác rỗng có cùng số chiều, nên ta cũng có thể giả sử rằng $X$ và $Y$ là afin.

*Bậc siêu việt.* Cho $r = \dim X$ và $s = \dim Y$. Theo A5, @thm:aclo-degree-invariant, một số phần tử sinh của $k[X]$ lập thành một cơ sở siêu việt $u_1, \dots, u_r$ của $k(X)$ trên $k$. Tương tự lấy $v_1, \dots, v_s \in k[Y]$. Ta coi tất cả chúng là các hàm trên $X \times Y$. Trường $k(X \times Y)$ được sinh bởi $k[X]$ và $k[Y]$. Các phần tử của chúng là đại số trên $k(u_1, \dots, u_r)$ và trên $k(v_1, \dots, v_s)$. Vậy $k(X \times Y)$ là đại số trên $k(u_1, \dots, u_r, v_1, \dots, v_s)$.

*Tính độc lập.* Cho $P(u, v) = 0$ trên $X \times Y$ với một đa thức $P = \sum_\alpha c_\alpha(v)u^\alpha$ trên $k$. Cố định $q \in Y$. Hàm $\sum_\alpha c_\alpha(v(q))u^\alpha$ bằng $0$ trên $X$, và các $u_i$ độc lập đại số trên $k$. Vậy $c_\alpha(v(q)) = 0$ với mọi $\alpha$. Điều này đúng với mọi $q$. Vậy $c_\alpha(v) = 0$ trong $k[Y]$, và đa thức $c_\alpha$ bằng $0$, vì các $v_j$ độc lập đại số. Do đó $P = 0$. Vậy $r + s$ hàm này lập thành một cơ sở siêu việt, và $\dim(X \times Y) = r + s$ theo @thm:vdim-trdeg.
:::

::: solution exr:vdim-curve-finite
Cho $q \in Y$. Thớ $\varphi^{-1}(q)$ là đóng trong $X$, và nó không là $X$, vì $\varphi$ không là hằng. Vậy số chiều của nó nhỏ hơn $1$ theo @exr:vdim-proper-subset, và nó là một tập hữu hạn. Theo @prop:vdim-finite-fibres cấu xạ $\varphi$ là hữu hạn. Theo @prop:vdim-finite ảnh của nó là đóng và có số chiều $1$. Nó bất khả quy vì là ảnh của một tập bất khả quy.
:::

::: solution exr:vdim-plane-to-line
Cho $\varphi : \mathbb{P}^n \to \mathbb{P}^1$ là một cấu xạ không là hằng. Ảnh của nó là đóng trong $\mathbb{P}^1$ (@cor:mrat-image), bất khả quy, và không là một điểm. Vậy nó là $\mathbb{P}^1$. Chọn hai điểm khác nhau $q$ và $q'$ của $\mathbb{P}^1$, một thành phần $Z$ của $\varphi^{-1}(q)$ và một thành phần $Z'$ của $\varphi^{-1}(q')$. Theo @thm:vdim-fibres cả hai có số chiều ít nhất là $n - 1$. Vì $2(n - 1) \ge n$ với $n \ge 2$, các tập $Z$ và $Z'$ có một điểm chung theo @thm:vdim-intersection. Nhưng các thớ khác nhau thì rời nhau, mâu thuẫn.
:::

::: solution exr:vdim-two-surfaces
1. Các mặt phẳng $x = y = 0$ và $z = w = 0$ trong $\mathbb{A}^4$ chỉ có gốc tọa độ là điểm chung. Định lý cho chặn $2 + 2 - 4 = 0$ cho số chiều, nên ở đây nó là một đẳng thức.
2. Nếu $x = y = 0$ hoặc $z = w = 0$ thì $xw - yz = 0$. Vậy cả hai mặt phẳng nằm trong $Q$. Nếu chặn của định lý đúng với $Q$ có số chiều $3$ ở vị trí của $\mathbb{A}^4$ thì mỗi thành phần của giao sẽ có số chiều ít nhất là $2 + 2 - 3 = 1$. Nhưng giao là một điểm. Chứng minh hỏng vì đường chéo của $Q$ không được cho bởi ba phương trình trong $Q \times Q$ gần gốc tọa độ.
:::

::: solution exr:vdim-codimension-one
Cho $X_1, \dots, X_l$ là các thành phần của $X$. Cố định $i$. Vì $X_i \ne \mathbb{P}^n$, có một dạng khác không trong $I(X_i)$. Iđêan $I(X_i)$ là nguyên tố, nên nó chứa một nhân tử bất khả quy $F_i$ của dạng này, và $F_i$ là một dạng vì nó là nhân tử của một dạng. Theo tính phân tích duy nhất iđêan $(F_i)$ là nguyên tố. Vậy $V(F_i)$ bất khả quy với iđêan $(F_i)$, và theo @thm:vdim-hypersurface số chiều của nó là $n - 1$. Tập con đóng $X_i$ của $V(F_i)$ có cùng số chiều. Vậy $X_i = V(F_i)$ theo @exr:vdim-proper-subset, và $I(X_i) = (F_i)$.

Các thành phần khác nhau, nên không $F_i$ nào là một bội hằng của một nhân tử khác. Cho $F = F_1 \cdots F_l$. Khi đó $X = V(F)$ là một siêu mặt. Một đa thức nằm trong $I(X) = I(X_1) \cap \dots \cap I(X_l)$ khi và chỉ khi mỗi $F_i$ là ước của nó, tức là khi $F$ là ước của nó. Vậy $I(X) = (F)$.
:::

::: solution exr:vdim-semicontinuous
*Phần 1, đưa về trường hợp đơn giản hơn.* Ta dùng quy nạp theo $\dim X$, cho mọi đa tạp $X$ và mọi $\varphi$. Với $X = \emptyset$ không có gì phải chứng minh. Cho $X_1, \dots, X_l$ là các thành phần của $X$, và cho $e_i(p)$ là số $e(p)$ đối với hạn chế $\varphi_i$ của $\varphi$ trên $X_i$. Số $e(p)$ là số chiều lớn nhất của một tập con đóng bất khả quy của thớ chứa $p$. Mỗi tập con như vậy nằm trong một $X_i$ nào đó. Vậy $e(p)$ là số lớn nhất trong các $e_i(p)$ với $p \in X_i$, và
$$ \{ p \in X : e(p) \ge m \} = \bigcup_{i = 1}^l \{ p \in X_i : e_i(p) \ge m \} . $$
Do đó chỉ cần xét mỗi $X_i$, và ta có thể giả sử rằng $X$ bất khả quy. Ta thay $Y$ bằng bao đóng của $\varphi(X)$. Điều này không thay đổi các thớ, và bây giờ $\varphi$ là trội và $Y$ bất khả quy. Cho $r = \dim X$ và $s = \dim Y$.

*Phần 1, $X$ bất khả quy.* Nếu $m \le r - s$ thì tập đó là $X$ theo phần 1 của @thm:vdim-fibres. Cho $m > r - s$, và cho $V \subseteq Y$ là tập mở của phần 2 của định lý đó. Nếu $\varphi(p) \in V$ thì $e(p) = r - s < m$. Vậy tập đó nằm trong $X' = \varphi^{-1}(Y \setminus V)$. Đây là một tập con đóng của $X$ và không là toàn bộ $X$, nên $\dim X' < r$. Với $p \in X'$ toàn bộ thớ đi qua $p$ nằm trong $X'$, nên $e(p)$ là cùng một số đối với $\varphi : X' \to Y$. Theo quy nạp tập đó là đóng trong $X'$, và do đó trong $X$.

*Phần 2.* Với $m \ge 0$ số chiều của $\varphi^{-1}(q)$ ít nhất là $m$ khi và chỉ khi $q = \varphi(p)$ với một điểm $p$ có $e(p) \ge m$. Vậy tập trong phần 2 là ảnh của tập đóng của phần 1, và nó là đóng theo giả thiết. Nếu $X$ là xạ ảnh thì mỗi tập con đóng của $X$ là xạ ảnh, và ảnh của nó là đóng (@cor:mrat-image).
:::

::: solution exr:vdim-nilpotent
*Các phương trình.* Một ma trận $A$ là lũy linh khi và chỉ khi đa thức đặc trưng của nó là $T^n$, tức là khi mọi trị riêng của nó bằng $0$. Vậy $N$ là tập không điểm chung của $n$ hệ số của $T^{n - 1}, \dots, 1$ trong $\det(T - A)$. Đó là các đa thức theo các phần tử của $A$. Vậy $N$ là đóng, nó chứa ma trận không, và mỗi thành phần có số chiều ít nhất là $n^2 - n$ theo @cor:vdim-many-equations.

*Các tham số.* Cho $U$ là không gian các ma trận tam giác trên chặt. Nó có số chiều $n(n - 1)/2$. Một ma trận lũy linh có một dạng tam giác với các trị riêng $0$ trên đường chéo. Vậy cấu xạ
$$ \psi : \mathrm{GL}_n(k) \times U \to N , \qquad (g, u) \mapsto gug^{-1} $$
là toàn ánh. Nguồn của nó bất khả quy, vì là một tập con mở của một không gian afin. Vậy $N$ bất khả quy.

*Các thớ.* Cho $B$ là nhóm các ma trận tam giác trên khả nghịch. Nó mở trong một không gian có số chiều $n(n + 1)/2$. Nếu $\psi(g, u) = A$ thì cũng có $\psi(gb, b^{-1}ub) = A$ với $b \in B$, và $b^{-1}ub \in U$. Ánh xạ $B \to \psi^{-1}(A)$, $b \mapsto (gb, b^{-1}ub)$, là một đẳng cấu lên một tập con đóng của thớ: ảnh là tập mọi $(h, v)$ trong $\mathrm{GL}_n(k) \times U$ với $g^{-1}h \in B$ và $v = h^{-1}Ah$. Vậy mọi thớ có số chiều ít nhất là $n(n + 1)/2$. Theo phần 2 của @thm:vdim-fibres một thớ nào đó có số chiều $n^2 + n(n - 1)/2 - \dim N$. Do đó
$$ \dim N \le n^2 + \frac{n(n - 1)}2 - \frac{n(n + 1)}2 = n^2 - n . $$
Cùng với chặn thứ nhất ta được $\dim N = n^2 - n$.
:::

::: solution exr:vdim-linear-subspace
Ta cần nhận xét này: với hữu hạn đa tạp xạ ảnh khác rỗng $Z_1, \dots, Z_l$ có một dạng tuyến tính không triệt tiêu trên đa tạp nào trong số chúng. Các dạng tuyến tính triệt tiêu trên $Z_i$ lập thành một không gian con tuyến tính thực sự của $S_1$. Vì $k$ vô hạn, $S_1$ không là hợp của hữu hạn không gian con thực sự.

1. Cho $L_0$ là một dạng tuyến tính không triệt tiêu trên thành phần nào của $X$. Theo @thm:vdim-hypersurface mỗi thành phần của $X \cap V(L_0)$ có số chiều nhiều nhất là $r - 1$. Lặp lại điều này với một dạng $L_1$ không triệt tiêu trên thành phần nào của $X \cap V(L_0)$, và cứ thế. Sau $r + 1$ bước không còn gì, nên $X \cap V(L_0, \dots, L_r) = \emptyset$. Không gian con tuyến tính $\Lambda = V(L_0, \dots, L_r)$ có số chiều ít nhất là $n - r - 1$. Theo phần 2 số chiều của nó nhỏ hơn $n - r$, vì nó không gặp $X$. Vậy số đó là $n - r - 1$.
2. Cho $\Lambda$ là một không gian con tuyến tính có số chiều $s \ge n - r$, và cho $X_1$ là một thành phần của $X$ có số chiều $r$. Khi đó $r + s \ge n$, nên $X_1 \cap \Lambda \ne \emptyset$ theo @thm:vdim-intersection.
3. Cho $M = \mathbb{A}^{(r + 1)(n + 1)}$. Tập $Z$ mọi $(x, (L_0, \dots, L_r))$ trong $X \times M$ với $L_0(x) = \dots = L_r(x) = 0$ là đóng, vì các phương trình này là thuần nhất theo $x$ và là đa thức theo các hệ số của các $L_i$ (@prop:mrat-product). Theo @thm:mrat-complete ảnh của $Z$ trong $M$ là đóng. Ảnh này gồm các danh sách có một không điểm chung trong $X$. Vậy các danh sách khác lập thành một tập mở, và nó khác rỗng theo phần 1.
:::

::: solution exr:vdim-two-quadrics
*Các mặt bậc hai chứa $C$.* Cho $S_2$ là không gian các dạng bậc hai theo $x, y, z, w$, có số chiều $10$. Thay $x = s^3$, $y = s^2t$, $z = st^2$, $w = t^3$ vào. Điều này cho một ánh xạ tuyến tính từ $S_2$ đến không gian các dạng hai biến bậc $6$, có số chiều $7$. Ánh xạ này là toàn ánh, vì mọi đơn thức $s^{6 - i}t^i$ là tích của hai trong bốn đơn thức. Vậy các dạng bậc hai triệt tiêu trên $C$ lập thành một không gian có số chiều $3$. Ba dạng @eq:vdim-three-quadrics độc lập tuyến tính và nằm trong đó, nên chúng là một cơ sở. Sai khác dấu, chúng là các định thức con cỡ $2 \times 2$ của ma trận với các hàng $\ell = (x, y, z)$ và $\ell' = (y, z, w)$. Khai triển một định thức theo hàng đầu tiên của nó. Ta thấy rằng các dạng triệt tiêu trên $C$ chính là các định thức $Q_c = \det(c, \ell, \ell')$ với các hàng $c \in k^3$, $\ell$ và $\ell'$, và rằng $c \mapsto Q_c$ là tuyến tính và song ánh.

*Hai trong số chúng.* Cho $C = V(Q_c, Q_{c'})$. Nếu $c$ và $c'$ phụ thuộc tuyến tính thì tập không điểm của $Q_c$ và $Q_{c'}$ chứa một mặt bậc hai hoặc là $\mathbb{P}^3$. Số chiều của nó ít nhất là $2$, mâu thuẫn. Vậy $c$ và $c'$ độc lập. Có một vectơ $v \in k^3$, $v \ne 0$, với $c \cdot v = c' \cdot v = 0$, trong đó dấu chấm là tổng các tích của các tọa độ. Xét hai phương trình tuyến tính
$$ \ell \cdot v = v_1x + v_2y + v_3z = 0 , \qquad \ell' \cdot v = v_1y + v_2z + v_3w = 0 $$
trong $\mathbb{P}^3$. Các không điểm chung của chúng chứa một đường thẳng $\Lambda$. Tại một điểm của $\Lambda$ ba vectơ $c, \ell, \ell'$ nằm trong mặt phẳng gồm mọi $a \in k^3$ với $a \cdot v = 0$. Vậy chúng phụ thuộc tuyến tính, và $Q_c = 0$ ở đó. Tương tự $Q_{c'} = 0$. Do đó $\Lambda \subseteq V(Q_c, Q_{c'}) = C$.

Nhưng $C$ không chứa đường thẳng nào. Một mặt phẳng gặp $C$ tại nhiều nhất ba điểm (@ex:pvar-planes-cubic). Một mặt phẳng chứa $\Lambda$ sẽ có vô hạn điểm chung với $C$. Mâu thuẫn này cho thấy hai dạng bậc hai không bao giờ có tập không điểm chung là $C$.
:::

::: solution exr:vdim-lang-weil
Phần 2 dùng định lý Lang và Weil, được trích dẫn trong @sec:vdim-computing và không được chứng minh trong cuốn sách này. Các phần 1 và 3 là các chứng minh đầy đủ.

1. Cho $X$ là tập không điểm của $f_1, \dots, f_h \in \mathbb{F}_q[x_1, \dots, x_n]$, và cho $A = \mathbb{F}_q[x_1, \dots, x_n]/(f_1, \dots, f_h)$. Vì $X \ne \emptyset$, ta có $A \ne 0$. Theo chuẩn hóa Noether trên trường $\mathbb{F}_q$ (A7, @prop:nlst-finite-field-normalization) có $y_1, \dots, y_d \in A$, độc lập đại số trên $\mathbb{F}_q$, sao cho $A$ hữu hạn trên $\mathbb{F}_q[y_1, \dots, y_d]$. Bây giờ hãy chuyển từ $\mathbb{F}_q$ sang $k$. Vành $A_k = k[x_1, \dots, x_n]/(f_1, \dots, f_h)$ hữu hạn trên $k[y_1, \dots, y_d]$, và các $y_i$ vẫn độc lập đại số: một cơ sở của $A$ trên $\mathbb{F}_q$ là một cơ sở của $A_k$ trên $k$. Vậy $\dim A_k = d$ (A7, @cor:nlst-polynomial-dimension). Các vành $A_k$ và $k[X]$ chỉ khác nhau ở các phần tử lũy linh, nên chúng có cùng các iđêan nguyên tố, và $d = r$. Mỗi tọa độ $x_i$ thỏa mãn một phương trình monic có một bậc $d_i$ nào đó với các hệ số trong $\mathbb{F}_q[y_1, \dots, y_r]$. Một điểm của $X(\mathbb{F}_{q^m})$ có các giá trị của $y_1, \dots, y_r$ trong $\mathbb{F}_{q^m}$, nên có nhiều nhất $q^{mr}$ danh sách giá trị. Với mỗi danh sách có nhiều nhất $c = d_1 \cdots d_n$ điểm. Vậy $\lvert X(\mathbb{F}_{q^m}) \rvert \le c\, q^{mr}$.
2. Cho $X_1, \dots, X_l$ là các thành phần có số chiều $r$, và $X_{l + 1}, \dots, X_t$ là các thành phần khác. Một điểm của $X$ không được đếm đúng một lần trong $\sum_{i \le l} \lvert X_i(\mathbb{F}_{q^m}) \rvert$ nằm trong một $X_i \cap X_j$ nào đó với $i < j \le l$ hoặc trong một $X_j$ nào đó với $j > l$. Mọi tập này là các tập không điểm của các đa thức trên $\mathbb{F}_q$, và số chiều của chúng nhiều nhất là $r - 1$. Theo phần 1 tất cả chúng có nhiều nhất $c_1q^{m(r - 1)}$ điểm, với một hằng số $c_1$. Một điểm được đếm nhiều nhất $l$ lần, nên
$$ \Bigl\lvert \, \lvert X(\mathbb{F}_{q^m}) \rvert - \sum_{i \le l} \lvert X_i(\mathbb{F}_{q^m}) \rvert \, \Bigr\rvert \le l\,c_1q^{m(r - 1)} . $$
Mỗi $X_i$ với $i \le l$ bất khả quy trên $k$. Theo định lý Lang và Weil $\lvert X_i(\mathbb{F}_{q^m}) \rvert$ khác $q^{mr}$ nhiều nhất một hằng số nhân với $q^{m(r - 1/2)}$. Cộng $l$ bất đẳng thức này và bất đẳng thức ở trên.
3. Một điểm $(a, b) \ne (0, 0)$ với $a^2 = -b^2$ có $b \ne 0$ và $(a/b)^2 = -1$. Nhóm $\mathbb{F}_{3^m}^\times$ là cyclic cấp $3^m - 1$, nên nó chứa một phần tử cấp $4$ khi và chỉ khi $4$ là ước của $3^m - 1$, tức là khi $m$ chẵn. Với $m$ lẻ có một điểm. Với $m$ chẵn tập này gồm hai đường thẳng $x = iy$ và $x = -iy$ với $i^2 = -1$, nên nó có $2 \cdot 3^m - 1$ điểm. Ở đây $r = 1$, và độ lệch so với $3^m$ là $3^m - 1$ trong cả hai trường hợp. Số này không nhiều nhất là $c \cdot 3^{m/2}$ với $m$ lớn. Đa tạp này bất khả quy trên $\mathbb{F}_3$, nhưng không bất khả quy trên $k$. Hai thành phần không là các tập không điểm của các đa thức trên $\mathbb{F}_3$, nên phần 2 cũng không áp dụng được.
:::

::: solution exr:vdim-n-hypersurfaces
Chứng minh này là đầy đủ. Nó theo ý tưởng của Eisenbud và Evans: mỗi lần một dạng làm cho tập xấu nhỏ đi.

1. Ta có thể chọn các tọa độ sao cho $p = [0 : \dots : 0 : 1] \in X$, vì $X \ne \emptyset$. Đặt $S' = k[x_0, \dots, x_{n - 1}]$ và $S = S'[x_n]$. Tập $C_B$ gồm $p$ và mọi điểm có $n$ tọa độ đầu cho một điểm của $B$. Với $B = \mathbb{P}^{n - 1}$ ta có $C_B = \mathbb{P}^n$ và $\dim B + 1 = n$. Vậy khẳng định với $B$ này là định lý.
2. Cho $B$ bất khả quy, và cho $P \subseteq S'$ là iđêan nguyên tố của nó. Một dạng $h \in S$ là một đa thức theo $x_n$ với các hệ số trong $S'$. Ta viết $\bar{h}$ cho cùng đa thức đó với các hệ số trong miền nguyên $S'/P$. Nếu $\bar{h} = 0$ với mọi dạng $h \in I(X)$ thì $C_B \subseteq X$, và có thể lấy $g = 0$ và $B' = \emptyset$. Nếu không, chọn một dạng $g \in I(X)$ với $\bar{g} \ne 0$ sao cho bậc $e$ của $\bar{g}$ theo $x_n$ nhỏ nhất có thể. Cho $\rho \in S'$ là một dạng có lớp là hệ số cao nhất của $\bar{g}$, nên $\rho \notin P$. Cho $h \in I(X)$ là một dạng. Phép chia có dư cho, với một $N$ nào đó,
$$ \bar\rho^N\bar{h} = u\,\bar{g} + v , \qquad u, v \in (S'/P)[x_n] , \quad \deg v < e . $$
Ta có thể lấy $u$ và $v$ thuần nhất. Nâng $u$ lên một dạng trong $S$. Khi đó $v$ là lớp của dạng $\rho^Nh - ug$, nằm trong $I(X)$. Theo cách chọn $e$ ta được $v = 0$. Cho $x \ne p$ là một điểm của $C_B$ với $\rho(x) \ne 0$ và $g(x) = 0$. Các đa thức trong $P$ triệt tiêu tại $x$, nên ta có thể tính với các lớp, và $\rho(x)^Nh(x) = u(x)g(x) = 0$. Vậy $h(x) = 0$ với mọi dạng $h \in I(X)$, và $x \in X$. Vậy $g$ là đủ bên ngoài $C_{B'}$ với $B' = B \cap V(\rho)$.
3. Ta chứng minh khẳng định bằng quy nạp theo $d = \dim B$. Với $d = -1$ ta có $C_B = \{ p \} \subseteq X$, và không cần dạng nào. Cho $d \ge 0$, và cho $B_1, \dots, B_l$ là các thành phần của $B$. Bước 2 cho một dạng $g_i \in I(X)$ và một dạng $\rho_i \in S'$ với mỗi $B_i$, trong đó $\rho_i = 1$ nếu $g_i = 0$. Với mỗi $i$ chọn một dạng $h_i \in S'$ triệt tiêu trên mọi $B_j$ với $j \ne i$, nhưng không triệt tiêu trên $B_i$. Nó tồn tại, vì $B_j \not\supseteq B_i$. Hãy lấy một tích gồm một dạng cho mỗi $j$. Chọn một dạng tuyến tính $L \in S'$ không triệt tiêu trên $B_i$ nào. Bây giờ đặt
$$ g = \sum_{i = 1}^l L^{m_i}h_ig_i , $$
trong đó các số $m_i \ge 0$ làm cho mọi số hạng khác không là các dạng cùng bậc. Khi đó $g \in I(X)$. Trên $C_{B_i}$ chỉ còn lại số hạng có chỉ số $i$.

Cho $B' = \bigcup_i B_i \cap V(\rho_ih_iL)$. Đây là một tập đóng. Iđêan của $B_i$ là nguyên tố và không chứa phần tử nào trong $\rho_i$, $h_i$, $L$. Vậy $B_i \cap V(\rho_ih_iL) \ne B_i$, và $\dim B' \le d - 1$. Theo quy nạp có $d$ dạng trong $I(X)$ mà các không điểm chung trong $C_{B'}$ là các điểm của $X \cap C_{B'}$ (thêm dạng $0$ nếu cần ít hơn). Cùng với $g$ đó là $d + 1$ dạng trong $I(X)$. Cho $x \in C_B$ là một không điểm chung của chúng. Nếu $x = p$ hoặc $x \in C_{B'}$ thì $x \in X$. Nếu không, $\pi(x)$ nằm trong một $B_i$ nào đó và không nằm trong $V(\rho_ih_iL)$. Khi đó $0 = g(x) = L(x)^{m_i}h_i(x)g_i(x)$ cho $g_i(x) = 0$, và $x \in X$ theo bước 2. Điều này chứng minh khẳng định.
:::

::: solution exr:vdim-monomials
1. Chương trình của @alg:vdim-monomial và một danh sách mọi điểm cho bảng này.

| $n$ | $\dim P_n$ | $q = 2$ | $q = 3$ | $q = 5$ |
| --- | --- | --- | --- | --- |
| 2 | 1 | 3 | 5 | 9 |
| 3 | 2 | 5 | 11 | 29 |
| 4 | 2 | 8 | 21 | 65 |
| 5 | 3 | 13 | 43 | 181 |
| 6 | 3 | 21 | 85 | 441 |

2. Một điểm nằm trong $P_n$ khi và chỉ khi không có hai tọa độ kề nhau nào cùng khác $0$. Nếu $x_n = 0$ thì $n - 1$ tọa độ đầu lập thành một điểm bất kỳ của $P_{n - 1}$. Nếu $x_n \ne 0$ thì có $q - 1$ giá trị cho $x_n$, khi đó $x_{n - 1} = 0$, và $n - 2$ tọa độ đầu lập thành một điểm bất kỳ của $P_{n - 2}$. Vậy
$$ N_n(q) = N_{n - 1}(q) + (q - 1)N_{n - 2}(q) , \qquad N_0 = 1 , \quad N_1 = q , $$
trong đó $P_1 = \mathbb{A}^1$ và $P_0$ là một điểm. Điều này cho
$$ \begin{aligned} N_2 &= 2q - 1 , & N_3 &= q^2 + q - 1 , & N_4 &= 3q^2 - 2q , \\ N_5 &= q^3 + 3q^2 - 4q + 1 , & N_6 &= 4q^3 - 2q^2 - 2q + 1 . \end{aligned} $$
Các giá trị với $q = 2, 3, 5$ phù hợp với bảng. Bậc của $N_n$ là $\dim P_n$. Hệ số cao nhất là số các thành phần có số chiều lớn nhất, tức là số các tập gồm $\dim P_n$ biến không kề nhau. Với $n = 4$ đó là $\{ x_1, x_3 \}$, $\{ x_1, x_4 \}$ và $\{ x_2, x_4 \}$. Điều này phù hợp với phần 2 của @exr:vdim-lang-weil.
:::

::: solution exr:vdim-lean
```lean
import Mathlib.Topology.KrullDimension

example {X : Type*} [TopologicalSpace X] (Y : Set X) :
    topologicalKrullDim Y ≤ topologicalKrullDim X :=
  Topology.IsInducing.topologicalKrullDim_le Topology.IsInducing.subtypeVal
```

Phép nhúng `Subtype.val : Y → X` cảm sinh tôpô của `Y`. Bổ đề chuyển một tập con đóng bất khả quy của `Y` thành bao đóng của nó trong `X`. Ánh xạ này giữ các bao hàm thực sự, như trong chứng minh của @thm:vdim-trdeg, nên một xích trong `Y` cho một xích có cùng độ dài trong `X`.
:::
