---
title: Lời giải
source: content/S19-trigonometry/02-special-angles/solutions.md
source_hash: "b2e03533"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spa-values
1. Xem bảng ở Mục 1. Trong nửa hình vuông, hai cạnh góc vuông đều bằng 1 và cạnh huyền bằng $\sqrt2$. Trong nửa tam giác đều, các cạnh góc vuông là 1 và $\sqrt3$ và cạnh huyền bằng 2.
2. $\sin A = \frac{1}{\sqrt2} = \frac{\sqrt2}{2}$, nên $A = 45^\circ$. $\tan B = \frac{\sqrt3}{3} = \tan 30^\circ$, nên $B = 30^\circ$.
3. $\cos 30^\circ = \frac{\sqrt3}{2} \approx 0.866$ lớn hơn $\sin 30^\circ = \frac12$. Với @prop:rtt-increasing: $\cos 30^\circ = \sin 60^\circ$, và $\sin 60^\circ > \sin 30^\circ$.
:::

::: answer chk:spa-exact
1. $\frac34 + \frac12 - 1 = \frac14$.
2. $\dfrac{2(\sqrt3 + 1)}{(\sqrt3 - 1)(\sqrt3 + 1)} = \dfrac{2(\sqrt3 + 1)}{2} = \sqrt3 + 1$.
3. Cả hai cạnh góc vuông đều bằng $8 \cdot \frac{\sqrt2}{2} = 4\sqrt2$, và diện tích là $\frac12 (4\sqrt2)^2 = 16$.
4. Vế trái là $\cos 60^\circ = \frac12$. Vế phải là $\sqrt3 - 1 \approx 0.732$. Hai vế khác nhau, nên công thức sai.
:::

::: answer chk:spa-half
1. Góc $A$ đối diện cạnh 3 có $\sin A = \frac35$ và $\cos A = \frac45$. Vậy $\tan \frac{A}{2} = \frac{3/5}{1 + 4/5} = \frac{3}{9} = \frac13$.
2. $(2 + \sqrt3)(2 - \sqrt3) = 4 - 3 = 1$. Tích phải bằng 1 vì $\tan(90^\circ - A) = \frac{1}{\tan A}$ (@prop:rtt-complement).
3. Không. $\sin 15^\circ \approx 0.2588$, còn một nửa của $\sin 30^\circ$ là $0.25$. Chúng gần nhau nhưng không bằng nhau. Sin không tỉ lệ với góc.
:::

::: answer chk:spa-golden
1. Hai góc ở đáy bằng nhau (@thm:cgr-base-angles), và tổng ba góc bằng $180^\circ$. Vậy mỗi góc ở đáy bằng $\frac{180^\circ - 36^\circ}{2} = 72^\circ$.
2. $\cos^2 36^\circ = \frac{(\sqrt5 + 1)^2}{16} = \frac{6 + 2\sqrt5}{16} = \frac{3 + \sqrt5}{8}$. Ngoài ra $\frac{1 + \cos 72^\circ}{2} = \frac12 \left(1 + \frac{\sqrt5 - 1}{4}\right) = \frac{3 + \sqrt5}{8}$. Hai giá trị bằng nhau.
3. $10 \cdot \frac{1 + \sqrt5}{2} \approx 16.18$ cm, nên khoảng 16,2 cm.
:::

## Bài tập

::: solution exr:spa-evaluate
(a) $2 \cdot \frac12 + 1 = 2$. (b) $\frac34 - \frac14 = \frac12$. (c) $\sqrt3 \cdot \frac{\sqrt3}{3} = 1$. (d) $\frac{\sqrt2}{2} \cdot \frac{\sqrt2}{2} = \frac12$.
:::

::: solution exr:spa-find-angle
(a) $\sin A = \frac{\sqrt3}{2}$, nên $A = 60^\circ$. (b) $A = 45^\circ$. (c) $\cos A = \frac12$, nên $A = 60^\circ$. (d) $\tan^2 A = \frac13$ và $\tan A > 0$, nên $\tan A = \frac{1}{\sqrt3}$ và $A = 30^\circ$. Mỗi đáp số là duy nhất, theo @cor:rtt-one-angle.
:::

::: solution exr:spa-sides
(a) Các cạnh góc vuông là $12 \sin 30^\circ = 6$ và $12 \cos 30^\circ = 6\sqrt3$.

(b) Cạnh góc vuông đối diện là $5 \tan 60^\circ = 5\sqrt3$, và cạnh huyền là $\frac{5}{\cos 60^\circ} = 10$.

(c) Cạnh góc vuông còn lại cũng bằng 7, vì tam giác là nửa hình vuông. Cạnh huyền là $7\sqrt2$.
:::

::: solution exr:spa-rationalize
(a) $\frac{1}{\sqrt3} = \frac{\sqrt3}{3}$. (b) $\frac{2}{\sqrt2} = \sqrt2$. (c) $1 - \frac{\sqrt3}{3} = \frac{3 - \sqrt3}{3}$, nên số đó là $\frac{3}{3 - \sqrt3} = \frac{3(3 + \sqrt3)}{9 - 3} = \frac{3 + \sqrt3}{2}$.
:::

::: solution exr:spa-equilateral
Đường cao chia tam giác thành hai tam giác vuông có cạnh huyền $a$ và góc $60^\circ$ ở đáy. Chiều cao là cạnh đối của $60^\circ$, nên nó bằng $a \sin 60^\circ = \frac{\sqrt3}{2} a$. Diện tích là $\frac12 \cdot a \cdot \frac{\sqrt3}{2} a = \frac{\sqrt3}{4} a^2$. Với $a = 6$: chiều cao là $3\sqrt3 \approx 5.20$ và diện tích là $9\sqrt3 \approx 15.59$.
:::

::: solution exr:spa-check-table
Với $30^\circ$: $\frac14 + \frac34 = 1$, và $\frac{1/2}{\sqrt3/2} = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}$. Với $45^\circ$: $\frac24 + \frac24 = 1$, và $\frac{\sqrt2/2}{\sqrt2/2} = 1$. Với $60^\circ$: $\frac34 + \frac14 = 1$, và $\frac{\sqrt3/2}{1/2} = \sqrt3$.
:::

::: solution exr:spa-ladder
Chân thang cách tường $6 \cos 60^\circ = 3$ m. Thang lên tới độ cao $6 \sin 60^\circ = 3\sqrt3 \approx 5.20$ m.
:::

::: solution exr:spa-rhombus
Đường chéo ngắn chia hình thoi thành hai tam giác có hai cạnh bằng 4 và góc $60^\circ$ xen giữa. Các góc còn lại của chúng cũng bằng $60^\circ$, nên chúng là tam giác đều, và đường chéo ngắn bằng 4. Đường chéo dài bằng hai chiều cao của các tam giác này, $2 \cdot 4 \sin 60^\circ = 4\sqrt3$. Diện tích bằng diện tích của hai tam giác đều cạnh 4. Theo @exr:spa-equilateral, nó bằng $2 \cdot \frac{\sqrt3}{4} \cdot 16 = 8\sqrt3$.
:::

::: solution exr:spa-trapezoid
Hạ các đường cao từ hai đầu mút của cạnh ngắn. Chúng cắt ra hai tam giác vuông, mỗi tam giác có cạnh góc vuông $\frac{10 - 4}{2} = 3$ nằm trên cạnh dài và góc $60^\circ$. Cạnh bên là $\frac{3}{\cos 60^\circ} = 6$, và chiều cao là $3 \tan 60^\circ = 3\sqrt3$. Diện tích là $\frac{10 + 4}{2} \cdot 3\sqrt3 = 21\sqrt3$.
:::

::: solution exr:spa-test-formula
(a) Với $A = 30^\circ$: $\cos 60^\circ = \frac12$ và $\cos^2 30^\circ - \sin^2 30^\circ = \frac34 - \frac14 = \frac12$. Công thức vượt qua phép thử, và Chương 10 chứng minh nó.

(b) Với $A = 30^\circ$: $\tan 60^\circ = \sqrt3 \approx 1.732$, nhưng $2 \tan 30^\circ \approx 1.155$. Sai.

(c) Với $A = 45^\circ$: $\frac{\sqrt2}{2} + \frac{\sqrt2}{2} = \sqrt2 \ne 1$. Sai.
:::

::: solution exr:spa-seventy-five
Theo @prop:spa-fifteen, $\sin 75^\circ = \cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$ và $\cos 75^\circ = \sin 15^\circ = \frac{\sqrt6 - \sqrt2}{4}$. Vậy biểu thức bằng
$$ \frac{(\sqrt6 + \sqrt2)^2 + (\sqrt6 - \sqrt2)^2}{16} = \frac{(8 + 4\sqrt3) + (8 - 4\sqrt3)}{16} = 1 . $$
Chương 9 cho thấy đây là $\sin(75^\circ + 15^\circ)$.
:::

::: solution exr:spa-octagon
Bát giác gồm 8 tam giác cân có hai cạnh bên bằng 1 và góc $45^\circ$ ở tâm. Theo @exr:rtt-chord, cạnh là $2 \sin 22.5^\circ = \sqrt{2 - \sqrt2} \approx 0.765$, nhờ @eq:spa-sin-22. Lấy một cạnh bên làm cạnh đáy của một tam giác. Chiều cao của nó là $\sin 45^\circ = \frac{\sqrt2}{2}$, nên diện tích một tam giác là $\frac{\sqrt2}{4}$. Diện tích của bát giác là $8 \cdot \frac{\sqrt2}{4} = 2\sqrt2 \approx 2.828$. Số này nhỏ hơn $\pi \approx 3.142$, và nhỏ hơn diện tích 3 của đa giác 12 cạnh.
:::

::: solution exr:spa-order
$\cos 15^\circ$ nằm giữa 0 và 1, và $\tan 15^\circ = \frac{\sin 15^\circ}{\cos 15^\circ}$. Chia cho một số nhỏ hơn 1 làm một số dương lớn hơn, nên $\sin 15^\circ < \tan 15^\circ$. Tiếp theo, $\tan 15^\circ = 2 - \sqrt3 < 2 - 1.7 = 0.3$, và $\cos 15^\circ > \cos 30^\circ = \frac{\sqrt3}{2} > 0.8$ theo @prop:rtt-increasing. Cuối cùng, $\cos 15^\circ < 1 < 2 + \sqrt3 = \tan 75^\circ$.
:::

::: solution exr:spa-product
$\sin 18^\circ \cdot \cos 36^\circ = \frac{\sqrt5 - 1}{4} \cdot \frac{\sqrt5 + 1}{4} = \frac{5 - 1}{16} = \frac14$, theo @cor:spa-golden-values.
:::

::: hint exr:spa-twenty-two
Tìm $\sin^2 22.5^\circ = \frac{1}{4 + 2\sqrt2}$ từ tam giác $DCB$ của @fig:spa-fifteen (b), rồi trục căn thức ở mẫu. Sau đó dùng $\cos^2 = 1 - \sin^2$.
:::

::: solution exr:spa-twenty-two
Trong tam giác $DCB$ của @fig:spa-fifteen (b), cạnh đối của $22.5^\circ$ bằng 1 và cạnh huyền bằng $\sqrt{4 + 2\sqrt2}$. Vậy
$$ \sin^2 22.5^\circ = \frac{1}{4 + 2\sqrt2} = \frac{4 - 2\sqrt2}{16 - 8} = \frac{2 - \sqrt2}{4} . $$
Khi đó $\cos^2 22.5^\circ = 1 - \frac{2 - \sqrt2}{4} = \frac{2 + \sqrt2}{4}$. Cả hai tỉ số đều dương, nên ta lấy các căn dương: $\sin 22.5^\circ = \frac{\sqrt{2 - \sqrt2}}{2}$ và $\cos 22.5^\circ = \frac{\sqrt{2 + \sqrt2}}{2}$.
:::

::: hint exr:spa-half-cos
Với $AB = 1$, các cạnh góc vuông là $BC = \sin A$ và $AC = \cos A$, và $DC = 1 + \cos A$. Hãy dùng $\sin^2 A = 1 - \cos^2 A = (1 - \cos A)(1 + \cos A)$.
:::

::: solution exr:spa-half-cos
(a) $DB^2 = BC^2 + DC^2 = \sin^2 A + (1 + \cos A)^2 = \sin^2 A + \cos^2 A + 1 + 2 \cos A = 2 + 2 \cos A$.

(b) Trong tam giác $DCB$, $\cos \frac{A}{2} = \frac{DC}{DB}$, nên
$$ \cos^2 \frac{A}{2} = \frac{(1 + \cos A)^2}{2(1 + \cos A)} = \frac{1 + \cos A}{2} . $$
Tương tự, $\sin^2 \frac{A}{2} = \frac{BC^2}{DB^2} = \frac{(1 - \cos A)(1 + \cos A)}{2(1 + \cos A)} = \frac{1 - \cos A}{2}$. Các tỉ số đều dương, nên ta lấy các căn dương.

(c) Với $A = 22.5^\circ$ và @eq:spa-sin-22,
$$ \cos 11.25^\circ = \sqrt{\frac{1 + \frac12\sqrt{2 + \sqrt2}}{2}} = \frac{\sqrt{2 + \sqrt{2 + \sqrt2}}}{2} . $$
Nếu $\cos A = \frac{\sqrt{u}}{2}$ thì (b) cho $\cos \frac{A}{2} = \sqrt{\frac{2 + \sqrt u}{4}} = \frac{\sqrt{2 + \sqrt u}}{2}$. Vậy mỗi lần chia đôi đặt căn cũ vào bên trong một căn mới.
:::

::: hint exr:spa-star
Mỗi góc của ngũ giác bằng $108^\circ$, và $\angle ABE = \angle BCA = 36^\circ$ như trong @ex:spa-pentagon. Hãy tìm các góc của tam giác $BCP$.
:::

::: solution exr:spa-star
(a) Tam giác $ABE$ cân với góc ở đỉnh $108^\circ$ tại $A$, nên $\angle ABE = 36^\circ$. Khi đó $\angle PBC = 108^\circ - 36^\circ = 72^\circ$. Tương tự, $\angle BCP = \angle BCA = 36^\circ$. Vậy $\angle BPC = 180^\circ - 72^\circ - 36^\circ = 72^\circ$. Các góc tại $B$ và tại $P$ bằng nhau, nên $CP = CB = 1$ (@thm:iso-converse).

(b) Theo @ex:spa-pentagon, $AC = \frac{1 + \sqrt5}{2}$. Vậy $AP = AC - CP = \frac{\sqrt5 - 1}{2} \approx 0.618$.

(c) Đường chéo $BD$ cắt $AC$ tại một điểm $Q$. Phép đối xứng qua đường thẳng đi qua $B$ và tâm của ngũ giác đổi chỗ $A$ với $C$, và đổi chỗ các đường chéo $BE$ với $BD$. Vậy $AQ = CP = 1$, và $Q$ nằm giữa $P$ và $C$. Cạnh của ngũ giác nhỏ là
$$ PQ = AC - AP - QC = \frac{1 + \sqrt5}{2} - 2 \cdot \frac{\sqrt5 - 1}{2} = \frac{3 - \sqrt5}{2} \approx 0.382 . $$
:::

::: hint exr:spa-double
Thay $c = \frac{\sqrt5 + 1}{4}$ vào phương trình rồi khai triển. Với (b), dùng giá trị của $c^2$ từ @chk:spa-golden.
:::

::: solution exr:spa-double
(a) $c^2 = \frac{6 + 2\sqrt5}{16}$, nên $4c^2 = \frac{3 + \sqrt5}{2}$ và $2c = \frac{\sqrt5 + 1}{2}$. Khi đó $4c^2 - 2c - 1 = \frac{3 + \sqrt5 - \sqrt5 - 1}{2} - 1 = 0$.

(b) $2c^2 - 1 = \frac{3 + \sqrt5}{4} - 1 = \frac{\sqrt5 - 1}{4} = \cos 72^\circ$, theo @cor:spa-golden-values.
:::

::: hint exr:spa-irrational
Giả sử $\sin 15^\circ = r$ với $r$ hữu tỉ. Nhân với 4 rồi bình phương cả hai vế.
:::

::: solution exr:spa-irrational
Giả sử $\sin 15^\circ = r$ là số hữu tỉ. Khi đó $\sqrt6 - \sqrt2 = 4r$. Bình phương cả hai vế: $8 - 2\sqrt{12} = 16r^2$, tức là $8 - 4\sqrt3 = 16r^2$. Vậy $\sqrt3 = \frac{8 - 16r^2}{4} = 2 - 4r^2$, là một số hữu tỉ. Điều này sai, nên $\sin 15^\circ$ là số vô tỉ.
:::

::: hint exr:spa-euclid
Nối tâm với hai đỉnh kề nhau của mỗi đa giác. Các góc ở tâm là $72^\circ$, $60^\circ$ và $36^\circ$. Hãy dùng @exr:rtt-chord và @thm:spa-golden.
:::

::: solution exr:spa-euclid
(a) Với lục giác, góc ở tâm bằng $60^\circ$. Tam giác có hai cạnh bên bằng 1 và góc $60^\circ$ xen giữa là tam giác đều, như trong @ex:spa-hexagon, nên $h = 1$. Với thập giác, góc ở tâm bằng $36^\circ$. Tam giác đó là một tam giác vàng có hai cạnh bên bằng 1, nên $t = \frac{\sqrt5 - 1}{2}$ theo @thm:spa-golden.

(b) Với ngũ giác, góc ở tâm bằng $72^\circ$. Theo @exr:rtt-chord, $p = 2 \sin 36^\circ$. Với $\sin^2 36^\circ = \frac{10 - 2\sqrt5}{16}$ từ Mục 4, $p^2 = \frac{10 - 2\sqrt5}{4}$.

(c) $h^2 + t^2 = 1 + \frac{6 - 2\sqrt5}{4} = \frac{10 - 2\sqrt5}{4} = p^2$. Theo định lý Pythagore đảo (@thm:pyt-converse), một tam giác có các cạnh $h$, $t$ và $p$ có một góc vuông đối diện với $p$. Đây là Mệnh đề 10 của Quyển XIII trong bộ Cơ sở của Euclid, nơi nó được dùng để dựng khối hai mươi mặt đều.
:::
