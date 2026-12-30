---
title: "Đó là đường cônic nào?"
source: content/S24-precalculus/04-conic-sections/05-con-general.md
source_hash: "68b88fb5"
translator: agent
reviewed_by: ""
---

Các phương trình của chương này, khi viết ra không có phân số, đều có dạng
$$ Ax^2 + Cy^2 + Dx + Ey + F = 0 $$
với các số $A$, $C$, $D$, $E$ và $F$, trong đó $A$ và $C$ không đồng thời bằng 0. Một đường tròn, một đường elip hay một đường hypebol có tâm tại $(h, k)$, hoặc một parabol có đỉnh ở đó, cho một phương trình như vậy sau khi khai triển các bình phương. Mục này đi theo chiều ngược lại: cho phương trình, tìm đường cong.

## Hoàn thành các bình phương

Phương pháp là phương pháp của S15, dùng hai lần. Nhóm các số hạng chứa $x$ và các số hạng chứa $y$, rồi [[completing-the-square|hoàn thành bình phương]] trong mỗi nhóm.

::: example ex:con-general-ellipse (Một đường elip trá hình)
Tìm đường cong $4x^2 + 9y^2 - 16x + 18y - 11 = 0$. Nhóm lại và đặt các hệ số đầu ra ngoài:
$$ 4\left(x^2 - 4x\right) + 9\left(y^2 + 2y\right) = 11. $$
Hoàn thành các bình phương trong ngoặc: $x^2 - 4x = (x - 2)^2 - 4$ và $y^2 + 2y = (y + 1)^2 - 1$. Khi đó
$$ 4(x - 2)^2 - 16 + 9(y + 1)^2 - 9 = 11, \quad\text{nên}\quad 4(x - 2)^2 + 9(y + 1)^2 = 36. $$
Chia cho 36: $\frac{(x - 2)^2}{9} + \frac{(y + 1)^2}{4} = 1$. Đây là một đường elip như trong @ex:con-ellipse-read, nhưng với các bán trục 3 và 2, và được tịnh tiến để tâm của nó là $(2, -1)$. Các đỉnh của nó là $(2 \pm 3, -1)$, tức là $(-1, -1)$ và $(5, -1)$, và với $c = \sqrt{9 - 4} = \sqrt{5}$, các tiêu điểm của nó là $\left(2 \pm \sqrt{5}, -1\right)$.
:::

::: example ex:con-general-hyperbola (Một đường hypebol trá hình)
Tìm đường cong $x^2 - 4y^2 - 2x - 8y - 7 = 0$. Nhóm lại: $\left(x^2 - 2x\right) - 4\left(y^2 + 2y\right) = 7$. Hoàn thành các bình phương:
$$ (x - 1)^2 - 1 - 4(y + 1)^2 + 4 = 7, \quad\text{nên}\quad (x - 1)^2 - 4(y + 1)^2 = 4. $$
Chia cho 4: $\frac{(x - 1)^2}{4} - (y + 1)^2 = 1$. Đây là một đường hypebol có tâm $(1, -1)$, $a = 2$ và $b = 1$. Nó mở sang trái và sang phải, với các đỉnh $(-1, -1)$ và $(3, -1)$. Vì $c = \sqrt{5}$, các tiêu điểm là $\left(1 \pm \sqrt{5}, -1\right)$. Các đường tiệm cận là các đường thẳng được tịnh tiến $y + 1 = \pm\frac{1}{2}(x - 1)$.
:::

@fig:con-general vẽ cả hai đường cong. Khi chỉ có một bình phương, kết quả là một parabol.

::: figure fig:con-general {fig=s24-con-general width=0.9}
(a) Đường elip $4x^2 + 9y^2 - 16x + 18y - 11 = 0$ của @ex:con-general-ellipse, với tâm $(2, -1)$. (b) Đường hypebol $x^2 - 4y^2 - 2x - 8y - 7 = 0$ của @ex:con-general-hyperbola, với tâm $(1, -1)$, các đỉnh và các đường tiệm cận.
:::

::: example ex:con-general-parabola (Một parabol trá hình)
Tìm đường cong $y^2 - 4y - 8x + 28 = 0$. Không có $x^2$, nên chỉ hoàn thành bình phương theo $y$: $(y - 2)^2 - 4 = 8x - 28$, tức là $(y - 2)^2 = 8(x - 3)$. Đây là parabol $y^2 = 8x$ được tịnh tiến 3 đơn vị sang phải và 2 đơn vị lên trên. Đỉnh của nó là $(3, 2)$, nó mở sang phải, và trục của nó là đường thẳng $y = 2$. Theo @ex:con-parabola-family với $4f = 8$, tiêu điểm của nó là $(3 + 2, 2) = (5, 2)$.
:::

## Phép thử dấu

Trong ba ví dụ trên, loại đường cong có thể đọc ra trước khi làm bất kỳ phép tính nào: từ dấu của $A$ và $C$.

::: proposition prop:con-sign-test (Phép thử dấu)
Cho $A$ và $C$ không đồng thời bằng 0. Đường cong $Ax^2 + Cy^2 + Dx + Ey + F = 0$ là

1. một đường elip, một đường tròn, một điểm duy nhất hoặc không có điểm nào, nếu $AC > 0$;
2. một đường hypebol hoặc hai đường thẳng cắt nhau, nếu $AC < 0$;
3. một parabol, một cặp đường thẳng song song, một đường thẳng hoặc không có điểm nào, nếu $AC = 0$.
:::

::: proof
Nếu $A \ne 0$ và $C \ne 0$, hoàn thành cả hai bình phương:
$$ A(x - h)^2 + C(y - k)^2 = G, \qquad h = -\frac{D}{2A},\quad k = -\frac{E}{2C}, $$
với một số $G$ nào đó. Nếu $AC > 0$, nhân với $-1$ nếu cần để $A$ và $C$ dương. Với $G > 0$, chia cho $G$ ta được một đường elip, và đó là một đường tròn khi $A = C$. Với $G = 0$, điểm duy nhất là $(h, k)$, và với $G < 0$ thì không có điểm nào. Nếu $AC < 0$, chẳng hạn $A > 0 > C$, phương trình là $A(x - h)^2 - |C|(y - k)^2 = G$. Với $G \ne 0$, chia cho $G$ ta được một đường hypebol, mở sang trái và sang phải nếu $G > 0$, và mở lên trên và xuống dưới nếu $G < 0$. Với $G = 0$, nó phân tích thành hai đường thẳng đi qua $(h, k)$:
$$ \left(\sqrt{A}(x - h) - \sqrt{|C|}(y - k)\right)\left(\sqrt{A}(x - h) + \sqrt{|C|}(y - k)\right) = 0. $$
Nếu $AC = 0$, chẳng hạn $C = 0$ và $A \ne 0$, hoàn thành bình phương theo $x$: $A(x - h)^2 + Ey + G = 0$. Nếu $E \ne 0$, đây là $y = -\frac{A}{E}(x - h)^2 - \frac{G}{E}$, một parabol. Nếu $E = 0$, thì $(x - h)^2 = -\frac{G}{A}$, cho hai đường thẳng song song $x = h \pm \sqrt{-G/A}$, một đường thẳng, hoặc không có gì, tùy theo dấu của $-\frac{G}{A}$. Trường hợp $A = 0$ cũng vậy, với $x$ và $y$ đổi chỗ cho nhau.
:::

Các trường hợp cho điểm, đường thẳng và không có điểm nào là các cônic suy biến. Hai loại đường thẳng đầu tiên là các nhát cắt qua đỉnh của @prop:con-degenerate. Các đường thẳng song song là nhát cắt của một mặt trụ, tức là một mặt nón có đỉnh đã được đưa ra vô cực.

::: example ex:con-degenerate (Ba phương trình suy biến)
(a) $x^2 - y^2 = 0$ có $AC < 0$, và nó phân tích thành $(x - y)(x + y) = 0$: hai đường thẳng $y = x$ và $y = -x$. (b) $x^2 + 2y^2 + 1 = 0$ có $AC > 0$, nhưng vế trái ít nhất bằng 1, nên không có điểm nào thỏa mãn. (c) $x^2 + y^2 - 2x + 1 = 0$ là $(x - 1)^2 + y^2 = 0$, chỉ một điểm $(1, 0)$: một đường tròn bán kính 0.
:::

::: pitfall pit:con-constant (Theo dõi hằng số)
Khi bạn hoàn thành bình phương bên trong một ngoặc có hệ số đứng trước, số bạn thêm vào được nhân với hệ số đó. Trong @ex:con-general-ellipse, $9\left(y^2 + 2y\right)$ là $9(y + 1)^2 - 9$, không phải $9(y + 1)^2 - 1$. Một sơ suất ở đây làm thay đổi $G$, và một dấu sai của $G$ biến một đường elip thành không có gì cả, hoặc một đường hypebol thành một đường hypebol mở theo hướng kia.
:::

## Số hạng $xy$

Phương trình bậc hai tổng quát có thêm một số hạng, $Bxy$. Đường cong $xy = 1$ của @ex:con-xy cho thấy tác dụng của nó: nó xoay đường cônic, để các trục của đường cônic không còn song song với các trục tọa độ. Một phép quay các trục với một góc thích hợp loại bỏ số hạng $Bxy$, và khi đó phép thử dấu áp dụng được. Ở đây chúng ta không chứng minh quy tắc cho trường hợp tổng quát, nhưng phát biểu nó thì ngắn. Đường cong $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ là một đường elip (hoặc suy biến) khi $B^2 - 4AC < 0$, một đường hypebol (hoặc suy biến) khi $B^2 - 4AC > 0$, và một parabol (hoặc suy biến) khi $B^2 - 4AC = 0$. Với $xy = 1$ ta có $B = 1$ và $A = C = 0$, nên $B^2 - 4AC = 1 > 0$: một đường hypebol, đúng như ta đã tìm thấy. Với $B = 0$, quy tắc chính là phép thử dấu, vì $-4AC$ có dấu ngược với dấu của $AC$.

::: check chk:con-general
1. Tìm tâm và các bán trục của $x^2 + 4y^2 + 6x - 8y + 9 = 0$.
2. Tìm tâm, các đỉnh và các đường tiệm cận của $4x^2 - y^2 - 8x - 4y - 4 = 0$.
3. Tìm đỉnh và trục của $x^2 + 6x - 4y + 1 = 0$.
4. Không hoàn thành bình phương, hãy nói đường cong $3x^2 - 5y^2 + x - y + 7 = 0$ có thể là loại nào.
:::
