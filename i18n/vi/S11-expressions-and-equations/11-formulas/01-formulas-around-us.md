---
title: Công thức quanh ta
source: content/S11-expressions-and-equations/11-formulas/01-formulas-around-us.md
source_hash: "9a295328"
translator: agent
reviewed_by: ""
---

Một hình chữ nhật có chiều dài $l$ và chiều rộng $w$. Để đi một vòng quanh nó, bạn đi dọc hai chiều dài và hai chiều rộng. Vậy chu vi của nó là $P = 2l + 2w$. Để phủ kín nó bằng các ô vuông đơn vị, bạn cần $l$ hàng, mỗi hàng $w$ ô. Vậy diện tích của nó là $A = lw$. @fig:for-rectangle cho thấy một hình chữ nhật với $l = 5$ cm và $w = 3$ cm.

::: figure fig:for-rectangle {fig=s11-for-rectangle width=0.6}
Một hình chữ nhật với $l = 5$ và $w = 3$. Đi một vòng quanh nó, ta được $P = 2 \cdot 5 + 2 \cdot 3 = 16$. Đếm các ô vuông, ta được $A = 5 \cdot 3 = 15$.
:::

Hai quy tắc này đúng với mọi hình chữ nhật. Mỗi chữ thay cho một đại lượng: một số kèm một đơn vị. Khi ta biết $l$ và $w$, các quy tắc cho ta $P$ và $A$.

::: definition def:for-formula (Công thức) {lean="none: a word of school language for an equation that a user reads as a rule"}
**Công thức** là một phương trình cho một đại lượng theo các đại lượng khác. Mỗi chữ của một công thức thay cho một đại lượng, tức là một số với một đơn vị mà ta nêu tên.
:::

Vậy $P = 2l + 2w$ và $A = lw$ là các công thức. Với $l = 5$ cm và $w = 3$ cm, chúng cho $P = 16$ cm và $A = 15$ xăng-ti-mét vuông. Đơn vị đến từ đơn vị của các chữ.

## Công thức trong đời sống hằng ngày

Một hãng taxi lấy 3 euro khi bắt đầu chuyến đi và 2 euro cho mỗi ki-lô-mét. Với một chuyến đi dài $k$ km, giá tiền tính bằng euro là

$$
C = 3 + 2k
$$

@fig:for-taxi biểu diễn giá tiền của một chuyến đi dài 6 km bằng một thanh.

::: figure fig:for-taxi {fig=s11-for-taxi width=0.8}
Giá tiền của một chuyến taxi dài $6$ km. Phần màu xám là giá mở cửa, $3$ euro. Mỗi phần có màu là một ki-lô-mét, $2$ euro. Cả thanh là $3 + 2 \cdot 6 = 15$ euro.
:::

Một chiếc ô tô đi với tốc độ không đổi $v = 60$ km mỗi giờ. Trong $t$ giờ nó đi được $d = vt$ ki-lô-mét. @fig:for-distance cho thấy quãng đường sau mỗi giờ: mỗi giờ thêm $60$ km.

::: figure fig:for-distance {fig=s11-for-distance width=0.9}
Quãng đường $d = 60t$ trên một con đường, với $t = 0, 1, 2, 3, 4$ giờ. Mỗi giờ thêm đúng $60$ km như nhau.
:::

::: example ex:for-use-formula (Dùng công thức theo các bước có tên)
Nhiệt độ là $C = 25$ độ C. Hãy đổi ra độ F bằng công thức $F = 1.8C + 32$.

$$
\begin{aligned} F&=1.8 \cdot (25)+32&& \text{thay số, có dấu ngoặc}\\ &=45+32&& \text{nhân trước}\\ &=77&& \text{rồi cộng} \end{aligned}
$$

Vậy $25$ độ C là $77$ độ F. Hãy che vế phải và làm lại các bước với $C = 10$. Bạn được $50$.
:::

::: example ex:for-distance (Quãng đường kèm đơn vị)
Một người đi xe đạp với tốc độ $v = 18$ km mỗi giờ trong $t = 2.5$ giờ. Khi đó $d = vt = 18 \cdot 2.5 = 45$, và đơn vị là km mỗi giờ nhân giờ, tức là km. Người đi xe đạp đi được $45$ km.
:::

Không phải dãy nào có chữ cũng là công thức. Biểu thức $3n + 1$ không phải là công thức, vì nó không có dấu “$=$” và không đặt tên cho đại lượng nào. Phương trình $2 + 3 = 5$ không phải là công thức, vì nó không có chữ. Phương trình $x + 3 = 10$ cũng không phải là công thức. Nó không cho một đại lượng theo các đại lượng khác. Nó hỏi một số, $x = 7$.

::: pitfall pit:for-units (Dùng đúng đơn vị của công thức)
Công thức $d = vt$ với $v$ tính bằng km mỗi giờ cần $t$ tính bằng giờ. Một chuyến đi $30$ phút với tốc độ $60$ km mỗi giờ là $d = 60 \cdot 0.5 = 30$ km, vì $30$ phút là $0.5$ giờ. Nếu bạn viết $t = 30$, bạn được $1800$ km, quá nhiều. Hãy đổi đơn vị trước khi thay số.
:::

::: check chk:for-formulas
1. Tìm $P$ và $A$ của một hình chữ nhật với $l = 7$ m và $w = 4$ m. Ghi đơn vị.
2. Với $C = 3 + 2k$, một chuyến đi dài $10$ km giá bao nhiêu?
3. Tìm $F$ với $C = 0$ và với $C = 100$. So sánh với @fig:for-opening.
4. Một người đi bộ với tốc độ $5$ km mỗi giờ trong $90$ phút. Người đó đi được bao xa?
:::
