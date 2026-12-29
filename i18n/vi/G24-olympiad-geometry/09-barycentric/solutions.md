---
title: "Lời giải"
source: content/G24-olympiad-geometry/09-barycentric/solutions.md
source_hash: "063830a4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bry-areas
1. Trung điểm của $AB$ là $(\tfrac12, \tfrac12, 0)$. Bộ ba $(3 : -1 : 2)$ có tổng bằng $4$, nên điểm này là $(\tfrac34, -\tfrac14, \tfrac12)$. Các dấu là $(+, -, +)$. Vậy điểm này nằm cùng phía với $A$ đối với $BC$ và cùng phía với $C$ đối với $AB$, nhưng khác phía với $B$ đối với $CA$. Nó nằm trong miền ở bên ngoài tam giác và kề với cạnh $CA$.
2. Tổng của nó bằng $0$. Bộ ba này ứng với vectơ dịch chuyển $A - B$, tức là một vectơ, không phải một điểm.
:::

::: answer chk:bry-lines
1. Theo @prop:bry-line (c), từ định thức với các hàng $(x, y, z)$, $(1, 1, 1)$, $(a, b, c)$, ta được $(c - b)x + (a - c)y + (b - a)z = 0$. Các hệ số không đồng thời bằng nhau, vì tam giác không đều.
2. Dùng @prop:bry-parallel, với $(1, -1, 0)$ và $(0, 1, -2)$ ta được $\mathbf{w} = (2, 2, 1)$, có tổng bằng $5$. Giao điểm là $(\tfrac25, \tfrac25, \tfrac15)$.
3. Định thức là $0 - \tfrac12 (0 - \tfrac14) + \tfrac12 (\tfrac14 - 0) = \tfrac14$, nên diện tích là $\tfrac14 [ABC]$. Đây là tam giác có ba đỉnh là trung điểm của các cạnh.
:::

::: answer chk:bry-distance
1. Vectơ dịch chuyển $M_a - A$ là $(-1, \tfrac12, \tfrac12)$, nên $\lvert AM_a \rvert^2 = -\tfrac14 a^2 + \tfrac12 b^2 + \tfrac12 c^2 = \tfrac14 (2b^2 + 2c^2 - a^2)$.
2. Lấy $\mathbf{d} = (-2, 1, 1)$ và $\mathbf{e} = (0, -1, 1)$, cả hai đều khác $\mathbf{0}$. Vế phải của @prop:bry-perpendicular là $a^2 (1 - 1) + b^2 (0 - 2) + c^2 (2 + 0) = 2(c^2 - b^2)$. Biểu thức này bằng $0$ khi và chỉ khi $b = c$.
:::

::: answer chk:bry-circles
1. Với $G = (\tfrac13, \tfrac13, \tfrac13)$, theo @thm:bry-circle (a) với $u = v = w = 0$, phương tích là $-\tfrac19 (a^2 + b^2 + c^2)$. Vậy $\lvert OG \rvert^2 = R^2 - \tfrac19 (a^2 + b^2 + c^2)$.
2. Hiệu của hai phương tích là $-\tfrac12 (S_A x + S_B y + S_C z)$. Với một tam giác không đều, $S_A$, $S_B$, $S_C$ không đồng thời bằng nhau, nên hiệu này không phải là hằng số và hai tâm khác nhau. Trục đẳng phương có phương trình $S_A x + S_B y + S_C z = 0$. Với $b = c \ne a$, vectơ chỉ phương $(0, S_A - S_B, S_B - S_A)$ của nó cùng phương với $BC$.
:::

::: answer chk:bry-conjugates
1. Điểm Gergonne nằm bên trong tam giác, nên nó nằm ngoài các đường thẳng chứa cạnh và không nằm trên $\Gamma$. Điểm liên hợp đẳng giác của nó là $\bigl( a^2 (s - a) : b^2 (s - b) : c^2 (s - c) \bigr)$.
2. Với $x = 0$, từ phương trình $c^2 y + b^2 z = 0$ ta được bộ ba $(0, b^2, -c^2)$, có tổng $b^2 - c^2$. Nếu $b \ne c$ thì giao điểm là $(0 : b^2 : -c^2)$. Nếu $b = c$ thì tổng bằng $0$, và tiếp tuyến song song với $BC$.
3. Các hệ số là $(a - b)^2$, $0$, $0$, nên trục đẳng phương có phương trình $x = 0$, tức là đường thẳng $BC$. Cả hai đường tròn đều đi qua $M_a$: đường tròn nội tiếp tiếp xúc với $BC$ tại $D = M_a$ (@prop:tcc-touch-points), và $M_a$ là một trong chín điểm. Cả hai tâm đều nằm trên trục đối xứng, và trục này vuông góc với $BC$ tại $M_a$. Vậy cả hai đường tròn tiếp xúc với $BC$ tại $M_a$, và $BC$ là trục đẳng phương.
:::

::: answer chk:bry-choice
1. Bộ ba $(-196, 450, 338)$ có tổng $592$, nên $S = (-\tfrac{49}{148}, \tfrac{225}{296}, \tfrac{169}{296})$.
2. Với $y = 0$, từ phương trình $2c^2 x + a^2 z = 0$ ta được bộ ba $(a^2, 0, -2c^2)$. Nếu $a^2 \ne 2c^2$ thì tổng của nó khác $0$, và giao điểm là $(a^2 : 0 : -2c^2)$. Nếu $a^2 = 2c^2$ thì tổng bằng $0$, và $BM$ song song với $AC$.
:::

## Lời giải các bài tập

::: solution exr:bry-ten-points
$M_a = (0 : 1 : 1)$, $M_b = (1 : 0 : 1)$, $M_c = (1 : 1 : 0)$. Chân các đường cao là $(0 : S_C : S_B)$, $(S_C : 0 : S_A)$, $(S_B : S_A : 0)$, như trong @ex:bry-feet-circle. Như trong chứng minh của @prop:bry-centres, $D = (0 : s - c : s - b)$ và $D' = (0 : s - b : s - c)$. Cũng như với $I_a$ trong @prop:bry-centres, $I_b = (a : -b : c)$ và $I_c = (a : b : -c)$.
:::

::: solution exr:bry-regions
Bộ ba $(1 : 1 : -3)$ có tổng $-1$, nên chuẩn hóa thành $(-1, -1, 3)$, cùng điểm với $(-1 : -1 : 3)$. Các dấu $(-, -, +)$ của điểm này ứng với miền nằm trong góc đối đỉnh với góc $C$. Bộ ba $(2 : -1 : 1)$ chuẩn hóa thành $(1, -\tfrac12, \tfrac12)$, và điểm này nằm trong miền ở bên ngoài tam giác và kề với cạnh $CA$.
:::

::: solution exr:bry-midline
Định thức với các hàng $(x, y, z)$, $(1, 0, 1)$, $(1, 1, 0)$ là $-x + y + z$, nên đường thẳng có phương trình $x = y + z$. Đường thẳng $BC$ có phương trình $x = 0$, và định thức với các hàng $(1, 1, 1)$, $(1, -1, -1)$, $(1, 0, 0)$ bằng $0$. Theo @prop:bry-parallel (a), hai đường thẳng song song. Đường trung tuyến có phương trình $y = z$, nên giao điểm là $(2 : 1 : 1)$, trung điểm của $AM_a$.
:::

::: solution exr:bry-incentre-distance
Vectơ dịch chuyển $I - A$ là $\tfrac{1}{2s} (-(b + c), b, c)$. Theo @thm:bry-distance,
$$ 4s^2 \lvert AI \rvert^2 = -a^2 bc + b^2 c (b + c) + c^2 b (b + c) = bc \bigl( (b + c)^2 - a^2 \bigr) = bc \cdot 2(s - a) \cdot 2s . $$
Vậy $\lvert AI \rvert^2 = bc(s - a)/s$.
:::

::: solution exr:bry-euler-line
Vì $a^2 = S_B + S_C$, số thứ nhất trong hàng của $O$ là $S_A S_B + S_A S_C = \sigma - S_B S_C$, và tương tự với hai số còn lại. Vậy hàng của $O$ bằng $\sigma$ nhân với hàng của $G$ rồi trừ đi hàng của $H$. Định thức tuyến tính theo từng hàng, vì mỗi tích trong sáu tích của nó chứa đúng một số của mỗi hàng. Vậy định thức bằng $\sigma$ nhân với một định thức có hai hàng đều là hàng của $G$, trừ đi một định thức có hai hàng đều là hàng của $H$, tức là bằng $0$. Theo @prop:bry-area-formula, $O$, $G$, $H$ thẳng hàng.
:::

::: solution exr:bry-nagel-line
Bộ ba chuẩn hóa của $N_a$ là $\tfrac1s (s - a, s - b, s - c) = (1, 1, 1) - \tfrac1s (a, b, c)$. Đây là $3G - 2I$, vì $G = \tfrac13 (1, 1, 1)$ và $I = \tfrac{1}{2s} (a, b, c)$. Vậy $N_a - G = -2(I - G)$. Nếu bạn đã đọc Chương 6, hãy so sánh với @thm:hmt-nagel-line.
:::

::: solution exr:bry-bisector-length
Vectơ dịch chuyển từ $A$ đến chân đường phân giác là $(-1, \tfrac{b}{b + c}, \tfrac{c}{b + c})$. Theo @thm:bry-distance, bình phương độ dài là $-\tfrac{a^2 bc}{(b + c)^2} + \tfrac{b^2 c}{b + c} + \tfrac{c^2 b}{b + c} = bc \bigl( 1 - \tfrac{a^2}{(b + c)^2} \bigr)$, như trong @cor:lgt-bisector.
:::

::: solution exr:bry-euler-formula
Với $I = \tfrac{1}{2s} (a, b, c)$, theo @thm:bry-circle (a), phương tích là $-\tfrac{1}{4s^2} (a^2 bc + b^2 ca + c^2 ab) = -\tfrac{abc}{2s}$. Theo @prop:law-area và @thm:law-sines-circle, $K = \tfrac12 ab \sin C$ với $\sin C = c/(2R)$, nên $abc = 4RK$; ngoài ra $K = rs$ (@prop:tcc-exradius (c)). Vậy phương tích là $-2Rr$. Theo @def:cir-power, phương tích này bằng $\lvert OI \rvert^2 - R^2$.
:::

::: solution exr:bry-incircle-touch
Với $x = 0$, phương trình là $-a^2 yz + \bigl( (s - b)^2 y + (s - c)^2 z \bigr)(y + z) = 0$. Vì $a = (s - b) + (s - c)$, hệ số của $yz$ là $(s - b)^2 + (s - c)^2 - a^2 = -2(s - b)(s - c)$. Vậy vế trái là $\bigl( (s - b) y - (s - c) z \bigr)^2$. Nó chỉ bằng $0$ tại điểm $(0 : s - c : s - b) = D$.
:::

::: solution exr:bry-excircle
Gọi $E_a$ và $D'$ lần lượt là các tiếp điểm trên các đường thẳng $CA$ và $BC$. Như trong chứng minh của @cor:bry-circles-named (b), phương tích của một đỉnh là bình phương độ dài đoạn tiếp tuyến kẻ từ đỉnh đó. Theo @prop:tcc-tangent-lengths, các độ dài này là $\lvert AE_a \rvert = s$, $\lvert BD' \rvert = s - c$, $\lvert CD' \rvert = s - b$.
:::

::: solution exr:bry-line-oi
Hai điểm $O$ và $I$ khác nhau, vì tam giác không đều (@thm:tcc-euler-relation (c)). Theo @prop:bry-line (c), hệ số thứ nhất trong phương trình của đường thẳng đi qua $I = (a : b : c)$ và $O = (a^2 S_A : b^2 S_B : c^2 S_C)$ là $bc(c S_C - b S_B)$. Ta có
$$ 2(c S_C - b S_B) = (c - b) a^2 + b^3 - c^3 + bc(b - c) = (b - c) \bigl( (b + c)^2 - a^2 \bigr) , $$
và $(b + c)^2 - a^2 = 4s(s - a)$. Vậy hệ số này là $2s \cdot bc(b - c)(s - a)$. Hoán vị vòng quanh các chữ cái, ta được hai hệ số còn lại. Với $b = c \ne a$, đường thẳng có phương trình $ab(a - b)(s - b)(z - y) = 0$, tức là $y = z$, trục đối xứng của tam giác.
:::

::: solution exr:bry-bic-circle
Phương tích của $B$ và $C$ bằng $0$. Theo @exr:bry-euler-formula, phần bậc hai tại $I$ là $\tfrac{abc}{2s}$, nên $u \cdot \tfrac{a}{2s} = \tfrac{abc}{2s}$ và $u = bc$. Với $I_a = \tfrac{1}{2(s - a)} (-a, b, c)$, phương tích là
$$ -\frac{abc}{2(s - a)} - \frac{abc(a - b - c)}{4(s - a)^2} = -\frac{abc}{2(s - a)} + \frac{abc}{2(s - a)} = 0 . $$
Vậy $B$, $C$, $I$, $I_a$ cùng nằm trên một đường tròn, như @cor:tcc-incentre-excentre cũng cho thấy.
:::

::: solution exr:bry-touch-area
$D = (0 : s - c : s - b)$, $E = (s - c : 0 : s - a)$, $F = (s - b : s - a : 0)$, với các tổng lần lượt là $a$, $b$, $c$. Định thức là $(s - c)(s - a)(s - b) + (s - b)(s - c)(s - a) = 2(s - a)(s - b)(s - c)$. Theo @prop:bry-area-formula, $[DEF]/[ABC] = 2(s - a)(s - b)(s - c)/(abc)$. Tam giác vuông $AFI$ có hai cạnh góc vuông là $r$ và $s - a$ (@prop:tcc-tangent-lengths). Vậy từ @thm:pyth-theorem và @exr:bry-incentre-distance, ta được $r^2 = bc(s - a)/s - (s - a)^2$. Vì $bc - s(s - a) = (s - b)(s - c)$, đẳng thức này trở thành $r^2 s = (s - a)(s - b)(s - c)$. Ngoài ra, $abc = 4RK = 4Rrs$, như trong @exr:bry-euler-formula. Tỉ số cần tìm là $2r^2 s/(4Rrs) = r/(2R)$.
:::

::: solution exr:bry-symmedian-squares
Theo @thm:bry-areas và quy tắc về dấu, $d_a = 2Kx/a$, $d_b = 2Ky/b$, $d_c = 2Kz/c$ với bộ ba chuẩn hóa $(x, y, z)$. Vậy $a d_a + b d_b + c d_c = 2K(x + y + z) = 2K$. Khai triển hai vế, ta kiểm tra được rằng
$$ \begin{aligned} &(a^2 + b^2 + c^2)(d_a^2 + d_b^2 + d_c^2) - (a d_a + b d_b + c d_c)^2 \\ &\quad = (a d_b - b d_a)^2 + (b d_c - c d_b)^2 + (c d_a - a d_c)^2 . \end{aligned} $$
Vế phải không âm, nên $d_a^2 + d_b^2 + d_c^2 \ge 4K^2/(a^2 + b^2 + c^2)$. Dấu bằng xảy ra khi và chỉ khi $d_a : d_b : d_c = a : b : c$, tức là khi và chỉ khi $x : y : z = a^2 : b^2 : c^2$. Đó là điểm Lemoine (@prop:bry-centres).
:::

::: solution exr:bry-newton-line
Đường thẳng thứ tư không đi qua đỉnh nào và không song song với cạnh nào, nên $p$, $q$, $r$ đôi một khác nhau và khác $0$. Nó lần lượt cắt $BC$, $CA$, $AB$ tại $(0 : r : -q)$, $(-r : 0 : p)$, $(q : -p : 0)$. Trung điểm của các đường chéo là $(r - q : r : -q)$, $(-r : p - r : p)$, $(q : -p : q - p)$. Tổng của ba hàng này là $(0, 0, 0)$. Vậy hàng thứ nhất là số đối của tổng hai hàng còn lại. Như trong @exr:bry-euler-line, định thức tách thành hai định thức, mỗi định thức có hai hàng bằng nhau. Vậy nó bằng $0$, và các trung điểm thẳng hàng theo @prop:bry-area-formula.
:::

::: hint exr:bry-imo1991
Theo @eq:bry-foot, $A' = (0 : b : c)$, và $I = (aA + (b + c)A')/(a + b + c)$. Vậy $\lvert AI \rvert / \lvert AA' \rvert = (b + c)/(2s)$. Tổng của ba tỉ số bằng $2$, và mỗi tỉ số lớn hơn $\tfrac12$ theo bất đẳng thức tam giác. Từ bất đẳng thức giữa trung bình cộng và trung bình nhân của ba số (@thm:ieq-mean-three), ta được chặn trên. Để có chặn dưới, hãy viết các tỉ số thành $\tfrac12 + \alpha$, $\tfrac12 + \beta$, $\tfrac12 + \gamma$ với $\alpha + \beta + \gamma = \tfrac12$, rồi khai triển tích. Ở bất đẳng thức bên phải, dấu bằng xảy ra với tam giác đều.
:::
