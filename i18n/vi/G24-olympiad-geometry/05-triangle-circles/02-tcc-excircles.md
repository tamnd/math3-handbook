---
title: "Đường tròn nội tiếp và các đường tròn bàng tiếp"
source: content/G24-olympiad-geometry/05-triangle-circles/02-tcc-excircles.md
source_hash: "dcbc6d1d"
translator: agent
reviewed_by: ""
---

Đường tròn nội tiếp tiếp xúc với ba cạnh của tam giác. Còn có ba đường tròn nữa tiếp xúc với cả ba đường thẳng chứa cạnh: mỗi đường tròn đó tiếp xúc với một cạnh và với phần kéo dài của hai cạnh kia (@fig:tcc-four-circles). Các bài toán Olympic hay dùng chúng, vì độ dài các đoạn tiếp tuyến của chúng là những biểu thức ngắn theo $a$, $b$, $c$. Ta dựng mỗi đường tròn bàng tiếp từ độ dài các đoạn tiếp tuyến của nó. Khi đó chính cách dựng này chứng minh rằng đường tròn tồn tại và cho thấy nó tiếp xúc với các đường thẳng tại đâu.

::: figure fig:tcc-four-circles {fig=g24-tcc-four-circles width=0.62}
Đường tròn nội tiếp có tâm $I$ và ba đường tròn bàng tiếp có tâm $I_a$, $I_b$, $I_c$. Mỗi đường tròn tiếp xúc với cả ba đường thẳng chứa cạnh.
:::

Trong mục này và trong phần còn lại của chương, $D$, $E$, $F$ lần lượt là tiếp điểm của đường tròn nội tiếp với $BC$, $CA$, $AB$. Chúng không còn là chân các đường cao nữa. Gọi $s = \tfrac12 (a + b + c)$ là nửa chu vi, $K$ là diện tích và $M$ là trung điểm của $BC$, tức là điểm $M_a$ trong @sec:tcc-nine-point. *Góc ngoài* tại $B$ là góc giữa tia $BC$ và phần kéo dài của $AB$ về phía $B$. Góc giữa $BA$ và phần kéo dài của $CB$ về phía $B$ đối đỉnh với góc đó, nên hai góc có chung một đường phân giác. Đường thẳng này vuông góc với đường phân giác của góc $B$, vì $\tfrac12 \angle B + \tfrac12 (180^\circ - \angle B) = 90^\circ$.

## Đường tròn bàng tiếp góc $A$

Theo bất đẳng thức tam giác, $s - a = \tfrac12 (b + c - a) > 0$. Theo cùng cách đó, $s - b > 0$ và $s - c > 0$.

::: proposition prop:tcc-excentres (Đường tròn bàng tiếp tồn tại) {lean="none: G24 không viết Lean; chứng minh dựng đường tròn từ độ dài các đoạn tiếp tuyến của nó"}
Gọi $X_c$ và $X_b$ lần lượt là các điểm trên tia $AB$ và tia $AC$ với $\lvert AX_c \rvert = \lvert AX_b \rvert = s$. Gọi $J$ là điểm trên tia phân giác của góc $A$ với $\lvert AJ \rvert \cos \tfrac{A}{2} = s$, và đặt $\rho = \lvert JX_c \rvert$.

(a) Điểm $X_c$ nằm ở phía bên kia $B$, với $\lvert BX_c \rvert = s - c$, và $X_b$ nằm ở phía bên kia $C$, với $\lvert CX_b \rvert = s - b$.

(b) Đường tròn có tâm $J$ và bán kính $\rho$ tiếp xúc với đường thẳng $AB$ tại $X_c$ và với đường thẳng $AC$ tại $X_b$. Nó tiếp xúc với đường thẳng $BC$ tại điểm $D'$ của cạnh $BC$ có $\lvert BD' \rvert = s - c$ và $\lvert CD' \rvert = s - b$.

(c) Đường thẳng $BJ$ chia đôi góc ngoài tại $B$, và đường thẳng $CJ$ chia đôi góc ngoài tại $C$.
:::

::: proof
(a) Vì $s - c > 0$, ta có $\lvert AX_c \rvert = s > c = \lvert AB \rvert$. Vậy trên tia $AB$, điểm $X_c$ nằm ở phía bên kia $B$, và $\lvert BX_c \rvert = s - c$. Lập luận này cũng đúng với $X_b$.

(b) Theo @thm:iso-angle-bisector (a), chân các đường vuông góc kẻ từ $J$ đến các đường thẳng $AB$ và $AC$ nằm trên các tia $AB$ và $AC$. Ngoài ra $J$ cách đều hai đường thẳng này. Chân đường vuông góc trên $AB$ cùng với $A$ và $J$ tạo thành một tam giác vuông có góc tại $A$ bằng $\tfrac{A}{2}$. Vì vậy chân đó cách $A$ một khoảng $\lvert AJ \rvert \cos \tfrac{A}{2} = s$, và nó là $X_c$. Theo cùng cách đó, chân đường vuông góc trên $AC$ là $X_b$, và $\lvert JX_b \rvert = \lvert JX_c \rvert = \rho$. Đường phân giác chỉ cắt đường thẳng $AB$ tại $A$, và $J \ne A$, nên $\rho > 0$. Theo @thm:cir-tangent-radius (a), đường tròn tiếp xúc với $AB$ tại $X_c$ và với $AC$ tại $X_b$.

Bây giờ xét đường thẳng $BC$. Tam giác $JX_cB$ vuông tại $X_c$, và tam giác $JX_bC$ vuông tại $X_b$. Theo @thm:pyt-similar và phần (a), ta có
$$ \lvert JB \rvert^2 = \rho^2 + (s - c)^2 , \qquad \lvert JC \rvert^2 = \rho^2 + (s - b)^2 . $$
Gọi $Y$ là chân đường vuông góc kẻ từ $J$ đến $BC$. Đặt một cái thước dọc theo $BC$ với $B$ ở số $0$ và $C$ ở số $a$, và giả sử $Y$ ở số $y$. Định lý Pythagore trong hai tam giác $JYB$ và $JYC$ cho $\lvert JB \rvert^2 - \lvert JC \rvert^2 = y^2 - (y - a)^2 = 2ay - a^2$. Đẳng thức này cũng đúng khi $Y$ là $B$ hoặc $C$, hoặc khi $J$ nằm trên $BC$. Vế trái là
$$ (s - c)^2 - (s - b)^2 = (b - c)(2s - b - c) = a(b - c) . $$
Do đó $2ay = a^2 + a(b - c)$, và $y = s - c$. Vì $s - c > 0$ và $a - (s - c) = s - b > 0$, điểm $Y$ chính là điểm $D'$ của cạnh $BC$ trong mệnh đề. Khi đó $\lvert JD' \rvert^2 = \lvert JB \rvert^2 - (s - c)^2 = \rho^2$. Vậy $D'$ nằm trên đường tròn và $JD' \perp BC$, nên $BC$ tiếp xúc với đường tròn tại $D'$ theo @thm:cir-tangent-radius (a).

(c) Ta có $\lvert BX_c \rvert = \lvert BD' \rvert = s - c$ và $\lvert JX_c \rvert = \lvert JD' \rvert = \rho$, và $B \ne J$ vì $\lvert JB \rvert > \rho > 0$. Theo @cor:iso-two-points, đường thẳng $BJ$ là đường trung trực của $X_c D'$. Theo @prop:iso-apex-line trong tam giác cân $BX_cD'$, đường thẳng này chia đôi góc $X_c B D'$. Góc đó là góc ngoài tại $B$, vì $X_c$ nằm trên phần kéo dài của $AB$ về phía $B$ và $D'$ nằm trên tia $BC$. Lập luận với $C$ cũng như vậy.
:::

::: definition def:tcc-excircle (Đường tròn bàng tiếp và tâm của nó) {lean="none: G24 không viết Lean; đường tròn bàng tiếp là đường tròn trong mệnh đề ngay trước"}
Đường tròn trong @prop:tcc-excentres được gọi là **đường tròn bàng tiếp** góc $A$ của $ABC$. Tâm $I_a = J$ của nó được gọi là **tâm đường tròn bàng tiếp** góc $A$, và bán kính $r_a = \rho$ của nó được gọi là *bán kính đường tròn bàng tiếp* góc $A$. Các đường tròn bàng tiếp góc $B$ và góc $C$, với các tâm $I_b$, $I_c$ và các bán kính $r_b$, $r_c$, có được từ cùng cách dựng đó tại $B$ và tại $C$.
:::

Vậy $I_a$ nằm trên đường phân giác của góc $A$ và trên các đường phân giác ngoài tại $B$ và $C$. Đường tròn bàng tiếp góc $A$ tiếp xúc với cạnh $BC$ tại một điểm nằm bên trong cạnh, và tiếp xúc với hai đường thẳng $CA$ và $AB$ tại những điểm nằm ngoài các cạnh. Ta gọi $D_a$, $E_a$, $F_a$ lần lượt là tiếp điểm của đường tròn bàng tiếp góc $A$ với $BC$, $CA$, $AB$; các ký hiệu với chỉ số $b$ và $c$ được hiểu tương tự cho đường tròn bàng tiếp góc $B$ và góc $C$. Ta còn viết $D' = D_a$, $E' = E_b$ và $F' = F_c$ cho những điểm mà tại đó các đường tròn bàng tiếp tiếp xúc với chính các cạnh.

## Độ dài các đoạn tiếp tuyến và các bán kính

::: proposition prop:tcc-tangent-lengths (Độ dài các đoạn tiếp tuyến) {lean="none: G24 không viết Lean; chứng minh đếm độ dài các đoạn tiếp tuyến"}
Với đường tròn nội tiếp, ta có
$$ \lvert AE \rvert = \lvert AF \rvert = s - a , \qquad \lvert BF \rvert = \lvert BD \rvert = s - b , \qquad \lvert CD \rvert = \lvert CE \rvert = s - c . $$
Với đường tròn bàng tiếp góc $A$, ta có
$$ \lvert AE_a \rvert = \lvert AF_a \rvert = s , \qquad \lvert BF_a \rvert = \lvert BD_a \rvert = s - c , \qquad \lvert CD_a \rvert = \lvert CE_a \rvert = s - b . $$
:::

::: proof
Theo @thm:ctr-incentre, chân các đường vuông góc kẻ từ $I$ đến các đường thẳng chứa cạnh nằm trên các cạnh và cách $I$ một khoảng $r$. Vì vậy theo @thm:cir-tangent-radius (a), chúng là các điểm $D$, $E$, $F$. Chân $D$ không phải là $B$: nếu không thì góc $IBC$ bằng $90^\circ$, nhưng góc này bằng $\tfrac12 \angle B$ nên là góc nhọn. Do đó $\lvert IB \rvert^2 = r^2 + \lvert BD \rvert^2 > r^2$, và $B$ nằm ngoài đường tròn nội tiếp. Theo @thm:cir-equal-tangents (a), $\lvert BF \rvert = \lvert BD \rvert$. Theo cùng cách đó, $\lvert AE \rvert = \lvert AF \rvert$ và $\lvert CD \rvert = \lvert CE \rvert$. Gọi các độ dài này là $x$, $y$, $z$, ứng với $A$, $B$, $C$. Các tiếp điểm nằm trên các cạnh, nên $y + z = a$, $z + x = b$ và $x + y = c$. Cộng lại, ta được $x + y + z = s$, nên $x = s - a$, $y = s - b$, $z = s - c$. Các độ dài ứng với đường tròn bàng tiếp đã có trong @prop:tcc-excentres (a) và (b).
:::

@fig:tcc-touch-points cho thấy hai đường tròn và các độ dài này.

::: figure fig:tcc-touch-points {fig=g24-tcc-touch-points width=0.6}
Đường tròn nội tiếp tiếp xúc với các cạnh tại $D$, $E$, $F$, và đường tròn bàng tiếp góc $A$ tiếp xúc với các đường thẳng chứa cạnh tại $D'$, $E_a$, $F_a$. Các vạch giống nhau đánh dấu các đoạn tiếp tuyến dài bằng nhau. Trung điểm $M$ của $BC$ nằm chính giữa $D$ và $D'$.
:::

::: proposition prop:tcc-exradius (Các bán kính và diện tích) {lean="none: G24 không viết Lean; chứng minh dùng hai tam giác vuông có đỉnh A"}
(a) Tâm đường tròn nội tiếp $I$ nằm trên đoạn thẳng $AI_a$, và $\lvert AI \rvert / \lvert AI_a \rvert = (s - a)/s$.

(b) $r = (s - a) \tan \tfrac{A}{2}$ và $r_a = s \tan \tfrac{A}{2}$.

(c) $K = rs = r_a (s - a)$. Do đó $r_a = K/(s - a)$, $r_b = K/(s - b)$ và $r_c = K/(s - c)$.
:::

::: proof
Hai điểm $I$ và $I_a$ nằm trên tia phân giác của góc $A$, theo @thm:ctr-incentre và @def:tcc-excircle. Chân các đường vuông góc kẻ từ chúng đến $AB$ là $F$ và $F_a$, lần lượt cách $A$ các khoảng $s - a$ và $s$ theo @prop:tcc-tangent-lengths. Hai tam giác vuông $AFI$ và $AF_aI_a$ có góc tại $A$ bằng $\tfrac{A}{2}$. Do đó $\lvert AI \rvert = (s - a)/\cos \tfrac{A}{2}$ và $\lvert AI_a \rvert = s / \cos \tfrac{A}{2}$, mà $I$ và $I_a$ nằm trên cùng một tia gốc $A$. Từ đó suy ra (a). Các cạnh góc vuông đối diện với $A$ cho $r = \lvert IF \rvert = (s - a) \tan \tfrac{A}{2}$ và $r_a = s \tan \tfrac{A}{2}$, tức là (b).

Theo @prop:ara-inradius với tâm đường tròn nội tiếp, $K = \tfrac12 r (a + b + c) = rs$. Theo (b), $r_a (s - a) = s (s - a) \tan \tfrac{A}{2} = rs = K$. Lập luận này tại $B$ và tại $C$ cho hai bán kính còn lại.
:::

Hãy thử các công thức với tam giác có các cạnh $a = 14$, $b = 15$, $c = 13$. Khi đó $s = 21$ và $K = 84$, nên $r = 84/21 = 4$ và $r_a = 84/7 = 12$. Phần (b) cho cùng kết quả: $\tan \tfrac{A}{2} = r/(s - a) = 4/7$, và $s \cdot \tfrac47 = 12$. Trong một tam giác đều, $r_a / r = s/(s - a) = 3$. Trong một tam giác vuông tại $C$, bán kính $r_c$ bằng $s$ (@exr:tcc-right-radii).

## Hai tiếp điểm trên $BC$

::: proposition prop:tcc-touch-points (Hai tiếp điểm $D$ và $D'$) {lean="none: G24 không viết Lean; chứng minh đọc độ dài hai đoạn tiếp tuyến trên một cái thước"}
Hai điểm $D$ và $D'$ đối xứng với nhau qua trung điểm $M$ của $BC$: $\lvert BD \rvert = \lvert CD' \rvert = s - b$ và $\lvert CD \rvert = \lvert BD' \rvert = s - c$. Vậy ta có
$$ \lvert MD \rvert = \lvert MD' \rvert = \tfrac12 \lvert b - c \rvert , \qquad \lvert DD' \rvert = \lvert b - c \rvert . $$
Nói riêng, $D = D' = M$ khi và chỉ khi $b = c$.
:::

::: proof
Đặt một cái thước dọc theo $BC$ với $B$ ở số $0$ và $C$ ở số $a$ (@fig:tcc-touch-points). Theo @prop:tcc-tangent-lengths, $D$ ở số $s - b$, $D'$ ở số $s - c$ và $M$ ở số $\tfrac12 a$. Tổng $(s - b) + (s - c) = a$ gấp đôi số của $M$, nên $M$ là trung điểm của $DD'$. Khi đó $\lvert MD \rvert = \lvert \tfrac12 a - (s - b) \rvert = \tfrac12 \lvert b - c \rvert$, và $\lvert DD' \rvert = \lvert (s - c) - (s - b) \rvert = \lvert b - c \rvert$.
:::

::: check chk:tcc-excircles
1. Cho một tam giác có $a = 5$, $b = 6$, $c = 7$. Tìm $s$, $\lvert BD \rvert$, $\lvert CD \rvert$, $\lvert BD' \rvert$, $\lvert CD' \rvert$ và $\lvert MD \rvert$.
2. Tam giác đó có diện tích $6\sqrt6$. Tìm $r$ và $r_a$.
3. Trong hai điểm $E_a$ và $F_a$, điểm nào nằm trên các cạnh của tam giác?
:::
