---
title: "Khoảng cách giữa hai số"
source: content/S10-integers-and-rational-numbers/04-subtracting-integers/04-distance-between-numbers.md
source_hash: "cfe187a0"
translator: agent
reviewed_by: ""
---

Vào một ngày mùa đông, nhiệt độ thấp nhất ở một thị trấn là $-3$ °C, và nhiệt độ cao nhất là 5 °C. Bản tin thời tiết cho biết khoảng biến thiên nhiệt độ của ngày: số độ giữa nhiệt độ thấp nhất và nhiệt độ cao nhất. Khoảng biến thiên là 8 độ. Nhiệt độ nào đến trước không quan trọng. Một khoảng biến thiên là một khoảng cách, và một khoảng cách không bao giờ là số âm.

## Khoảng cách giữa hai số

Ở Chương 2, [[absolute-value-as-distance|giá trị tuyệt đối]] $\lvert a \rvert$ là khoảng cách từ 0 đến $a$. Bây giờ ta đo khoảng cách giữa hai số bất kỳ.

::: definition def:isb-distance (Khoảng cách giữa hai số) {lean="none: the school name for |a - b|; Mathlib has dist and abs_sub_comm"}
**Khoảng cách giữa hai số** $a$ và $b$ là số đơn vị từ $a$ đến $b$ trên trục số, tính cả các đơn vị trọn vẹn và các phần của đơn vị. Nó không bao giờ là số âm, và nó chỉ bằng 0 khi $a = b$.
:::

@fig:isb-distance cho thấy hai ví dụ. Khoảng cách giữa $-3$ và 5 là 8. Khoảng cách giữa $-7$ và $-2$ là 5.

::: figure fig:isb-distance {fig=s10-isb-distance width=1}
(a) Khoảng cách giữa $-3$ và 5 là 8 đơn vị. (b) Khoảng cách giữa $-7$ và $-2$ là 5 đơn vị.
:::

## Khoảng cách từ một hiệu

Hiệu $5 - (-3)$ là lần di chuyển từ $-3$ đến 5, tức là $+8$. Hiệu $-3 - 5$ là lần di chuyển từ 5 đến $-3$, tức là $-8$. @fig:isb-both-ways cho thấy hai lần di chuyển này. Chúng có cùng độ lớn, 8, và ngược hướng nhau.

::: figure fig:isb-both-ways {fig=s10-isb-both-ways width=1}
Lần di chuyển từ $-3$ đến 5 là $+8$, nên $5 - (-3) = 8$. Lần di chuyển từ 5 đến $-3$ là $-8$, nên $-3 - 5 = -8$. Hai hiệu là hai số đối nhau, và khoảng cách là 8.
:::

::: proposition prop:isb-opposite-differences (Hai thứ tự, hai số đối nhau)
Với hai số bất kỳ $a$ và $b$, các hiệu $a - b$ và $b - a$ là hai số đối nhau:
$$b - a = -(a - b).$$
:::

::: proof
Biến cả hai hiệu thành tổng: $a - b = a + (-b)$ và $b - a = b + (-a)$. Cộng chúng lại. Theo tính chất giao hoán và tính chất kết hợp, tổng là $(a + (-a)) + (b + (-b))$. Mỗi dấu ngoặc bằng 0, nên tổng bằng 0. Theo các bài tập cuối của Chương 3, hai số có tổng bằng 0 là hai số đối nhau. Vậy $b - a$ là số đối của $a - b$.
:::

::: proposition prop:isb-distance-abs (Khoảng cách là giá trị tuyệt đối của hiệu)
Với hai số bất kỳ $a$ và $b$, khoảng cách giữa chúng là
$$\lvert a - b \rvert = \lvert b - a \rvert.$$
:::

::: proof
Theo @prop:isb-move, hiệu $a - b$ là lần di chuyển từ $b$ đến $a$. Độ lớn của lần di chuyển này là số đơn vị từ $b$ đến $a$, tức là khoảng cách. Độ lớn của một số là giá trị tuyệt đối của nó, nên khoảng cách là $\lvert a - b \rvert$. Theo @prop:isb-opposite-differences, $b - a$ là số đối của $a - b$, và hai số đối nhau có cùng giá trị tuyệt đối. Vậy khoảng cách cũng là $\lvert b - a \rvert$.
:::

Khi $b = 0$, quy tắc cho $\lvert a - 0 \rvert = \lvert a \rvert$. Đây là khoảng cách từ 0 đến $a$, như ở Chương 2.

::: example ex:isb-distance (Các khoảng cách)
1. Giữa $-3$ và 5: $\lvert 5 - (-3) \rvert = \lvert 8 \rvert = 8$.
2. Giữa $-7$ và $-2$: $\lvert -7 - (-2) \rvert = \lvert -5 \rvert = 5$.
3. Giữa $-4.5$ và 2: $\lvert 2 - (-4.5) \rvert = \lvert 6.5 \rvert = 6.5$.
4. Một con mòng biển bay ở độ cao 12 m trên mặt biển, và một con cá bơi ở độ sâu 9 m dưới mặt biển, tức là ở độ cao $-9$ m. Khoảng cách giữa chúng là $\lvert 12 - (-9) \rvert = 21$ m. @fig:isb-heights cho thấy điều đó.
:::

::: figure fig:isb-heights {fig=s10-isb-heights width=0.5}
Một con mòng biển ở độ cao 12 m và một con cá ở độ cao $-9$ m. Khoảng cách giữa chúng là $\lvert 12 - (-9) \rvert = 21$ m.
:::

::: example ex:isb-distance-non (Một phản ví dụ)
Leo tìm khoảng cách giữa $-7$ và $-2$ là $-7 - (-2) = -5$. Nhưng một khoảng cách không bao giờ là số âm. Leo đã tìm lần di chuyển từ $-2$ đến $-7$, đi 5 đơn vị sang trái. Khoảng cách là giá trị tuyệt đối của nó, $\lvert -5 \rvert = 5$. Mai mắc một lỗi khác: bạn ấy cộng các độ lớn, $7 + 2 = 9$. Nhưng $-7$ và $-2$ nằm cùng một phía của 0, nên các khoảng cách từ 0 chồng lên nhau.
:::

## Khoảng biến thiên của một dãy số

::: example ex:isb-range (Khoảng biến thiên của một tuần)
Nhiệt độ thấp nhất của các ngày trong một tuần ở một thị trấn miền núi là $-6$, $-2$, $1$, $-9$, $-4$, $0$ và $3$ °C. Tìm khoảng biến thiên của tuần đó.

Bước 1. Tìm giá trị cao nhất. Trên trục số, 3 nằm xa nhất về bên phải.

Bước 2. Tìm giá trị thấp nhất. Trên trục số, $-9$ nằm xa nhất về bên trái.

Bước 3. Lấy giá trị cao nhất trừ đi giá trị thấp nhất: $3 - (-9) = 3 + 9 = 12$.

Bước 4. Khoảng biến thiên là khoảng cách giữa hai giá trị đó, nên nó là 12 độ. Nó là số dương, vì giá trị cao nhất đứng trước trong hiệu.
:::

::: pitfall pit:isb-same-side (Cùng phía hay khác phía)
Khi hai số nằm ở hai phía khác nhau của 0, khoảng cách giữa chúng là tổng các độ lớn của chúng: giữa $-3$ và 5 khoảng cách là $3 + 5 = 8$. Khi hai số nằm cùng một phía của 0, khoảng cách giữa chúng là độ lớn lớn hơn trừ đi độ lớn nhỏ hơn: giữa $-7$ và $-2$ khoảng cách là $7 - 2 = 5$. Quy tắc $\lvert a - b \rvert$ đúng trong cả hai trường hợp, nên hãy dùng nó nếu bạn không chắc.
:::

::: check chk:isb-distance-between-numbers
1. Tìm khoảng cách giữa $-6$ và 4, giữa $-6$ và $-1$, và giữa 2.5 và $-1.5$.
2. Một thang máy đi từ tầng $-3$ lên tầng 8. Nó đi lên bao nhiêu tầng?
3. Tìm hai số có khoảng cách tới $-1$ bằng 4.
4. Bạn biết rằng $a - b = -7$. Tìm $b - a$ và khoảng cách giữa $a$ và $b$.
:::
