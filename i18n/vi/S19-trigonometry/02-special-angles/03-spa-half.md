---
title: "Góc chia đôi: 15° và 22,5°"
source: content/S19-trigonometry/02-special-angles/03-spa-half.md
source_hash: "3b5b3785"
translator: agent
reviewed_by: ""
---

Ta đã biết các tỉ số của $30^\circ$ và $45^\circ$. Ta có thể tìm các tỉ số của một nửa các góc này không? Công cụ là một tam giác cân. Nó biến một góc của một tam giác vuông thành một góc bằng một nửa, và nó giữ mọi độ dài ở dạng chính xác.

## Chia đôi một góc bằng một tam giác cân

::: lemma lem:spa-half (Chia đôi một góc)
Cho $ABC$ là một tam giác vuông tại $C$ có góc nhọn $A$. Kéo dài cạnh góc vuông $CA$ về phía $A$ tới một điểm $D$ sao cho $AD = AB$. Khi đó $\angle ADB = \frac{A}{2}$, và
$$ \tan \frac{A}{2} = \frac{BC}{AB + AC} = \frac{\sin A}{1 + \cos A} . $$
:::

::: proof
Tam giác $ABD$ có $AD = AB$, nên hai góc ở đáy tại $D$ và tại $B$ bằng nhau (@thm:cgr-base-angles). Góc $BAC$ là một góc ngoài của tam giác $ABD$, nên nó bằng tổng hai góc trong không kề với nó (@cor:pll-exterior-angle). Vậy $A = 2 \angle ADB$, và $\angle ADB = \frac{A}{2}$.

Tam giác $DCB$ vuông tại $C$ và có góc $\frac{A}{2}$ tại $D$. Cạnh đối của góc này là $BC$, và cạnh kề là $DC = DA + AC = AB + AC$. Điều này cho dạng thứ nhất của $\tan \frac{A}{2}$. Chia cả tử và mẫu cho $AB$, và dùng $\frac{BC}{AB} = \sin A$ và $\frac{AC}{AB} = \cos A$. Điều này cho dạng thứ hai.
:::

Dạng thứ hai là quy tắc của @exr:rtt-half-tangent, mà bạn đã chứng minh ở đó bằng định lý đường phân giác. Đây là một chứng minh thứ hai, không dùng đường phân giác. @fig:spa-fifteen cho thấy cách dựng với các góc $30^\circ$ và $45^\circ$.

::: figure fig:spa-fifteen {fig=s19-spa-fifteen width=1}
(a) Tam giác có các góc $30^\circ$ và $60^\circ$, cạnh góc vuông $BC = 1$ và cạnh huyền $AB = 2$. Cạnh góc vuông $CA$ được kéo dài thêm $AD = 2$, và góc tại $D$ bằng $15^\circ$. (b) Cùng cách dựng với nửa hình vuông, hai cạnh góc vuông bằng 1 và cạnh huyền $\sqrt2$. Góc tại $D$ bằng $22.5^\circ$.
:::

## Các góc 15° và 75°

Dùng @lem:spa-half với nửa tam giác đều, như trong @fig:spa-fifteen (a). Khi đó $BC = 1$, $AC = \sqrt3$ và $AB = AD = 2$, nên $DC = 2 + \sqrt3$. Cạnh huyền $DB$ của tam giác $DCB$ có từ định lý Pythagore:
$$ DB^2 = 1^2 + (2 + \sqrt3)^2 = 1 + 4 + 4\sqrt3 + 3 = 8 + 4\sqrt3 . $$
Căn này có một dạng đơn giản hơn. Vì $(\sqrt6 + \sqrt2)^2 = 6 + 2\sqrt{12} + 2 = 8 + 4\sqrt3$, và $\sqrt6 + \sqrt2$ dương, nên $DB = \sqrt6 + \sqrt2$.

::: proposition prop:spa-fifteen (Các tỉ số của 15° và 75°)
$$ \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{4}, \qquad \cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}, \qquad \tan 15^\circ = 2 - \sqrt3 . $$
Các tỉ số của $75^\circ$ là cùng các số đó, với sin và côsin đổi chỗ cho nhau, và $\tan 75^\circ = 2 + \sqrt3$.
:::

::: proof
Trong tam giác $DCB$, góc tại $D$ bằng $15^\circ$, cạnh đối bằng 1, cạnh kề bằng $2 + \sqrt3$ và cạnh huyền bằng $\sqrt6 + \sqrt2$. Vậy
$$ \tan 15^\circ = \frac{1}{2 + \sqrt3} = \frac{2 - \sqrt3}{(2 + \sqrt3)(2 - \sqrt3)} = \frac{2 - \sqrt3}{4 - 3} = 2 - \sqrt3, $$
và $\sin 15^\circ = \frac{1}{\sqrt6 + \sqrt2} = \frac{\sqrt6 - \sqrt2}{6 - 2} = \frac{\sqrt6 - \sqrt2}{4}$.

Với côsin, $\cos^2 15^\circ = 1 - \sin^2 15^\circ = 1 - \frac{8 - 4\sqrt3}{16} = \frac{8 + 4\sqrt3}{16}$, và đây là bình phương của $\frac{\sqrt6 + \sqrt2}{4}$. Côsin dương, nên $\cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$.

Góc $75^\circ$ là góc phụ với $15^\circ$, nên @prop:rtt-complement cho các tỉ số của nó. Đặc biệt, $\tan 75^\circ = \frac{1}{2 - \sqrt3} = 2 + \sqrt3$.
:::

Kiểm tra bằng máy tính cầm tay: $\frac{\sqrt6 - \sqrt2}{4} \approx \frac{2.4495 - 1.4142}{4} \approx 0.2588$, và $\sin 15^\circ \approx 0.2588$.

::: pitfall pit:spa-roots (Căn không tách được qua một tổng)
$\sqrt{8 + 4\sqrt3}$ không phải là $\sqrt8 + \sqrt{4\sqrt3}$, và $\sqrt{a + b}$ không phải là $\sqrt a + \sqrt b$ (@prop:surd-sum). Để kiểm tra một khẳng định như $\sqrt{8 + 4\sqrt3} = \sqrt6 + \sqrt2$, hãy bình phương vế phải rồi so sánh. Cả hai vế cũng phải dương.
:::

## Góc 22,5°

Cùng cách dựng với nửa hình vuông cho một nửa của $45^\circ$. Trong @fig:spa-fifteen (b), $BC = AC = 1$ và $AB = AD = \sqrt2$, nên $DC = 1 + \sqrt2$. Khi đó
$$ \tan 22.5^\circ = \frac{1}{1 + \sqrt2} = \frac{\sqrt2 - 1}{(\sqrt2 + 1)(\sqrt2 - 1)} = \sqrt2 - 1 \approx 0.4142 . $$ {#eq:spa-tan-22}
Cạnh huyền là $DB = \sqrt{1 + (1 + \sqrt2)^2} = \sqrt{4 + 2\sqrt2}$. Căn này không có dạng đơn giản hơn, và sin cùng côsin có dạng căn nằm trong căn:
$$ \sin 22.5^\circ = \frac{\sqrt{2 - \sqrt2}}{2}, \qquad \cos 22.5^\circ = \frac{\sqrt{2 + \sqrt2}}{2} . $$ {#eq:spa-sin-22}
@exr:spa-twenty-two yêu cầu bạn chứng minh chúng. Hãy so sánh chúng với $\cos 45^\circ = \frac{\sqrt2}{2}$: mỗi lần chia đôi thêm lại đặt thêm một căn vào bên trong. @exr:spa-half-cos giải thích vì sao.

## Đa giác đều mười hai cạnh

::: example ex:spa-dodecagon (Thập nhị giác đều)
Một đa giác đều 12 cạnh có các đỉnh nằm trên một đường tròn bán kính 1 và tâm $O$. Tìm cạnh, chu vi và diện tích của nó.

Nối $O$ với 12 đỉnh. Điều này chia đa giác thành 12 tam giác cân, mỗi tam giác có hai cạnh bên bằng 1 và góc $\frac{360^\circ}{12} = 30^\circ$ tại $O$. Theo @exr:rtt-chord, cạnh là $2 \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{2} \approx 0.5176$. Chu vi là $6(\sqrt6 - \sqrt2) \approx 6.212$.

Với diện tích của một tam giác $OPQ$, lấy $OP$ làm cạnh đáy. Chiều cao từ $Q$ tới đường thẳng $OP$ là cạnh góc vuông đối diện góc $30^\circ$ trong một tam giác vuông có cạnh huyền $OQ = 1$, nên nó bằng $\sin 30^\circ = \frac12$. Diện tích của một tam giác là $\frac12 \cdot 1 \cdot \frac12 = \frac14$, và diện tích của đa giác là $12 \cdot \frac14 = 3$.
:::

Đường tròn bán kính 1 có chu vi $2\pi \approx 6.283$ và diện tích $\pi \approx 3.142$. Đa giác 12 cạnh gần với đường tròn, nên chu vi và diện tích của nó gần với các số này. Archimedes đã tìm các cận của $\pi$ bằng những đa giác như vậy, và ông chia đôi góc hết lần này tới lần khác, tới 96 cạnh.

::: check chk:spa-half
1. Dùng @lem:spa-half với tam giác 3, 4, 5 để tìm tang của một nửa góc đối diện cạnh 3.
2. Tìm $\tan 75^\circ$ và $\tan 15^\circ$, và kiểm tra rằng tích của chúng bằng 1. Vì sao nó phải bằng 1?
3. $\sin 15^\circ$ có bằng một nửa $\sin 30^\circ$ không? Hãy so sánh các số thập phân.
:::
