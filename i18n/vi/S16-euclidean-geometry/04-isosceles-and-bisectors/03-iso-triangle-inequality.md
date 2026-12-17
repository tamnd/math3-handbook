---
title: Bất đẳng thức tam giác
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/03-iso-triangle-inequality.md
source_hash: "1ed28831"
translator: agent
reviewed_by: ""
---

Trong S12, Chương 3, bạn đã dựng tam giác từ ba que, và bạn thấy rằng ba que dài 3 cm, 4 cm và 8 cm không khép lại thành một tam giác. Quy tắc là mỗi cạnh phải ngắn hơn tổng của hai cạnh kia. S12 gọi quy tắc này là bất đẳng thức tam giác và kiểm tra nó bằng thước và compa. Bây giờ ta chứng minh nó từ các tiên đề.

::: theorem thm:iso-triangle-inequality (Bất đẳng thức tam giác)
Trong mọi tam giác $ABC$,
$$ AB + BC > AC. $$ {#eq:iso-triangle-inequality}
Điều này đúng với mỗi cạnh: tổng của hai cạnh bất kỳ lớn hơn cạnh thứ ba.
:::

Chứng minh kéo dài cạnh $AB$ về phía $B$, như trong @fig:iso-triangle-inequality.

::: figure fig:iso-triangle-inequality {fig=s16-iso-triangle-inequality width=0.6}
Kéo dài $AB$ về phía $B$ đến $D$ với $BD = BC$. Khi đó $AD = AB + BC$, tam giác $BCD$ cân, và trong $\triangle ACD$ góc tại $C$ lớn hơn góc tại $D$.
:::

::: proof
Trên tia đối của tia $BA$, chọn điểm $D$ với $BD = BC$ (Tiên đề 2), như trong @fig:iso-triangle-inequality. Khi đó $B$ nằm giữa $A$ và $D$, nên $AD = AB + BD = AB + BC$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle BCD = \angle BDC$ | $BC = BD$, và @thm:cgr-base-angles trong $\triangle BCD$ |
| 2. $B$ nằm trong $\angle ACD$ | $B$ nằm giữa $A$ và $D$ |
| 3. $\angle ACD = \angle ACB + \angle BCD > \angle BCD$ | 2, và Tiên đề 4 (c) |
| 4. $\angle ACD > \angle ADC$ | 3 và 1, vì $\angle ADC = \angle BDC$ |
| 5. $AD > AC$ | 4, và @thm:iso-larger-side (b) trong $\triangle ACD$ |
| 6. $AB + BC > AC$ | 5, vì $AD = AB + BC$ |

Tên của các đỉnh có thể đặt tùy ý, nên cùng chứng minh này đúng cho mỗi cạnh.
:::

Bất đẳng thức là chặt vì $A$, $B$ và $C$ không thẳng hàng. Với ba điểm thẳng hàng, $AB + BC = AC$ khi $B$ nằm giữa $A$ và $C$, như trong Chương 1. Gộp lại, với ba điểm bất kỳ,
$$ AB + BC \ge AC, $$
và dấu bằng xảy ra khi và chỉ khi $B$ nằm trên đoạn thẳng $AC$. Đường ngắn nhất từ $A$ đến $C$ đi qua một điểm $B$ là đường mà $B$ nằm trên đoạn thẳng nối hai điểm đó.

::: corollary cor:iso-difference (Một cạnh lớn hơn hiệu của hai cạnh kia)
Trong mọi tam giác, $|AB - BC| < AC < AB + BC$.
:::

::: proof
Bất đẳng thức bên phải là @eq:iso-triangle-inequality. Với bất đẳng thức bên trái, áp dụng định lý cho hai cạnh còn lại: $AC + BC > AB$ cho $AB - BC < AC$, và $AC + AB > BC$ cho $BC - AB < AC$. Hai điều này nói rằng $|AB - BC| < AC$.
:::

::: example ex:iso-which-triangles (Ba độ dài nào tạo thành một tam giác?)
Chỉ cần so sánh độ dài lớn nhất với tổng của hai độ dài kia.

(a) 3, 4 và 8: $3 + 4 = 7 < 8$, nên không có tam giác như vậy.

(b) 5, 5 và 9: $5 + 5 = 10 > 9$, nên tam giác tồn tại. Nó là tam giác cân, và rất hẹp.

(c) 2, 3 và 5: $2 + 3 = 5$, không lớn hơn 5. Ba điểm sẽ thẳng hàng, nên không có tam giác.
:::

Tại sao chỉ cần kiểm tra độ dài lớn nhất? Nếu $c$ là số lớn nhất trong $a$, $b$, $c$ thì $a + c > b$ và $b + c > a$ đúng ngay, nên chỉ có $a + b > c$ là có thể sai. Điều kiện này cũng là đủ, tức là có một tam giác với các cạnh $a$, $b$, $c$ khi $a + b > c$. Để chứng minh điều đó, ta cần tiên đề của Chương 11 về việc hai đường tròn cắt nhau.

::: example ex:iso-third-side (Các giá trị có thể của cạnh thứ ba)
Hai cạnh của một tam giác là 4 cm và 9 cm. Theo @cor:iso-difference, cạnh thứ ba $x$ thỏa mãn $9 - 4 < x < 9 + 4$, tức là $5 < x < 13$. Nếu tam giác còn là tam giác cân thì $x$ bằng 4 hoặc 9, và chỉ $x = 9$ nằm giữa 5 và 13. Vậy cạnh thứ ba là 9 cm.
:::

::: example ex:iso-road-crossing (Một lối đi băng qua đường)
Hai ngôi làng $A$ và $B$ nằm ở hai phía khác nhau của một con đường thẳng $\ell$. Một lối đi đi từ $A$ đến một điểm $X$ của con đường rồi tiếp tục đến $B$. Điểm $X$ nào làm cho lối đi $AX + XB$ ngắn nhất? Theo Tiên đề 3 (b), đoạn thẳng $AB$ cắt $\ell$ tại một điểm $X_0$, và $AX_0 + X_0B = AB$. Với mọi điểm $X$ khác của $\ell$, ba điểm $A$, $X$, $B$ không thẳng hàng, vì đường thẳng $AB$ chỉ cắt $\ell$ tại $X_0$. Vậy $AX + XB > AB$ theo bất đẳng thức tam giác. Điểm tốt nhất là $X_0$, nơi đoạn thẳng $AB$ cắt con đường. Khi $A$ và $B$ nằm cùng phía đối với $\ell$, câu hỏi khó hơn; @exr:iso-heron-reflection giải quyết nó.
:::

::: pitfall pit:iso-straight-line-proof (Một chứng minh rằng đường thẳng là ngắn nhất)
“Đoạn thẳng $AC$ là đường ngắn nhất từ $A$ đến $C$, nên $AB + BC > AC$.” Lập luận này dùng chính điều nó phải chứng minh. Mệnh đề “một đoạn thẳng ngắn hơn một đường gấp khúc” chính là bất đẳng thức tam giác. Một chứng minh phải đi đến nó từ các tiên đề, như ở trên.
:::

::: check chk:iso-triangle-inequality
1. Có tam giác nào với các cạnh 6, 7 và 12 không? Với 6, 7 và 13 thì sao?
2. Hai cạnh của một tam giác là 7 và 3. Cạnh thứ ba có thể là những số tự nhiên nào?
3. Ba điểm $A$, $B$, $C$ có $AB = 4$, $BC = 6$ và $AC = 10$. Bạn có thể nói gì về chúng?
:::
