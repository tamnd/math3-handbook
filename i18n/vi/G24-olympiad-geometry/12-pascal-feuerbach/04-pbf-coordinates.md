---
title: "Điểm Feuerbach trong tọa độ"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/04-pbf-coordinates.md
source_hash: "07684945"
translator: agent
reviewed_by: ""
---

Chứng minh thứ hai dùng tọa độ trọng tâm của Chương 9. Ở đó ta đã tìm được trục đẳng phương của $\omega$ và $\nu$ (@prop:bry-incircle-nine-point). Bây giờ ta chỉ ra rằng đường thẳng này chỉ cắt $\omega$ tại một điểm. Một điểm của trục đẳng phương có cùng phương tích đối với hai đường tròn, nên hai đường tròn chỉ có điểm chung này.

::: proposition prop:pbf-feuerbach-coordinates (Điểm Feuerbach trong tọa độ) {lean="none: G24 không viết Lean; chứng minh là một phép tính với đa thức"}
Cho $ABC$ là một tam giác không đều. Khi đó
$$ F = \bigl( (s - a)(b - c)^2 : (s - b)(c - a)^2 : (s - c)(a - b)^2 \bigr) . $$
Nếu $a$, $b$, $c$ là ba số khác nhau thì trục đẳng phương của $\omega$ và $\nu$ tiếp xúc với $\omega$ tại $F$, và $F$ là điểm chung duy nhất của $\omega$ và $\nu$.
:::

::: proof
*Hai cạnh bằng nhau.* Giả sử $b = c$, nên $a \ne b$ và $s - b = s - c$. Bộ ba này bằng $(0 : 1 : 1)$ nhân với $(s - b)(a - b)^2$, nên nó là điểm $M$, và $F = M$ theo @sec:pbf-feuerbach. Các trường hợp $c = a$ và $a = b$ cũng vậy.

*Ký hiệu mới.* Bây giờ giả sử $a$, $b$, $c$ khác nhau. Đặt
$$ \alpha = (s - a)(b - c) , \qquad \beta = (s - b)(c - a) , \qquad \gamma = (s - c)(a - b) . $$
Các số này khác $0$, và $\alpha + \beta + \gamma = s \cdot 0 - \bigl( a(b - c) + b(c - a) + c(a - b) \bigr) = 0$. Với một điểm $(x : y : z)$, đặt $X = (s - a)x$, $Y = (s - b)y$, $Z = (s - c)z$.

*Đường tròn nội tiếp.* Theo @cor:bry-circles-named (b), đường tròn nội tiếp có phương trình @eq:bry-circle với $(u, v, w) = \bigl( (s - a)^2, (s - b)^2, (s - c)^2 \bigr)$. Trong phương trình này, hệ số của $xy$ là $(s - a)^2 + (s - b)^2 - c^2 = -2(s - a)(s - b)$, vì $c = (s - a) + (s - b)$. Với hai tích còn lại cũng vậy. Do đó $\omega$ có phương trình
$$ X^2 + Y^2 + Z^2 - 2XY - 2YZ - 2ZX = 0 . $$ {#eq:pbf-incircle}

*Trục đẳng phương.* Nhân phương trình của @prop:bry-incircle-nine-point với $-(s - a)(s - b)(s - c)$. Số hạng chứa $x$ trở thành $(s - b)(s - c)(c - a)(a - b) \cdot (s - a)x = \beta\gamma X$, và các số hạng khác thay đổi theo cùng cách đó. Vậy trục đẳng phương $L$ có phương trình $\beta\gamma X + \gamma\alpha Y + \alpha\beta Z = 0$, hay $X/\alpha + Y/\beta + Z/\gamma = 0$.

*Một điểm chung.* Lấy một điểm của $L$, và đặt $u = X/\alpha$ và $v = Y/\beta$. Khi đó $Z = -\gamma(u + v)$. Thay $X = \alpha u$, $Y = \beta v$ và giá trị này của $Z$ vào vế trái của @eq:pbf-incircle. Với $\alpha + \gamma = -\beta$ và $\beta + \gamma = -\alpha$, hệ số của $u^2$ là $\alpha^2 + \gamma^2 + 2\alpha\gamma = \beta^2$, hệ số của $v^2$ là $\alpha^2$, và hệ số của $uv$ là $2\gamma(\alpha + \beta + \gamma) - 2\alpha\beta = -2\alpha\beta$. Vậy vế trái bằng $(\beta u - \alpha v)^2$.

Do đó một điểm của $L$ nằm trên $\omega$ khi và chỉ khi $\beta u = \alpha v$, tức là $u = \alpha k$ và $v = \beta k$ với một số $k$ nào đó, và $k \ne 0$ vì $(0, 0, 0)$ không phải là một điểm. Khi đó $X : Y : Z = \alpha^2 : \beta^2 : -\gamma(\alpha + \beta) = \alpha^2 : \beta^2 : \gamma^2$. Chia lần lượt cho $s - a$, $s - b$, $s - c$, ta được bộ ba của mệnh đề. Tổng của bộ ba này dương, nên nó là một điểm. Một điểm của $L$ nằm trên $\omega$ khi và chỉ khi nó nằm trên $\nu$, và mỗi điểm chung của $\omega$ và $\nu$ nằm trên $L$. Vậy hai đường tròn có đúng một điểm chung. Chúng tiếp xúc với nhau tại đó, và điểm này là $F$.
:::

Với $a = 14$, $b = 15$, $c = 13$, ta được $F = (28 : 6 : 8) = (14 : 3 : 4)$. Tọa độ không cho biết hai đường tròn tiếp xúc trong hay tiếp xúc ngoài.

## Các đường tròn bàng tiếp

Các công thức của chứng minh là những hằng đẳng thức theo $a$, $b$, $c$, nên chúng vẫn đúng khi thay $a$ bằng $-a$. Khi đó $s - a$, $s - b$, $s - c$ lần lượt trở thành $s$, $-(s - c)$, $-(s - b)$. Vậy bộ ba của đường tròn nội tiếp trở thành $\bigl( s^2, (s - c)^2, (s - b)^2 \bigr)$, là bộ ba phương tích của các đỉnh đối với $\omega_a$ (@prop:tcc-tangent-lengths). Các phương tích đối với $\nu$ chỉ chứa $a^2$, nên chúng không thay đổi. Chứng minh còn cần $\alpha$, $\beta$, $\gamma$ khác $0$. Với $b \ne c$, điều này vẫn đúng, vì $s$, $s - b$, $s - c$, $c + a$ và $a + b$ là các số dương. Vậy cùng chứng minh đó chỉ ra rằng trục đẳng phương của $\nu$ và $\omega_a$ chỉ cắt $\omega_a$ tại điểm có bộ ba dưới đây. Điểm mà tại đó $\nu$ tiếp xúc với $\omega_a$ (@thm:pbf-feuerbach (b)) nằm trên đường thẳng này, nên nó là
$$ F_a = \bigl( s(b - c)^2 : -(s - c)(c + a)^2 : -(s - b)(a + b)^2 \bigr) . $$

::: check chk:pbf-coordinates
1. Chỉ ra rằng điểm $(14 : 3 : 4)$ nằm bên trong tam giác có $a = 14$, $b = 15$, $c = 13$.
2. Vì sao tổng của bộ ba của $F$ dương?
3. Chứng minh dùng điều kiện $a$, $b$, $c$ khác nhau ở chỗ nào?
:::
