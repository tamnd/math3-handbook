---
title: "Định lý đảo"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/04-pyt-converse.md
source_hash: "ad9f3e59"
translator: agent
reviewed_by: ""
---

Sợi dây ở đầu chương là một tam giác có các cạnh 3, 4 và 5, và $3^2 + 4^2 = 5^2$. Định lý Pythagore không nói rằng góc của nó là góc vuông. Định lý đi từ một góc vuông đến một đẳng thức, còn sợi dây cần chiều ngược lại, từ đẳng thức đến góc vuông. Một mệnh đề và mệnh đề đảo của nó là hai mệnh đề khác nhau (@pit:prf-converse-used), nên ta cần một chứng minh. Euclid đưa ra chứng minh này ở Mệnh đề 48 của Quyển I, ngay sau định lý [@heath1908].

::: theorem thm:pyt-converse (Định lý Pythagore đảo)
Cho tam giác $ABC$ có các cạnh $a = BC$, $b = CA$ và $c = AB$. Nếu $a^2 + b^2 = c^2$ thì góc tại $C$ là góc vuông.
:::

Chứng minh dựng một tam giác thứ hai mà ta biết là tam giác vuông, rồi chỉ ra rằng nó là một bản sao của tam giác thứ nhất (@fig:pyt-converse).

::: figure fig:pyt-converse {fig=s16-pyt-converse width=0.85}
(a) Một tam giác $ABC$ với $a^2 + b^2 = c^2$. (b) Tam giác vuông $DEF$ có hai cạnh góc vuông $FE = a$ và $FD = b$. Theo định lý Pythagore, cạnh huyền của nó bằng $c$, nên hai tam giác bằng nhau theo c.c.c.
:::

::: proof
Vẽ một góc vuông có đỉnh $F$ (Tiên đề 4), và trên hai cạnh của nó chọn các điểm $E$ và $D$ với $FE = a$ và $FD = b$ (Tiên đề 2), như trong @fig:pyt-converse (b).

| Khẳng định | Lý do |
| --- | --- |
| 1. $DE^2 = a^2 + b^2$ | định lý Pythagore (@thm:pyt-similar) trong $\triangle DEF$, vuông tại $F$ |
| 2. $DE^2 = c^2$ | 1, và đẳng thức đã cho $a^2 + b^2 = c^2$ |
| 3. $DE = c$ | 2, và cả hai độ dài đều dương |
| 4. $\triangle ABC \cong \triangle DEF$ | $BC = EF$, $CA = FD$, $AB = DE$, và c.c.c (@thm:cgr-sss) |
| 5. $\angle C = \angle F = 90^\circ$ | 4, các góc tương ứng của hai tam giác bằng nhau |
:::

Chứng minh dùng chính định lý, trong tam giác $DEF$. Đây không phải là lập luận vòng quanh: ta dùng định lý, đã được chứng minh, để chứng minh một mệnh đề khác, là mệnh đề đảo của nó.

::: example ex:pyt-rope (Sợi dây và những người thợ xây)
Sợi dây ở @fig:pyt-opening có các cạnh 3, 4 và 5, và $9 + 16 = 25$, nên theo @thm:pyt-converse góc đối diện với cạnh 5 là góc vuông. Một người thợ kiểm tra góc phòng đánh dấu 3 m trên một bức tường và 4 m trên bức tường kia. Nếu hai dấu cách nhau 5 m thì góc phòng là góc vuông. Nếu chúng cách nhau 5,1 m thì góc lớn hơn góc vuông, như định lý tiếp theo cho thấy. Với một công trình lớn, người thợ dùng một bội số: 6 m, 8 m và 10 m, hay 9 m, 12 m và 15 m.
:::

## Nhọn hay tù

Định lý và định lý đảo của nó nói rằng: góc tại $C$ là góc vuông khi và chỉ khi $c^2 = a^2 + b^2$. Khi góc không vuông, độ lớn của $c^2$ cho ta biết thêm. Chứng minh kẻ đường vuông góc từ $A$ đến đường thẳng $BC$, như trong @fig:pyt-acute-obtuse.

::: theorem thm:pyt-acute-obtuse (Nhọn, vuông hay tù)
Trong tam giác $ABC$ có các cạnh $a = BC$, $b = CA$ và $c = AB$:

(a) nếu $\angle C$ nhọn thì $c^2 < a^2 + b^2$;

(b) nếu $\angle C$ tù thì $c^2 > a^2 + b^2$.

Do đó góc tại $C$ nhọn, vuông hay tù khi và chỉ khi $c^2$ lần lượt nhỏ hơn, bằng hay lớn hơn $a^2 + b^2$.
:::

::: figure fig:pyt-acute-obtuse {fig=s16-pyt-acute-obtuse width=0.95}
Chân $H$ của đường vuông góc kẻ từ $A$ đến đường thẳng $BC$, với $x = CH$. (a) Nếu $\angle C$ nhọn, $H$ nằm trên tia $CB$. (b) Nếu $\angle C$ tù, $H$ nằm trên tia đối của tia $CB$.
:::

::: proof
Gọi $H$ là chân đường vuông góc kẻ từ $A$ đến đường thẳng $BC$, đặt $x = CH$ và $y = AH$. Vì $\angle C$ không phải góc vuông nên $H \ne C$, do đó $x > 0$. Theo định lý Pythagore trong tam giác vuông $ACH$, $b^2 = x^2 + y^2$.

(b) Cho $\angle C$ tù, như trong @fig:pyt-acute-obtuse (b). Nếu $H$ nằm trên tia $CB$ thì tam giác $ACH$ có một góc tù tại $C$ và một góc vuông tại $H$, trái với tổng các góc. Vậy $H$ nằm trên tia đối của tia $CB$, và $C$ nằm giữa $H$ và $B$, nên $HB = x + a$. Trong tam giác vuông $AHB$,
$$ c^2 = y^2 + (x + a)^2 = (x^2 + y^2) + a^2 + 2ax = a^2 + b^2 + 2ax > a^2 + b^2 . $$

(a) Cho $\angle C$ nhọn, như trong @fig:pyt-acute-obtuse (a). Nếu $H$ nằm trên tia đối của tia $CB$ thì góc $\angle ACH$ kề bù với $\angle ACB$ và là góc tù, điều này không thể xảy ra trong tam giác vuông $ACH$. Vậy $H$ nằm trên tia $CB$, và $HB = |a - x|$. Nếu $H = B$ thì $c = y$ và công thức dưới đây vẫn đúng. Trong tam giác vuông $AHB$,
$$ c^2 = y^2 + (a - x)^2 = (x^2 + y^2) + a^2 - 2ax = a^2 + b^2 - 2ax < a^2 + b^2 . $$

Về câu cuối: ba trường hợp của góc loại trừ lẫn nhau, và ba trường hợp của các số cũng vậy. Mỗi trường hợp của góc cho một trường hợp của các số, theo (a), theo (b) và theo @thm:pyt-similar, nên mỗi trường hợp của các số đến từ đúng một trường hợp của góc.
:::

Hai công thức $c^2 = a^2 + b^2 \pm 2ax$ cho thấy $c^2$ cách $a^2 + b^2$ bao xa. Trong S19, độ dài $x$ trở thành $b$ nhân với côsin của góc tại $C$, và hai công thức hợp thành một công thức chung cho mọi tam giác: định lý côsin.

::: example ex:pyt-classify (Tam giác loại nào)
Một tam giác có các cạnh 7, 8 và 11. Chỉ cạnh lớn nhất mới có thể đối diện với một góc vuông hay một góc tù (@thm:iso-larger-side), nên ta so sánh $11^2 = 121$ với $7^2 + 8^2 = 113$. Vì $121 > 113$, góc đối diện với cạnh 11 là góc tù. Một tam giác có các cạnh 6, 7 và 9 có $81 < 36 + 49 = 85$, nên góc lớn nhất của nó là góc nhọn, và tam giác là tam giác nhọn.
:::

::: pitfall pit:pyt-largest-side (Hãy thử với cạnh lớn nhất)
Để kiểm tra một tam giác có vuông hay không, hãy đặt cạnh lớn nhất vào vị trí của $c$. Các cạnh 5, 12 và 13 cho $5^2 + 13^2 = 194 \ne 144 = 12^2$. Điều này chỉ chứng minh rằng góc đối diện với cạnh 12 không vuông. Thật ra nó là góc nhọn. Phép thử với cạnh lớn nhất, $25 + 144 = 169 = 13^2$, cho thấy tam giác có một góc vuông đối diện với cạnh 13.
:::

::: check chk:pyt-converse
1. Bộ ba nào sau đây là ba cạnh của một tam giác vuông: (8; 15; 17), (6; 9; 11), (1,5; 2; 2,5), (1; 1; $\sqrt2$)?
2. Phân loại các tam giác có các cạnh 4, 5, 6 và 4, 5, 7 thành tam giác nhọn hay tam giác tù.
3. Trong chứng minh của @thm:pyt-converse, đẳng thức đã cho $a^2 + b^2 = c^2$ được dùng ở đâu?
:::
