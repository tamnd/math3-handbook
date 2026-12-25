---
title: "Một đường cong và các hàm trên nó"
source: content/G7-algebraic-varieties/01-affine-varieties/01-avar-opening.md
source_hash: "f7f8ec59"
translator: agent
reviewed_by: ""
---

Trong cuốn sách này $k$ là một trường đóng đại số, có đặc số bất kỳ, trừ khi văn bản nói khác. Trong mục này
$$ C = V(y^2 - x^3 - x^2) \subseteq k^2 $$
là đường cong của @fig:avar-opening. Nó được gọi là đường bậc ba có điểm nút, và nó trở lại trong hầu hết các chương.

## Các điểm của đường cong

Một đường thẳng $y = tx$ qua gốc tọa độ cắt $C$ tại nơi $t^2x^2 = x^3 + x^2$, tức là nơi $x = 0$ hoặc $x = t^2 - 1$. Vậy mỗi hệ số góc $t$ cho một điểm
$$ \varphi(t) = (t^2 - 1, \; t(t^2 - 1)) = (t^2 - 1, \; t^3 - t) . $$ {#eq:avar-node-map}
Với $t = 2$ đó là $(3, 6)$, và $36 = 27 + 9$.

::: proposition prop:avar-node-points (Các điểm của đường bậc ba có điểm nút)
Ánh xạ $\varphi$ đưa $k$ lên $C$. Một điểm $(a, b) \in C$ với $a \neq 0$ đến từ đúng một giá trị $t = b/a$. Điểm duy nhất với $a = 0$ là gốc tọa độ, và nó đến từ $t = 1$ và $t = -1$.
:::

::: proof
Điểm $\varphi(t)$ nằm trên $C$, vì $(t^3 - t)^2 = t^2(t^2 - 1)^2$ và $x^3 + x^2 = x^2(x + 1) = (t^2 - 1)^2t^2$ tại $x = t^2 - 1$. Cho $(a, b) \in C$ với $a \neq 0$, và đặt $t = b/a$. Chia $b^2 = a^3 + a^2$ cho $a^2$, ta được $t^2 = a + 1$. Vậy $a = t^2 - 1$ và $b = ta = t^3 - t$, nghĩa là $\varphi(t) = (a, b)$. Ngược lại, $\varphi(s) = (a, b)$ với $a \neq 0$ cho $s = b/a$. Nếu $a = 0$ thì $b^2 = 0$, nên $b = 0$, và $\varphi(t) = (0, 0)$ khi và chỉ khi $t^2 = 1$.
:::

::: lean prop:avar-node-points
:::

Nếu đặc số của $k$ khác $2$ thì $1 \neq -1$, và đường cong đi qua gốc tọa độ hai lần. Với đặc số $2$ ta có $1 = -1$, và $\varphi$ là một song ánh. Khi đó phương trình là $(y + x)^2 = x^3$, nên các tọa độ $x$ và $y + x$ biến $C$ thành đường bậc ba có điểm lùi của @sec:avar-maps. Một phát biểu về “điểm nút” cần đặc số khác $2$.

Trên $\mathbb{C}$ giá trị $t = i$ cho điểm $(-2, -2i)$, mà hình vẽ thực không cho thấy.

## Các hàm trên đường cong

Một đa thức $f \in k[x, y]$ cho một hàm $C \to k$. Những đa thức nào cho hàm $0$? Các bội của $F = y^2 - x^3 - x^2$ thì có. Ta chứng tỏ rằng không còn đa thức nào khác, và ta tìm vành của mọi hàm này.

::: proposition prop:avar-node-ring (Các hàm trên đường bậc ba có điểm nút) {lean="none: the ideal of the nodal cubic and the image ring k[t^2 - 1, t^3 - t] need a computation with polynomial ideals and subrings that Mathlib does not give as a short proof"}
1. Iđêan của mọi đa thức triệt tiêu trên $C$ là $(F)$.
2. Ánh xạ $f \mapsto f(t^2 - 1, t^3 - t)$ cảm sinh một đẳng cấu từ $k[x, y]/(F)$ đến vành con $R = k[t^2 - 1, \, t^3 - t]$ của $k[t]$.
3. $R$ gồm các đa thức $u(t^2) + t\,w(t^2)$ với $u, w \in k[z]$ và $w(1) = 0$.
:::

::: proof
Cho $\alpha : k[x, y] \to k[t]$ là phép thế $f \mapsto f(t^2 - 1, t^3 - t)$. Xem như đa thức theo $y$, $F$ là đa thức monic bậc $2$. Phép chia có dư cho $f = qF + r_0(x) + r_1(x)y$, nên
$$ \alpha(f) = r_0(t^2 - 1) + t\,(t^2 - 1)\,r_1(t^2 - 1) . $$ {#eq:avar-node-image}
Số hạng thứ nhất chỉ có các lũy thừa chẵn của $t$, và số hạng thứ hai chỉ có các lũy thừa lẻ. Vậy $\alpha(f) = 0$ chỉ xảy ra khi $r_0 = r_1 = 0$, tức là khi $f \in (F)$. Do đó hạt nhân của $\alpha$ là $(F)$, và điều này chứng minh phần 2. Trong @eq:avar-node-image, $r_0(z - 1)$ là một đa thức $u(z)$ bất kỳ, và $(z - 1)r_1(z - 1)$ là một đa thức $w(z)$ bất kỳ với $w(1) = 0$. Đó là phần 3.

Theo @prop:avar-node-points, $f$ triệt tiêu trên $C$ khi và chỉ khi đa thức $\alpha(f)$ theo $t$ có giá trị $0$ tại mọi phần tử của $k$. Một trường đóng đại số là vô hạn, nên điều này có nghĩa là $\alpha(f) = 0$ (A4, @thm:pring-roots). Điều này chứng minh phần 1.
:::

Hàm $t$ không có mặt trong $R$, vì ở đây $w = 1$ và $w(1) \neq 0$.

$R$ biết gì về chỗ tự cắt? Với $g = u(t^2) + t\,w(t^2)$ ta có $g(1) - g(-1) = 2w(1)$. Vậy với đặc số khác $2$
$$ R = \{ g \in k[t] : g(1) = g(-1) \} . $$ {#eq:avar-node-condition}
Một đa thức theo $t$ là một hàm trên đường cong khi và chỉ khi nó không phân biệt được hai giá trị của $t$ tại điểm nút. Với đặc số $2$ điều kiện này là trống.

::: example ex:avar-node-maximal (Các điểm xem như iđêan tối đại)
Cho $p = (a, b)$ là một điểm của $C$. Các hàm $g \in R$ có giá trị $0$ tại $p$ tạo thành một iđêan $\mathfrak{m}_p$, là hạt nhân của một đồng cấu toàn ánh $R \to k$. Vậy $\mathfrak{m}_p$ là một iđêan tối đại. Trong vành lớn hơn $k[t]$ các iđêan tối đại $(t - 1)$ và $(t + 1)$ khác nhau khi đặc số khác $2$. Nhưng $(t - 1) \cap R = (t + 1) \cap R = \mathfrak{m}_{(0, 0)}$ theo @eq:avar-node-condition. Vậy hai iđêan tối đại của $k[t]$ nằm trên một iđêan tối đại của $R$, và điều này ghi lại rằng hai điểm của đường thẳng được dán vào nhau. Vành $k[t]$ nguyên trên $R$, vì $t$ là một nghiệm của $z^2 - t^2$ với $t^2 \in R$, nên đây là một trường hợp của tính nằm trên (A7, @thm:intx-lying-over).
:::

@sec:avar-dictionary chứng minh rằng mọi iđêan tối đại của một vành như vậy là $\mathfrak{m}_p$ với đúng một điểm $p$.

::: check chk:avar-opening
1. Cho $k = \mathbb{C}$. Tìm các giá trị của $t$ ứng với các điểm $(8, -24)$ và $(-1, 0)$ của $C$.
2. Những đa thức nào trong $t^3$, $t^3 - t$, $t^4 + 5$ và $t^5 - t^3$ nằm trong $R$?
3. Những đường thẳng nào qua gốc tọa độ cắt $C$ chỉ tại gốc tọa độ?
:::
