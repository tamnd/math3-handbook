---
title: Lời giải
source: content/G5-algebraic-topology/03-van-kampen/solutions.md
source_hash: "4c1dbc66"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:svk-examples
1. Ánh xạ $(r_a)_*$ biến $[a]$ thành $1$ và $[b]$ thành $0$, nên lớp của $a \cdot b \cdot a^{-1} \cdot a \cdot a$ đi đến $1 + 0 - 1 + 1 + 1 = 2$.
2. $a b b^{-1} a^{-1} b$ rút gọn thành $b$, còn $a^{-1} b a b^{-1} b a^{-1}$ rút gọn thành $a^{-1} b a a^{-1}$ rồi thành $a^{-1} b$.
3. Nếu $\varphi \colon G \to A$ là một đồng cấu và $A$ abel thì $\varphi(g h g^{-1} h^{-1}) = \varphi(g) \varphi(h) \varphi(g)^{-1} \varphi(h)^{-1} = 1$, vì các thừa số giao hoán với nhau.
:::

::: answer chk:svk-free-product
1. Từ ghép được là $x y y x x y y = x y^2 x^2 y^2$. Vì $x^2 = 1$ nên nó trở thành $x y^4 = x y$. Vậy dạng chuẩn tắc là $x y$.
2. $\varphi(s t s) = \sigma \tau \sigma$ biến $x$ thành $\sigma(\tau(-x)) = \sigma(1 + x) = -1 - x$, phép đối xứng qua $-\frac12$. Hơn nữa $(s t s)^2 = s t s s t s = s t t s = s s = 1$.
3. Một đồng cấu đi ra từ $G_1 \ast_H G_2$ là một cặp $\varphi_1$, $\varphi_2$ với $\varphi_1 i_1 = \varphi_2 i_2$, và khi đó $\varphi_1 = \varphi_2 i_2 i_1^{-1}$ được xác định bởi $\varphi_2$. Vậy $G_2$, cùng với các ánh xạ $i_2 i_1^{-1} \colon G_1 \to G_2$ và $\mathrm{id} \colon G_2 \to G_2$, có tính chất phổ dụng của đối tích thớ. Hai đối tích thớ của cùng các ánh xạ thì đẳng cấu với nhau, theo tính duy nhất trong tính chất phổ dụng.
:::

::: answer chk:svk-theorem
1. $U$ và $V$ đồng phôi với $\mathbb{R}^2$ qua phép chiếu nổi, như trong @prop:tmap-stereographic, nên chúng đơn liên, và $U \cap V$ liên thông đường. Định lý cho $\pi_1(S^2) \cong 1 \ast_{\pi_1(U \cap V)} 1 = 1$.
2. Không. Theo @prop:svk-wedge, nhóm là $F_3$, và $a b a^{-1} b^{-1} c$ là một từ rút gọn khác từ rỗng, nên nó khác $1$ (@thm:pres-reduced-unique).
3. Đường $g_i$ kết thúc vòng $h_i$, vốn phải nằm trong $U_i$, và bắt đầu vòng $h_{i+1}$, vốn phải nằm trong $U_{i+1}$. Vậy $g_i$ phải nằm trong cả hai tập.
:::

::: answer chk:svk-graphs
1. $9 - 6 + 1 = 4$, nên nhóm là $F_4$.
2. Không. Mỗi cây tối đại của một đồ thị hữu hạn liên thông có $V - 1$ cạnh, nên có $E - V + 1 = 7 - 5 + 1 = 3$ cạnh nằm ngoài nó, dù ta chọn cây nào.
3. $4 \cdot 3^2 = 36$. Hành trình đánh vần $a b b^{-1} a$, từ này rút gọn thành $a^2$.
:::

::: answer chk:svk-cells
1. $\langle a, b \mid a^2 b^3 \rangle$. Ma trận số mũ của nó là $(2, 3)$, có các phần tử với ước chung lớn nhất $1$, nên dạng Smith của nó là $(1, 0)$ và abel hóa là $\mathbb{Z}$.
2. Nhóm của một điểm là tầm thường, và định lý cho nhóm tầm thường chia cho lớp của vòng hằng, cũng tầm thường. Điều này khớp với @prop:fgrp-sphere.
3. $\pi_1(Y) \cong \pi_1(S^1) \cong \mathbb{Z}$, theo @prop:svk-higher-cells.
:::

::: answer chk:svk-surfaces
1. Không. Đánh số các đỉnh $v_0, \dots, v_6 = v_0$. Các cạnh $a$ dán $v_0$ với $v_4$ và $v_1$ với $v_3$, các cạnh $b$ dán $v_1$ với $v_5$ và $v_2$ với $v_4$, còn các cạnh $c$ dán $v_2$ với $v_0$ và $v_3$ với $v_5$. Vậy có hai lớp, $\{ v_0, v_2, v_4 \}$ và $\{ v_1, v_3, v_5 \}$. Như trong lời cảnh báo, biên sau khi dán là một đồ thị theta. Lấy cạnh $a$ làm một cây tối đại. Khi đó $b$ và $c$ cho một cơ sở của nhóm tự do hạng $2$, và từ trở thành $b c b^{-1} c^{-1}$. Vậy nhóm là $\langle b, c \mid b c b^{-1} c^{-1} \rangle \cong \mathbb{Z}^2$, và abel hóa là $\mathbb{Z}^2$. Hình lục giác là một từ khác cho xuyến.
2. $N_4$, vì $h - 1 = 3$.
3. Các điểm của một đoạn của phép co rút có cùng góc của $z$ và của $w$, nên chúng có cùng hình chiếu. Tập $W$ gồm các điểm có hình chiếu không nằm trên $k$.
:::

## Bài tập

::: solution exr:svk-reduce-words
$a b b^{-1} a^{-1} b a \to a a^{-1} b a \to b a$. Tiếp theo, $a b a^{-1} a b^{-1} b a^{-1} \to a b b^{-1} b a^{-1} \to a b a^{-1}$. Cuối cùng, $b^{-1} a a^{-1} b a b a^{-1} b^{-1} \to b^{-1} b a b a^{-1} b^{-1} \to a b a^{-1} b^{-1}$. Ảnh trong $\mathbb{Z}^2$ là $(1, 1)$, $(0, 1)$ và $(0, 0)$. Vậy chỉ có từ thứ ba được ánh xạ thành $0$. Không từ nào trong ba từ bằng $1$ trong $F_2$, vì mỗi dạng rút gọn là một từ khác từ rỗng, và mỗi phần tử có đúng một dạng rút gọn (@thm:pres-reduced-unique). Từ thứ ba là một hoán tử: nó nằm trong hạt nhân của ánh xạ vào $\mathbb{Z}^2$ nhưng nó khác $1$.
:::

::: solution exr:svk-theta
Lấy $p$ làm điểm gốc. Khi đó $\gamma_{e_2} = e_2 \cdot \bar{e}_1$ và $\gamma_{e_3} = e_3 \cdot \bar{e}_1$, vì đường trong $T$ từ $q$ trở về $p$ là $\bar{e}_1$. Theo @thm:svk-graph-free, $\pi_1(\Theta, p)$ tự do trên $[\gamma_{e_2}]$ và $[\gamma_{e_3}]$, nên nó là $F_2$. Vòng $e_2 \cdot \bar{e}_3$ đồng luân với $e_2 \cdot \bar{e}_1 \cdot e_1 \cdot \bar{e}_3 = \gamma_{e_2} \cdot \bar{\gamma}_{e_3}$, nên lớp của nó là $[\gamma_{e_2}][\gamma_{e_3}]^{-1}$.
:::

::: solution exr:svk-cube-rank
Đặt tên các đỉnh bằng các xâu $000, \dots, 111$, với một cạnh giữa hai xâu khác nhau ở đúng một vị trí. Lấy bảy cạnh từ $000$ đến $100$, $010$ và $001$, từ $100$ đến $110$ và $101$, từ $010$ đến $011$, và từ $110$ đến $111$. Chúng tạo thành một cây chứa cả $8$ đỉnh, nên đó là một cây tối đại. Năm cạnh nằm ngoài nó nối $010$ với $110$, $001$ với $101$, $001$ với $011$, $101$ với $111$, và $011$ với $111$. Vậy $\pi_1(X) \cong F_5$, và $E - V + 1 = 12 - 8 + 1 = 5$.
:::

::: solution exr:svk-lean-commutator
Mathlib có một instance `DecidableEq` trên `FreeGroup α`, so sánh các từ rút gọn, và `decide` chạy nó.

```lean
import Mathlib.GroupTheory.FreeGroup.Reduce

open FreeGroup

example : (of 0 * of 1 * (of 0)⁻¹ * (of 1)⁻¹ : FreeGroup (Fin 2)) ≠ 1 := by
  decide
```
:::

::: solution exr:svk-pseudo-projective
Cho $\varphi(z) = z^n$ trên $S^1$, và cho $Y = S^1 \cup_\varphi D^2$. Hai điểm của $S^1$ có cùng ảnh qua $\varphi$ khi và chỉ khi $z^n = w^n$, tức là khi $w = e^{2 \pi i k / n} z$ với một $k$ nào đó. Đây là các lớp của quan hệ sinh bởi $z \sim e^{2 \pi i / n} z$. Giờ hãy lập luận bằng hai ánh xạ ngược nhau, như trong chứng minh của @lem:svk-polygon. Ánh xạ $\varphi$ là toàn ánh, và nó đóng vì $S^1$ compact và Hausdorff, nên nó là một ánh xạ thương (@prop:spq-closed-surjection). Ánh xạ thương $D^2 \to X_n$, trên đường tròn biên, là hằng trên các thớ của $\varphi$. Vậy nó cho một ánh xạ liên tục $S^1 \to X_n$ (@thm:spq-quotient-universal), và cùng với ánh xạ thương trên $D^2$, một ánh xạ liên tục $Y \to X_n$. Theo chiều ngược lại, ánh xạ $D^2 \to Y$ là hằng trên các lớp của $X_n$, nên nó cho một ánh xạ liên tục $X_n \to Y$. Hai ánh xạ là ngược của nhau, nên $X_n$ đồng phôi với $Y$, và theo @ex:svk-cyclic, nhóm của nó là $\mathbb{Z}/n$. Các nhóm có cấp khác nhau thì không đẳng cấu, nên các không gian $X_n$ có kiểu đồng luân khác nhau (@thm:fgrp-homotopy-invariance). Không gian $X_2$ dán $z$ với $-z$, nên nó là mặt phẳng xạ ảnh.
:::

::: solution exr:svk-sphere-wedge-circle
Với $S^2 \vee S^1$, lấy điểm gốc của $S^2$ tại cực bắc, với một chỏm mở làm lân cận của nó, và một cung mở nhỏ quanh điểm gốc của $S^1$. Cả hai đều co rút biến dạng về điểm gốc. Vậy @prop:svk-wedge cho $\pi_1(S^2) \ast \pi_1(S^1) = 1 \ast \mathbb{Z} \cong \mathbb{Z}$. Với $S^1 \vee S^2 \vee \mathbb{R}P^2$, lấy điểm gốc của $\mathbb{R}P^2$ tại ảnh của tâm đĩa, với ảnh của một đĩa mở nhỏ quanh nó, tập này co rút theo bán kính về tâm. Nhóm là $\mathbb{Z} \ast 1 \ast \mathbb{Z}/2 \cong \mathbb{Z} \ast \mathbb{Z}/2$. Nhóm này không abel: với phần tử sinh $a$ của $\mathbb{Z}$ và $t$ của $\mathbb{Z}/2$, các từ rút gọn $a t$ và $t a$ khác nhau.
:::

::: solution exr:svk-two-lines
Mỗi đường thẳng qua gốc tọa độ là một hợp các tia từ $0$, nên $X$ là một hợp các tia mở từ $0$. Phép co rút biến dạng $(x, t) \mapsto (1 - t) x + t x / |x|$ của $\mathbb{R}^3 \setminus \{ 0 \}$ về $S^2$ (@prop:htpy-punctured-space) di chuyển mỗi điểm dọc tia của nó. Vậy thu hẹp của nó là một phép co rút biến dạng của $X$ về $S^2$ bỏ đi bốn điểm $\pm u$, $\pm v$, nơi các đường thẳng gặp $S^2$. Hãy quay sao cho $u$ và $v$ nằm trên xích đạo. Phép chiếu nổi từ $u$ biến $S^2 \setminus \{ u \}$ một cách đồng phôi lên mặt phẳng qua $0$ vuông góc với $u$, như trong @prop:tmap-stereographic. Nó biến xích đạo bỏ đi $u$ thành một đường thẳng, nên ba điểm $-u$, $v$, $-v$ đi đến ba điểm trên một đường thẳng. Một phép đồng phôi $(x, y) \mapsto (h(x), y)$ của mặt phẳng, với $h$ tuyến tính từng khúc và tăng, di chuyển chúng đến $(-1, 0)$, $(0, 0)$ và $(1, 0)$. Cho $U = \{ x < \frac12 \}$ bỏ đi hai điểm đầu và $V = \{ x > \frac14 \}$ bỏ đi điểm thứ ba. Một ánh xạ $(x, y) \mapsto (k(x), y)$, với $k$ là một phép đồng phôi tăng từ $(-\infty, \frac12)$ lên $\mathbb{R}$ biến $-1$ thành $-1$ và $0$ thành $1$, biến $U$ lên mặt phẳng bỏ đi $(\pm 1, 0)$. Vậy $\pi_1(U) \cong F_2$ theo @ex:svk-figure-eight. Tập $V$ là một tập lồi bỏ đi một điểm, nên $\pi_1(V) \cong \mathbb{Z}$, và $U \cap V$ là một dải lồi. Vậy $\pi_1(X) \cong F_2 \ast \mathbb{Z} \cong F_3$. Nếu hai đường thẳng song song thì $X$ là mặt phẳng bỏ đi hai điểm, nhân với $\mathbb{R}$. Theo @prop:fgrp-product, nhóm của nó là $F_2 \times 1 \cong F_2$.
:::

::: solution exr:svk-dihedral-index-two
Theo @thm:pres-dyck có một đồng cấu $\varepsilon \colon G \to \mathbb{Z}/2$ với $\varepsilon(s) = \varepsilon(t) = 1$, vì $s^2$ và $t^2$ đi đến $0$. Nó biến một từ rút gọn thành độ dài của từ đó theo modulo $2$. Vậy các từ có độ dài chẵn tạo thành hạt nhân của nó, một nhóm con có chỉ số $2$, vì $\varepsilon$ là toàn ánh. Theo @ex:svk-infinite-dihedral, mỗi phần tử là $c^k$ hoặc $c^k t$ với $c = t s$. Giờ $\varepsilon(c^k) = 0$ và $\varepsilon(c^k t) = 1$, nên hạt nhân là $\{ c^k \}$, nhóm con sinh bởi $c$, hay bởi $c^{-1} = s t$. Ánh xạ $\varphi$ biến $c^k$ thành phép tịnh tiến một đoạn $k$, nên các lũy thừa của $c$ đều khác nhau, và hạt nhân đẳng cấu với $\mathbb{Z}$.
:::

::: solution exr:svk-rp2-wedge
Lấy điểm gốc của mỗi $\mathbb{R}P^2$ tại ảnh của tâm đĩa. Ảnh của một đĩa mở nhỏ quanh tâm là mở và co rút theo bán kính về tâm, nên @prop:svk-wedge áp dụng được. Nhóm là $\mathbb{Z}/2 \ast \mathbb{Z}/2$, nhóm nhị diện vô hạn của @ex:svk-infinite-dihedral. Nếu $s$ và $t$ là các phần tử sinh thì $t s$ có cấp vô hạn, vì $\varphi(t s)$ là phép tịnh tiến $x \mapsto x + 1$.
:::

::: solution exr:svk-abelianize-compute
`Reduce` trả về `ba`, `abA` và `abAB`. `Abelianize` cho các kết quả sau. Với $\langle a, b \mid a^3 b^{-2} \rangle$, ma trận là $(3, -2)$, với ước chung lớn nhất $1$, nên nhóm là $\mathbb{Z}$. Với $\langle a, b \mid a^2 b^2 \rangle$, ma trận $(2, 2)$ trở thành $(2, 0)$ khi ta trừ cột thứ nhất khỏi cột thứ hai, nên nhóm là $\mathbb{Z} \oplus \mathbb{Z}/2$. Với $\langle a, b, c \mid a^2 b^4 c^6 \rangle$, ước chung lớn nhất của hàng là $2$, nên nhóm là $\mathbb{Z}^2 \oplus \mathbb{Z}/2$. Với $\langle a, b \mid a b a^{-1} b^{-2} \rangle$, hàng là $(0, -1)$, nên nhóm là $\mathbb{Z}$. Với nhóm cuối cùng, các hàng là $(0, 0, 0)$ và $(2, 0, -3)$, với đường chéo dạng Smith $(1)$, nên nhóm là $\mathbb{Z}^2$.
:::

::: solution exr:svk-klein-mobius
Cho $F \colon F(a, b) \to F(x, y)$ biến $a \mapsto x y$ và $b \mapsto y^{-1}$. Khi đó $F(a b a b^{-1}) = x y y^{-1} x y y = x^2 y^2$. Cho $G \colon F(x, y) \to F(a, b)$ biến $x \mapsto a b$ và $y \mapsto b^{-1}$. Khi đó $G(x^2 y^2) = a b a b b^{-1} b^{-1} = a b a b^{-1}$. Vậy theo @thm:pres-dyck, cả hai ánh xạ đều chuyển xuống các nhóm được trình bày. Hơn nữa $G F(a) = a b b^{-1} = a$, $G F(b) = b$, $F G(x) = x y y^{-1} = x$ và $F G(y) = y$. Vậy các ánh xạ cảm sinh là các đẳng cấu ngược nhau, vì một đồng cấu được xác định bởi giá trị của nó trên các phần tử sinh.
:::

::: solution exr:svk-arcs-circle
Cả $U$ và $V$ đều đồng phôi với một khoảng mở, nên chúng co rút được, và $\pi_1(U) \ast \pi_1(V)$ tầm thường. Nhưng $\pi_1(S^1) \cong \mathbb{Z}$ (@thm:fgrp-circle), nên $\Phi$ không là toàn ánh. Giao $U \cap V$ là nửa đường tròn mở phía trên, chứa $i$, cùng với nửa đường tròn mở phía dưới. Trong chứng minh của phần 1, một vòng chạy quanh đường tròn có các điểm chia $f(s_i)$ trên nửa đường tròn phía dưới, và không có đường $g_i$ nào trong $U \cap V$ từ $i$ đến một điểm như thế. Mỗi vòng tại $i$ trong $U$ hay trong $V$ đều đồng luân không ở đó, nên mỗi tích các vòng như thế đều đồng luân không trong $S^1$, còn vòng chạy một lần quanh đường tròn thì không.
:::

::: solution exr:svk-universal-proof
Định nghĩa $\varphi$ trên mọi từ bởi $\varphi(g_1, \dots, g_m) = \varphi_{\alpha_1}(g_1) \cdots \varphi_{\alpha_m}(g_m)$. Một phép rút gọn sơ cấp không làm thay đổi giá trị này: xóa một phần tử đơn vị là xóa thừa số $\varphi_\alpha(1) = 1$, còn gộp $g$ và $h$ của $G_\alpha$ dùng đến $\varphi_\alpha(g) \varphi_\alpha(h) = \varphi_\alpha(g h)$. Vậy $\varphi(w) = \varphi(\operatorname{red}(w))$ với mỗi từ $w$. Với $u$ và $v$ rút gọn, điều này cho $\varphi(u \cdot v) = \varphi(\operatorname{red}(u v)) = \varphi(u v) = \varphi(u) \varphi(v)$. Vậy $\varphi$ là một đồng cấu trên tích tự do, và $\varphi(\iota_\alpha(g)) = \varphi_\alpha(g)$. Một đồng cấu thứ hai $\psi$ với $\psi \iota_\alpha = \varphi_\alpha$ trùng với $\varphi$ trên mỗi $G_\alpha$. Các nhóm con này sinh ra tích tự do, vì $(g_1, \dots, g_m) = g_1 \cdots g_m$, nên $\psi = \varphi$.
:::

::: solution exr:svk-tree-contractible
Một cây không có cạnh nào từ một đỉnh đến chính nó, vì cạnh đó là một hành trình đóng qua các cạnh phân biệt. Hai đầu mút của một cạnh có các giá trị của $d$ chênh nhau nhiều nhất $1$. Trước hết, một hành trình đóng $u_0, u_1, \dots, u_m = u_0$ với $m > 0$ không bao giờ quay đầu thì chứa một hành trình đóng qua các cạnh phân biệt. Lấy $i < j$ với $u_i = u_j$, với $j - i$ nhỏ nhất có thể. Khi đó $u_i, \dots, u_{j-1}$ phân biệt. Nếu $j - i \ge 3$, hai cạnh của phần từ $u_i$ đến $u_j$ có các cặp đầu mút khác nhau, nên chúng khác nhau. Nếu $j - i = 2$, hai cạnh khác nhau vì hành trình không quay đầu tại $u_{i+1}$. Nếu $j - i = 1$, cạnh đó là một khuyên. Một hành trình ngắn nhất từ $x_0$ không bao giờ quay đầu. Cho $e$ nối $v$ và $w$ với $d(v) = d(w) = n$. Hãy đi theo một hành trình ngắn nhất từ $x_0$ đến $v$, rồi theo $e$, rồi theo một hành trình ngắn nhất từ $w$ trở về $x_0$. Cạnh cuối cùng của hành trình thứ nhất có đầu mút kia ở khoảng cách $n - 1$, còn $e$ có đầu mút kia ở khoảng cách $n$, nên hành trình không quay đầu tại $v$, cũng không quay đầu tại $w$. Điều này mâu thuẫn với bước đầu, nên $d(w) = d(v) \pm 1$ với mỗi cạnh. Tương tự, cho $v$ với $d(v) = n + 1$ có hai cạnh $e \neq e'$ đến các đỉnh $w$ và $w'$ với $d = n$. Khi đó hành trình đến $w$, rồi theo $e$, rồi theo $e'$ trở về $w'$, rồi trở về $x_0$, không quay đầu, điều này không thể xảy ra. Cạnh cuối cùng của một hành trình ngắn nhất đến $v$ là một cạnh như thế, nên $e_v$ tồn tại và duy nhất. Mỗi cạnh là $e_v$ ứng với đầu mút $v$ xa $x_0$ hơn của nó.

Tham số hóa $e_v$ bởi $s \in I$, với $s = 0$ tại đầu mút thấp hơn $u$ và $s = 1$ tại $v$. Định nghĩa $H(x_0, t) = x_0$, và với một điểm $s$ của $e_v$ với $d(v) = n + 1$, đặt
$$ H(s, t) = \begin{cases} s & t \le 2^{-n-1}, \\ \bigl( 2 - 2^{n+1} t \bigr) s & 2^{-n-1} \le t \le 2^{-n}, \\ H(u, t) & t \ge 2^{-n} , \end{cases} $$
trong đó dòng giữa là một điểm của $e_v$. Điều này định nghĩa $H$ bằng quy nạp theo $n$. Trên $e_v \times I$, nó chỉ dùng các cạnh $e_v, e_u, \dots$ đi xuống đến $x_0$, nên nó liên tục ở đó, theo bổ đề dán cho ba mảnh đóng. Các trường hợp khớp nhau tại $t = 2^{-n}$, vì $u$ không di chuyển trước thời điểm đó. Tại một đỉnh $v$, công thức cho $e_v$ tại $s = 1$ và các công thức cho các cạnh phía trên $v$ tại $s = 0$ đều cho $H(v, t)$, vì $v$ không di chuyển trước $2^{-n-1}$. Vậy $H$ tương thích với phép dán. Không gian $T \times I$ là một thương của hợp rời của các tập $I_e \times I$ và $T^0 \times I$ (@lem:htpy-quotient-product), nên $H$ liên tục trên nó (@thm:spq-quotient-universal). Giờ $H_0$ là ánh xạ đồng nhất, và $H_1$ là ánh xạ hằng $x_0$. Tại $t = 1$, mỗi điểm của một cạnh $e_v$ với $d(v) = 1$ đều ở tại $x_0$, và theo quy nạp, mỗi điểm khác đi theo một đỉnh về $x_0$. Vậy $T$ co rút được.
:::

::: solution exr:svk-genus-onto-free
Ánh xạ biến từ quan hệ $[a_1, b_1][a_2, b_2] \cdots [a_g, b_g]$ thành $[a, 1][b, 1] \cdot 1 \cdots 1 = 1$, nên nó được định nghĩa tốt theo @thm:pres-dyck. Ảnh của nó chứa $a$ và $b$, nên nó là toàn ánh. Ảnh của một nhóm abel là abel, còn $F_2$ thì không, nên nhóm của $M_g$ không abel. Về ánh xạ, cho $r$ biến đường tròn $a_1$ của bó $2g$ đường tròn lên đường tròn $a$ của $S^1 \vee S^1$ bằng ánh xạ đồng nhất. Cho nó biến đường tròn $a_2$ lên $b$, và các đường tròn khác thành điểm. Khi đó $r \circ \varphi_w$ là vòng của từ $a a^{-1} b b^{-1}$, với các khoảng dừng hằng, và vòng này đồng luân không. Vậy nó mở rộng được lên đĩa (@prop:htpy-nullhomotopic-extends), và $r$ cùng phần mở rộng trùng nhau trên biên được dán, nên chúng cho một ánh xạ $M_g \to S^1 \vee S^1$ theo @lem:svk-polygon và @thm:spq-quotient-universal. Ánh xạ này biến các vòng $a_1$ và $a_2$ thành $a$ và $b$ và các vòng khác thành vòng hằng, nên nó cảm sinh đồng cấu ở trên.
:::

::: solution exr:svk-torus-knot
Vì $p$ và $q$ nguyên tố cùng nhau, có các số nguyên $r$ và $s$ với $p s - q r = 1$. Ánh xạ tuyến tính với ma trận $\left(\begin{smallmatrix} p & r \\ q & s \end{smallmatrix}\right)$ cho một phép đồng phôi của xuyến $T$ biến đường thẳng $v = 0$ thành $k_{p, q}$. Vậy $T \setminus k_{p, q}$ là một hình vành khăn mở, có đường lõi $k'$ là ảnh của đường thẳng $v = \pi$, tức đường cong với các góc $(p \theta + \pi r, q \theta + \pi s)$. Các tập $U$, $V$ và $W$ được định nghĩa như trong chứng minh của @prop:svk-trefoil, với $k_{p, q}$ thay cho $k$, và chúng co rút về $C_1$, $C_2$ và $T \setminus k_{p, q}$ theo cùng cách. Phép co rút của $U$ biến $k'$ thành $\theta \mapsto (0, e^{i (q \theta + \pi s)})$, vòng này chạy $q$ lần quanh $C_1$, và phép co rút của $V$ biến nó thành một vòng chạy $p$ lần quanh $C_2$. Vậy nhóm là $\langle x, y \mid x^q = y^p \rangle$, tức là $\langle x, y \mid x^p = y^q \rangle$ sau khi đổi tên. Với $p = 1$, các ánh xạ $x \mapsto q$, $y \mapsto 1$ từ $\langle x, y \mid x = y^q \rangle$ vào $\mathbb{Z}$ và $1 \mapsto y$ theo chiều ngược lại là các đẳng cấu ngược nhau, theo @thm:pres-dyck. Với $p, q \ge 2$, nhóm này có toàn cấu lên $\mathbb{Z}/p \ast \mathbb{Z}/q$, với $x$ và $y$ đi đến các phần tử sinh. Nhóm đó không abel, vì $x y$ và $y x$ là các từ rút gọn khác nhau.
:::

::: solution exr:svk-seifert
Gọi kết quả là $Y$, với các xuyến đặc $T_1$ và $T_2$ và xuyến chung $\partial T_1$, và cho $\kappa$ là đường tròn lõi của $T_2$. Cho $U = Y \setminus \kappa$ và $V$ là phần trong của $T_2$. Đẩy các điểm của $T_2 \setminus \kappa$ theo bán kính ra $\partial T_2$ là một phép co rút biến dạng của $U$ về $T_1$, và $T_1$ co rút biến dạng về lõi của nó. Vậy $\pi_1(U) \cong \mathbb{Z}$, sinh bởi đường tròn $\ell = S^1 \times \{ 1 \}$, và đường tròn $m = \{ 1 \} \times S^1$ của $\partial T_1$ tầm thường trong $U$, vì nó bao một đĩa. Tập $V$ co rút về $\kappa$, nên $\pi_1(V) \cong \mathbb{Z}$, sinh bởi $\kappa$. Tập $U \cap V$ là $T_2 \setminus \kappa$ bỏ đi biên của nó, tập này co rút về một xuyến, với nhóm $\mathbb{Z}^2$ trên các đường tròn $m_2 = \{ 1 \} \times S^1$ và $\ell_2 = S^1 \times \{ 1 \}$ của $T_2$. Trong $V$, $m_2$ là $1$ và $\ell_2$ là $\kappa$. Trong $U$, $m_2$ là $h(m_2) = \ell^p m^q = \ell^p$, và $\ell_2$ là một lũy thừa $\ell^k$ nào đó, vì $\pi_1(U)$ cyclic. Theo @thm:svk-van-kampen và @prop:svk-amalgam-presentation, $\pi_1(Y) \cong \langle \ell, \kappa \mid \ell^p, \ell^k \kappa^{-1} \rangle \cong \langle \ell \mid \ell^p \rangle \cong \mathbb{Z}/p$. Lấy $S^3 = T_1 \cup T_2$ như trong @prop:svk-trefoil. Đường tròn của $T_2$ bao một đĩa trong $T_2$ giữ nguyên góc của $z$ và quay góc của $w$, nên nó chạy một lần dọc $C_1$. Đây là trường hợp $p = 1$, và nhóm tầm thường. Với $p = 0$, $q = \pm 1$, nhóm là $\mathbb{Z}$.
:::

::: solution exr:svk-van-kampen
Cố định một đường $\delta_U$ từ $a$ đến $b$ trong $U$ và một đường $\delta_V$ từ $b$ đến $a$ trong $V$, sao cho $\gamma = \delta_U \cdot \delta_V$. Cho $f$ là một vòng tại $a$. Như trong chứng minh của @thm:svk-van-kampen, hãy cắt $f$ thành các mảnh $f_i$, mỗi mảnh nằm trong $U$ hoặc trong $V$, và gộp các mảnh kề nhau nằm trong cùng một tập. Khi đó mỗi điểm chia $f(s_i)$ nằm trong $U \cap V$, tức là trong $A$ hoặc trong $B$. Hãy nối nó với $a$ bằng một đường trong $A$, hoặc với $b$ bằng một đường trong $B$, và chèn đường này cùng đường đảo ngược của nó. Giờ $f$ là một tích các đường $k_i$, mỗi đường nằm trong một tập và có các đầu mút trong $\{ a, b \}$. Với một đường $k$ trong $U$ từ $x$ đến $y$, cho $c_a$ là đường hằng tại $a$ và cho $c_b = \delta_U$. Viết $k \simeq \bar{c}_x \cdot (c_x \cdot k \cdot \bar{c}_y) \cdot c_y$, trong đó phần giữa là một vòng tại $a$ trong $U$. Với các đường trong $V$, dùng $c_b = \bar{\delta}_V$. Ở chỗ một mảnh trong $U$ gặp một mảnh trong $V$ tại $b$, các đường còn thừa cho $\delta_U \cdot \delta_V = \gamma$ hoặc $\bar{\delta}_V \cdot \bar{\delta}_U = \bar{\gamma}$. Vậy $[f]$ là một tích các lớp từ $\pi_1(U, a)$, từ $\pi_1(V, a)$ và các lớp $[\gamma]^{\pm 1}$. Với xuyến $S^1 \times S^1$, lấy $U = S^1 \times J_1$ và $V = S^1 \times J_2$ với hai cung mở $J_1$, $J_2$ phủ $S^1$ và giao nhau theo hai cung. Ảnh của $\pi_1(U)$ và $\pi_1(V)$ đều sinh bởi đường tròn $S^1 \times \{ \ast \}$ qua $a$, và có thể lấy $\gamma$ là $\{ \ast \} \times S^1$. Vậy hai đường tròn này sinh ra $\pi_1(T^2)$, điều này khớp với $\mathbb{Z}^2$. Nếu $U$ và $V$ đơn liên thì riêng $[\gamma]$ đã sinh ra nhóm, nên nhóm là cyclic. Đường tròn, được phủ bởi hai cung, là một ví dụ, và ở đó nhóm là $\mathbb{Z}$.
:::
