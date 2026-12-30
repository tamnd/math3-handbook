---
title: "Vành chia của đại số Weyl"
source: content/A18-noncommutative-rings/02-rings-of-fractions/06-oreq-weyl-division-ring.md
source_hash: "83b0f056"
translator: agent
reviewed_by: ""
---

Đại số Weyl $A_n(k)$ là một miền (@thm:weya-simple) và là một vành Noether (@thm:weya-noetherian). Theo @prop:oreq-noetherian-domain, nó là một miền Ore trái và phải, và theo @thm:oreq-ore, nó có một vành chia các thương trái. Ta gọi vành chia này là $D_n(k)$. Mục này tính toán trong $D_1(k)$, tìm tâm của nó, và chỉ ra rằng thương trái và thương phải cho cùng một vành.

## Tìm bội chung bằng cách đếm

Điều kiện Ore trong $A_1(k)$ cũng suy ra được từ một phép đếm số chiều, không cần điều kiện dây chuyền. Cho $B_m$ là bao tuyến tính của các đơn thức $x^i \partial^j$ với $i + j \leq m$ (@def:weya-two-filtrations). Các đơn thức này lập thành một cơ sở (@prop:weya-basis), nên $\dim B_m = (m + 1)(m + 2)/2$. Ngoài ra $B_i B_j \subseteq B_{i+j}$.

::: example ex:oreq-count (Điều kiện Ore cho $x$ và $\partial$)
Ánh xạ tuyến tính $(p, q) \mapsto p x - q \partial$ biến $B_m \times B_m$ vào $B_{m+1}$. Hạt nhân của nó là không gian các cặp có $p x = q \partial$. Không gian nguồn có số chiều $(m + 1)(m + 2)$ và không gian đích có số chiều $(m + 2)(m + 3)/2$. Với $m = 2$, hai số này là $12$ và $10$, nên hạt nhân có số chiều ít nhất là $2$. Chương trình của chúng ta (`examples/A18/ore`) giải hệ này chính xác trên $\mathbb{Q}$. Với $m = 0, 1, \dots, 5$, hạt nhân có số chiều lần lượt là $0, 0, 2, 5, 9, 14$. Với $m \geq 2$, các số này bằng $2 \dim B_m - \dim B_{m+1}$, nên ánh xạ là toàn ánh lên $B_{m+1}$. Với $m = 2$, hạt nhân có cơ sở
$$ (x \partial - 1, \ x^2) , \qquad (\partial^2, \ x \partial + 2) , $$
ứng với hai đẳng thức $(x \partial - 1) x = x^2 \partial$ và $\partial^2 x = (x \partial + 2) \partial$ của @sec:oreq-opening.
:::

Phép đếm này dùng được cho mọi $a, b \in B_d$ khác không. Ánh xạ $(p, q) \mapsto p a - q b$ biến $B_m \times B_m$ vào $B_{m+d}$, và
$$ (m + 1)(m + 2) > \frac{(m + d + 1)(m + d + 2)}{2} $$
với mọi $m$ đủ lớn, vì vế trái tăng như $m^2$ còn vế phải tăng như $m^2/2$. Một cặp $(p, q)$ khác không trong hạt nhân có $p \neq 0$ và $q \neq 0$, vì $A_1(k)$ là một miền, nên $p a = q b \neq 0$. Với $d = 3$, giá trị $m$ đầu tiên mà phép đếm bảo đảm là $m = 6$, với $56$ ẩn và $55$ phương trình. Ta đã thử $100$ cặp ngẫu nhiên có bậc không quá $3$ (@exr:oreq-compute). Giá trị $m$ nhỏ nhất có hạt nhân khác không là $3$ với $4$ cặp, $4$ với $5$ cặp, $5$ với $12$ cặp và $6$ với $79$ cặp.

## Tính toán với thương

Trong $D_1(k)$, tổng của @eq:oreq-first-sum bây giờ đã có căn cứ:
$$ x^{-1} \partial + \partial^{-1} x = (x^2 \partial)^{-1} (x \partial^2 - \partial + x^3) . $$
Với một tích, ta chuyển $x^{-1}$ sang bên trái $\partial$. Cặp Ore $(x^2, \ x \partial - 1)$ ứng với $(\partial, x)$, lấy từ $x^2 \partial = (x \partial - 1) x$, cho ta, theo @eq:oreq-move,
$$ \partial x^{-1} = (x^2)^{-1} (x \partial - 1) = x^{-1} \partial - x^{-2} . $$ {#eq:oreq-dx-inverse}
Đây là quy tắc lấy đạo hàm của $1/x$: trong $D_1(k)$, $[\partial, x^{-1}] = - x^{-2}$.

## Tâm và hai phía

::: proposition prop:oreq-weyl-centre (Tâm của vành chia) {lean="none: Mathlib has no Weyl algebra"}
Nếu $k$ có đặc số $0$, thì tâm của $D_n(k)$ là $k$.
:::

::: proof
Viết $A = A_n(k)$ và $D = D_n(k)$. Một phần tử $c \in k$ giao hoán với mọi $s \in A$, nên cũng giao hoán với $s^{-1}$, vì $c s^{-1} = s^{-1} (s c) s^{-1} = s^{-1} c$. Vậy $c$ giao hoán với mọi $s^{-1} r$, và $k$ nằm trong tâm của $D$.

Ngược lại, cho $z$ thuộc tâm của $D$, và cho $J = \{ a \in A : a z \in A \}$. $J$ đóng với phép cộng và với phép nhân bên trái bởi $A$. Nó cũng đóng với phép nhân bên phải, vì $(a r) z = (a z) r$. Vậy $J$ là một iđêan hai phía của $A$. Viết $z = s^{-1} r$ với $s \neq 0$. Khi đó $s z = r \in A$, nên $s \in J$ và $J \neq 0$. Vì $k$ có đặc số $0$, vành $A$ là đơn (@thm:weya-simple), nên $J = A$ và $1 \in J$. Do đó $z \in A$. Vì $z$ giao hoán với mọi phần tử của $A$, nó thuộc $Z(A_n(k)) = k$ (@prop:weya-centre).
:::

::: pitfall pit:oreq-characteristic-p
Trong đặc số $p > 0$, tâm của $D_1(k)$ lớn hơn. Từ $\partial x^p = x^p \partial + p x^{p-1} = x^p \partial$, phần tử $x^p$ giao hoán với $x$ và $\partial$, nên nó thuộc $Z(A_1(k))$ (@prop:weya-centre). Đoạn đầu của chứng minh trên, với $x^p$ thay cho $c$, chỉ ra rằng $x^p$ thuộc tâm của $D_1(k)$, và $x^p \notin k$.
:::

Một vành chia các thương phải của một miền $R$ được định nghĩa theo cùng cách, với mọi phần tử có dạng $\varphi(r) \varphi(s)^{-1}$. Theo @thm:oreq-ore áp dụng cho $R^{\mathrm{op}}$, nó tồn tại khi và chỉ khi $R$ là Ore phải.

::: proposition prop:oreq-left-right (Thương trái và thương phải cho cùng một vành) {lean="none: Mathlib has OreLocalization on one side only and no comparison of the two sides"}
Cho $R$ là một miền Ore trái và phải, với vành chia các thương trái $D$. Khi đó mọi phần tử của $D$ là một thương phải $r_1 s_1^{-1}$ với $r_1, s_1 \in R$ và $s_1 \neq 0$. Vậy $D$ cũng là một vành chia các thương phải. Mọi vành chia các thương phải của $R$ đẳng cấu với $D$ qua đúng một đẳng cấu là ánh xạ đồng nhất trên $R$.
:::

::: proof
Cho $s^{-1} r \in D$ với $s \neq 0$. Nếu $r = 0$, thì $s^{-1} r = 0 \cdot 1^{-1}$. Nếu $r \neq 0$, điều kiện Ore phải cho $s r_1 = r s_1 \neq 0$ với $r_1, s_1 \in R$. Khi đó $s_1 \neq 0$ và $s^{-1} r s_1 = s^{-1} s r_1 = r_1$, nên $s^{-1} r = r_1 s_1^{-1}$. Bây giờ cho $D'$ là một vành chia các thương phải của $R$. Các vành đối $D^{\mathrm{op}}$ và $D'^{\mathrm{op}}$ là các vành chia các thương trái của $R^{\mathrm{op}}$, vì $r_1 s_1^{-1}$ trong $D$ là $s_1^{-1} * r_1$ trong $D^{\mathrm{op}}$. Tính duy nhất trong @thm:oreq-ore áp dụng cho $R^{\mathrm{op}}$ cho đúng một đẳng cấu $D^{\mathrm{op}} \to D'^{\mathrm{op}}$ trên $R^{\mathrm{op}}$, và cùng ánh xạ đó là một đẳng cấu $D \to D'$ trên $R$.
:::

Vậy $D_n(k)$ vừa là vành chia các thương trái, vừa là vành chia các thương phải của $A_n(k)$. Chẳng hạn, @eq:oreq-dx-inverse viết thương phải $\partial x^{-1}$ thành một thương trái.

::: check chk:oreq-weyl-division-ring

1. Viết $x \partial^{-1}$ thành một thương trái trong $D_1(k)$.
2. Kiểm tra rằng $x^{-1} \partial - x^{-2}$ nhân với $x$ bằng $\partial$ trong $D_1(k)$.
3. $\partial^p$ có thuộc tâm của $D_1(k)$ không khi $k$ có đặc số $p$?
:::
