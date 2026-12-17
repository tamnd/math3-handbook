---
title: "Định lý côsin"
source: content/S19-trigonometry/04-sine-cosine-laws/03-law-cosines.md
source_hash: "b40aef12"
translator: agent
reviewed_by: ""
---

Định lý sin cần một góc và cạnh đối diện với nó. Ở cái hồ của @fig:law-opening, ta biết hai cạnh và góc xen giữa chúng, và không cạnh nào đối diện với một góc đã biết. Vì vậy không thể bắt đầu bằng định lý sin. Ta cần một định lý liên hệ ba cạnh với một góc.

## Định lý Pythagore với một số hạng hiệu chỉnh

::: theorem thm:law-cosines (Định lý côsin)
Trong mọi tam giác $ABC$,
$$ c^2 = a^2 + b^2 - 2ab \cos C . $$ {#eq:law-cosines}
Tương tự, $a^2 = b^2 + c^2 - 2bc \cos A$ và $b^2 = c^2 + a^2 - 2ca \cos B$.
:::

::: proof
Đặt tam giác vào một mặt phẳng tọa độ với $C$ tại gốc tọa độ và $B = (a, 0)$ trên chiều dương của trục $x$, và với $A$ ở phía trên trục $x$ (@fig:law-cosines). Góc $C$ có đỉnh tại gốc tọa độ, một cạnh dọc theo chiều dương của trục $x$, và điểm $A$ trên cạnh thứ hai của nó ở khoảng cách $b$. Vậy theo @def:law-obtuse, $\cos C = \frac{x}{b}$ và $\sin C = \frac{y}{b}$ với $A = (x, y)$. Tức là $A = (b \cos C, b \sin C)$. Điều này đúng khi góc $C$ nhọn, vuông hoặc tù. Theo công thức khoảng cách (@cor:pyt-distance),
$$ c^2 = (b \cos C - a)^2 + (b \sin C)^2 = b^2 \cos^2 C - 2ab \cos C + a^2 + b^2 \sin^2 C . $$
Vì $\cos^2 C + \sin^2 C = 1$, biểu thức này bằng $a^2 + b^2 - 2ab \cos C$.
:::

::: figure fig:law-cosines {fig=s19-law-cosines width=1}
Đỉnh $C$ tại gốc tọa độ và $B = (a, 0)$. Đỉnh $A$ là điểm $(b \cos C, b \sin C)$. (a) Khi góc $C$ nhọn, tọa độ thứ nhất của nó dương. (b) Khi góc $C$ tù, tọa độ đó âm.
:::

**Định lý côsin** chứa định lý Pythagore. Nếu $C = 90^\circ$ thì $\cos C = 0$ và $c^2 = a^2 + b^2$. Với các góc khác, số hạng $-2ab \cos C$ hiệu chỉnh tổng $a^2 + b^2$. Nếu $C$ nhọn thì $\cos C > 0$, và $c^2$ nhỏ hơn $a^2 + b^2$. Nếu $C$ tù thì $\cos C < 0$, và $c^2$ lớn hơn $a^2 + b^2$. Đây là dấu hiệu của S16 cho tam giác nhọn, vuông và tù (@thm:pyt-acute-obtuse), giờ đây với một lượng chính xác.

::: example ex:law-lake (Băng qua hồ)
Trong @fig:law-opening, cho $a = CB = 320$ m, $b = CA = 250$ m và $C = 72^\circ$. Khi đó
$$ c^2 = 320^2 + 250^2 - 2 \cdot 320 \cdot 250 \cos 72^\circ \approx 102400 + 62500 - 49442.7 = 115457.3 , $$
nên khoảng cách băng qua hồ là $c \approx 339.8$ m.
:::

## Các góc từ ba cạnh

Giải @eq:law-cosines theo $\cos C$:

::: corollary cor:law-cos-angle (Các góc từ các cạnh)
Trong mọi tam giác $ABC$,
$$ \cos C = \frac{a^2 + b^2 - c^2}{2ab}, \qquad \cos A = \frac{b^2 + c^2 - a^2}{2bc}, \qquad \cos B = \frac{c^2 + a^2 - b^2}{2ca} . $$
:::

Theo @prop:law-cosine-fixes, côsin xác định góc. Vậy ba cạnh xác định ba góc, như trường hợp c.c.c của S16 đã hứa (@thm:cgr-sss). Giờ đây ta có thể tính chúng.

::: example ex:law-sss (Tam giác có các cạnh 4, 5 và 6)
Cho $a = 4$, $b = 5$ và $c = 6$. Khi đó
$$ \cos C = \frac{16 + 25 - 36}{40} = \frac18, \qquad \cos A = \frac{25 + 36 - 16}{60} = \frac34 . $$
Vậy $C \approx 82.82^\circ$ và $A \approx 41.41^\circ$, và $B = 180^\circ - A - C \approx 55.77^\circ$. Góc lớn nhất là góc nhọn, nên tam giác là tam giác nhọn. Hãy nhìn các con số: $C$ gấp đôi $A$. @exr:law-double chứng minh điều này.
:::

::: example ex:law-walk (Một hành trình trong một tam giác)
Trong @ex:hgt-two-legs, một người đi bộ đi 10 km theo phương vị $030^\circ$ tới $T$, rồi đi 6 km theo phương vị $110^\circ$ tới $E$. Tại $T$, phương vị quay về điểm xuất phát $S$ là $210^\circ$ (@prop:hgt-back), và phương vị tới $E$ là $110^\circ$. Vậy góc $STE$ bằng $210^\circ - 110^\circ = 100^\circ$. Theo định lý côsin,
$$ SE^2 = 10^2 + 6^2 - 2 \cdot 10 \cdot 6 \cos 100^\circ \approx 136 + 20.84 = 156.84 , $$
và $SE \approx 12.52$ km, như ở Chương 3. Ở đây côsin của góc tù là số âm, nên số hạng hiệu chỉnh được cộng vào $136$.
:::

::: pitfall pit:law-order (Tính theo đúng thứ tự)
Trong $a^2 + b^2 - 2ab \cos C$, hãy nhân trước khi trừ. Một lỗi thường gặp là tính $(a^2 + b^2 - 2ab) \cos C$. Hãy kiểm tra với $C = 90^\circ$: công thức đúng cho $a^2 + b^2$, còn công thức sai cho 0.
:::

::: check chk:law-cosines
1. Một tam giác có $b = 5$, $c = 8$ và $A = 60^\circ$. Tìm chính xác $a$.
2. Tìm góc lớn nhất của tam giác có các cạnh 7, 8 và 13.
3. Tam giác có các cạnh 6, 9 và 11 là tam giác nhọn, vuông hay tù?
:::
