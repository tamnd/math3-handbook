---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/solutions.md
source_hash: "cdbd879f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsrg-opening
1. Điểm $(0, 1)$. Đường thẳng $OP'$ là trục $x$, và đường thẳng qua $P'$ và $X$ là $x = -1$. Vậy $Q = (-1, -1)$. Đường thẳng $P'B$ là $y = 2x + 2$. Đường song song với nó qua $Q$ là $y = 2x + 1$, và đường này cắt $m$ tại $(0, 1)$. Vậy với người bạn, ngay cả thứ tự của $A$ và $B$ cũng có ảnh hưởng.
2. Cho $B = O$. Khi đó $Z = OP \cap l = Y$, và $Q$ và $Z$ nằm trên đường thẳng $AY$. Vậy $S = A$. Cho $A = O$. Khi đó $AY$ là đường thẳng $OP$, nên $Q = P$. Đường thẳng $QZ$ là $PZ$, và nó chứa $B$. Vậy $S = B$.
3. Các phép dịch $(x, y) \mapsto (x + s, y)$ là các phép cộng tuyến của mặt phẳng Moulton. Phép dịch biến $O$ thành $A$ thì biến $P$ thành $Q$ và biến $B$ thành $S$, với mỗi điểm phụ. Vậy $S$ là ảnh của $B$, và nó không phụ thuộc vào $P$.
:::

::: answer chk:dsrg-plane
1. Với $z = 0$, phương trình là $y = ix$. Vậy điểm đó là $[1 : i : 0]$.
2. Các phương trình của cặp thứ nhất mô tả các đường thẳng khác nhau, và các phương trình của cặp thứ hai mô tả cùng một đường thẳng. Các hàng $(i, j, 0)$ và $(1, b, 0)$ cho cùng một đường thẳng khi và chỉ khi $(i, j, 0) = i (1, b, 0)$, nên $b = -ij = -k$.
3. Điều kiện này cho $PQ \ne P'Q'$. Nếu không có điều kiện này, điểm $X$ không xác định.
:::

::: answer chk:dsrg-baer
1. $4$ và $3$.
2. Nhóm $\Gamma(C, l)$ cố định các điểm của $l$. Vậy nhóm này chỉ có thể chuyển $P$ tới một điểm khác $P'$ nếu $P$ không nằm trên $l$.
3. Nhóm có $n - 1 = 2$ phần tử, nên cấp là $2$.
:::

::: answer chk:dsrg-coordinates
1. $25$, $5$ và $5$.
2. Với bước cuối của chứng minh rằng $\kappa$ là đơn ánh, ta cần hai điểm khác nhau $C'$ và $C''$ không phải là $C$.
3. Đó là phần tử $2 = 1 + 1$. Phần tử này là $0$ khi và chỉ khi $\tau + \tau = 0$ với mọi $\tau \in T$, tức là khi mỗi phép elation $\ne 1$ trong $T$ có cấp $2$. Đây là trường hợp đặc số $2$.
:::

::: answer chk:dsrg-drawing
1. Đường song song với $IP$ qua $(2, 0)$ là $x + y = 2$, nên $Q = (0, 2)$. Đường thẳng $PA$ là $x + 3y = 3$. Đường song song với nó qua $Q$ là $x + 3y = 6$, nên $S = (6, 0)$.
2. $Q = (0, 4)$. Đường thẳng $PA$ là $x + 3y = 3$, và đường song song với nó qua $Q$ là $x + 3y = 12 = 2$. Vậy $S = (2, 0)$, và $3 \cdot 4 = 2$ trong $\mathbb{F}_5$.
3. Thực hiện phép dựng theo chiều ngược lại. Cho $A \ne O$ và $Z = PA \cap l$. Đường thẳng $IZ$ cắt $OP$ tại $Q$. Với $W = IP \cap l$, đường thẳng $QW$ cắt $m$ tại $B$.
:::

::: answer chk:dsrg-pappus
1. Cả ba điểm $P$, $S$ và $R$ đều nằm trên cạnh $PR$. Điểm $S$ cũng nằm trên cạnh $Q'R'$.
2. $P'Q'R'$ nội tiếp trong $PQR$. Không thể có cả hai cùng lúc. Khi đó $Q$ sẽ nằm trên $P'R'$ và $R'$ sẽ nằm trên $PQ$, và bước đặt tên cho thấy rằng điều này dẫn tới một mâu thuẫn.
3. Không có bảng nào. Mỗi đường thẳng chỉ có hai điểm không nằm trên đường thẳng kia, và một bảng cần ba điểm. Vậy điều kiện là rỗng, và mặt phẳng này là mặt phẳng Pappus.
:::

::: answer chk:dsrg-dictionary
1. Không có mặt phẳng hữu hạn nào như vậy, theo @cor:dsrg-finite. Mặt phẳng $\mathbf{P}^2(\mathbb{H})$ là một mặt phẳng vô hạn như vậy.
2. Sau khi đổi tỉ lệ, các vectơ là $p = (1, 0, 0)$, $q = (0, i, 0)$ và $r = (0, 0, j)$. Vậy các điểm là $[0 : i : j]$, $[1 : 0 : j]$ và $[1 : i : 0]$.
3. Trên $\mathbb{F}_9$, tiên đề đúng, vì ở đó $2 \ne 0$. Trên $\mathbb{F}_8$, tiên đề không đúng.
:::

## Bài tập

::: solution exr:dsrg-join-quaternion
Cho đường thẳng là $ax + by + cz = 0$. Hai điểm cho $a + bj = 0$ và $bi + c = 0$. Với $b = 1$, ta được $a = -j$ và $c = -i$. Vậy đường thẳng là $-jx + y - iz = 0$. Với $(k, i, 0)$, giá trị là $-jk + i = -i + i = 0$, nên điểm này nằm trên đường thẳng. Thật ra nó là $[1 : j : 0]$, vì $(1, j, 0) k = (k, i, 0)$. Với $(k, -i, 0)$, giá trị là $-i - i = -2i \ne 0$, nên điểm này không nằm trên đường thẳng.
:::

::: solution exr:dsrg-one-plus-one
Đường thẳng $OP$ là trục $y$, và đường thẳng $PX$ là $y = 1$. Với $A = B = (1, 0)$, đường thẳng $AY$ là $x = 1$, nên $Q = (1, 1)$. Đường thẳng $PB$ là $x + y = 1$. Đường song song với nó qua $Q$ là $x + y = 2$, nên $S = (2, 0)$. Với $A = (2, 0)$ và $B = (1, 0)$, ta được $Q = (2, 1)$. Đường song song với $PB$ qua $Q$ là $x + y = 3 = 0$, nên $S = (0, 0) = O$. Đây là $1 + 1 + 1 = 0$.
:::

::: solution exr:dsrg-gamma-five
Với $C = [1 : 0 : 0]$, nhóm gồm năm ánh xạ $[x : y : z] \mapsto [x + sz : y : z]$ với $s \in \mathbb{F}_5$. Với $C = [0 : 0 : 1]$, nhóm gồm bốn ánh xạ $[x : y : z] \mapsto [x : y : dz]$ với $d \ne 0$. Các ánh xạ này nằm trong các nhóm đó, và theo phép đếm sau @def:dsrg-transitive, không có thêm phần tử nào.

Mặt phẳng có $31$ điểm và $31$ đường thẳng. Nó là mặt phẳng Desargues, nên nó là $(C, l)$-bắc cầu với mọi $C$ và $l$ (@cor:dsrg-all). Theo cùng phép đếm đó, mỗi nhóm $\Gamma(C, l)$ có $5$ phần tử nếu $C$ nằm trên $l$, và có $4$ phần tử nếu không. Mỗi đường thẳng chứa $6$ điểm, nên có $31 \cdot 6 = 186$ cặp với $C$ nằm trên $l$, và mỗi cặp cho $4$ phép elation. Có $31 \cdot 25 = 775$ cặp với $C$ không nằm trên $l$, và mỗi cặp cho $3$ phép vị tự xạ ảnh. Tâm và trục là duy nhất, nên không có gì được đếm hai lần. Số đó là $186 \cdot 4 + 775 \cdot 3 = 744 + 2325 = 3069$.
:::

::: solution exr:dsrg-square
Hai cặp cạnh đối diện song song. Chúng cho các điểm $[1 : 0 : 0]$ và $[0 : 1 : 0]$ của đường thẳng $z = 0$. Hai đường thẳng còn lại là $y = x$ và $x + y = 1$, và điểm chung của chúng là $[1 : 1 : 2]$. Trên $\mathbb{R}$, điểm này là tâm $(\frac12, \frac12)$ của hình vuông. Trên $\mathbb{F}_3$, nó là $(2, 2)$. Trên $\mathbb{F}_4$, nó là $[1 : 1 : 0]$, nên hai đường chéo song song. Ba điểm cùng nằm trên một đường thẳng khi và chỉ khi $[1 : 1 : 2]$ nằm trên đường thẳng $z = 0$. Điều này có nghĩa là $2 = 0$ trong $F$.
:::

::: solution exr:dsrg-groups
Trước hết ta chọn các tọa độ thuận tiện. Nếu $C$ nằm trên $l$, lấy một cơ sở $u_1, u_2, u_3$ của $D^3$ với $C = [u_1]$ sao cho $u_1, u_2$ sinh ra $l$. Nếu $C$ không nằm trên $l$, lấy một cơ sở với $C = [u_3]$ sao cho $u_1, u_2$ sinh ra $l$. Trong các tọa độ theo cơ sở này, $l$ là đường thẳng $z = 0$, và $C$ là $[1 : 0 : 0]$ hoặc $[0 : 0 : 1]$.

*Phần 1.* Với $s \in D$, cho $\alpha_s$ là ánh xạ $[x : y : z] \mapsto [x + sz : y : z]$. Ánh xạ này đến từ một song ánh tuyến tính. Nó cố định các điểm có $z = 0$. Nó cũng biến mỗi đường thẳng $by + cz = 0$ lên chính đường thẳng đó, và đây là các đường thẳng qua $C$. Vậy $\alpha_s \in \Gamma(C, l)$, và $\alpha_s \alpha_t = \alpha_{s + t}$. Các $s$ khác nhau cho các ảnh khác nhau $[s : 0 : 1]$ của $[0 : 0 : 1]$. Cho $\alpha \in \Gamma(C, l)$. Ảnh của $[0 : 0 : 1]$ nằm trên đường thẳng $y = 0$ qua $C$, và nó không phải là $C$ và không nằm trên $l$. Vậy nó là $[s : 0 : 1]$ với một $s$ nào đó, và $\alpha = \alpha_s$ theo @prop:plax-determined.

*Phần 2.* Với $d \ne 0$, cho $\delta_d$ là ánh xạ $[x : y : z] \mapsto [x : y : dz]$. Ánh xạ này cố định các điểm có $z = 0$ và biến mỗi đường thẳng $ax + by = 0$ lên chính đường thẳng đó. Vậy $\delta_d \in \Gamma(C, l)$, và $\delta_d \delta_e = \delta_{de}$. Các $d$ khác nhau cho các ảnh khác nhau $[1 : 0 : d]$ của $[1 : 0 : 1]$. Cho $\delta \in \Gamma(C, l)$. Ảnh của $[1 : 0 : 1]$ nằm trên đường thẳng $y = 0$, và nó không phải là $C$ và không nằm trên $l$. Vậy nó là $[1 : 0 : d]$ với $d \ne 0$, và $\delta = \delta_d$.
:::

::: solution exr:dsrg-quaternion-dual
*Phần 1.* Ánh xạ $q \mapsto \bar q$ là một song ánh với $\overline{q + r} = \bar q + \bar r$ và $\overline{qr} = \bar r \bar q$. Vậy nó là một đẳng cấu từ $\mathbb{H}$ tới $\mathbb{H}^{\mathrm{op}}$. Theo @thm:dsrg-plane, mặt phẳng đối ngẫu của $\mathbf{P}^2(\mathbb{H})$ đẳng cấu với $\mathbf{P}^2(\mathbb{H}^{\mathrm{op}})$, và do đó đẳng cấu với $\mathbf{P}^2(\mathbb{H})$.

*Phần 2.* Ta có $(u \lambda)^* = \bar\lambda u^*$. Vậy đường thẳng không phụ thuộc vào cách chọn $u$, theo phần 2 của @thm:dsrg-plane. Mỗi hàng là $u^*$ với đúng một cột $u$, và $u'^* = \mu u^*$ có nghĩa là $u' = u \bar\mu$. Vậy $\pi$ là một song ánh. Với $u = (x, y, z)$ và $v = (x', y', z')$, liên hợp của $u^* v = \bar x x' + \bar y y' + \bar z z'$ là $\bar x' x + \bar y' y + \bar z' z = v^* u$. Vậy giá trị này bằng $0$ khi và chỉ khi giá trị kia cũng vậy.

*Phần 3.* Với $q = a + bi + cj + dk$, tích $\bar q q$ là số thực $a^2 + b^2 + c^2 + d^2$. Vậy $u^* u$ là một tổng của các số thực không âm, và ít nhất một trong các số đó là dương vì $u \ne 0$. Vậy $u^* u \ne 0$.
:::

::: solution exr:dsrg-dual-desargues
Cho $\Pi$ là mặt phẳng Desargues. Theo @thm:dsrg-coordinates, nó đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$ nào đó. Theo @thm:dsrg-plane, mặt phẳng đối ngẫu của nó đẳng cấu với $\mathbf{P}^2(D^{\mathrm{op}})$. Vành $D^{\mathrm{op}}$ là một vành chia, nên mặt phẳng đối ngẫu là mặt phẳng Desargues theo @thm:dsrg-desargues. Mặt phẳng đối ngẫu của mặt phẳng đối ngẫu là $\Pi$. Vậy chiều kia suy ra từ chiều thứ nhất.
:::

::: solution exr:dsrg-flags
*Phần 1.* Cho $P = [u_1]$, và cho $u_1, u_2$ là một cơ sở của $k$ và $u_1, u_2, u_3$ là một cơ sở của $D^3$. Chọn $u_1', u_2', u_3'$ cho $P'$ và $k'$ theo cùng cách. Song ánh tuyến tính của $D^3$ biến $u_i$ thành $u_i'$ cho phép cộng tuyến cần tìm.

*Phần 2.* Như trong chứng minh của @prop:dsrg-fano, ta có thể chọn các vectơ $p, q, r, o$ cho bốn điểm với $o = p + q + r$, và $p', q', r', o'$ với $o' = p' + q' + r'$. Các vectơ $p, q, r$ là một cơ sở, và $p', q', r'$ cũng vậy. Song ánh tuyến tính biến $p, q, r$ thành $p', q', r'$ thì biến $o$ thành $o'$.
:::

::: solution exr:dsrg-commute-figure
*Phần 1.* Ta có $B \ne O$, nên $PB \ne PO$ và $Z \ne Y$. Các điểm $Y$ và $Z$ không phải là $X$, vì $P$ không nằm trên $m$. Vậy $OZ \ne m$. Nếu $OZ = PX$, thì đường thẳng này chứa $O$ và $X$, nên nó là $m$, và điều này sai. Vậy $OZ$ và $PX$ cắt nhau tại đúng một điểm. Điểm $P_2$ nằm trên $OZ$ và trên $PX$. Nếu nó nằm trên $m$, thì nó là $PX \cap m = X$. Khi đó $OZ$ chứa $X$, nên $OZ = m$, và điều này sai. Nếu nó nằm trên $l$, thì nó là $PX \cap l = X$, và ta có cùng mâu thuẫn đó. Vậy $P_2$ là một điểm phụ được phép dùng.

*Phần 2.* Hàng thứ nhất nằm trên $m$, và hàng thứ hai nằm trên $PX$. Điểm chung của hai đường thẳng này là $X$, và nó không phải là điểm nào trong sáu điểm. Với $Q$, ta thấy điều này như sau: nếu $Q = X$, thì $AY$ chứa $X$, nên $AY = m$ và $Y = X$, và điều này sai. Các điểm còn lại đã được xét ở trên.

Các điểm của mỗi hàng khác nhau. Theo giả thiết, $A$ và $S$ không phải là $O$. Nếu $S = A$, thì $QZ = QA = AY$, nên $Z = Y$. Nếu $Q = P$, thì $AY = PY = OY$, nên $A = O$. Nếu $P_2 = P$, thì $OZ = OP$, nên $Z = Y$. Nếu $P_2 = Q$, thì $OZ = QZ$, và đường thẳng này cắt $m$ tại $O$ và tại $S$, nên $S = O$. Mọi điều này đều sai. Vậy bảng này được phép dùng.

Bây giờ $C_{12} = OP \cap AQ = Y$ và $C_{13} = OP_2 \cap SQ = OZ \cap QZ = Z$. Theo định lý Pappus, điểm $C_{23} = A P_2 \cap S P$ nằm trên $YZ = l$.

Tổng của $B$ và $A$ với điểm phụ $P_2$ đi qua các bước sau. Điểm thứ nhất trên $l$ là $O P_2 \cap l = Z$. Rồi $P_2 X \cap BZ = PX \cap PB = P$. Điểm thứ hai trên $l$ là $P_2 A \cap l = C_{23}$. Đường thẳng $P C_{23}$ là $PS$, và nó cắt $m$ tại $S$. Vậy kết quả là $S$.
:::

::: solution exr:dsrg-count-figures
*Phần 1.* Các số là $0$, $2340$, $100800$ và $1581000$, và mọi hình đều khép kín.

*Phần 2.* Có $n^2 + n + 1$ điểm $C$ và $\binom{n + 1}{3}$ cách chọn ba đường thẳng qua $C$. Ta cố định $C$ và các đường thẳng $a$, $b$, $c$. Mỗi đường thẳng có $n$ điểm $\ne C$. Ta đếm các cặp có thứ tự của các bộ ba $(P, Q, R)$ và $(P', Q', R')$ với $P \ne P'$ trên $a$, $Q \ne Q'$ trên $b$ và $R \ne R'$ trên $c$. Có $n^3 (n - 1)^3$ cặp như vậy.

Một đường thẳng không chứa $C$ cho một bộ ba trên nó, và có $n^2$ đường thẳng như vậy. Vậy trong $n^2 (n - 1)^3$ cặp, bộ ba thứ nhất cùng nằm trên một đường thẳng, và có cùng số cặp mà bộ ba thứ hai cùng nằm trên một đường thẳng. Cả hai bộ ba đều nằm trên các đường thẳng $k$ và $k'$ khi $k \cap k'$ không nằm trên đường thẳng nào trong $a, b, c$. Với một $k$ cho trước, có $n - 2$ điểm cho $k \cap k'$, và qua mỗi điểm đó có $n - 1$ đường thẳng $k'$ không phải là $k$ và không chứa $C$. Vậy có $n^2 (n - 1)(n - 2)$ cặp như vậy. Vậy số cặp tam giác là
$$ n^3 (n - 1)^3 - 2 n^2 (n - 1)^3 + n^2 (n - 1)(n - 2) = n^2 (n - 1)(n - 2) \big( (n - 1)^2 + 1 \big) . $$
Thừa số cuối là $n^2 - 2n + 2$. Ta chia cho $2$, vì thứ tự của các tam giác không quan trọng.
:::

::: solution exr:dsrg-third-centre
Với $C = A$ và $C = B$, điều này đã được cho. Cho $C$ là một điểm khác của $l$, cho $m \ne l$ là một đường thẳng qua $C$, và cho $P \ne P'$ là các điểm của $m$ không nằm trên $l$. Các đường thẳng $PA$ và $P'B$ khác nhau, vì một đường thẳng chứa $A$ và $B$ là $l$. Cho $Q$ là điểm chung của chúng. Điểm này không nằm trên $l$, vì nếu không, $Q = A$ và $Q = B$. Vậy có một $\alpha \in \Gamma(A, l)$ với $\alpha(P) = Q$, và có một $\beta \in \Gamma(B, l)$ với $\beta(Q) = P'$. Tích $\beta \alpha$ nằm trong nhóm các phép elation với trục $l$, theo @thm:plax-elation-group. Tích này biến $P$ thành $P' \ne P$, nên nó là một phép elation. Tâm của nó nằm trên $l$ và trên đường thẳng $PP' = m$. Vậy tâm là $C$, và $\beta \alpha \in \Gamma(C, l)$.
:::

::: solution exr:dsrg-unit-coordinates
*Phần 1.* Cho $[v]$ là một điểm và $r = \sqrt{|x|^2 + |y|^2 + |z|^2}$ với $v = (x, y, z)$. Khi đó $u = v r^{-1}$ là một cột đơn vị. Cho $u$ và $v$ là các cột đơn vị với $[u] = [v]$. Khi đó $v = u \lambda$ với một $\lambda \ne 0$ nào đó, và $1 = |\lambda|^2 \cdot 1$ theo quy tắc tích của chuẩn. Chiều ngược lại đúng vì cùng lý do.

*Phần 2.* Ta có $(1, i, 0) j = (j, k, 0)$. Vậy $\frac{1}{\sqrt2} (j, k, 0)$ là một cột đơn vị cho điểm này.

*Phần 3.* Ánh xạ $v \mapsto qv$ là một song ánh với $q(v \lambda) = (qv) \lambda$. Vậy nó tuyến tính trên không gian phải $\mathbb{H}^3$, và nó cho một phép cộng tuyến. Điểm $[1 : i : 0]$ được biến thành $[q : qi : 0]$. Đây là cùng một điểm khi và chỉ khi $(q, qi) = (\lambda, i \lambda)$ với một $\lambda$ nào đó. Điều này có nghĩa là $\lambda = q$ và $qi = iq$. Nếu ánh xạ là ánh xạ đồng nhất, thì nó cũng cố định $[1 : j : 0]$, nên $qj = jq$. Với $q = a + bi + cj + dk$, điều kiện thứ nhất cho $c = d = 0$, và điều kiện thứ hai cho $b = d = 0$. Vậy $q$ là số thực. Với $q \ne 0$ thực, ánh xạ là ánh xạ đồng nhất, vì $qv = vq$.
:::

::: solution exr:dsrg-abelian-homologies
Theo @thm:dsrg-coordinates và @exr:dsrg-groups, ta có thể giả sử rằng $\Pi = \mathbf{P}^2(D)$, và $\Gamma(O, l)$ đẳng cấu với $D^\times$. Nhóm này là nhóm abel khi và chỉ khi $ab = ba$ với mọi $a, b \ne 0$ trong $D$. Với $a = 0$ hoặc $b = 0$, đẳng thức luôn đúng. Vậy nhóm là nhóm abel khi và chỉ khi $D$ giao hoán. Theo @thm:rpp-pappus-commutative, điều này đúng khi và chỉ khi $\Pi$ là mặt phẳng Pappus.
:::

::: solution exr:dsrg-lean-quaternions
Lấy $i$ và $j$. Hệ số của $k$ là $1$ trong $ij$ và là $-1$ trong $ji$.

```lean
import Mathlib

theorem quaternions_not_commutative :
    ∃ a b : Quaternion ℝ, a * b ≠ b * a := by
  refine ⟨⟨0, 1, 0, 0⟩, ⟨0, 0, 1, 0⟩, fun h => ?_⟩
  have hk := congrArg QuaternionAlgebra.imK h
  rw [Quaternion.imK_mul, Quaternion.imK_mul] at hk
  norm_num at hk
```
:::

::: solution exr:dsrg-prime-power
Theo @lem:dsrg-translations, nhóm $T$ của các phép elation với trục $l$ có một phần tử cho mỗi điểm không nằm trên $l$. Vậy $|T| = n^2$. Mỗi điểm của $l$ là tâm của một phép elation nào đó trong $T$, nên có hai tâm khác nhau. Theo @thm:plax-elation-group, mọi phần tử $\ne 1$ của $T$ có cùng một cấp nguyên tố $p$, vì một nhóm hữu hạn không có phần tử nào có cấp vô hạn. Giả sử rằng một số nguyên tố $q$ chia hết $|T|$. Theo định lý Cauchy, $T$ có một phần tử cấp $q$, nên $q = p$. Vậy $n^2 = |T|$ là một lũy thừa của $p$, và khi đó $n$ cũng là một lũy thừa của $p$.
:::

::: solution exr:dsrg-converse
Ta kiểm tra các giả thiết của định lý Desargues cho $P P' Y$ và $Q Q' Z$ với tâm $X$.

Nếu $Y$ nằm trên $PP'$, thì $PY = PR$ chứa $P'$, và $P'Y = P'R'$ chứa $P$. Vậy $PR$ và $P'R'$ đều là $PP'$, nhưng hai đường thẳng này khác nhau. Vậy $PP'Y$ là một tam giác. Theo cùng cách, $QQ'Z$ là một tam giác. Điểm $X$ không nằm trong danh sách sáu đỉnh, vì $P, P', Q, Q'$ không nằm trên $l$ và $Y$ và $Z$ không phải là $X$. Các đỉnh tương ứng $P, Q$ khác nhau, và $P', Q'$ cũng vậy, và $Y, Z$ cũng vậy. Đường thẳng $PQ$ chứa $X$, đường thẳng $P'Q'$ chứa $X$, và $YZ = l$ chứa $X$. Ba đường thẳng này khác nhau, vì $PQ \ne P'Q'$, và $l$ không chứa đỉnh nào.

Vậy hình khép kín. Ba điểm chung của các cạnh là $PP' \cap QQ'$, rồi $PY \cap QZ = PR \cap QR = R$, và $P'Y \cap Q'Z = P'R' \cap Q'R' = R'$. Ba điểm này cùng nằm trên một đường thẳng. Vì $R \ne R'$, đường thẳng này là $RR'$. Vậy điểm chung của $PP'$ và $QQ'$ nằm trên $RR'$.
:::

::: solution exr:dsrg-order-four
Mỗi đường thẳng có $5$ điểm, và mặt phẳng có $21$ điểm. Cho $E = AC \cap BD$, $F = AD \cap BC$ và $G = AB \cap CD$ là các điểm chéo. Chúng khác nhau và không điểm nào là một đỉnh. Ví dụ, nếu $E = G$, thì điểm này nằm trên $AC$ và trên $AB$, nên nó là $A$, nhưng $A$ không nằm trên $CD$.

*Phần 1.* Hai trong sáu cạnh cắt nhau tại một đỉnh, hoặc, nếu chúng không có đỉnh chung, tại một điểm chéo. Vậy một cạnh có hai đỉnh, một điểm chéo và hai điểm nữa, và hai điểm này không nằm trên cạnh nào khác. Số điểm nằm trên các cạnh là $4 + 3 + 6 \cdot 2 = 19$. Vậy còn lại đúng hai điểm.

*Phần 2.* Xét ba đường thẳng qua $G$ không phải là $AB$ và không phải là $CD$. Cho $k$ là một trong ba đường thẳng đó. Đường thẳng này không chứa đỉnh nào, vì một đường thẳng qua $G$ và một đỉnh là $AB$ hoặc $CD$. Nó có bốn điểm $\ne G$. Mỗi cạnh $AC$, $BD$, $AD$, $BC$ cắt $k$ tại một trong bốn điểm này, vì $G$ không nằm trên cạnh nào trong các cạnh này. Điểm $E$ nằm trên hai trong bốn cạnh đó, và $F$ cũng vậy. Các điểm $U$ và $V$ không nằm trên cạnh nào, và mỗi điểm khác nằm trên nhiều nhất một cạnh. Vậy tính chung, bốn điểm đó nằm trên bốn cạnh đúng bốn lần. Nếu $k$ chứa $E$ và $F$, thì hai điểm còn lại của nó không nằm trên cạnh nào, nên chúng là $U$ và $V$. Nếu $k$ chứa đúng một trong hai điểm $E$ và $F$, thì ba điểm còn lại của nó cho hai lần, nên đúng một trong ba điểm đó là $U$ hoặc $V$.

Giả sử rằng $E$, $F$, $G$ không cùng nằm trên một đường thẳng. Khi đó các đường thẳng $GE$ và $GF$ khác nhau, và mỗi đường thẳng chứa đúng một trong hai điểm $U$ và $V$. Hai đường thẳng này không chứa cùng một điểm, vì chúng chỉ cắt nhau tại $G$, và $G$ nằm trên một cạnh. Điều tương tự đúng tại $E$ và tại $F$, theo cùng lập luận với các tên khác. Vậy mỗi đường thẳng trong ba đường thẳng $GE$, $GF$, $EF$ chứa một trong hai điểm $U$ và $V$, và hai đường thẳng bất kỳ trong số đó chứa các điểm khác nhau. Nhưng chỉ có hai điểm. Đây là một mâu thuẫn. Vậy $E$, $F$, $G$ cùng nằm trên một đường thẳng, và đường thẳng đó chứa $U$ và $V$.

*Phần 3.* Không có ba điểm nào trong $A, B, C, D$ cùng nằm trên một đường thẳng. Một đường thẳng qua hai đỉnh là một cạnh, và nó không chứa $U$ hay $V$. Một đường thẳng qua $U$ và $V$ chứa $G$ và $E$ theo phần 2. Nếu nó chứa $A$, thì nó sẽ là $AG = AB$, và cũng là $AE = AC$. Nhưng hai đường thẳng này khác nhau. Cùng lập luận đó dùng được cho $B$, $C$ và $D$.
:::

::: solution exr:dsrg-both-kinds
*Phần 1.* $X$ là một mặt phẳng bộ phận, vì hai điểm bất kỳ trong bảy điểm có một đường thẳng chung, và $E$ không nằm trên đường thẳng nào. Mặt phẳng Fano có bốn điểm mà không có ba điểm nào cùng nằm trên một đường thẳng của $X$. Vậy $\Pi$ là một mặt phẳng xạ ảnh theo @prop:plax-free-plane. Các đường thẳng của $\Pi$ qua hai điểm của mặt phẳng Fano là các đường thẳng của $X$, vì hai điểm chỉ có một đường thẳng chung. Vậy bốn điểm đó là một tứ đỉnh của $\Pi$, và các điểm chéo của nó là các điểm chéo trong mặt phẳng Fano. Các điểm chéo này cùng nằm trên một đường thẳng theo @prop:dsrg-fano với $D = \mathbb{F}_2$.

*Phần 2.* Các đường thẳng $AB$, $AC$, $BC$ là các đường thẳng khác nhau của $X$, và không đường thẳng nào chứa $E$. Vậy $A, B, C, E$ là một tứ đỉnh. Giả sử rằng các điểm chéo $AB \cap CE$, $AC \cap BE$ và $BC \cap AE$ của nó cùng nằm trên một đường thẳng $h$. Lấy bốn điểm cùng với ba điểm chéo, và sáu cạnh cùng với $h$. Bảy điểm này khác nhau, và bảy đường thẳng cũng vậy, vì một cạnh chỉ chứa một điểm chéo. Mỗi cạnh chứa hai đỉnh và một điểm chéo, và $h$ chứa ba điểm chéo. Mỗi đỉnh nằm trên ba cạnh, và mỗi điểm chéo nằm trên hai cạnh và trên $h$. Vậy đây là một cấu hình khép của $F(X)$. Theo @thm:plax-free, cấu hình này nằm trong $X$. Nhưng nó có các đường thẳng qua $E$, còn $X$ không có đường thẳng nào như vậy. Đây là một mâu thuẫn.

*Phần 3.* Nếu $\Pi$ là mặt phẳng Desargues, thì nó là $\mathbf{P}^2(D)$ với một vành chia $D$ nào đó. Theo @prop:dsrg-fano, hoặc mọi tứ đỉnh đều có các điểm chéo cùng nằm trên một đường thẳng, hoặc không tứ đỉnh nào có. Phần 1 và phần 2 cho thấy rằng $\Pi$ có các tứ đỉnh của cả hai loại.
:::
