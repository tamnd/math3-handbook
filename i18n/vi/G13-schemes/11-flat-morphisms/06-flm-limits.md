---
title: "Giới hạn phẳng"
source: content/G13-schemes/11-flat-morphisms/06-flm-limits.md
source_hash: "d7a2fe95"
translator: agent
reviewed_by: ""
---

## Bài toán

Cho $k$ là một trường, và với $a \in k$, $a \neq 0$, cho $C_a$ là đường cong trong không gian với các điểm
$$ x = s^2 - 1, \qquad y = s^3 - s, \qquad z = as . $$ {#eq:flm-cubic}
Ta có $z/a = s$, nên $C_a$ là một đường thẳng được uốn vào không gian, và nó được cho bởi $x = (z/a)^2 - 1$ và $y = x \cdot z/a$. Với $a$ nhỏ, nó bị ép vào mặt phẳng $z = 0$ (@fig:flm-cubic). Giới hạn của nó khi $a \to 0$ là gì?

Đặt $a = 0$ trong các phương trình thì chưa đủ. Viết không có mẫu số, chúng là $z^2 = a^2(x + 1)$ và $xz = ay$. Với $a = 0$ ta được $z^2 = xz = 0$, và đó là cả một mặt phẳng. Các điểm cũng không cho câu trả lời đầy đủ. Các điểm với $a = 0$ trong @eq:flm-cubic tạo thành đường bậc ba có điểm nút $y^2 = x^2(x + 1)$ trong mặt phẳng, nhưng ta sẽ thấy rằng giới hạn chứa nhiều hơn thế.

Tính phẳng cho ta biết phải làm gì. Theo @prop:flm-curve, ta phải chia các phương trình cho $a$ mỗi khi có thể.

## Sự tồn tại và tính duy nhất

::: theorem thm:flm-limit (Giới hạn phẳng tồn tại và duy nhất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $C$ là một lược đồ Noether nguyên, chính quy với số chiều $1$, $o \in C$ là một điểm đóng và $C^\ast = C \setminus \{o\}$. Cho $X$ là một lược đồ trên $C$ và $Z^\ast$ là một lược đồ con đóng của $X^\ast = X \times_C C^\ast$ phẳng trên $C^\ast$. Khi đó có đúng một lược đồ con đóng $Z$ của $X$ phẳng trên $C$ và có $Z \cap X^\ast = Z^\ast$.
:::

::: proof
*Phát biểu địa phương.* Iđêan tối đại của $\mathcal{O}_{C,o}$ được sinh bởi một phần tử. Vậy $o$ có một lân cận mở afin $V = \operatorname{Spec} A$ với một phần tử $\pi \in A$ sinh ra iđêan nguyên tố của $o$. Cho $U = \operatorname{Spec} R$ là một tập mở afin của $X$ được ánh xạ vào $V$. Khi đó $U \cap X^\ast = \operatorname{Spec} R_\pi$, và ở đó $Z^\ast$ được cho bởi một iđêan $J^\ast$ của $R_\pi$. Một lược đồ con đóng $Z$ của $U$ mở rộng $Z^\ast \cap U$ khi và chỉ khi iđêan $J$ của nó thỏa mãn $J_\pi = J^\ast$. Đặt
$$ J^{\mathrm{c}} = \{ g \in R : g/1 \in J^\ast \} . $$ {#eq:flm-closure-ideal}
Khi đó $(J^{\mathrm{c}})_\pi = J^\ast$, và $R/J^{\mathrm{c}}$ là một vành con của $R_\pi/J^\ast$. Ta chứng minh rằng một $J$ với $J_\pi = J^\ast$ cho một $Z$ phẳng khi và chỉ khi $J = J^{\mathrm{c}}$.

Vành $A$ là một miền Dedekind, nên phẳng có nghĩa là không xoắn (@prop:flt-dedekind). Vành $R_\pi/J^\ast$ phẳng trên $A_\pi$, nên nó không xoắn trên $A_\pi$ và trên $A$. Vậy vành con $R/J^{\mathrm{c}}$ của nó không xoắn trên $A$. Ngược lại, cho $R/J$ phẳng trên $A$. Khi đó $\pi$ không phải là ước của không trên $R/J$, nên $R/J \to (R/J)_\pi = R_\pi/J^\ast$ là đơn ánh. Điều này có nghĩa là $J = J^{\mathrm{c}}$.

*Dán.* Phủ $X$ bằng $X^\ast$ và các tập $U$ như trên. Trên $X^\ast$ lấy $Z^\ast$, và trên $U$ lấy iđêan $J^{\mathrm{c}}$. Hai lược đồ con như vậy trùng nhau trên mỗi tập mở afin trong phần giao. Lý do là ở đó cả hai đều phẳng trên $C$ và mở rộng $Z^\ast$, và phát biểu địa phương cho tính duy nhất. Vậy chúng dán lại thành một lược đồ con đóng $Z$ của $X$. Tính duy nhất của $Z$ cũng suy ra từ phát biểu địa phương.
:::

Theo @eq:flm-closure-ideal, một hàm nằm trong iđêan của $Z$ khi nó bằng $0$ trên $Z^\ast$. Cấu xạ $Z^\ast \to X$ là tựa compact, vì $C^\ast \to C$ là như vậy. Vậy $Z$ là ảnh theo nghĩa lược đồ của nó (@prop:fpr-image), và tập các điểm của $Z$ là bao đóng của $Z^\ast$ trong $X$.

::: definition def:flm-limit (Giới hạn phẳng) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Trong tình huống của định lý, thớ $Z_o \subseteq X_o$ của $Z$ trên $o$ là **giới hạn phẳng** của $Z^\ast$ tại $o$.
:::

Iđêan của giới hạn phẳng là ảnh của $J^{\mathrm{c}}$ trong $R/\pi R$. Với không gian xạ ảnh, ta có thể làm việc với các iđêan thuần nhất.

::: corollary cor:flm-limit-ideal (Iđêan của một giới hạn trong không gian xạ ảnh) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $C = \operatorname{Spec} A$, cho $o$ được cho bởi iđêan $(\pi)$, và cho $Z^\ast \subseteq \mathbb{P}^n_{A_\pi}$ phẳng trên $A_\pi$ và được xác định bởi một iđêan thuần nhất $I$ của $A[x_0, \dots, x_n]$. Đặt
$$ J = (I : \pi^\infty) = \{ F \in A[x_0, \dots, x_n] : \pi^NF \in I \text{ với một số mũ } N \ge 0 \} . $$ {#eq:flm-saturation}
Khi đó $J$ xác định lược đồ con đóng $Z$ của $\mathbb{P}^n_A$ trong định lý. Giới hạn phẳng được xác định bởi ảnh $J_o$ của $J$ trong $\kappa(o)[x_0, \dots, x_n]$.
:::

::: proof
Trên $D_+(x_i)$, cho $R = A[x_0/x_i, \dots, x_n/x_i]$. Cho $g = F/x_i^m \in R$ với một dạng $F$ bậc $m$. Khi đó $g/1 \in J^\ast$ có nghĩa là $\pi^Nx_i^lF \in I$ với $N$ và $l$ nào đó. Đây là điều kiện $x_i^lF \in J$ với một $l$ nào đó, tức là $g$ nằm trong iđêan mà $J$ xác định trên $D_+(x_i)$. Vậy iđêan này là $J^{\mathrm{c}}$. Khẳng định cuối cùng suy ra khi chia cho $\pi$.
:::

## Đường bậc ba xoắn bị ép vào mặt phẳng

::: example ex:flm-cubic (Một đường bậc ba xoắn trở thành một đường bậc ba phẳng với một điểm thêm)
Ta tính giới hạn phẳng của các đường cong $C_a$ trong $\mathbb{P}^3$ trên một trường $k$ bất kỳ. Với $C = \mathbb{A}^1_k$ và tọa độ $a$, bao đóng của $C_a$ là ảnh của
$$ (u : s) \mapsto (w : x : y : z) = (u^3 : us^2 - u^3 : s^3 - su^2 : asu^2) . $$
Bốn dạng triệt tiêu trên đó, kể cả khi $a$ là một biến:
$$ z^2 - a^2w(x + w), \quad xz - ayw, \quad yz - ax(x + w), \quad y^2w - x^2(x + w) . $$ {#eq:flm-cubic-forms}
Cho $J \subseteq k[a][w, x, y, z]$ là iđêan mà chúng sinh ra, và $T$ là thương.

*Vành $T$ tự do trên $k[a]$.* Ta dùng bốn dạng này như các quy tắc: thay $z^2$, $xz$, $yz$ và $y^2w$ bằng các hạng tử khác. Cho $w, x, y, z$ các trọng số $0, 2, 4, 3$. Mỗi quy tắc thay một đơn thức bằng các đơn thức có trọng số nhỏ hơn, nên quá trình này dừng lại. Do đó $T$ được sinh trên $k[a]$ bởi các đơn thức không chia hết cho đơn thức nào trong $z^2, xz, yz, y^2w$. Với bậc $m \ge 1$, đó là
$$ w^{m - j}x^j \ (0 \le j \le m), \quad w^{m - 1 - j}x^jy \ (0 \le j < m), \quad x^{m - i}y^i \ (2 \le i \le m), \quad w^{m - 1}z . $$ {#eq:flm-cubic-monomials}
Thế phép tham số hóa với $u = 1$. Ta được các đa thức theo $s$ có các bậc lần lượt là $2j$, rồi $2j + 3$, rồi $2m + i$, và $1$. Vậy mỗi bậc từ $0$ đến $3m$ xuất hiện đúng một lần, và các hệ số cao nhất là $1$ hoặc $a$. Do đó các đơn thức độc lập tuyến tính trên $k[a]$ sau phép thế, và cũng độc lập trong $T$. Chúng là một cơ sở của $T_m$, và có $3m + 1$ đơn thức như vậy.

Vậy $T$ không xoắn, và $J = (J : a^\infty)$. Ở nơi $a$ khả nghịch, các hệ số cao nhất là các phần tử khả nghịch. Ở đó $T_m$ được ánh xạ lên toàn bộ các dạng bậc $3m$ theo $u$ và $s$, và $J$ xác định một đường bậc ba xoắn (@ex:lbd-twisted-cubic). Theo @cor:flm-limit-ideal, giới hạn phẳng được xác định bởi các dạng với $a = 0$:
$$ J_0 = (z^2,\ xz,\ yz,\ y^2w - x^2(x + w)) . $$ {#eq:flm-cubic-limit}

*Hình dạng của giới hạn.* Trong bản đồ $w = 1$, đây là iđêan $(z^2, xz, yz, y^2 - x^2(x + 1))$. Hàm $z$ khác $0$ trên giới hạn, và nó bị triệt tiêu khi nhân với $x$, với $y$ hay với $z$. Nếu ta lấy thương theo $z$ thì còn lại đường bậc ba có điểm nút trong mặt phẳng $z = 0$. Vậy giới hạn là đường bậc ba này cùng với một điểm nhúng tại điểm nút $(0, 0, 0)$. Với $w = 0$, các dạng cho $x = 0$ và $z = 0$. Đây là điểm $(0 : 0 : 1 : 0)$. Ở gần điểm đó $y$ là một phần tử khả nghịch, nên $yz = 0$ cho $z = 0$, và không có điểm nhúng nào ở vô cực.
:::

::: figure fig:flm-cubic {fig=g13-flm-cubic width=0.98}
Các đường cong $C_a$ với $a = 1$, $a = 1/2$ và $a = 1/5$, và giới hạn phẳng của chúng. Giới hạn là đường bậc ba có điểm nút trong mặt phẳng $z = 0$ với một điểm nhúng tại điểm nút. Hai điểm được đánh dấu ứng với $s = 1$ và $s = -1$. Mũi tên tại điểm nút là phương của $z$.
:::

Vì sao điểm nút giữ lại một thứ gì đó? Đường cong $C_a$ đi qua $(0, 0, a)$ khi $s = 1$ và qua $(0, 0, -a)$ khi $s = -1$. Nó không tự cắt. Trong giới hạn, hai điểm này nhập lại dọc theo phương của $z$, và hàm $z$ vẫn thấy phương này: $z \neq 0$ nhưng $z^2 = 0$. Trong đặc số $2$, ta có $1 = -1$, và đường cong $y^2 = x^2(x + 1)$ là $(x + y)^2 = x^3$. Khi đó điểm kỳ dị là một điểm lùi chứ không phải một điểm nút. Phép tính giới hạn vẫn như cũ.

::: check chk:flm-limits
1. Cho $Z^\ast \subset \mathbb{A}^1 \times (\mathbb{A}^1 \setminus 0)$ được cho bởi $tx = 1$. Giới hạn phẳng của nó tại $t = 0$ trong $\mathbb{A}^1$ là gì, và trong $\mathbb{P}^1$ là gì?
2. Tìm giới hạn phẳng trong mặt phẳng của các đường thẳng $y = x/t$ khi $t \to 0$.
3. Chứng minh rằng giới hạn phẳng của họ $Z^\ast = Y \times C^\ast$, với một lược đồ con đóng cố định $Y$ của $\mathbb{P}^n_k$, là $Y$ (sai khác phép đổi cơ sở sang $\kappa(o)$).
4. Tìm một phần tử khác không của $(I : a^\infty)$ không nằm trong $I = (z^2 - a^2w(x + w),\ xz - ayw)$.
:::
