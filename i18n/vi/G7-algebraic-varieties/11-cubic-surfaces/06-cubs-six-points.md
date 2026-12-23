---
title: "Sáu điểm của mặt phẳng"
source: content/G7-algebraic-varieties/11-cubic-surfaces/06-cubs-six-points.md
source_hash: "18af780c"
translator: agent
reviewed_by: ""
---

## Năm điểm của một mặt bậc hai

Ta vẫn dùng hai đường thẳng chéo nhau $l$ và $m$ của $S$, các tọa độ của @sec:cubs-rational và các dạng $P$ và $R$. Cấu xạ $\varphi : S \to \mathbb{P}^1 \times \mathbb{P}^1$ chuyển mỗi đường cắt chung $n_i$ của $l$ và $m$ thành một điểm $q_i$. Nó không co đường cong nào khác thành điểm.

::: proposition prop:cubs-contraction (Ánh xạ đến mặt bậc hai là một phép nổ) {lean="none: Mathlib has no blow-up of P^1 x P^1 at points, so the map from the cubic surface to the quadric has no statement there"}
1. Các điểm $q_1, \dots, q_5$ là các không điểm chung của $P$ và $R$. Không bao giờ có hai điểm trong số đó có cùng thành phần thứ nhất hoặc cùng thành phần thứ hai.
2. Gần mỗi $q_i$, trong các tọa độ afin của hai nhân tử, $P$ và $R$ là các tham số địa phương tại $q_i$.
3. Cấu xạ $\varphi$ là phép nổ $\mathbb{P}^1 \times \mathbb{P}^1$ tại $q_1, \dots, q_5$, với các đường cong ngoại lệ $n_1, \dots, n_5$.
:::

::: proof
*Phần 1.* Cho $q$ là một không điểm chung. Theo @eq:cubs-third-point đường thẳng ứng với $q$ nằm trong $S$. Nó cắt $l$ và $m$, nên nó là một trong các $n_i$. Ngược lại, $F$ bằng $0$ trên đường thẳng $n_i$, nên $P$ và $R$ bằng $0$ tại $q_i$. Nếu $q_i$ và $q_j$ có cùng thành phần thứ nhất, thì $n_i$ và $n_j$ cắt $l$ tại cùng một điểm. Điều này mâu thuẫn với @prop:cubs-transversals. Thành phần thứ hai thì tương tự.

*Phần 2.* Bằng cách đổi chỗ $x$ với $y$ và $z$ với $w$, ta có thể lấy $q_i = ([1 : y_0], [1 : w_0])$. Đặt
$$ \hat{P}(y, w) = P(1, y, 1, w) = P_1(1, y) + wP_2(1, y) , \qquad \hat{R}(y, w) = R(1, y, 1, w) . $$
Vì $P_1(1, y_0) + w_0P_2(1, y_0) = 0$ và $P_1$, $P_2$ không có không điểm chung nào, $\partial \hat{P}/\partial w = P_2(1, y_0) \ne 0$ tại $q_i$. Vậy phần tuyến tính của $\hat{P}$ tại $q_i$ khác $0$. Điều tương tự đúng với $\hat{R}$. Giả sử hai phần tuyến tính phụ thuộc nhau. Khi đó $\sigma\hat{P} + \tau\hat{R}$ không có phần tuyến tính tại $q_i$ với một cặp $\sigma, \tau \ne 0$ nào đó. Trong
$$ F(\sigma, \sigma y, \tau, \tau w) = \sigma\tau(\sigma\hat{P} + \tau\hat{R}) $$ {#eq:cubs-chart}
ta lấy các đạo hàm theo $y$ và $w$, rồi các đạo hàm theo $\sigma$ và $\tau$. Cả bốn bằng $0$ tại điểm này. Vậy mọi đạo hàm của $F$ bằng $0$ tại $[\sigma : \sigma y_0 : \tau : \tau w_0]$. Điều này không thể xảy ra, vì $F$ trơn.

*Phần 3.* Cho $U = \mathbb{A}^2$ là bản đồ với các tọa độ $y, w$, và đặt
$$ T = \{ (q, [\sigma : \tau]) \in U \times \mathbb{P}^1 : \sigma\hat{P}(q) + \tau\hat{R}(q) = 0 \} . $$
Ta khẳng định rằng $\varphi^{-1}(U)$ đẳng cấu với $T$ trên $U$. Theo @eq:cubs-chart có một cấu xạ $T \to S$, $(y, w, [\sigma : \tau]) \mapsto [\sigma : \sigma y : \tau : \tau w]$. Theo chiều kia ta chuyển $p = [x : y : z : w]$ thành $(\varphi(p), [x : z])$. Điều này xác định trên $\varphi^{-1}(U)$: trên $l$ ta có $x \ne 0$, trên $m$ ta có $z \ne 0$, và ở những chỗ khác cả hai khác $0$. Ánh xạ này có ảnh trong $T$ và là một nghịch đảo phải của ánh xạ thứ nhất. Thật vậy, cả hai khẳng định là các điều kiện đóng, và chúng đúng ở ngoài $l$ và $m$. Còn phải thấy rằng một điểm $(q, [\sigma : \tau])$ của $T$ trở về chính nó. Với $\sigma, \tau \ne 0$ điều này rõ ràng từ các công thức. Với $\tau = 0$ ta có $\hat{P}(q) = 0$, nên $P_1(1, y) = -wP_2(1, y)$ và $P_2(1, y) \ne 0$. Ảnh là điểm $[1 : y : 0 : 0]$ của $l$, và $\varphi$ chuyển nó thành $([1 : y], [-P_2 : P_1]) = ([1 : y], [1 : w])$. Trường hợp $\sigma = 0$ thì tương tự.

Tại các điểm $q$ khác các $q_i$, ánh xạ $T \to U$ là một đẳng cấu với nghịch đảo $q \mapsto (q, [\hat{R}(q) : -\hat{P}(q)])$. Gần $q_i$ ta dùng @prop:blw-local với các tham số địa phương $s = \hat{P}$ và $t = -\hat{R}$. Tập $sb = ta$ với $[a : b] = [\tau : \sigma]$ là $T$. Vậy ở đó $T$ là phép nổ tại $q_i$. Bốn bản đồ loại này phủ $\mathbb{P}^1 \times \mathbb{P}^1$.
:::

## Từ mặt bậc hai đến mặt phẳng

::: definition def:cubs-general (Sáu điểm ở vị trí tổng quát)
Cho sáu điểm khác nhau của $\mathbb{P}^2$. Ta gọi chúng là **sáu điểm ở vị trí tổng quát đối với đường bậc ba** nếu không có ba điểm nào thẳng hàng và sáu điểm không cùng nằm trên một đường conic.
:::

::: lean def:cubs-general
:::

Trong @fig:cubs-six-points có một ví dụ. Các dạng bậc ba theo $u_0, u_1, u_2$ có $10$ hệ số. Mỗi điểm cho một điều kiện tuyến tính.

::: lemma lem:cubs-dimension (Các đường bậc ba đi qua sáu điểm) {lean="none: Mathlib does not count the conditions that six points in general position put on cubic forms, which needs the linear algebra of the space of cubic forms in three variables"}
Cho $p_1, \dots, p_6$ là sáu điểm ở vị trí tổng quát đối với đường bậc ba. Các dạng bậc ba triệt tiêu tại cả sáu điểm lập thành một không gian vectơ $W$ có số chiều $4$.
:::

::: proof
Đường conic đi qua năm điểm $p_i$ với $i \ne j$ không chứa $p_j$ (@prop:pvar-five-points). Nhân phương trình của nó với một dạng tuyến tính khác $0$ tại $p_j$. Tích là một dạng bậc ba triệt tiêu tại năm điểm ấy, nhưng không triệt tiêu tại $p_j$. Vậy không điều kiện nào trong sáu điều kiện suy ra được từ các điều kiện còn lại, và $\dim W = 10 - 6 = 4$.
:::

Một cơ sở $G_0, \dots, G_3$ của $W$ cho một ánh xạ hữu tỉ $\mathbb{P}^2 \dashrightarrow \mathbb{P}^3$, $u \mapsto [G_0(u) : \dots : G_3(u)]$. Một cơ sở khác thay đổi nó bằng một ánh xạ xạ ảnh của $\mathbb{P}^3$.

::: theorem thm:cubs-six-points (Mặt bậc ba và sáu điểm) {lean="none: Mathlib has no blow-up of P^2 at six points and no rational maps given by cubics, so this theorem has no statement there"}
1. Cho $S$ là một mặt bậc ba trơn. Có sáu điểm của $\mathbb{P}^2$ ở vị trí tổng quát đối với đường bậc ba sao cho $S$ đẳng cấu với mặt phẳng $\mathbb{P}^2$ được nổ tại các điểm này. Ánh xạ hữu tỉ $\mathbb{P}^2 \dashrightarrow S$ được cho bởi một cơ sở của không gian $W$ gồm các dạng bậc ba triệt tiêu tại chúng.
2. Ngược lại, cho $p_1, \dots, p_6$ là sáu điểm ở vị trí tổng quát đối với đường bậc ba. Khi đó một cơ sở của $W$ xác định một đẳng cấu từ mặt phẳng $\mathbb{P}^2$ được nổ tại $p_1, \dots, p_6$ đến một mặt bậc ba trơn.
3. Cả $27$ đường thẳng đều là ảnh của ba loại đường cong. Có $6$ đường cong ngoại lệ $a_i$ trên $p_i$, và các biến đổi ngặt $c_{ij}$ của $15$ đường thẳng đi qua $p_i$ và $p_j$. Và có các biến đổi ngặt $b_j$ của $6$ đường conic đi qua năm điểm $p_i$ với $i \ne j$.
:::

::: proof
*Phần 1, sáu điểm.* Ta chọn các tọa độ sao cho $q_1 = ([0 : 1], [0 : 1])$. Ánh xạ song hữu tỉ
$$ \chi : \mathbb{P}^2 \dashrightarrow \mathbb{P}^1 \times \mathbb{P}^1 , \qquad [u_0 : u_1 : u_2] \mapsto ([u_0 : u_1], [u_0 : u_2]) $$ {#eq:cubs-chi}
không xác định tại $p_1 = [0 : 0 : 1]$ và $p_2 = [0 : 1 : 0]$. Theo @prop:blw-quadric với $[X : Y : Z] = [u_0 : u_2 : u_1]$, mặt bậc hai $\mathbb{P}^1 \times \mathbb{P}^1$ được nổ tại $q_1$ chính là mặt phẳng $\mathbb{P}^2$ được nổ tại $p_1$ và $p_2$. Ánh xạ $\chi$ là một đẳng cấu từ phần $u_0 \ne 0$ lên phần $x \ne 0$, $z \ne 0$. Phần này chứa $q_2, \dots, q_5$, theo phần 1 của @prop:cubs-contraction. Gọi $p_3, \dots, p_6$ là các điểm tương ứng của mặt phẳng. Khi đó theo @prop:cubs-contraction $S$ là mặt phẳng $\mathbb{P}^2$ được nổ tại $p_1, \dots, p_6$.

*Phần 1, các phương trình.* Vì $P$ và $R$ triệt tiêu tại $q_1$, chúng không có các hạng tử $y^2w$ và $yw^2$. Các hạng tử khác của $P(u_0, u_1, u_0, u_2)$ và $R(u_0, u_1, u_0, u_2)$ đều chứa $u_0$. Vậy
$$ P(u_0, u_1, u_0, u_2) = u_0C , \qquad R(u_0, u_1, u_0, u_2) = u_0D $$ {#eq:cubs-two-conics}
với các dạng $C$ và $D$ bậc $2$. Ta thế $\chi$ vào @eq:cubs-psi và chia cho nhân tử chung $u_0$. Điều này cho
$$ \psi \circ \chi : \ [u_0 : u_1 : u_2] \mapsto [u_0D : u_1D : -u_0C : -u_2C] . $$ {#eq:cubs-four-cubics}
Phép thế $\chi$ đổi các hạng tử của $P$ và $R$ như sau, sau khi chia cho $u_0$:
$$ \begin{array}{c|ccccc} P & x^2z & xyz & y^2z & x^2w & xyw \\ \hline C & u_0^2 & u_0u_1 & u_1^2 & u_0u_2 & u_1u_2 \end{array} \qquad \begin{array}{c|ccccc} R & xz^2 & xzw & xw^2 & yz^2 & yzw \\ \hline D & u_0^2 & u_0u_2 & u_2^2 & u_0u_1 & u_1u_2 \end{array} $$ {#eq:cubs-table}
Trong $C$ không có $u_2^2$ và trong $D$ không có $u_1^2$, nên $C(p_1) = 0$ và $D(p_2) = 0$. Và $C$ và $D$ triệt tiêu tại $p_3, \dots, p_6$. Vậy bốn dạng bậc ba trong @eq:cubs-four-cubics triệt tiêu tại cả sáu điểm. Chúng độc lập tuyến tính, vì $S$ không nằm trong một mặt phẳng.

*Phần 1, không có nhân tử chung.* Giả sử một dạng bất khả quy $g$ chia hết cả bốn dạng bậc ba. Khi đó $g$ chia hết $C$ và $D$. Theo phần 1 của @prop:cubs-contraction, $C$ và $D$ chỉ có hữu hạn không điểm chung với $u_0 \ne 0$. Vậy $g = u_0$ sai khác một hằng số. Khi đó theo @eq:cubs-table không có các hạng tử $xyw$ và $y^2z$ trong $P$ và không có các hạng tử $xw^2$ và $yzw$ trong $R$. Với $y = w = 1$ các dạng $P$ và $R$ không có phần tuyến tính tại $q_1$. Điều này mâu thuẫn với phần 2 của @prop:cubs-contraction.

*Phần 1, vị trí tổng quát.* Gọi $V$ là không gian sinh bởi bốn dạng bậc ba này. Giả sử $C'$ là một đường thẳng đi qua ba trong sáu điểm, hoặc không có ba điểm nào thẳng hàng và $C'$ là một đường conic đi qua cả sáu điểm. Trong trường hợp thứ hai $C'$ bất khả quy. Cho $u \in C'$ là một điểm, không phải là một trong sáu điểm, mà tại đó không phải mọi dạng của $V$ đều bằng $0$. Có vô hạn điểm như vậy. Các dạng của $V$ triệt tiêu tại $u$ lập thành một không gian con $V_u$ có số chiều $3$. Mỗi dạng trong đó có ít nhất $3 \deg C' + 1$ không điểm chung với $C'$. Vậy theo định lý Bézout (@thm:bzt-bezout) nó bằng $0$ trên $C'$. Nếu $u'$ là một điểm khác như vậy, thì $V_u \subseteq V_{u'}$, và hai không gian bằng nhau. Vậy $u$ và $u'$ có cùng ảnh trong $S$. Nhưng ánh xạ $S \to \mathbb{P}^2$ chuyển ảnh của $u$ trở về $u$. Điều này mâu thuẫn. Vậy sáu điểm ở vị trí tổng quát đối với đường bậc ba. Theo @lem:cubs-dimension $V$ là không gian $W$.

*Phần 2, phương trình.* Ta chọn các tọa độ sao cho $p_1 = [0 : 0 : 1]$ và $p_2 = [0 : 1 : 0]$. Khi đó $u_0 = 0$ là đường thẳng đi qua $p_1$ và $p_2$, và $u_0 \ne 0$ tại các điểm khác. Gọi $C$ là đường conic đi qua mọi điểm trừ $p_2$, và $D$ là đường conic đi qua mọi điểm trừ $p_1$. Theo @prop:pvar-five-points chúng tồn tại và bất khả quy. Ta có $C(p_2) \ne 0$ và $D(p_1) \ne 0$, vì sáu điểm không cùng nằm trên một đường conic. Vì $C(p_1) = 0$ và $D(p_2) = 0$, ta có thể đọc @eq:cubs-table từ dưới lên trên. Vậy có các dạng $P$ và $R$ với @eq:cubs-two-conics. Ta đặt $F = P + R$ và khẳng định rằng $F$ trơn.

*Phần 2, các không điểm chung của $P$ và $R$.* Ta chứng tỏ rằng tại mỗi không điểm chung $q$ trong $\mathbb{P}^1 \times \mathbb{P}^1$ các phần tuyến tính của $P$ và $R$ độc lập. Nếu $x \ne 0$ và $z \ne 0$, thì $q = \chi(u)$ với $u_0 = 1$, và gần $q$ các hàm $P$ và $R$ là các đa thức $C(1, u_1, u_2)$ và $D(1, u_1, u_2)$. Hai đường conic $C$ và $D$ có bốn điểm chung $p_3, \dots, p_6$. Theo @thm:bzt-bezout không có điểm nào khác, và các số giao bằng $1$. Vậy các đường tiếp tuyến khác nhau (@prop:bzt-multiplicities). Bây giờ cho $x = 0$. Khi đó $P = \beta y^2z$, trong đó $\beta$ là hệ số của $u_1^2$ trong $C$. Nó bằng $C(p_2) \ne 0$. Vậy $z = 0$. Tương tự, $z = 0$ cho $x = 0$, vì $D(p_1) \ne 0$. Vậy không điểm chung duy nhất còn lại là $q_1 = ([0 : 1], [0 : 1])$. Với $y = w = 1$ các phần tuyến tính ở đó là $\alpha x + \beta z$ và $\gamma x + \delta z$, và theo @eq:cubs-table
$$ C(0, u_1, u_2) = u_1(\beta u_1 + \alpha u_2) , \qquad D(0, u_1, u_2) = u_2(\gamma u_2 + \delta u_1) . $$
Nếu các phần tuyến tính phụ thuộc nhau, thì $\alpha\delta = \beta\gamma$, và $[0 : -\alpha : \beta]$ là một không điểm chung của $C$ và $D$. Điều này không thể xảy ra, vì $p_3, \dots, p_6$ không nằm trên đường thẳng $u_0 = 0$.

*Phần 2, dạng $F$ trơn.* Giả sử $F$ và các đạo hàm của nó bằng $0$ tại $p = [x : y : z : w]$. Trước hết cho $p$ là một điểm của $l$, đường thẳng $z = w = 0$. Khi đó $P_1$ và $P_2$ bằng $0$ tại $[x : y]$, nên $P = gB$ với một dạng tuyến tính $g$ theo $x, y$ và một dạng $B$ có bậc $1$ theo $x, y$ và bậc $1$ theo $z, w$. Trong $u_0C = g(u_0, u_1) \, B(u_0, u_1, u_0, u_2)$ dạng bất khả quy $C$ chia hết nhân tử thứ hai. Vậy $C(p_2)$ là một bội của $B(0, 1, 0, 0) = 0$, mâu thuẫn. Trường hợp của đường thẳng $x = y = 0$ cũng vậy, với $R$, $D$ và $p_1$. Bây giờ cho $p$ ở ngoài hai đường thẳng này. Khi đó
$$ 0 = xF_x + yF_y = 2P + R , \qquad 0 = zF_z + wF_w = P + 2R , \qquad 0 = F = P + R $$
tại $p$. Vậy $P = R = 0$ tại $p$, và $q = ([x : y], [z : w])$ là một không điểm chung. Ta chia $p$ cho một tọa độ khác không trong hai tọa độ $x$ và $y$, đổi tỉ lệ hai tọa độ kia và dùng @eq:cubs-chart. Các đạo hàm của $F$ bằng $0$, nên có một tổ hợp $\sigma\hat{P} + \tau\hat{R}$ với $\sigma, \tau \ne 0$ không có phần tuyến tính tại $q$. Điều này mâu thuẫn với bước trước.

*Phần 2, kết thúc.* Vậy $S = V(F)$ là một mặt bậc ba trơn, và $F = P + R$ như trong @eq:cubs-pr. Điểm $q_1$ là một không điểm chung của $P$ và $R$, và các không điểm chung khác là $\chi(p_3), \dots, \chi(p_6)$. Theo chứng minh của phần 1, $S$ là mặt phẳng $\mathbb{P}^2$ được nổ tại $p_1, \dots, p_6$, và ánh xạ đến $S$ được cho bởi một cơ sở của $W$.

*Phần 3.* Trong cách xây dựng này $a_3, \dots, a_6$ là các đường cắt chung $n_2, \dots, n_5$, và $c_{12}$, biến đổi ngặt của $u_0 = 0$, là $n_1$. Tại một điểm của đường conic $C = 0$ ở ngoài $D = 0$, giá trị của @eq:cubs-four-cubics nằm trên $z = w = 0$. Vậy $b_2 = l$, và tương tự $b_1 = m$. Tất cả các đường này là đường thẳng của $S$. Không gian $W$ không phụ thuộc vào thứ tự của các điểm, nên $S$ cũng không phụ thuộc vào nó, sai khác một ánh xạ xạ ảnh. Do đó với một thứ tự khác ta thấy rằng mọi $a_i$, $b_j$ và $c_{ij}$ đều là đường thẳng. Đó là $6 + 6 + 15 = 27$ đường cong khác nhau, nên chúng là tất cả các đường thẳng của $S$.
:::

::: figure fig:cubs-six-points {fig=g7-cubs-six-points width=0.85}
Sáu điểm ở vị trí tổng quát đối với đường bậc ba, ở đây là các đỉnh của một ngũ giác đều và tâm của nó. Bên trái: $15$ đường thẳng đi qua hai trong sáu điểm. Bên phải: $6$ đường conic đi qua năm trong sáu điểm. Trên mặt phẳng được nổ, các đường cong này và sáu đường cong ngoại lệ trở thành $27$ đường thẳng của một mặt bậc ba.
:::

Một thiết diện phẳng của $S$ ứng với một đường bậc ba đi qua sáu điểm. Với một mặt phẳng tiếp xúc tại ba điểm, đường bậc ba này gồm một đường thẳng $c_{ij}$ và một đường conic, hoặc gồm ba đường thẳng.

::: check chk:cubs-six-points
1. Sáu điểm nằm trên một đường conic, không có ba điểm nào thẳng hàng. Ánh xạ cho bởi các đường bậc ba đi qua chúng chuyển đường cong nào thành một điểm?
2. Cho $u$ là một điểm khác sáu điểm ấy. Điều kiện nào về $u$ nói rằng ảnh của nó trên $S$ không nằm trên đường nào trong $27$ đường thẳng?
3. Đường bậc ba nào đi qua sáu điểm ứng với ba đường thẳng $a_1$, $b_2$ và $c_{12}$ trong một mặt phẳng?
:::
