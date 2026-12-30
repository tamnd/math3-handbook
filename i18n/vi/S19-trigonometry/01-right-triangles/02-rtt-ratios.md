---
title: "Sin, côsin và tang"
source: content/S19-trigonometry/01-right-triangles/02-rtt-ratios.md
source_hash: "445a1b5e"
translator: agent
reviewed_by: ""
---

Tam giác vuông có hai cạnh góc vuông 3 và 4 thì có cạnh huyền 5. Hãy xét góc nhọn nhỏ hơn $A$ của nó, góc đối diện với cạnh góc vuông 3. Ba tỉ số của @thm:rtt-ratios là $\frac{3}{5}$, $\frac{4}{5}$ và $\frac{3}{4}$, và mọi tam giác vuông có góc $A$ đều có cùng ba tỉ số đó. Các tỉ số này là những con số thuộc về góc, nên chúng xứng đáng có tên riêng.

## Ba tỉ số

::: definition def:rtt-trig (Sin, côsin và tang của một góc nhọn)
Cho $A$ là một góc nhọn của một tam giác vuông. Khi đó
$$ \sin A = \frac{\text{cạnh đối}}{\text{cạnh huyền}}, \qquad \cos A = \frac{\text{cạnh kề}}{\text{cạnh huyền}}, \qquad \tan A = \frac{\text{cạnh đối}}{\text{cạnh kề}} . $$
Ta đọc $\sin A$ là “sin $A$”, $\cos A$ là “côsin $A$” và $\tan A$ là “tang $A$”.
:::

Theo @thm:rtt-ratios, **sin**, **côsin** và **tang** của $A$ không phụ thuộc vào tam giác mà ta chọn. Mọi tam giác vuông có góc $A$ đều cho cùng ba số đó. Đó là lý do định nghĩa này hợp lệ: nó cho đúng một giá trị với mỗi góc nhọn.

Trong một tam giác $ABC$ vuông tại $C$ với các chữ cái quen thuộc $a$, $b$ và $c$,
$$ \sin A = \frac{a}{c}, \quad \cos A = \frac{b}{c}, \quad \tan A = \frac{a}{b}, \qquad \sin B = \frac{b}{c}, \quad \cos B = \frac{a}{c}, \quad \tan B = \frac{b}{a} . $$ {#eq:rtt-abc}

::: example ex:rtt-345 (Tam giác 3, 4, 5)
Trong tam giác vuông có hai cạnh góc vuông $a = 3$ và $b = 4$, cạnh huyền là $c = 5$. Theo @eq:rtt-abc, $\sin A = \frac35$, $\cos A = \frac45$ và $\tan A = \frac34$. Với góc nhọn còn lại, $\sin B = \frac45$, $\cos B = \frac35$ và $\tan B = \frac43$. Sin của góc này là côsin của góc kia. Mục 3 giải thích vì sao.
:::

## Giá trị từ máy tính cầm tay

Máy tính cầm tay cho ba tỉ số với mọi góc. Trước hết hãy đặt máy ở chế độ độ. Phần lớn máy tính hiện chữ DEG trên màn hình khi ở chế độ độ. Bảng dưới đây cho các giá trị với một số góc, làm tròn tới bốn chữ số.

| $A$ | $10^\circ$ | $20^\circ$ | $30^\circ$ | $40^\circ$ | $50^\circ$ | $60^\circ$ | $70^\circ$ | $80^\circ$ |
|---|---|---|---|---|---|---|---|---|
| $\sin A$ | 0,1736 | 0,3420 | 0,5000 | 0,6428 | 0,7660 | 0,8660 | 0,9397 | 0,9848 |
| $\cos A$ | 0,9848 | 0,9397 | 0,8660 | 0,7660 | 0,6428 | 0,5000 | 0,3420 | 0,1736 |
| $\tan A$ | 0,1763 | 0,3640 | 0,5774 | 0,8391 | 1,1918 | 1,7321 | 2,7475 | 5,6713 |

Máy tính không đo hình vẽ. Nó tính các giá trị bằng những công thức mà bạn sẽ gặp trong các cuốn sách sau. Hiện tại, giá trị của máy tính là một sự thật mà bạn có thể kiểm tra bằng một hình vẽ cẩn thận, như trong @ex:rtt-measure: máy tính cho $\tan 35^\circ \approx 0.7002$, và hình vẽ cho 0,70.

::: pitfall pit:rtt-sin-times (Sin không phải là một tích)
$\sin A$ là một số, sin của góc $A$. Nó không phải là “sin” nhân với $A$, và “sin” không kèm góc thì không có nghĩa gì. Vì vậy bạn không thể giản ước: $\frac{\sin A}{A}$ không phải là “sin”, và $\sin 2A$ không phải là $2 \sin A$. Ví dụ, $\sin 60^\circ \approx 0.866$, nhưng $2 \sin 30^\circ = 1$.
:::

## Tam giác có cạnh huyền bằng 1

Khi cạnh huyền bằng 1, định nghĩa trở nên ngắn gọn: cạnh đối là $\sin A$ và cạnh kề là $\cos A$. Với cạnh huyền $c$, tam giác lớn gấp $c$ lần, nên các cạnh góc vuông là $c \sin A$ và $c \cos A$. @fig:rtt-unit cho thấy cả hai tam giác. Ta dùng các độ dài này trong suốt cuốn sách.

::: figure fig:rtt-unit {fig=s19-rtt-unit width=1}
(a) Một tam giác vuông có cạnh huyền 1 và góc nhọn $A$ có các cạnh góc vuông $\sin A$ và $\cos A$. (b) Một tam giác vuông có cạnh huyền $c$ và góc $A$ có các cạnh góc vuông $c \sin A$ và $c \cos A$.
:::

Các quy tắc $\text{cạnh đối} = c \sin A$, $\text{cạnh kề} = c \cos A$ và $\text{cạnh đối} = \text{cạnh kề} \cdot \tan A$ chính là ba định nghĩa sau khi nhân ra.

## Ba tính chất của các tỉ số

Ta viết $\sin^2 A$ thay cho $(\sin A)^2$, và $\cos^2 A$ thay cho $(\cos A)^2$. Đây là quy ước của mọi sách về lượng giác.

::: proposition prop:rtt-basic (Ba tính chất)
Với mọi góc nhọn $A$:

(a) $0 < \sin A < 1$ và $0 < \cos A < 1$, và $\tan A > 0$;

(b) $\tan A = \dfrac{\sin A}{\cos A}$;

(c) $\sin^2 A + \cos^2 A = 1$.
:::

::: proof
Lấy một tam giác vuông có góc $A$, với các cạnh góc vuông $a$ và $b$ và cạnh huyền $c$. Cả ba độ dài đều dương, nên cả ba tỉ số đều dương. Theo định lý Pythagore (@thm:pyt-similar), $c^2 = a^2 + b^2 > a^2$, nên $c > a$ và $\sin A = \frac{a}{c} < 1$. Tương tự, $c > b$ và $\cos A < 1$. Điều này chứng minh (a).

Với (b), $\dfrac{\sin A}{\cos A} = \dfrac{a/c}{b/c} = \dfrac{a}{b} = \tan A$.

Với (c), $\sin^2 A + \cos^2 A = \dfrac{a^2}{c^2} + \dfrac{b^2}{c^2} = \dfrac{a^2 + b^2}{c^2} = 1$, cũng theo định lý Pythagore.
:::

Tang không bị chặn trên: $\tan 80^\circ \approx 5.67$, và tang của một góc gần $90^\circ$ còn lớn hơn nữa. Đẳng thức (c) là định lý Pythagore cho tam giác có cạnh huyền 1 trong @fig:rtt-unit. Chương 8 chứng minh nó với mọi góc.

## Một tỉ số cho hai tỉ số còn lại

Theo @prop:rtt-basic, một trong ba tỉ số xác định hai tỉ số còn lại.

::: example ex:rtt-from-sine (Từ sin đến côsin và tang)
Một góc nhọn $A$ có $\sin A = \frac{5}{13}$. Tìm $\cos A$ và $\tan A$.

Theo (c), $\cos^2 A = 1 - \frac{25}{169} = \frac{144}{169}$. Côsin dương, nên $\cos A = \frac{12}{13}$. Theo (b), $\tan A = \frac{5/13}{12/13} = \frac{5}{12}$.

Cách thứ hai: vẽ một tam giác vuông có cạnh đối 5 và cạnh huyền 13. Định lý Pythagore cho cạnh kề $\sqrt{169 - 25} = 12$, và các định nghĩa cho cùng các đáp số.
:::

::: check chk:rtt-ratios
1. Một tam giác vuông có hai cạnh góc vuông 8 và 15. Tìm sin, côsin và tang của góc đối diện với cạnh góc vuông 8.
2. Một góc nhọn có $\cos A = 0.6$. Tìm $\sin A$ và $\tan A$.
3. Một góc nhọn có thể có $\tan A = 3$ không? Nó có thể có $\sin A = 1.2$ không? Nêu lý do.
:::
