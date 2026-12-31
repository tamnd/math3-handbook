---
title: "Mặt phẳng trên một vành chia"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/02-dsrg-plane.md
source_hash: "29584077"
translator: agent
reviewed_by: ""
---

Một [[division-ring|vành chia]] là một vành trong đó $1 \ne 0$ và mỗi phần tử khác không có một nghịch đảo. Một trường là một vành chia giao hoán. Các quaternion $\mathbb{H}$ là ví dụ không giao hoán được biết đến nhiều nhất. G2 đã dùng các vành chia cho một mặt phẳng trong đó định lý Pappus không đúng, và đã bỏ qua một phần của đại số tuyến tính (@sec:rpp-desargues-pappus). Bây giờ ta bổ sung phần này.

Cho $D$ là một vành chia. Trong cuốn sách này, một không gian vectơ trên $D$ là một không gian phải: các vô hướng đứng bên phải các vectơ, và $(v \lambda) \mu = v (\lambda \mu)$. Không gian $D^3$ gồm các cột $(x, y, z)$. Các quy tắc về cơ sở và số chiều giống như trên một trường. Các chứng minh dùng tổng, tích và nghịch đảo của các vô hướng, và không bao giờ dùng luật giao hoán. Đây là nhận xét trong chứng minh của @thm:lmod-ibn-division, và theo @prop:lmod-right-is-left, một không gian phải trên $D$ là một không gian trái trên [[opposite-ring|vành đối]] $D^{\mathrm{op}}$. Đặc biệt, với các không gian con $U$ và $W$ của một không gian có số chiều hữu hạn,
$$ \dim U + \dim W = \dim (U + W) + \dim (U \cap W) . $$ {#eq:dsrg-dimension}

Các điểm của $\mathbf{P}^2(D)$ là các không gian con có số chiều $1$ của $D^3$. Ta viết $[v] = \{ v \lambda : \lambda \in D \}$ với $v \ne 0$, và viết $[x : y : z]$ cho điểm của cột $(x, y, z)$. Các đường thẳng là các không gian con có số chiều $2$. Một điểm nằm trên một đường thẳng nếu điểm đó được chứa trong đường thẳng đó.

Một hàng $r = (a, b, c) \ne 0$ của $D$ cho một ánh xạ $v \mapsto rv = ax + by + cz$ từ $D^3$ tới $D$. Ánh xạ này tuyến tính, vì $r(v \lambda) = (rv) \lambda$. Vậy các hệ số của một phương trình đứng bên trái. Đây là lý do để đặt các vô hướng bên phải.

::: theorem thm:dsrg-plane (Mặt phẳng trên một vành chia) {lean="none: this library has not stated it yet"}
Cho $D$ là một vành chia.

1. $\mathbf{P}^2(D)$ là một mặt phẳng xạ ảnh.
2. Các đường thẳng của nó là các tập $\{ [v] : rv = 0 \}$ với các hàng $r \ne 0$. Hai hàng $r$ và $r'$ cho cùng một đường thẳng khi và chỉ khi $r' = \mu r$ với một $\mu \ne 0$ nào đó.
3. Mặt phẳng đối ngẫu của $\mathbf{P}^2(D)$ đẳng cấu với $\mathbf{P}^2(D^{\mathrm{op}})$.
:::

::: proof
*Phần 1.* Hai điểm $[u] \ne [v]$ sinh ra một không gian con có số chiều $2$, và đây là không gian con duy nhất chứa cả hai điểm. Đây là P1. Cho $U \ne W$ là hai đường thẳng. Khi đó $U + W$ lớn hơn $U$, nên nó là $D^3$. Theo @eq:dsrg-dimension, số chiều của $U \cap W$ là $2 + 2 - 3 = 1$. Đây là P2. Các vectơ đơn vị $e_1, e_2, e_3$ và tổng của chúng là bốn vectơ, trong đó ba vectơ bất kỳ là một cơ sở. Đây là P3.

*Phần 2.* Cho $r \ne 0$. Ánh xạ $v \mapsto rv$ là toàn ánh lên $D$, nên hạt nhân của nó có số chiều $2$, và hạt nhân này là một đường thẳng. Bây giờ cho $U$ là một đường thẳng. Lấy một cơ sở $u_1, u_2$ của $U$ và thêm một vectơ $u_3$ để được một cơ sở của $D^3$. Ánh xạ tuyến tính tới $D$ biến $u_1, u_2, u_3$ thành $0, 0, 1$ là $v \mapsto rv$ với một hàng $r$, và các phần tử của hàng này là ảnh của $e_1, e_2, e_3$. Hạt nhân của ánh xạ này là $U$. Cho $r'$ là một hàng khác có hạt nhân $U$, và cho $\mu = r' u_3$. Khi đó $\mu \ne 0$, và $r'$ và $\mu r$ trùng nhau tại $u_1$, $u_2$ và $u_3$. Vậy $r' = \mu r$. Điều ngược lại đúng vì $(\mu r) v = \mu (r v)$.

*Phần 3.* Các hàng tạo thành một không gian trái có số chiều $3$ trên $D$. Vậy chúng là một không gian phải trên $D^{\mathrm{op}}$, và các không gian con có số chiều $1$ của không gian này là các điểm của $\mathbf{P}^2(D^{\mathrm{op}})$. Theo phần 2, ánh xạ biến không gian con $D r$ của không gian hàng thành đường thẳng $rv = 0$ là một song ánh từ các điểm này tới các đường thẳng của $\mathbf{P}^2(D)$. Với một điểm $[v]$, các hàng $r$ có $rv = 0$ tạo thành một không gian con trái có số chiều $2$. Đây là phần 2 với trái và phải đổi chỗ cho nhau, và nó cũng cho thấy rằng mỗi không gian con có số chiều $2$ của không gian hàng thuộc về đúng một điểm $[v]$. Vậy các đường thẳng qua $[v]$ tương ứng với các điểm của một đường thẳng của $\mathbf{P}^2(D^{\mathrm{op}})$, và mỗi đường thẳng của mặt phẳng này xuất hiện một lần.
:::

::: example ex:dsrg-quaternion-line (Một đường thẳng trên các quaternion)
Lấy $u = (1, i, 0)$ và $v = (j, 0, 1)$ trên $\mathbb{H}$. Ta tìm đường thẳng $ax + by + cz = 0$ qua $[u]$ và $[v]$. Hai điều kiện là $a + bi = 0$ và $aj + c = 0$. Với $b = 1$, ta được $a = -i$ và $c = -aj = ij = k$. Vậy đường thẳng là
$$ -i x + y + k z = 0 . $$ {#eq:dsrg-quaternion-line}
Điểm $[1 : i : 0]$ có trùng với $[i : -1 : 0]$ không? Có, vì $(1, i, 0) i = (i, -1, 0)$. Và nó có trùng với $[k : j : 0]$ không? Ta có $(1, i, 0) k = (k, ik, 0) = (k, -j, 0)$. Vậy $[k : -j : 0]$ là cùng điểm đó, còn $[k : j : 0]$ là một điểm khác. Nếu bạn nhân nhầm phía, thì bạn được $k \cdot i = j$ và một câu trả lời sai.
:::

## Hình Desargues

Ta nhắc lại mệnh đề, với các tên gọi mà ta dùng trong cả chương. Một tam giác là ba điểm không cùng nằm trên một đường thẳng.

Cho $PQR$ và $P'Q'R'$ là hai tam giác, và cho $C$ là một điểm không phải là đỉnh nào trong sáu đỉnh. Hai tam giác phối cảnh từ $C$ nếu $P \ne P'$, $Q \ne Q'$, $R \ne R'$, và nếu $PP'$, $QQ'$, $RR'$ là ba đường thẳng khác nhau qua $C$. Khi đó các cạnh $PQ$ và $P'Q'$ khác nhau, vì nếu không thì $PP' = QQ'$. Điều này cũng đúng với các cạnh khác. Vậy có ba điểm
$$ X = PQ \cap P'Q', \qquad Y = PR \cap P'R', \qquad Z = QR \cap Q'R' . $$ {#eq:dsrg-meets}
Ta nói rằng hình khép kín nếu $X$, $Y$ và $Z$ cùng nằm trên một đường thẳng. Một mặt phẳng là một [[desarguesian-plane|mặt phẳng Desargues]] nếu hình khép kín với mỗi cặp tam giác phối cảnh từ một điểm (@def:rpp-desarguesian).

::: lemma lem:dsrg-position (Các vị trí trong hình) {lean="none: this library has not stated it yet"}
Trong một mặt phẳng bất kỳ, cho các tam giác $PQR$ và $P'Q'R'$ phối cảnh từ $C$. Khi đó $X$, $Y$, $Z$ đôi một khác nhau. Nếu hai trong ba điểm này cùng nằm trên một đường thẳng $l$, thì không đỉnh nào trong sáu đỉnh nằm trên $l$.
:::

::: proof
Điểm $P$ không nằm trên $P'Q'$. Nếu không, $P'Q'$ chứa $P$ và $P'$, nên nó là đường thẳng $CP$, và $Q'$ nằm trên đường thẳng này. Khi đó $CQ' = CP$, nhưng hai đường thẳng này khác nhau. Cùng lập luận đó cho thấy không đỉnh nào nằm trên một cạnh của tam giác kia chứa đỉnh tương ứng với đỉnh đó. Vậy $X$ không phải là điểm nào trong $P, Q, P', Q'$, và điều này cũng đúng với $Y$ và $Z$ cùng các cạnh của chúng.

Nếu $X = Y$, thì điểm này nằm trên $PQ$ và trên $PR$, nên nó là $P$. Điều này đã bị loại trừ. Vậy $X \ne Y$, và tương tự, $Z$ khác cả hai điểm đó. Cho $X$ và $Y$ nằm trên $l$, khi đó $l = XY$. Nếu $P$ nằm trên $l$, thì $l$ chứa $P$ và $X$, nên $l = PQ$. Tương tự, $l = PR$, và đây là một mâu thuẫn. Nếu $Q$ nằm trên $l$, thì $l$ chứa $Q$ và $X$, nên $l = PQ$. Khi đó $Y$ nằm trên $PQ$ và trên $PR$, nên $Y = P$, điều đã bị loại trừ. Cùng lập luận đó đúng với $R$, và với tam giác kia, đúng với $P'$, $Q'$, $R'$.
:::

::: theorem thm:dsrg-desargues (Desargues trên một vành chia) {lean="none: this library has not stated it yet"}
Cho $D$ là một vành chia. Khi đó $\mathbf{P}^2(D)$ là một mặt phẳng Desargues.
:::

::: proof
Cho $C = [c]$, $P = [p]$ và $P' = [p']$. Điểm $P'$ nằm trên đường thẳng $CP$, và nó không phải là $C$ và không phải là $P$. Vậy $p' = p \lambda + c \mu$ với $\lambda, \mu \ne 0$. Ta thay $p$ bằng $p \lambda \mu^{-1}$ và thay $p'$ bằng $p' \mu^{-1}$. Các điểm không thay đổi, và bây giờ $p' = p + c$. Tương tự, ta chọn các vectơ với $q' = q + c$ và $r' = r + c$.

Khi đó $p - q = p' - q'$. Vectơ này khác $0$. Nó nằm trong không gian con sinh bởi $p$ và $q$, và trong không gian con sinh bởi $p'$ và $q'$. Vậy $X = [p - q]$, và tương tự, $Y = [p - r]$ và $Z = [q - r]$. Tổng của $p - q$ và $q - r$ là $p - r$. Vậy $X$, $Y$ và $Z$ nằm trong không gian con sinh bởi $p - q$ và $q - r$. Không gian con này có số chiều $2$, vì $p$, $q$, $r$ độc lập tuyến tính.
:::

Chứng minh này là chứng minh trên một trường, chỉ cần để ý phía của các vô hướng. Chứng minh cộng các vectơ và nhân riêng mỗi vectơ với một vô hướng, và không bao giờ đổi chỗ hai vô hướng.

::: check chk:dsrg-plane
1. Tìm điểm chung của đường thẳng $-ix + y + kz = 0$ của $\mathbf{P}^2(\mathbb{H})$ và đường thẳng $z = 0$.
2. Trong $\mathbf{P}^2(\mathbb{H})$, các phương trình $ix + jy = 0$ và $x + ky = 0$ có mô tả cùng một đường thẳng không? Còn $ix + jy = 0$ và $x - ky = 0$ thì sao?
3. Trong chứng minh của @thm:dsrg-desargues, ở đâu ta dùng điều kiện đường thẳng $CP$ không phải là đường thẳng $CQ$?
:::
