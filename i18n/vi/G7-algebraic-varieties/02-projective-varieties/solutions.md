---
title: "Lời giải"
source: content/G7-algebraic-varieties/02-projective-varieties/solutions.md
source_hash: "21765fb7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pvar-opening
1. Với $x = 0$ nó cho $(0, -1)$, và với $x = 1$ nó cho $(1, 0)$.
2. Đường thẳng này sinh ra mặt phẳng $2x + 3y = 5z$. Với $z = 0$ ta được đường thẳng đi qua $(3, -2, 0)$.
3. Mặt phẳng $z = 1$. Nó bỏ sót các đường thẳng của mặt nón có $z = 0$. Ở đó $x^2 + y^2 = 0$, nên chúng là các đường thẳng đi qua $(1, i, 0)$ và $(1, -i, 0)$.
:::

::: answer chk:pvar-space
1. Nó nằm trong các mảnh $y \ne 0$ và $z \ne 0$. Trong mảnh thứ nhất nó là $(x, z) = (0, 2)$, và trong mảnh thứ hai $(x, y) = (0, \tfrac12)$.
2. Hiệu của hai phương trình là $z = 0$, và khi đó $x = -y$. Điểm này là $[1 : -1 : 0]$.
3. Trong $\mathbb{P}^4$ chúng gặp nhau theo một không gian con tuyến tính có số chiều ít nhất $2 + 2 - 4 = 0$, nên tại ít nhất một điểm. Trong $\mathbb{P}^5$ chúng có thể rời nhau, vì $2 + 2 = 5 - 1$. Nếu vậy thì qua mỗi điểm nằm ngoài chúng có đúng một đường thẳng gặp cả hai.
:::

::: answer chk:pvar-varieties
1. Iđêan thứ nhất là $(x, y^2)$, được sinh bởi các dạng, nên nó thuần nhất. Iđêan thứ hai thì không. Nó chứa $x + y^2$, nhưng không chứa $x$, vì mọi bội khác không của $x + y^2$ có bậc ít nhất $2$.
2. Nó là hợp của ba đường thẳng đi qua $0$ trong $\mathbb{A}^2$.
3. $\binom{2 + 3}{2} = 10$.
:::

::: answer chk:pvar-nullstellensatz
1. Một đơn thức $x^ay^b$ không nằm trong iđêan khi và chỉ khi $a \le 2$ và $b \le 1$. Bậc lớn nhất của một đơn thức như vậy là $3$, nên $d = 4$.
2. Các không điểm là $[1 : 0]$ và $[0 : 1]$. Iđêan là $(xy)$: nó là iđêan căn, và $(xy)^2 = x^2y \cdot y$ nằm trong iđêan đã cho.
3. Với $y = 0$ ta được $x^3 - xz^2 = x(x - z)(x + z) = 0$. Các điểm là $[0 : 0 : 1]$, $[1 : 0 : 1]$ và $[-1 : 0 : 1]$. Trong đặc số $2$ hai điểm cuối trùng nhau.
:::

::: answer chk:pvar-closure
1. $y^2z = x^3 + x^2z$. Với $z = 0$ ta được $x^3 = 0$, nên điểm duy nhất ở vô cực là $[0 : 1 : 0]$.
2. Bao đóng là $yz^3 = x^4$, và $y = 1$ cho $z^3 = x^4$.
3. Ví dụ $F = xz$. Tập $V(F) \cap \mathbb{A}^2$ là đường thẳng $x = 0$, và bao đóng của nó là $V(x)$, không có phần còn lại của đường thẳng ở vô cực.
:::

::: answer chk:pvar-quadrics
1. Các hạng là $4$ và $2$.
2. Các ma trận $\lambda I$ với $\lambda \ne 0$, theo @lem:pvar-pgl.
3. Đỉnh có số chiều $n - r = 0$. Nó là một điểm.
:::

::: answer chk:pvar-twisted-cubic
1. Phương trình là $s^3 = t^3$, nên $t/s$ là một căn bậc ba của đơn vị. Với $\omega = e^{2\pi i/3}$ các điểm là $[1 : 1 : 1 : 1]$, $[1 : \omega : \omega^2 : 1]$ và $[1 : \omega^2 : \omega : 1]$.
2. Không. Ba điểm đầu tiên nằm trên đường thẳng $z = 0$.
3. Đường thẳng $z = 0$ chứa ba trong số các điểm, nên nó là một phần của đường conic. Phần kia là đường thẳng $x = y$ đi qua hai điểm còn lại. Đường conic là $z(x - y) = 0$.
:::

::: answer chk:pvar-computing
1. $15$ điểm, và một mặt phẳng có $7$ điểm.
2. $7$ điểm, vì điểm duy nhất với $x = 0$ là $[0 : 0 : 1]$.
3. Trong $\mathbb{F}_3$ phần tử $-1$ không là một bình phương, nên $x^2 + y^2 = 0$ cho $x = y = 0$ và một điểm $[0 : 0 : 1]$. Dạng $x^2 - y^2$ cho hai đường thẳng, với $2 \cdot 3 + 1 = 7$ điểm.
:::

## Lời giải

::: solution exr:pvar-hyperbola-infinity
Bao đóng là $x^2 - y^2 = z^2$ theo @cor:pvar-hypersurface-closure. Với $z = 0$ ta được $(x - y)(x + y) = 0$, nên các điểm ở vô cực là $[1 : 1 : 0]$ và $[1 : -1 : 0]$, các phương của các đường tiệm cận. Trong đặc số $2$ đây là một điểm. Ở đó $x^2 - y^2 - 1 = (x + y + 1)^2$, và “hypebol” là một đường thẳng.
:::

::: solution exr:pvar-parabola-tangent
Bao đóng là $x^2 = yz$. Với $z = 0$ ta được $x^2 = 0$, nên điểm chung duy nhất là $[0 : 1 : 0]$, được đếm hai lần. Trong mảnh $y = 1$ với các tọa độ $(x, z)$ đường cong là $z = x^2$, điểm này là gốc tọa độ, và đường thẳng ở vô cực là $z = 0$. Đây là tiếp tuyến của parabol $z = x^2$ tại gốc tọa độ, vì đạo hàm của $x^2$ bằng $0$ tại $x = 0$.
:::

::: solution exr:pvar-space-f3
Theo @prop:pvar-count-space, $\mathbb{P}^3(\mathbb{F}_3)$ có $1 + 3 + 9 + 27 = 40$ điểm, và một mặt phẳng có $1 + 3 + 9 = 13$ điểm. Cố định một điểm $p$. Mỗi điểm trong $39$ điểm còn lại nằm trên đúng một đường thẳng đi qua $p$, và mỗi đường thẳng như vậy có $4$ điểm, tức là $3$ điểm khác. Điều này cho $39/3 = 13$ đường thẳng.
:::

::: solution exr:pvar-rank-xyz
Ma trận đối xứng có $0$ trên đường chéo và $\tfrac12$ ở mọi chỗ khác. Định thức của nó là $2 \cdot (\tfrac12)^3 = \tfrac14 \ne 0$, nên hạng là $3$. Theo phần 3 của @thm:pvar-quadrics dạng này không là một tích của hai dạng tuyến tính.
:::

::: solution exr:pvar-homogeneous-ideal
Cho $J$ thuần nhất. Các phần thuần nhất của các phần tử của $J$ nằm trong $J$, và mỗi phần tử là tổng của các phần của nó. Vậy các dạng này sinh ra $J$. Ngược lại cho $J$ được sinh bởi các dạng $G_j$ có các bậc $d_j$. Một phần tử là $f = \sum_j h_jG_j$ với hữu hạn số hạng. Phần bậc $e$ của nó là $\sum_j (h_j)_{e - d_j}G_j$, trong đó $(h_j)_i$ là phần của $h_j$ có bậc $i$. Phần này nằm trong $J$.

Nếu $\operatorname{char} k \ne 2$, iđêan chứa $2x$ và $2y^2$, nên nó là $(x, y^2)$, và nó thuần nhất. Nếu $\operatorname{char} k = 2$, hai phần tử sinh bằng nhau, và iđêan là $(x + y^2)$. Mọi bội khác không của $x + y^2$ có bậc ít nhất $2$, nên $x$ không nằm trong iđêan. Iđêan không thuần nhất.
:::

::: solution exr:pvar-ideal-homogeneous
1. Cho $f = \sum_d f_d$ nằm trong $I(X)$, và cho $a$ là một vectơ tọa độ của một điểm của $X$. Với mọi $\lambda \ne 0$ trong $K$ vectơ $\lambda a$ là một vectơ tọa độ của cùng điểm đó. Vậy $0 = f(\lambda a) = \sum_d f_d(a)\lambda^d$. Đây là một đa thức theo $\lambda$ có vô số không điểm, nên mọi hệ số $f_d(a)$ của nó bằng $0$. Do đó $f_d \in I(X)$ với mọi $d$.
2. Phần tử khác không duy nhất của $\mathbb{F}_2$ là $1$, nên điểm này chỉ có vectơ tọa độ $(1, 0)$. Đa thức $x^2 + x$ triệt tiêu tại đó, còn các phần thuần nhất $x^2$ và $x$ của nó thì không.
:::

::: solution exr:pvar-linear
Cho $L = \mathbb{P}(V)$ và $M = \mathbb{P}(W)$. Các giả thiết nói rằng $V \cap W = 0$ và $\dim V + \dim W = (\dim L + 1) + (\dim M + 1) = n + 1$. Vậy $k^{n + 1} = V \oplus W$. Cho $p = [a]$ nằm ngoài $L \cup M$, và viết $a = v + w$ với $v \in V$ và $w \in W$. Cả hai đều khác không, vì $p$ không nằm trong $M$ và không nằm trong $L$. Đường thẳng $\mathbb{P}(\operatorname{span}(v, w))$ chứa $p$, điểm $[v]$ của $L$ và điểm $[w]$ của $M$.

Bây giờ cho $N$ là một đường thẳng bất kỳ đi qua $p$, gặp $L$ tại $[v']$ và $M$ tại $[w']$. Hai điểm này khác nhau, nên $N = \mathbb{P}(\operatorname{span}(v', w'))$ và $a = \alpha v' + \beta w'$. Phân tích của $a$ trong $V \oplus W$ là duy nhất, nên $v = \alpha v'$ và $w = \beta w'$. Do đó $N$ là đường thẳng ở trên. Một vectơ $\alpha v + \beta w$ nằm trong $V$ chỉ khi $\beta = 0$, nên $[v]$ là điểm duy nhất của $L$ trên đường thẳng này, và $[w]$ là điểm duy nhất của $M$.
:::

::: solution exr:pvar-irreducible-cone
Vì $X \ne \emptyset$, ta có $I(X) \ne S$, và $I(X)$ là iđêan của $C(X)$ theo @prop:pvar-cone.

*$C(X)$ là bất khả quy khi và chỉ khi $I(X)$ là nguyên tố.* Đây là phần 2 của @thm:avar-dictionary.

*Nếu $I(X)$ là nguyên tố thì $X$ là bất khả quy.* Cho $X = X_1 \cup X_2$ với các tập đóng $X_i \ne X$. Vì $X_i = V(I(X_i))$, có các dạng $F_i \in I(X_i)$ không nằm trong $I(X)$. Tích $F_1F_2$ triệt tiêu trên $X$, nên nó nằm trong $I(X)$, và $I(X)$ không nguyên tố.

*Nếu $X$ là bất khả quy thì $I(X)$ là nguyên tố.* Giả sử $fg \in I(X)$, nhưng $f$ và $g$ không nằm trong $I(X)$. Bỏ khỏi $f$ và $g$ mọi phần thuần nhất nằm trong $I(X)$. Tích vẫn nằm trong $I(X)$, và bây giờ các phần $f_d$ và $g_e$ có bậc cao nhất không nằm trong $I(X)$. Phần có bậc cao nhất của $fg$ là $f_dg_e$, và nó nằm trong $I(X)$, vì $I(X)$ là thuần nhất. Vậy $X$ là hợp của các tập con đóng $X \cap V(f_d)$ và $X \cap V(g_e)$ của nó, và không tập nào trong hai tập này là $X$. Đây là một mâu thuẫn.
:::

::: solution exr:pvar-closure-irreducible
Theo @prop:pvar-pieces tôpô của $\mathbb{A}^n$ là tôpô mà nó có như một tập con của $\mathbb{P}^n$.

1. Cho $X$ là bất khả quy, và cho $\overline{X} = Y_1 \cup Y_2$ với các tập đóng. Khi đó $X = (X \cap Y_1) \cup (X \cap Y_2)$, nên $X \subseteq Y_1$, chẳng hạn. Vì $Y_1$ là đóng, $\overline{X} \subseteq Y_1$.
2. Hợp $\overline{X_1} \cup \dots \cup \overline{X_r}$ là đóng và chứa $X$, và nó nằm trong $\overline{X}$. Vậy nó là $\overline{X}$. Mỗi $\overline{X_i}$ là bất khả quy theo phần 1. Nếu $\overline{X_i} \subseteq \overline{X_j}$ thì ta lấy giao với $\mathbb{A}^n$ và được $X_i \subseteq X_j$ theo @thm:pvar-closure, nên $i = j$. Các tập đóng bất khả quy có hợp là $\overline{X}$ và không có bao hàm nào giữa chúng là các thành phần bất khả quy (@sec:avar-components). Mỗi $\overline{X_i}$ chứa tập khác rỗng $X_i \subseteq \mathbb{A}^n$, nên nó không nằm trong $H_\infty$.
:::

::: solution exr:pvar-cubic-ideal
1. Modulo ba dạng này ta có $x_1^2 \equiv x_0x_2$, $x_1x_2 \equiv x_0x_3$ và $x_2^2 \equiv x_1x_3$. Lấy một đơn thức trong đó $x_1$ và $x_2$ xuất hiện tổng cộng ít nhất hai lần. Nó chứa $x_1^2$, $x_1x_2$ hoặc $x_2^2$, và ta dùng đồng dư thức tương ứng. Số các nhân tử $x_1$ và $x_2$ giảm đi $1$ hoặc $2$. Sau hữu hạn bước còn lại nhiều nhất một nhân tử như vậy.
2. Ba dạng này nằm trong $I(C)$. Cho $F \in I(C)$ là một dạng bậc $d$. Theo phần 1, $F \equiv G$, trong đó $G$ là một tổ hợp của các đơn thức trong danh sách, và $G \in I(C)$. Đặt $x_i = s^{3 - i}t^i$. Các đơn thức của danh sách trở thành
$$ x_0^ax_3^b \mapsto s^{3a}t^{3b} , \qquad x_0^ax_1x_3^b \mapsto s^{3a + 2}t^{3b + 1} , \qquad x_0^ax_2x_3^b \mapsto s^{3a + 1}t^{3b + 2} . $$
Đây là các đơn thức khác nhau theo $s$ và $t$: số mũ của $t$ modulo $3$ cho biết loại, và khi đó các số mũ cho $a$ và $b$. Vậy các hệ số của $G$ là các hệ số của đa thức $G(s^3, s^2t, st^2, t^3)$. Nó triệt tiêu với mọi $s, t \in k$, nên nó bằng $0$. Do đó $G = 0$ và $F \in (Q_1, Q_2, Q_3)$. Vì $I(C)$ được sinh bởi các dạng, hai iđêan bằng nhau.
3. Mọi vectơ tọa độ của một điểm của $C$ có dạng $(s^3, s^2t, st^2, t^3)$: với $\lambda = \mu^3$, $\lambda(s^3, s^2t, st^2, t^3)$ là vectơ của $(\mu s, \mu t)$. Vậy một đa thức $f$ nằm trong $I(C)$ khi và chỉ khi $f(s^3, s^2t, st^2, t^3) = 0$ trong $k[s, t]$. Vậy $I(C)$ là hạt nhân của một đồng cấu vành từ $S$ đến $k[s, t]$. Vành thương $S/I(C)$ đẳng cấu với một vành con của một miền nguyên, và nó là một miền nguyên.
:::

::: solution exr:pvar-frames
1. Bài học cho một ánh xạ xạ ảnh $T_0$ đưa $[e_0], \dots, [e_n], [u]$ đến $p_0, \dots, p_{n + 1}$. Nếu $T$ giữ cố định mọi $p_i$ thì $T_0^{-1}TT_0$ giữ cố định $[e_0], \dots, [e_n], [u]$. Cho $A$ là ma trận của nó. Khi đó $Ae_i = \lambda_ie_i$ và $Au = \mu u$. Nhưng $Au = \sum_i \lambda_ie_i$, nên mọi $\lambda_i = \mu$, và ánh xạ này là ánh xạ đồng nhất. Vậy $T$ là ánh xạ đồng nhất. Nếu $T$ và $T'$ cùng đưa $p_i$ đến $q_i$ với mọi $i$ thì $T^{-1}T'$ giữ cố định mọi $p_i$, và $T = T'$.
2. Có $q^2 + q + 1$ cách chọn điểm thứ nhất và $q^2 + q$ cách chọn điểm thứ hai. Điểm thứ ba phải nằm ngoài đường thẳng đi qua chúng, nên còn $q^2$ cách chọn. Điểm thứ tư phải nằm ngoài ba đường thẳng gặp nhau từng đôi một tại ba điểm khác nhau. Các đường thẳng này có tổng cộng $3(q + 1) - 3 = 3q$ điểm, nên còn $q^2 + q + 1 - 3q = (q - 1)^2$ cách chọn. Chứng minh của @prop:pvar-frames và phần 1 đúng trên mọi trường. Vậy $\mathrm{PGL}_3(\mathbb{F}_q)$ có đúng một phần tử cho mỗi danh sách, đó là ánh xạ đưa danh sách chính tắc đến nó. Do đó
$$ |\mathrm{PGL}_3(\mathbb{F}_q)| = (q^2 + q + 1)(q^2 + q)\,q^2(q - 1)^2 . $$
Với $q = 2$ số này là $7 \cdot 6 \cdot 4 \cdot 1 = 168$.
:::

::: solution exr:pvar-char-two
1. Điểm $p$ không nằm trên $X$, vì $1 \ne 0$. Các điểm khác của đường thẳng đi qua $p$ và $[0 : b : c]$ là $[t : b : c]$ với $t \in k$. Một điểm như vậy nằm trên $X$ khi $t^2 = bc$. Trong đặc số $2$ phương trình $t^2 = e^2$ nói rằng $(t - e)^2 = 0$, nên mỗi phần tử của $k$ có đúng một căn bậc hai. Vậy có đúng một điểm.
2. Cho $p$ có tính chất này. Chọn các tọa độ với $p = [1 : 0 : 0]$ và viết $Q = \alpha x^2 + x\,\ell(y, z) + g(y, z)$. Nếu $\alpha = 0$ thì $p$ nằm trên đường conic, và $\ell \ne 0$, vì nếu không thì hạng nhiều nhất là $2$. Với $\ell(b, c) \ne 0$ đường thẳng đi qua $p$ và $[0 : b : c]$ chứa một điểm thứ hai, với $t = -g(b, c)/\ell(b, c)$. Đây là một mâu thuẫn. Nếu $\alpha \ne 0$ thì $\alpha t^2 + \ell(b, c)t + g(b, c)$ có đúng một không điểm $t$ với mọi $(b, c) \ne 0$. Vậy biệt thức $\ell(b, c)^2 - 4\alpha g(b, c)$ của nó bằng $0$. Vì $k$ là vô hạn, $\ell^2 = 4\alpha g$ như các đa thức. Khi đó $Q = \alpha\bigl(x + \ell/(2\alpha)\bigr)^2$, có hạng $1$.
:::

::: solution exr:pvar-transversals
*Một đường thẳng qua mỗi điểm.* Cho $p \in L_1$. Các đường thẳng $L_2$ và $L_3$ rời nhau, $1 + 1 = 3 - 1$, và $p$ không nằm trên đường nào trong hai đường này. Theo phần 2 của @prop:pvar-linear có đúng một đường thẳng $T_p$ đi qua $p$ gặp $L_2$ và $L_3$. Một đường thẳng gặp cả ba đường thì khác $L_1$, vì $L_1$ không gặp $L_2$. Vậy nó gặp $L_1$ tại một điểm $p$, và nó là $T_p$.

*Các đường thẳng chéo nhau, và hợp là một mặt bậc hai.* Cho $L_i = \mathbb{P}(V_i)$. Khi đó $k^4 = V_1 \oplus V_2$. Mặt phẳng $V_3$ của $k^4$ chỉ gặp $V_1$ và $V_2$ tại $0$. Vậy mỗi $v \in V_1$ có đúng một $g(v) \in V_2$ với $v + g(v) \in V_3$, và $g : V_1 \to V_2$ là một đẳng cấu. Đường thẳng $T_{[v]}$ là $\mathbb{P}(\operatorname{span}(v, g(v)))$, vì đường thẳng này chứa $[v]$, $[g(v)]$ và $[v + g(v)]$. Nếu $\alpha v + \beta g(v) = \alpha'w + \beta'g(w) \ne 0$ với $v, w \in V_1$ khác không thì $\alpha v = \alpha'w$ và $\beta v = \beta'w$, nên $[v] = [w]$. Do đó các đường thẳng $T_{[v]}$ và $T_{[w]}$ khác nhau thì chéo nhau.

Lấy một cơ sở $e_1, e_2$ của $V_1$, và viết một vectơ thành $x_0e_1 + x_1e_2 + x_2g(e_1) + x_3g(e_2)$. Với $v = v_1e_1 + v_2e_2$ các điểm của $T_{[v]}$ có các tọa độ $(\alpha v_1, \alpha v_2, \beta v_1, \beta v_2)$. Chúng thỏa mãn
$$ x_0x_3 - x_1x_2 = 0 . $$
Ngược lại, nếu một vectơ thỏa mãn phương trình này thì $(x_0, x_1)$ và $(x_2, x_3)$ phụ thuộc tuyến tính, nên chúng là các bội của một vectơ $(v_1, v_2) \ne 0$. Vậy hợp của các đường thẳng là mặt bậc hai này. Ma trận đối xứng của nó có định thức $\tfrac1{16} \ne 0$, và hạng là $4$.
:::

::: solution exr:pvar-four-points
Một ánh xạ xạ ảnh thay đổi iđêan bằng một phép thế tuyến tính khả nghịch, phép này giữ nguyên số lượng và các bậc của các phần tử sinh. Vậy theo @prop:pvar-frames ta có thể lấy $X = \{ [1 : 0 : 0], [0 : 1 : 0], [0 : 0 : 1], [1 : 1 : 1] \}$. Cho
$$ G_1 = xy - xz , \qquad G_2 = xy - yz . $$
Cả hai triệt tiêu trên $X$. Cho $J = (G_1, G_2)$, sao cho $xy \equiv xz \equiv yz$ modulo $J$.

*Các đơn thức.* Ta gọi một đơn thức là hỗn hợp nếu nó chứa ít nhất hai trong số các biến. Ta chứng tỏ bằng quy nạp theo $d \ge 2$ rằng mọi đơn thức hỗn hợp bậc $d$ đồng dư với nhau modulo $J$. Với $d = 2$ đây là dòng ở trên. Cho điều này đúng với $d$, và cho $m$ là một đơn thức hỗn hợp bậc $d$. Khi đó
$$ mx \equiv y^{d - 1}z \cdot x = y^{d - 1} \cdot xz \equiv y^{d - 1} \cdot yz \equiv my , \qquad mz \equiv x^{d - 1}y \cdot z = x^{d - 1} \cdot yz \equiv x^{d - 1} \cdot xy \equiv mx . $$
Một đơn thức hỗn hợp bậc $d + 1 \ge 3$ là một đơn thức hỗn hợp bậc $d$ nhân với một biến. Vậy tất cả chúng đồng dư với nhau.

*Các dạng.* Cho $F \in I(X)$ là một dạng bậc $d$. Với $d = 0$, $F = 0$. Với $d = 1$, các không điểm tại ba điểm đầu tiên cho $F = 0$. Với $d \ge 2$,
$$ F \equiv \alpha x^d + \beta y^d + \gamma z^d + \delta\, x^{d - 1}y \pmod J . $$
Vế phải triệt tiêu trên $X$. Ba điểm đầu tiên cho $\alpha = \beta = \gamma = 0$, và khi đó $[1 : 1 : 1]$ cho $\delta = 0$. Vậy $F \in J$, và $I(X) = J$.
:::

::: solution exr:pvar-pappus
Viết $P_{ij} = A_iB_j \cap A_jB_i$. Ta dùng mảnh afin gồm các điểm $D(x, y, 1)$, với đường thẳng ở vô cực gồm các điểm $D(x, y, 0)$. Điểm ở vô cực của đường thẳng đi qua $D(x, y, 1)$ và $D(x', y', 1)$ là $D(x - x', y - y', 0)$.

*Một tiêu chuẩn.* Cho $\ell$ là đường thẳng $y = 0$ và $m$ là đường thẳng $x = 0$. Cho $A_i = (a_i, 0)$ và $B_i = (0, b_i)$ với $a_i, b_i \ne 0$. Điểm ở vô cực của $A_iB_j$ là $D(a_i, -b_j, 0)$, và của $A_jB_i$ là $D(a_j, -b_i, 0)$. Chúng bằng nhau khi và chỉ khi có một $\lambda \in D$ thỏa mãn $\lambda a_i = a_j$ và $\lambda b_j = b_i$. Vậy
$$ P_{ij} \text{ ở vô cực} \iff a_ja_i^{-1} = b_ib_j^{-1} . $$

*Định lý Pappus cho $pr = rp$.* Cho $p$ và $r$ là các phần tử khác không của $D$. Nếu $p = 1$, $r = 1$ hoặc $rp = 1$ thì chúng giao hoán. Nếu không, đặt
$$ a_1 = 1 , \quad a_2 = p , \quad a_3 = rp , \qquad b_1 = pr , \quad b_2 = r , \quad b_3 = 1 . $$
Các $a_i$ khác nhau, và các $b_i$ cũng vậy. Ta có $a_2a_1^{-1} = p = b_1b_2^{-1}$ và $a_3a_2^{-1} = r = b_2b_3^{-1}$. Vậy theo tiêu chuẩn các điểm $P_{12}$ và $P_{23}$ ở vô cực. Chúng là $D(1, -r, 0)$ và $D(p, -1, 0) = D(1, -p^{-1}, 0)$, và chúng khác nhau vì $rp \ne 1$. Theo định lý Pappus $P_{13}$ nằm trên đường thẳng đi qua chúng, là đường thẳng ở vô cực. Vậy $a_3a_1^{-1} = b_1b_3^{-1}$, tức là $rp = pr$. Do đó $D$ giao hoán.

*Một trường thỏa mãn định lý Pappus.* Cho $D$ giao hoán. Nếu $P_{12} = P_{23}$ thì không có gì phải chứng minh. Nếu không, cho $h$ là đường thẳng đi qua $P_{12}$ và $P_{23}$. Ta phải chứng tỏ $P_{13} \in h$.

Không $A_i$ nào và không $B_i$ nào nằm trên $h$. Trước hết, $P_{ij}$ không là điểm nào trong $A_i, A_j, B_i, B_j$: đường thẳng $A_jB_i$ chỉ gặp $\ell$ tại $A_j$ và chỉ gặp $m$ tại $B_i$, và với $A_iB_j$ các điểm này là $A_i$ và $B_j$. Nếu $A_1 \in h$ thì $h = A_1P_{12} = A_1B_2$. Điểm $P_{23}$ nằm trên $h$ và trên $A_3B_2$, nên nó là $B_2$, là một mâu thuẫn. Trường hợp $A_3 \in h$ cũng như vậy với $1$ và $3$ đổi chỗ cho nhau. Nếu $A_2 \in h$ thì $h = A_2P_{12} = A_2B_1$ và $h = A_2P_{23} = A_2B_3$, nhưng các đường thẳng này khác nhau. Với các $B_i$ hãy đổi chỗ các chữ $A$ và $B$.

Cho $O = \ell \cap m$. Ta chọn các tọa độ trong đó $h$ là đường thẳng ở vô cực $z = 0$.

- Nếu $O \notin h$ thì các phương trình của $h$, $\ell$ và $m$ là các dạng tuyến tính độc lập, và ta có thể lấy $\ell$ và $m$ như trong tiêu chuẩn. Trong một $D$ giao hoán tiêu chuẩn nói rằng $P_{ij}$ ở vô cực khi và chỉ khi $a_ib_i = a_jb_j$. Điều này đúng với các cặp $12$ và $23$, nên $a_1b_1 = a_2b_2 = a_3b_3$, và $P_{13}$ ở vô cực.
- Nếu $O \in h$ thì $\ell$ và $m$ song song trong mảnh này, và ta có thể lấy các phương trình $y = 0$ và $y = 1$. Cho $A_i = (a_i, 0)$ và $B_i = (b_i, 1)$. Đường thẳng $A_iB_j$ có điểm ở vô cực $D(b_j - a_i, 1, 0)$. Vậy $P_{ij}$ ở vô cực khi và chỉ khi $b_j - a_i = b_i - a_j$, tức là $a_i + b_i = a_j + b_j$. Một lần nữa các cặp $12$ và $23$ cho cặp $13$.
:::

::: solution exr:pvar-rational-normal-curve
Một ánh xạ xạ ảnh đưa một đường cong hữu tỉ chuẩn tắc đến một đường cong hữu tỉ chuẩn tắc, vì một ma trận khả nghịch đưa một cơ sở $F_0, \dots, F_n$ đến một cơ sở. Cho $p_0, \dots, p_{n + 2}$ là các điểm. Theo @prop:pvar-frames ta có thể giả sử
$$ p_i = [e_i] \ (0 \le i \le n) , \qquad p_{n + 1} = [1 : \dots : 1] , \qquad p_{n + 2} = [a_0 : \dots : a_n] . $$
Nếu $a_i = 0$ thì siêu phẳng $x_i = 0$ chứa $p_{n + 2}$ và $n$ điểm $p_j$ với $j \le n$, $j \ne i$. Nếu $a_i = a_j$ với $i \ne j$ thì siêu phẳng $x_i = x_j$ chứa $p_{n + 1}$, $p_{n + 2}$ và $n - 1$ trong số các điểm $p_0, \dots, p_n$. Cả hai đều không thể xảy ra, nên các $a_i$ khác không và khác nhau. Cho $b_i = 1/a_i$.

*Sự tồn tại.* Cho $F_i = \prod_{j \ne i} (t - b_js)$, trong đó $j$ chạy từ $0$ đến $n$. Đây là một dạng bậc $n$. Nó bằng $0$ tại $[1 : b_l]$ với $l \ne i$ và khác $0$ tại $[1 : b_i]$. Vậy $F_0, \dots, F_n$ là độc lập, và vì các dạng bậc $n$ theo $s, t$ có số chiều $n + 1$, chúng là một cơ sở. Đường cong đi qua mọi điểm:

- tại $[1 : b_i]$ chỉ $F_i$ khác $0$, và điểm này là $p_i$;
- tại $[0 : 1]$ mọi $F_i$ bằng $1$, và điểm này là $p_{n + 1}$;
- tại $[1 : 0]$ ta có $F_i = \prod_{j \ne i}(-b_j)$, bằng một hằng số nhân với $1/b_i = a_i$, và điểm này là $p_{n + 2}$.

*Tính duy nhất.* Cho một đường cong hữu tỉ chuẩn tắc với cơ sở $G_0, \dots, G_n$ đi qua các điểm, và cho $\tau_i \in \mathbb{P}^1$ là một tham số của $p_i$. Các $\tau_i$ khác nhau. Một ánh xạ xạ ảnh của $\mathbb{P}^1$ thay đổi tham số và giữ nguyên đường cong, nên ta có thể giả sử $\tau_{n + 1} = [0 : 1]$ và $\tau_{n + 2} = [1 : 0]$. Khi đó $\tau_i = [1 : \beta_i]$ với $\beta_i \ne 0$ khi $i \le n$. Dạng $G_i$ có bậc $n$ và bằng $0$ tại $n$ điểm $\tau_j$ với $j \le n$, $j \ne i$. Vậy $G_i = c_i\prod_{j \ne i}(t - \beta_js)$. Tại $[0 : 1]$ điểm này là $[c_0 : \dots : c_n] = p_{n + 1}$, nên mọi $c_i$ bằng nhau, và ta có thể lấy $c_i = 1$. Tại $[1 : 0]$ điểm này là $[1/\beta_0 : \dots : 1/\beta_n] = p_{n + 2}$. Vậy có một $\lambda \ne 0$ với $1/\beta_i = \lambda a_i$, tức là $\beta_i = b_i/\lambda$ với mọi $i$. Bây giờ $G_i(\lambda s, t) = \prod_{j \ne i}(t - b_js) = F_i(s, t)$. Hai đường cong chỉ khác nhau một phép đổi tham số, nên chúng bằng nhau.
:::

::: solution exr:pvar-conics-f5
Cốt lõi của một chương trình là một vòng lặp trên $\mathbb{P}^5(\mathbb{F}_5)$ bao quanh một vòng lặp trên $\mathbb{P}^2(\mathbb{F}_5)$. Cả hai dùng @alg:pvar-count.

```go file=examples/G7/projective/projective.go region=by-rank
Count(5, p, func(a []int) int {
    q := Conic(a)
    points := Count(2, p, func(b []int) int { return q.At([3]int(b)) })
    classes[Class{q.Rank(p), points}]++
    return 0
})
```

Nó tìm được các số sau.

| hạng | số điểm | số đường conic |
|---|---|---|
| $1$ | $6$ | $31$ |
| $2$ | $11$ | $465$ |
| $2$ | $1$ | $310$ |
| $3$ | $6$ | $3100$ |

Tổng cộng là $(5^6 - 1)/4 = 3906$. Tính bằng tay, một đường conic hạng $1$ là $\ell^2 = 0$ với một trong $31$ đường thẳng. Một đường conic hạng $2$ là một tích thì được cho bởi hai đường thẳng khác nhau, và có $\binom{31}{2} = 465$ cặp. Các đường conic hạng $2$ khác có một trong $31$ điểm làm đỉnh. Nếu đỉnh là $[1 : 0 : 0]$ thì dạng này là một dạng bất khả quy bậc $2$ theo $y$ và $z$, sai khác một thừa số. Chúng tương ứng với các đa thức monic bất khả quy bậc $2$ trên $\mathbb{F}_5$. Có $25$ đa thức monic bậc $2$, trong đó $5 + \binom52 = 15$ đa thức là các tích, nên $10$ đa thức là bất khả quy. Điều này cho $31 \cdot 10 = 310$. Các đường conic còn lại, gồm $3906 - 31 - 465 - 310 = 3100$ đường, có hạng $3$.
:::

::: solution exr:pvar-homogenize-product
1. Cho $d = \deg f$ và $e = \deg g$. Phần bậc $d + e$ của $fg$ là tích của các phần có bậc cao nhất của $f$ và $g$. Nó khác $0$, vì một vành đa thức trên một trường là một miền nguyên. Vậy $\deg(fg) = d + e$, và
$$ (fg)^{\mathrm{h}} = x_0^{d + e}\, f\!\left( \tfrac{x_1}{x_0}, \dots, \tfrac{x_n}{x_0} \right) g\!\left( \tfrac{x_1}{x_0}, \dots, \tfrac{x_n}{x_0} \right) = f^{\mathrm{h}} g^{\mathrm{h}} . $$
2. Trong Lean hai bước này là các bổ đề `natDegree_mul`, cần $f \ne 0$ và $g \ne 0$, và `Polynomial.homogenize_mul`.

```lean
import Mathlib

open Polynomial

example {k : Type*} [Field k] (f g : k[X]) :
    (f * g).homogenize (f * g).natDegree =
      f.homogenize f.natDegree * g.homogenize g.natDegree := by
  by_cases hf : f = 0
  · simp [hf]
  by_cases hg : g = 0
  · simp [hg]
  rw [natDegree_mul hf hg]
  exact homogenize_mul f g le_rfl le_rfl
```
:::
