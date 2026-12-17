---
title: "Diện tích và định lý sin"
source: content/S19-trigonometry/04-sine-cosine-laws/02-law-sines.md
source_hash: "66f85df5"
translator: agent
reviewed_by: ""
---

Trong một tam giác $ABC$, ta viết $a$, $b$ và $c$ cho các cạnh đối diện với các góc $A$, $B$ và $C$. Vậy $a = BC$, $b = CA$ và $c = AB$. Với cách ký hiệu này, các công thức của chương dễ đọc và dễ nhớ: mỗi cạnh mang cùng chữ cái với góc đối diện.

## Diện tích từ hai cạnh và một góc

Diện tích của một tam giác bằng một nửa tích của một cạnh với đường cao ứng với cạnh đó (@thm:ara-triangle). Nhờ sin, đường cao có được từ một cạnh và một góc.

::: proposition prop:law-area (Diện tích theo sin)
Diện tích của một tam giác $ABC$ là
$$ \frac12 ab \sin C = \frac12 bc \sin A = \frac12 ca \sin B . $$
:::

::: proof
Gọi $H$ là chân của đường cao $h$ kẻ từ $A$ tới đường thẳng $BC$. Ta chứng minh $h = b \sin C$. Xem @fig:law-area. Nếu $C$ nhọn, tam giác $AHC$ có góc vuông tại $H$, cạnh huyền $CA = b$ và góc $C$ tại $C$, nên $h = b \sin C$. Nếu $C = 90^\circ$ thì $H = C$ và $h = b = b \sin 90^\circ$. Nếu $C$ tù, $H$ nằm trên phần kéo dài của $BC$ về phía $C$. Tam giác $AHC$ có góc $180^\circ - C$ tại $C$, nên $h = b \sin(180^\circ - C) = b \sin C$ theo @prop:law-supplement. Trong mỗi trường hợp, diện tích là $\frac12 a h = \frac12 ab \sin C$. Hai dạng còn lại suy ra theo cùng cách, với các đường cao kẻ từ $B$ và từ $C$.
:::

::: figure fig:law-area {fig=s19-law-area width=1}
Đường cao $h$ kẻ từ $A$. (a) Nếu $C$ nhọn, chân $H$ nằm trên cạnh $CB$, và $h = b \sin C$. (b) Nếu $C$ tù, $H$ nằm trên phần kéo dài của $BC$, và $h = b \sin(180^\circ - C) = b \sin C$.
:::

Nói bằng lời: diện tích bằng một nửa tích của hai cạnh với sin của góc xen giữa chúng.

::: example ex:law-area (Hai cạnh và góc xen giữa)
Một tam giác có hai cạnh 7 và 10, và góc xen giữa chúng là $120^\circ$. Diện tích của nó là
$$ \frac12 \cdot 7 \cdot 10 \cdot \sin 120^\circ = 35 \cdot \frac{\sqrt3}{2} = \frac{35\sqrt3}{2} \approx 30.31 . $$
:::

::: example ex:law-octagon (Một bát giác đều)
Một bát giác đều có tám đỉnh nằm trên một đường tròn bán kính 1. Các đoạn thẳng nối tâm với các đỉnh chia nó thành tám tam giác. Mỗi tam giác có hai cạnh bằng 1 và góc xen giữa là $\frac{360^\circ}{8} = 45^\circ$. Vậy diện tích của bát giác là $8 \cdot \frac12 \sin 45^\circ = 4 \cdot \frac{\sqrt2}{2} = 2\sqrt2 \approx 2.83$. Hình tròn có diện tích $\pi \approx 3.14$, lớn hơn một chút.
:::

## Định lý sin

Ba dạng của diện tích bằng nhau. Sự kiện đơn giản này cho định lý thứ nhất.

::: theorem thm:law-sines (Định lý sin)
Trong mọi tam giác $ABC$,
$$ \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} . $$ {#eq:law-sines}
:::

::: proof
Theo @prop:law-area, $\frac12 bc \sin A = \frac12 ca \sin B = \frac12 ab \sin C$. Chia mỗi vế cho $\frac12 abc$. Ta được $\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$. Mọi số này đều dương, nên ta có thể lấy nghịch đảo.
:::

**Định lý sin** nói rằng các cạnh của một tam giác tỉ lệ với sin của các góc đối diện. Góc lớn hơn thì cạnh đối diện lớn hơn, như S16 đã chứng minh (@thm:iso-larger-side), nhưng các cạnh không tỉ lệ với các góc. Chúng tỉ lệ với sin của các góc.

::: example ex:law-asa (Hai góc và một cạnh)
Trong một tam giác, $A = 40^\circ$, $B = 65^\circ$ và $c = 12$. Tìm các cạnh còn lại.

Góc thứ ba là $C = 180^\circ - 40^\circ - 65^\circ = 75^\circ$. Theo định lý sin,
$$ a = \frac{c \sin A}{\sin C} = \frac{12 \sin 40^\circ}{\sin 75^\circ} \approx 7.99, \qquad b = \frac{c \sin B}{\sin C} = \frac{12 \sin 65^\circ}{\sin 75^\circ} \approx 11.26 . $$
:::

::: example ex:law-river (Chiều rộng của một con sông)
Hai điểm $A$ và $B$ trên một bờ sông cách nhau 200 m. Một cái cây $T$ đứng ở bờ bên kia. Các góc $TAB = 52^\circ$ và $TBA = 71^\circ$ được đo ở bờ bên này. Con sông rộng bao nhiêu?

Góc tại $T$ là $180^\circ - 52^\circ - 71^\circ = 57^\circ$. Theo định lý sin trong tam giác $ABT$, $AT = \frac{200 \sin 71^\circ}{\sin 57^\circ} \approx 225.48$ m. Chiều rộng là đường cao kẻ từ $T$ tới bờ. Như ở Chương 3, nó bằng $AT \sin 52^\circ \approx 177.68$ m.
:::

## Tỉ số chung và đường tròn ngoại tiếp

Tỉ số chung $\frac{a}{\sin A}$ có một ý nghĩa. Mỗi tam giác có một đường tròn ngoại tiếp, là đường tròn đi qua ba đỉnh của nó (@def:ctr-circumcentre). Gọi $R$ là bán kính của đường tròn này.

::: theorem thm:law-sines-circle (Tỉ số chung là đường kính)
Trong mọi tam giác $ABC$ có bán kính đường tròn ngoại tiếp $R$,
$$ \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R . $$
:::

::: proof
Theo @thm:law-sines, ta chỉ cần chứng minh $a = 2R \sin A$. Gọi $O$ là tâm đường tròn ngoại tiếp, và gọi $BD$ là đường kính đi qua $B$, nên $BD = 2R$ (@fig:law-circum).

Nếu $A = 90^\circ$ thì $BC$ là một đường kính (@cor:cir-semicircle), và $a = 2R = 2R \sin 90^\circ$.

Nếu $A \ne 90^\circ$ thì $D \ne C$, và góc $BCD$ chắn đường kính $BD$, nên nó là góc vuông (@cor:cir-semicircle). Trong tam giác vuông $BCD$, $a = BC = BD \sin \angle BDC = 2R \sin \angle BDC$.

Nếu $A$ và $D$ nằm cùng phía đối với $BC$, các góc $BAC$ và $BDC$ cùng chắn một cung, nên $\angle BDC = A$ (@cor:cir-same-arc). Nếu chúng nằm khác phía, $ABDC$ là một tứ giác nội tiếp, nên $\angle BDC = 180^\circ - A$ (@thm:cir-cyclic). Trong cả hai trường hợp, $\sin \angle BDC = \sin A$ theo @prop:law-supplement, và $a = 2R \sin A$.
:::

::: figure fig:law-circum {fig=s19-law-circum width=0.5}
Đường kính $BD$ của đường tròn ngoại tiếp. Góc $BCD$ là góc vuông, và góc tại $D$ bằng góc tại $A$. Vậy $a = 2R \sin A$.
:::

::: example ex:law-radius (Bán kính đường tròn ngoại tiếp)
Một tam giác có $a = 6$ và $A = 30^\circ$. Dù các yếu tố còn lại của nó là gì, bán kính đường tròn ngoại tiếp của nó là $R = \frac{a}{2 \sin A} = \frac{6}{2 \cdot \frac12} = 6$. Mọi tam giác như vậy đều nằm trong một đường tròn bán kính 6, và cạnh $a$ là một dây cung cố định của đường tròn đó.
:::

::: check chk:law-sines
1. Tìm diện tích của một tam giác có $b = 6$, $c = 9$ và $A = 150^\circ$.
2. Trong một tam giác, $A = 35^\circ$, $C = 100^\circ$ và $a = 10$. Tìm $b$.
3. Một tam giác có các góc $30^\circ$, $60^\circ$ và $90^\circ$ và bán kính đường tròn ngoại tiếp bằng 5. Tìm các cạnh của nó.
:::
