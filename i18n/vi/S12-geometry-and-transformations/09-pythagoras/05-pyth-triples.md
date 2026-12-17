---
title: Bộ ba, căn và đường ngắn nhất
source: content/S12-geometry-and-transformations/09-pythagoras/05-pyth-triples.md
source_hash: "93f526ed"
translator: agent
reviewed_by: ""
---

Tam giác có các cạnh 3, 4 và 5 rất hiếm: cả ba cạnh đều là số tự nhiên. Hầu hết các tam giác vuông có các cạnh góc vuông nguyên đều có cạnh huyền không nguyên, như $\sqrt{13}$ với các cạnh góc vuông 2 và 3. Mục này tìm thêm các tam giác thuộc loại hiếm đó. Sau đó nó dùng định lý theo hướng khác, để vẽ các độ dài $\sqrt{n}$, và để chỉ ra rằng đường vuông góc là đường ngắn nhất đến một đường thẳng.

## Bộ ba Pythagore

::: definition def:pyth-triple (Bộ ba Pythagore)
Một **bộ ba Pythagore** là ba số tự nhiên $a$, $b$, $c$, đều lớn hơn 0, thỏa mãn $a^2 + b^2 = c^2$.
:::

Theo @thm:pyth-converse, các số của một bộ ba Pythagore là các cạnh của một tam giác vuông có cạnh huyền $c$. Bộ ba 3, 4, 5 là bộ ba nhỏ nhất: $9 + 16 = 25$. Bộ ba 5, 12, 13 là một bộ ba khác: $25 + 144 = 169$.

::: proposition prop:pyth-multiple (Bội của một bộ ba)
Nếu $a$, $b$, $c$ là một bộ ba Pythagore và $k$ là một số tự nhiên lớn hơn 0 thì $ka$, $kb$, $kc$ cũng là một bộ ba Pythagore.
:::

::: proof
$(ka)^2 + (kb)^2 = k^2 a^2 + k^2 b^2 = k^2 (a^2 + b^2) = k^2 c^2 = (kc)^2$.
:::

Vậy 3, 4, 5 cho 6, 8, 10 và 9, 12, 15 và 30, 40, 50. Các tam giác này đều có cùng hình dạng. Mỗi tam giác là tam giác 3, 4, 5 với mọi cạnh được nhân với cùng một số.

## Một quy tắc cho các số lẻ

Các bộ ba 3, 4, 5 và 5, 12, 13 có một quy luật. Cạnh huyền lớn hơn cạnh góc vuông dài hơn 1 đơn vị. Ta có thể tìm thêm các bộ ba như vậy không?

Hãy nhìn @fig:pyth-odd-triple. Một hình vuông $5 \times 5$ ô là một hình vuông $4 \times 4$ ô cùng với một dải $4 + 4 + 1 = 9$ ô bao quanh hai cạnh. Dải có 9 ô, và 9 là số chính phương $3^2$. Vậy $3^2 + 4^2 = 5^2$.

::: figure fig:pyth-odd-triple {fig=s12-pyth-odd-triple width=0.32}
Một hình vuông $5 \times 5$ ô. Hình vuông sáng màu có 16 ô, và dải sẫm màu bao quanh nó có $4 + 4 + 1 = 9$ ô.
:::

Tương tự, một hình vuông cạnh $b + 1$ là một hình vuông cạnh $b$ cùng với một dải $2b + 1$ ô:
$$
(b + 1)^2 = b^2 + 2b + 1 .
$$
Nếu dải $2b + 1$ là một số chính phương $a^2$ thì $a^2 + b^2 = (b + 1)^2$ và ta có một bộ ba. Số $2b + 1$ lẻ, nên $a$ phải lẻ.

::: proposition prop:pyth-odd (Bộ ba từ các số lẻ)
Cho $a$ là một số lẻ, bằng 3 hoặc lớn hơn. Đặt $b = \dfrac{a^2 - 1}{2}$ và $c = b + 1$. Khi đó $a$, $b$, $c$ là một bộ ba Pythagore.
:::

::: proof
Số $a^2$ lẻ, nên $a^2 - 1$ chẵn, và $b$ là một số tự nhiên. Ngoài ra $2b + 1 = a^2$. Vậy $c^2 = (b + 1)^2 = b^2 + 2b + 1 = b^2 + a^2$.
:::

Quy tắc cho một bộ ba mới với mỗi số lẻ:

| $a$ | $b = (a^2 - 1)/2$ | $c = b + 1$ | kiểm tra |
| --- | --- | --- | --- |
| 3 | 4 | 5 | $9 + 16 = 25$ |
| 5 | 12 | 13 | $25 + 144 = 169$ |
| 7 | 24 | 25 | $49 + 576 = 625$ |
| 9 | 40 | 41 | $81 + 1600 = 1681$ |
| 11 | 60 | 61 | $121 + 3600 = 3721$ |

Vậy có vô số bộ ba Pythagore, và vô số hình dạng tam giác vuông có các cạnh nguyên. Không phải bộ ba nào cũng đến từ quy tắc này. Trong bộ ba 8, 15, 17, cạnh huyền lớn hơn cạnh góc vuông dài hơn 2 đơn vị. @exr:pyth-even-rule tìm một quy tắc cho các bộ ba loại này.

## Một đường xoắn ốc của các căn

Chương 8 đã chỉ ra rằng $\sqrt{2}$ là đường chéo của một hình vuông cạnh 1 (@prop:irr-diagonal). Định lý Pythagore cho phép ta vẽ mọi căn $\sqrt{n}$ thành một độ dài theo cùng cách đó.

Bắt đầu với một tam giác vuông có các cạnh góc vuông 1 và 1. Cạnh huyền của nó là $\sqrt{1 + 1} = \sqrt{2}$. Trên cạnh huyền này, vẽ một tam giác vuông mới: cạnh huyền $\sqrt{2}$ là một cạnh góc vuông, và một đoạn thẳng dài 1 vuông góc với nó là cạnh góc vuông kia. Cạnh huyền mới là
$$
\sqrt{(\sqrt{2})^2 + 1^2} = \sqrt{2 + 1} = \sqrt{3} .
$$
Làm như vậy nhiều lần. Mỗi bước cộng thêm 1 vào số dưới dấu căn, nên các cạnh huyền là $\sqrt{2}$, $\sqrt{3}$, $\sqrt{4} = 2$, $\sqrt{5}$, và cứ thế tiếp tục. Các tam giác xoay quanh đỉnh đầu tiên và tạo thành một đường xoắn ốc, như trong @fig:pyth-spiral.

::: figure fig:pyth-spiral {fig=s12-pyth-spiral width=0.5}
Một đường xoắn ốc của các tam giác vuông. Mỗi cạnh ngoài dài 1, và các cạnh huyền là $\sqrt{2}$, $\sqrt{3}$, cho đến $\sqrt{10}$.
:::

Để chỉ vẽ một căn, thường có cách ngắn hơn. Với $\sqrt{13}$, vẽ một tam giác vuông có các cạnh góc vuông 2 và 3, vì $4 + 9 = 13$. Với $\sqrt{8}$, dùng các cạnh góc vuông 2 và 2.

## Đường ngắn nhất đến một đường thẳng

Cho $P$ là một điểm và $l$ là một đường thẳng không đi qua $P$. Theo @prop:apl-one-perpendicular-through, có đúng một đường thẳng qua $P$ vuông góc với $l$. Gọi $H$ là giao điểm của nó với $l$, như trong @fig:pyth-shortest. Đoạn thẳng $PH$ là đường vuông góc kẻ từ $P$ đến $l$.

::: figure fig:pyth-shortest {fig=s12-pyth-shortest width=0.5}
Một điểm $P$, một đường thẳng $l$ và chân $H$ của đường vuông góc kẻ từ $P$. Với mọi điểm $Q$ khác trên $l$, tam giác $PHQ$ có một góc vuông tại $H$.
:::

::: proposition prop:pyth-shortest (Đường vuông góc là ngắn nhất)
Cho $H$ là chân đường vuông góc kẻ từ $P$ đến đường thẳng $l$. Với mọi điểm $Q$ trên $l$ khác $H$, $PQ > PH$.
:::

::: proof
Tam giác $PHQ$ có một góc vuông tại $H$, nên $PQ$ là cạnh huyền của nó. Theo @thm:pyth-theorem,
$$
PQ^2 = PH^2 + HQ^2 .
$$
Vì $Q \ne H$, độ dài $HQ$ lớn hơn 0, nên $PQ^2 > PH^2$. Cả hai độ dài đều dương, nên $PQ > PH$ (@prop:sqr-root-order).
:::

Vậy độ dài $PH$ là khoảng cách ngắn nhất từ $P$ đến đường thẳng $l$. Ta gọi nó là khoảng cách từ điểm đến đường thẳng. Một người đi bộ trên cánh đồng muốn đến một con đường thẳng nhanh nhất có thể thì đi theo đường vuông góc.

::: check chk:pyth-triples
1. 20, 21, 29 có phải là một bộ ba Pythagore không?
2. Dùng quy tắc số lẻ với $a = 13$ để tìm một bộ ba.
3. Tam giác vuông nào có các cạnh góc vuông nguyên có cạnh huyền $\sqrt{10}$? Nó tiết kiệm được bao nhiêu bước của đường xoắn ốc?
4. Một vòi nước cách một hàng rào thẳng 6 m. Một ống nước dài 5 m có thể nối từ vòi đến hàng rào không?
:::
