---
title: Tìm một cạnh
source: content/S12-geometry-and-transformations/09-pythagoras/03-pyth-finding.md
source_hash: "601fd443"
translator: agent
reviewed_by: ""
---

Định lý Pythagore nối ba độ dài. Nếu bạn biết hai cạnh của một tam giác vuông, bạn có thể tìm cạnh thứ ba. Trước hết hãy xác định cạnh nào là cạnh huyền: nó nằm đối diện góc vuông.

## Cạnh huyền từ các cạnh góc vuông

Nếu các cạnh góc vuông là $a$ và $b$ thì $c^2 = a^2 + b^2$. Cạnh huyền $c$ dương, nên theo @thm:sqr-one-root,
$$
c = \sqrt{a^2 + b^2} .
$$

::: example ex:pyth-hypotenuse (Một tam giác bị xoay)
Tìm cạnh huyền của tam giác trong @fig:pyth-which (a).

Lời giải. Góc vuông ở đỉnh trên bên phải. Hai cạnh tạo thành nó, 15 và 8, là các cạnh góc vuông. Cạnh đối diện góc vuông là cạnh huyền $c$. Vậy $c^2 = 15^2 + 8^2 = 225 + 64 = 289$, và $c = \sqrt{289} = 17$.
:::

::: figure fig:pyth-which {fig=s12-pyth-which width=0.85}
Hai tam giác vuông ở các vị trí bị xoay. (a) Các cạnh góc vuông là 15 và 8, và cạnh huyền chưa biết. (b) Cạnh huyền là 10 và một cạnh góc vuông là 6, và cạnh góc vuông kia chưa biết.
:::

Đáp số thường không phải là một số tự nhiên. Một tam giác vuông có các cạnh góc vuông 2 và 3 có cạnh huyền $\sqrt{4 + 9} = \sqrt{13}$. Chương 8 đã chỉ ra rằng $\sqrt{13}$ không phải là một phân số (@thm:irr-whole-root). Vậy đáp số chính xác là $\sqrt{13}$, và $3.61$ chỉ là một giá trị gần nó. Hãy viết đáp số chính xác bằng một căn, và thêm một giá trị thập phân khi câu hỏi yêu cầu một số đo.

## Một cạnh góc vuông từ cạnh huyền

Nếu biết cạnh huyền $c$ và cạnh góc vuông $a$ thì $b^2 = c^2 - a^2$, và
$$
b = \sqrt{c^2 - a^2} .
$$
Lấy bình phương của cạnh huyền trừ đi bình phương của cạnh góc vuông, không làm ngược lại.

::: example ex:pyth-leg (Cạnh góc vuông còn thiếu)
Tìm cạnh góc vuông chưa biết trong @fig:pyth-which (b).

Lời giải. Góc vuông ở đỉnh bên phải, và cạnh đối diện nó, 10, là cạnh huyền. Các cạnh góc vuông là 6 và $b$ chưa biết. Vậy $6^2 + b^2 = 10^2$, và $b^2 = 100 - 36 = 64$. Khi đó $b = \sqrt{64} = 8$.
:::

::: example ex:pyth-ladder (Cái thang dựa vào tường)
Một cái thang dài 5 m dựa vào một bức tường, và chân thang cách tường 1.4 m, như trong @fig:pyth-ladder. Bức tường vuông góc với mặt đất. Thang chạm tường ở độ cao bao nhiêu?

Lời giải. Cái thang là cạnh huyền, 5 m. Các cạnh góc vuông là khoảng cách 1.4 m trên mặt đất và độ cao $h$ trên tường. Vậy $1.4^2 + h^2 = 5^2$, suy ra $h^2 = 25 - 1.96 = 23.04$. Khi đó $h = \sqrt{23.04} = 4.8$, vì $4.8^2 = 23.04$. Thang chạm tường ở độ cao 4.8 m.
:::

::: figure fig:pyth-ladder {fig=s12-pyth-ladder width=0.32}
Một cái thang dài 5 m có chân cách tường 1.4 m. Nó chạm tường ở độ cao $h$.
:::

## Đường chéo của một hình chữ nhật

Một đường chéo chia một hình chữ nhật thành hai tam giác vuông. Vậy một hình chữ nhật có các cạnh $a$ và $b$ có đường chéo dài $\sqrt{a^2 + b^2}$. Với một hình vuông cạnh $s$, điều này cho $\sqrt{s^2 + s^2} = \sqrt{2s^2} = \sqrt{2} \cdot s$, như trong Chương 8.

::: example ex:pyth-screen (Một màn hình)
Kích thước của một màn hình ti vi là độ dài đường chéo của nó. Một màn hình rộng 89 cm và cao 50 cm. Kích thước của nó là bao nhiêu?

Lời giải. Đường chéo là $\sqrt{89^2 + 50^2} = \sqrt{7921 + 2500} = \sqrt{10\,421}$ cm. Ta có $102^2 = 10\,404$ và $103^2 = 10\,609$, nên đường chéo dài hơn 102 cm một chút. Làm tròn đến một chữ số thập phân, nó là $102.1$ cm.
:::

## Hai lỗi

::: pitfall pit:pyth-sum (Cạnh huyền không phải là tổng các cạnh góc vuông)
Một bạn học sinh viết $\sqrt{3^2 + 4^2} = 3 + 4 = 7$. Điều này sai: $\sqrt{9 + 16} = \sqrt{25} = 5$. Căn của một tổng không phải là tổng các căn (@pit:sqr-sum). Hình vẽ cũng cho thấy điều đó: đường đi dọc theo hai cạnh góc vuông dài hơn đường đi dọc theo cạnh huyền.
:::

Câu cuối là bất đẳng thức tam giác của Chương 3 (@thm:ruc-triangle-inequality): $c < a + b$. Định lý cho nhiều hơn thế. Từ $c^2 = a^2 + b^2$ và $b^2 > 0$, ta được $c^2 > a^2$, nên $c > a$ theo @prop:sqr-root-order. Tương tự, $c > b$.

::: proposition prop:pyth-longest (Cạnh huyền là cạnh dài nhất)
Trong một tam giác vuông, cạnh huyền dài hơn mỗi cạnh góc vuông, và ngắn hơn hai cạnh góc vuông gộp lại.
:::

::: pitfall pit:pyth-no-right-angle (Không có góc vuông thì không có định lý)
Quy tắc $a^2 + b^2 = c^2$ chỉ dành cho tam giác vuông, và $c$ phải là cạnh đối diện góc vuông. Các tam giác của @fig:pyth-not-right không có góc vuông, và quy tắc sai với chúng. Trước khi dùng quy tắc, hãy tìm góc vuông. Nếu một tam giác không có góc vuông, quy tắc không cho cạnh thứ ba của nó.
:::

::: check chk:pyth-finding
1. Một tam giác vuông có các cạnh góc vuông 7 và 24. Tìm cạnh huyền.
2. Một tam giác vuông có cạnh huyền 13 và một cạnh góc vuông 12. Tìm cạnh góc vuông kia.
3. Một tam giác vuông có các cạnh góc vuông 1 và 3. Viết cạnh huyền chính xác, và một giá trị làm tròn đến hai chữ số thập phân.
4. Một bạn học sinh nói: “Các cạnh là 5, 12 và 13, nên $5^2 + 13^2 = 12^2$.” Sai ở đâu?
:::
