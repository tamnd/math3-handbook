---
title: "Mặt và nút"
source: content/G5-algebraic-topology/03-van-kampen/06-svk-surfaces.md
source_hash: "2012a31d"
translator: agent
reviewed_by: ""
---

Sáu không gian của tập sách này giờ đã nằm trong tầm tay. Mục này tính nhóm của các mặt đóng cho bởi các từ, phân biệt chúng qua abel hóa, rồi chuyển sang hai đường cong trong không gian: một đường tròn và nút ba lá.

## Các từ của mặt

Một đa giác có một từ trên biên được dán như trong G1 (@fig:spq-gluing-words). Ta đọc các cạnh một vòng, ngược chiều kim đồng hồ từ một đỉnh được đánh dấu, và dán các cạnh có cùng chữ cái sao cho các mũi tên của chúng khớp nhau. Khi mọi đỉnh rơi vào một lớp, @lem:svk-polygon biến đa giác đã dán thành một bó đường tròn có dán một đĩa, và @thm:svk-attach-cell cho nhóm của nó: một phần tử sinh cho mỗi chữ cái và một quan hệ, chính là từ ấy. Các từ của @fig:svk-surface-words là danh sách mà Chương 8 dùng.

::: figure fig:svk-surface-words {fig=g5-svk-surface-words width=1}
Bốn đa giác với các từ của chúng, đọc ngược chiều kim đồng hồ từ đỉnh được đánh dấu. (a) Xuyến, $a b a^{-1} b^{-1}$. (b) Mặt phẳng xạ ảnh, đĩa với $a a$: mỗi điểm biên được dán vào điểm đối diện. (c) Chai Klein, $a b a b^{-1}$. (d) Mặt giống $2$, hình bát giác với $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$. Trong mỗi đa giác, mọi đỉnh được dán vào một điểm.
:::

::: proposition prop:svk-surfaces (Nhóm của các mặt) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Các đa giác sau dán mọi đỉnh của chúng vào một điểm, và các không gian đã dán có các nhóm được chỉ ra.

1. Xuyến $T^2$, hình vuông với $a b a^{-1} b^{-1}$: $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$.
2. Mặt phẳng xạ ảnh $\mathbb{R}P^2$, đĩa với $a a$: $\langle a \mid a^2 \rangle \cong \mathbb{Z}/2$.
3. Chai Klein $K$, hình vuông với $a b a b^{-1}$: $\langle a, b \mid a b a b^{-1} \rangle$.
4. Mặt $M_g$ giống $g \ge 1$, đa giác có $4g$ cạnh và từ $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$: nhóm có $2g$ phần tử sinh $a_1, b_1, \dots, a_g, b_g$ và một quan hệ duy nhất $[a_1, b_1] \cdots [a_g, b_g]$, trong đó $[a, b] = a b a^{-1} b^{-1}$.
5. Mặt $N_h$ với $h \ge 1$, đa giác có $2h$ cạnh và từ $a_1 a_1 a_2 a_2 \cdots a_h a_h$: $\langle a_1, \dots, a_h \mid a_1^2 a_2^2 \cdots a_h^2 \rangle$.
:::

::: proof
Theo @lem:svk-polygon và @thm:svk-attach-cell, với nhóm $F(S)$ của bó đường tròn (@prop:svk-wedge), chỉ cần kiểm tra rằng các đỉnh tạo thành một lớp. Đánh số các đỉnh $v_0, v_1, \dots$ theo thứ tự đọc. Một cạnh mang chữ cái $x$ chạy từ $v_{i-1}$ đến $v_i$, và một cạnh mang $x^{-1}$ có mũi tên từ $v_i$ đến $v_{i-1}$. Dán hai cạnh có cùng chữ cái sẽ dán hai điểm đầu của chúng với nhau và hai điểm cuối của chúng với nhau.

Với một khối $a b a^{-1} b^{-1}$ trên các đỉnh $v_0, \dots, v_4$, các cạnh $a$ dán $v_0$ với $v_3$ và $v_1$ với $v_2$, còn các cạnh $b$ dán $v_1$ với $v_4$ và $v_2$ với $v_3$. Vậy cả năm đỉnh nằm trong một lớp. Các khối của $M_g$ chung nhau các đỉnh đầu mút, nên mọi đỉnh của $M_g$ nằm trong một lớp, và $M_1 = T^2$ là trường hợp 1. Với một khối $a a$ trên $v_0, v_1, v_2$, hai cạnh dán $v_0$ với $v_1$ và $v_1$ với $v_2$, điều này giải quyết trường hợp 5. Trường hợp 2 là $N_1$, đĩa với hai cạnh $a a$. Ở đây cạnh thứ hai là ảnh của cạnh thứ nhất qua $z \mapsto -z$, nên mỗi điểm $z$ của biên được dán vào $-z$, và đây là mặt phẳng xạ ảnh của G1 và Chương 1. Với $a b a b^{-1}$ trên $v_0, \dots, v_4 = v_0$, các cạnh $a$ dán $v_0$ với $v_2$ và $v_1$ với $v_3$, còn các cạnh $b$ dán $v_1$ với $v_4 = v_0$ và $v_2$ với $v_3$. Vậy cả bốn góc nằm trong một lớp. Nhóm $\mathbb{Z}^2$ trong trường hợp 1 là @ex:svk-torus-cell.
:::

Từ $a b a b^{-1}$ là từ $a b a^{-1} b$ của G1 đọc từ một góc khác, với hai tên $a$ và $b$ đổi chỗ cho nhau, nên cả hai đều cho chai Klein. Trường hợp 2 giải quyết câu hỏi của G2: mặt phẳng xạ ảnh có nhóm $\mathbb{Z}/2$. Một vòng đi một lần dọc theo một đường thẳng của $\mathbb{R}P^2$ không thể co về một điểm, nhưng vòng đi hai lần dọc theo nó thì có thể. Các mặt $N_h$ cũng bao gồm chai Klein: @exr:svk-klein-mobius chỉ ra rằng $N_2$, với từ $a a b b$, có cùng nhóm với $K$, và Chương 5 chỉ ra rằng $N_2$ đồng phôi với $K$. Chương ấy cũng chứng minh rằng mỗi mặt đóng là một trong các mặt $S^2$, $M_g$ hoặc $N_h$.

Mặt cầu là đĩa với từ $a a^{-1}$. Hai đỉnh của nó không được dán với nhau, nên @lem:svk-polygon không áp dụng được. Biên đã dán là một cung, co rút được, và nhóm là tầm thường (@prop:fgrp-sphere).

## Một cảnh báo về hình vuông của mặt phẳng xạ ảnh

G1 và Chương 1 cũng cho $\mathbb{R}P^2$ dưới dạng hình vuông với từ $a b a b$. Ta dễ bị cám dỗ đọc ra $\langle a, b \mid a b a b \rangle$, nhưng nhóm đó sai. Đặt $c = a b$. Khi đó nhóm là $\langle a, c \mid c^2 \rangle \cong \mathbb{Z} \ast \mathbb{Z}/2$, một nhóm vô hạn. Sai lầm nằm ở chỗ @lem:svk-polygon cần mọi đỉnh nằm trong một lớp, còn hình vuông với $a b a b$ có hai lớp, như Chương 1 đã nhận ra. Các cạnh $a$ dán góc dưới trái $v_0$ với góc trên phải $v_2$, còn các cạnh $b$ dán $v_1$ với $v_3$.

Chứng minh của @lem:svk-polygon vẫn đúng khi thay bó đường tròn bằng biên đã dán. Ở đây biên đã dán là một đồ thị với hai đỉnh $[v_0] = \{ v_0, v_2 \}$ và $[v_1] = \{ v_1, v_3 \}$, một cạnh $a$ từ $[v_0]$ đến $[v_1]$ và một cạnh $b$ từ $[v_1]$ đến $[v_0]$. Nó là một đường tròn. Lấy cạnh $a$ làm cây tối đại. Theo @thm:svk-graph-free, nhóm của nó là $\mathbb{Z}$, sinh bởi $c = [a \cdot b]$. Đĩa được dán dọc theo vòng của $a b a b$, tức là $c^2$. Vậy @thm:svk-attach-cell cho $\langle c \mid c^2 \rangle \cong \mathbb{Z}/2$, đúng như phải thế. Tổng quát, hãy co một cây tối đại của biên đã dán trước khi đọc từ.

## Phân biệt các mặt

Các nhóm của @prop:svk-surfaces được cho bởi các phép trình bày, và nói chung việc quyết định hai phép trình bày có cho cùng một nhóm hay không là khó. Abel hóa của chúng thì dễ so sánh. Với một từ $r$ và một chữ cái $s$, tổng số mũ $e_s(r)$ là tổng các số mũ của $s$ trong $r$. Vậy $e_a(a b a b^{-1}) = 2$ và $e_b(a b a b^{-1}) = 0$.

::: lemma lem:svk-abelianize (Abel hóa của một phép trình bày) {lean="none: Mathlib có nhóm được trình bày và Abel hóa, nhưng không có Abel hóa của một phép trình bày"}
Cho $G = \langle S \mid R \rangle$. Khi đó abel hóa $G / G'$ đẳng cấu với $\mathbb{Z}^S / L$, trong đó $L$ là nhóm con sinh bởi các vectơ $(e_s(r))_{s \in S}$ với $r \in R$.
:::

::: proof
Cả hai nhóm đều abel, và ta chỉ ra rằng chúng có cùng các đồng cấu vào mỗi nhóm abel $A$, theo một cách tương thích với phép hợp thành. Một đồng cấu $G/G' \to A$ là một đồng cấu $G \to A$ (@prop:hom-abelianization). Theo định lý von Dyck (@thm:pres-dyck), nó là một ánh xạ $f \colon S \to A$ sao cho mở rộng lên $F(S)$ triệt tiêu mỗi $r \in R$. Vì $A$ abel, mở rộng ấy biến $r$ thành $\sum_s e_s(r) f(s)$, viết theo lối cộng. Một đồng cấu $\mathbb{Z}^S / L \to A$ cũng là một ánh xạ $f \colon S \to A$ với $\sum_s e_s(r) f(s) = 0$ cho mỗi $r \in R$. Lần lượt lấy $A$ là mỗi nhóm trong hai nhóm. Các ánh xạ đến từ các ánh xạ đồng nhất là các đẳng cấu nghịch đảo của nhau, vì chúng giữ cố định các lớp của các chữ cái.
:::

Với $S$ và $R$ hữu hạn, hãy viết các tổng số mũ thành một ma trận có một hàng cho mỗi quan hệ và một cột cho mỗi chữ cái. Theo @thm:fab-smith, có các ma trận nguyên khả nghịch đưa nó về dạng Smith, với đường chéo $d_1 \mid d_2 \mid \dots \mid d_\ell$, $d_i > 0$. Khi đó abel hóa là $\mathbb{Z}^{|S| - \ell} \oplus \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_\ell$, trong đó các số hạng $\mathbb{Z}/1$ bị bỏ đi, như trong @ex:fab-structure.

::: algorithm alg:svk-abelianize (Abel hóa của một phép trình bày hữu hạn)
1. đầu vào: một phép trình bày hữu hạn $\langle s_1, \dots, s_n \mid r_1, \dots, r_m \rangle$
2. dựng ma trận $m \times n$ với phần tử $e_{s_j}(r_i)$ ở hàng $i$ và cột $j$
3. đưa ma trận về dạng Smith bằng các phép biến đổi hàng và cột trên $\mathbb{Z}$
4. cho $d_1, \dots, d_\ell$ là các phần tử đường chéo khác không
5. trả về hạng $n - \ell$ và các hệ số xoắn $d_i$ với $d_i > 1$
:::

Hàm `Abelianize` trong `examples/G5/freegroup/freegroup.go` đi theo thuật toán này. Nó nhận các phần tử quan hệ dưới dạng chuỗi, với một chữ thường cho một phần tử sinh và chữ hoa tương ứng cho nghịch đảo của nó, nên `abaB` là $a b a b^{-1}$. Các phép thử của nó kiểm tra bốn nhóm của hệ quả tiếp theo. Chai Klein cho hạng $1$ và phần xoắn $2$, xuyến cho hạng $2$, mặt giống $2$ cho hạng $4$, và nhóm $\langle x, y \mid x^2 y^{-3} \rangle$ cho hạng $1$.

::: corollary cor:svk-abelianization-distinguishes (Các mặt khác nhau) {lean="none: chứng minh cần nhóm của các mặt, mà thư viện này chưa phát biểu"}
Các nhóm của $S^2$, $M_g$ và $N_h$ có abel hóa lần lượt là
$$ 0, \qquad \mathbb{Z}^{2g}, \qquad \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2 . $$
Vậy không có hai không gian nào trong số $S^2$, $M_g$ với $g \ge 1$ và $N_h$ với $h \ge 1$ có cùng kiểu đồng luân, và không có hai không gian nào đồng phôi. Đặc biệt, $T^2$, $\mathbb{R}P^2$, $K$ và $S^2$ khác nhau.
:::

::: proof
Với $M_g$, mỗi chữ cái xuất hiện một lần với mỗi dấu, nên ma trận số mũ là hàng không, $\ell = 0$, và hạng là $2g$. Với $N_h$, ma trận là hàng $(2, 2, \dots, 2)$. Trừ cột đầu tiên khỏi các cột khác để được $(2, 0, \dots, 0)$, nên $\ell = 1$, $d_1 = 2$, và hạng là $h - 1$. Theo @thm:fab-structure, hạng và các $d_i$ xác định nhóm sai khác đẳng cấu và được xác định bởi nhóm, nên các nhóm được liệt kê đôi một không đẳng cấu. Mặt $K$ có ma trận $(2, 0)$ và có cùng abel hóa với $N_2$. Các nhóm đẳng cấu có abel hóa đẳng cấu. Một tương đương đồng luân cảm sinh một đẳng cấu nhóm (@thm:fgrp-homotopy-invariance), và một phép đồng phôi là một tương đương đồng luân.
:::

Abel hóa không thấy được mọi thứ. Nhóm của $M_g$ với $g \ge 2$ không abel, vì nó có toàn cấu lên $F_2$ (@exr:svk-genus-onto-free), nhưng abel hóa của nó thì abel. Ví dụ tiếp theo cho một nhóm có abel hóa $\mathbb{Z}$ nhưng không phải là $\mathbb{Z}$: nhóm của nút ba lá trong @fig:svk-trefoil.

## Hai đường cong trong không gian

::: figure fig:svk-trefoil {fig=g5-svk-trefoil width=0.95}
Nút ba lá trên một xuyến. (a) Xuyến nhìn từ trên xuống, với nút ba lá vẽ trên nó. Nút đi hai lần quanh trục và ba lần quanh đường tròn lõi $C_2$, vẽ bằng nét đứt. Vành tô bóng là xuyến đặc $T_2$ quanh $C_2$, và phần còn lại của $S^3$, với trục $C_1$ khép lại qua $\infty$, là xuyến đặc kia $T_1$. (b) Xuyến dưới dạng một hình vuông: nút $k$ là đường thẳng có hệ số góc $3/2$, và đường nét đứt $k'$ chạy bên cạnh nó mà không chạm vào nó.
:::

Hãy xem $S^3$ như mặt cầu đơn vị trong $\mathbb{C}^2$, gồm các điểm $(z, w)$ với $|z|^2 + |w|^2 = 1$. Đặt $p_\infty = (0, i)$. Phép chiếu nổi từ $p_\infty$,
$$ \sigma(x_1, x_2, x_3, x_4) = \frac{(x_1, x_2, x_3)}{1 - x_4}, \qquad z = x_1 + i x_2, \quad w = x_3 + i x_4 , $$
là một phép đồng phôi từ $S^3 \setminus \{ p_\infty \}$ lên $\mathbb{R}^3$. Chứng minh giống như của @prop:tmap-stereographic, với nghịch đảo $y \mapsto (2y, |y|^2 - 1) / (|y|^2 + 1)$. Các đường tròn $C_1 = \{ z = 0 \}$ và $C_2 = \{ w = 0 \}$ chia $S^3$ thành hai xuyến đặc, $T_1 = \{ |z| \le |w| \}$ quanh $C_1$ và $T_2 = \{ |z| \ge |w| \}$ quanh $C_2$. Chúng giao nhau tại xuyến $T = \{ |z| = |w| = 1/\sqrt{2} \}$. Ánh xạ $\sigma$ biến $C_2$ thành đường tròn đơn vị trong mặt phẳng $x_3 = 0$, và biến $C_1$, vốn đi qua $p_\infty$, thành trục $x_3$.

Bỏ đi một điểm không làm thay đổi nhóm của các phần bù này. Cho $O$ là một tập con mở liên thông đường của $S^3$ và $p \in O$. Một quả cầu mở nhỏ $B$ quanh $p$ trong $O$ đồng phôi với một quả cầu mở trong $\mathbb{R}^3$. Vậy $B \setminus \{ p \}$ liên thông đường, có kiểu đồng luân của $S^2$ và đơn liên (@prop:htpy-punctured-space, @prop:fgrp-sphere). Tập $O \setminus \{ p \}$ cũng liên thông đường. Lấy một đường trong $O$ giữa hai điểm của $O \setminus \{ p \}$. Các thời điểm mà nó gặp $p$ tạo thành một tập compact, được phủ bởi hữu hạn thành phần của nghịch ảnh của $B$. Trong mỗi thành phần như thế, lấy một khoảng đóng chứa các thời điểm này và có các đầu mút được ánh xạ vào $B \setminus \{ p \}$. Trên khoảng ấy, thay đường bằng một đường trong $B \setminus \{ p \}$ có cùng các đầu mút. Giờ hãy áp dụng @thm:svk-van-kampen cho $O \setminus \{ p \}$ và $B$, với điểm gốc trong $B \setminus \{ p \}$. Cả $\pi_1(B)$ lẫn $\pi_1(B \setminus \{ p \})$ đều tầm thường, nên $\pi_1(O \setminus \{ p \}) \cong \pi_1(O)$.

::: proposition prop:svk-circle-complement (Phần bù của một đường tròn) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Phần bù của một đường tròn trong $\mathbb{R}^3$ có nhóm $\mathbb{Z}$.
:::

::: proof
Một phép đồng dạng của $\mathbb{R}^3$ đưa đường tròn về $\sigma(C_2)$, nên phần bù đồng phôi với $S^3 \setminus (C_2 \cup \{ p_\infty \})$. Theo nhận xét trên, nó có nhóm của $S^3 \setminus C_2$, gồm các điểm với $w \neq 0$. Đồng luân $H_t(z, w) = ((1 - t) z, w) / |((1 - t) z, w)|$ giữ $w \neq 0$, giữ cố định $C_1$, và kết thúc trên $C_1$. Vậy nó là một phép co rút biến dạng của $S^3 \setminus C_2$ lên đường tròn $C_1$, và nhóm là $\mathbb{Z}$ (@thm:fgrp-circle).
:::

Một phần tử sinh là một vòng nhỏ đi một lần quanh đường tròn, như một chiếc nhẫn trên ngón tay. @exr:svk-two-lines bỏ đi hai đường thẳng thay cho một đường tròn. Giờ cho $k$ là đường cong $\theta \mapsto (e^{2 i \theta}, e^{3 i \theta}) / \sqrt{2}$ trên $T$. Ảnh $\sigma(k)$ của nó trong $\mathbb{R}^3$ là nút ba lá của @fig:svk-trefoil.

::: proposition prop:svk-trefoil (Nhóm của nút ba lá) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Phần bù của nút ba lá $k$ trong $S^3$, và phần bù của $\sigma(k)$ trong $\mathbb{R}^3$, có nhóm $\langle x, y \mid x^2 = y^3 \rangle$.
:::

::: proof
Điểm $p_\infty$ không nằm trên $k$, nên theo nhận xét trên, hai phần bù có cùng nhóm. Viết $\rho = |z|^2$, để $T$ là tập $\rho = \frac12$. Với một điểm có $z \neq 0$ và $w \neq 0$, cho $\operatorname{pr}(z, w) = (z / |z|, w / |w|) / \sqrt{2}$ là hình chiếu của nó lên $T$, giữ nguyên các góc của $z$ và $w$. Đặt
$$ W = \{ |\rho - \tfrac12| < \tfrac14, \ \operatorname{pr}(z, w) \notin k \}, \quad U = \{ \rho < \tfrac12 \} \cup W, \quad V = \{ \rho > \tfrac12 \} \cup W . $$
Các tập này mở, $U \cup V = S^3 \setminus k$ và $U \cap V = W$.

Đồng luân $H_t$ của chứng minh trước co $z$ lại và giữ nguyên các góc của $z$ và $w$. Một điểm của $W$ với $\rho > \frac12$ cắt $T$ tại hình chiếu của nó, vốn không nằm trên $k$, nên $H_t$ biến $U$ vào $U$. Vậy nó là một phép co rút biến dạng của $U$ lên $C_1$. Tương tự, co $w$ lại cho một phép co rút $V$ về $C_2$. Dịch chuyển $\rho$ về $\frac12$ dọc theo phép chiếu cho một phép co rút $W$ về $T \setminus k$. Theo các góc $(\theta_1, \theta_2)$ của $z$ và $w$, xuyến $T$ là $\mathbb{R}^2 / (2 \pi \mathbb{Z})^2$. Ánh xạ tuyến tính $(u, v) \mapsto (2u + v, 3u + 2v)$, với ma trận $\left(\begin{smallmatrix} 2 & 1 \\ 3 & 2 \end{smallmatrix}\right)$ có định thức $1$, cho một phép đồng phôi của $T$ biến đường thẳng $v = 0$ thành $k$. Vậy $T \setminus k$ là một hình vành khăn mở, có lõi $k'$, ảnh của đường thẳng $v = \pi$: đường cong $\theta \mapsto (-e^{2 i \theta}, e^{3 i \theta}) / \sqrt{2}$. Do đó $U$, $V$ và $W$ liên thông đường, có các nhóm $\mathbb{Z}$, sinh lần lượt bởi các đường tròn $x = C_1$, $y = C_2$ và vòng $k'$.

Lấy điểm gốc trên $k'$. Phép co rút của $U$ biến $k'$ thành vòng $\theta \mapsto (0, e^{3 i \theta})$, chạy ba lần quanh $C_1$. Vậy $k'$ là $x^3$ trong $\pi_1(U)$, sau phép đổi điểm gốc dọc theo vết của điểm gốc. Tương tự, $k'$ là $y^2$ trong $\pi_1(V)$. Theo @thm:svk-van-kampen và @prop:svk-amalgam-presentation, nhóm là $\langle x, y \mid x^3 = y^2 \rangle$. Đổi tên $x$ và $y$ cho nhau.
:::

Theo @ex:svk-amalgam-23, nhóm này có toàn cấu lên $S_3$, nên nó không abel, và đặc biệt nó không phải là $\mathbb{Z}$. Vậy không có phép đồng phôi nào của $\mathbb{R}^3$ đưa nút ba lá về một đường tròn: nút ba lá thực sự bị thắt nút. Abel hóa của nó là $\mathbb{Z}$, vì ma trận số mũ $(2, -3)$ có dạng Smith $(1, 0)$. Vậy riêng abel hóa không thể thấy được nút.

::: check chk:svk-surfaces
1. Mọi đỉnh của hình lục giác với từ $a b c a^{-1} b^{-1} c^{-1}$ có rơi vào một lớp không? Hãy tìm nhóm của hình lục giác đã dán và abel hóa của nó.
2. Mặt nào trong danh sách của @prop:svk-surfaces có abel hóa $\mathbb{Z}^3 \oplus \mathbb{Z}/2$?
3. Vì sao phép chiếu $\operatorname{pr}$ không đưa một điểm của $W$ lên $k$?
:::
