---
title: "Hai đường thẳng cắt nhau"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/02-apl-crossing.md
source_hash: "e8a4a572"
translator: agent
reviewed_by: ""
---

Hãy mở một cái kéo. Hai lưỡi kéo cắt nhau tại con ốc và tạo ra bốn góc. Khi bạn mở kéo rộng hơn, cả bốn góc đều thay đổi, nhưng các góc đối diện nhau vẫn bằng nhau. Ở S7 bạn đã thấy điều này bằng thước đo góc. Ở đây bạn chứng minh nó.

## Góc đối đỉnh

Trong @fig:apl-crossing (a), các đường thẳng $l$ và $m$ cắt nhau tại điểm $O$ và tạo ra các góc $a$, $b$, $c$ và $d$. Các góc $a$ và $b$ có chung một cạnh, và $b$ và $c$ cũng vậy. Các góc $a$ và $c$ không có chung cạnh: chúng đối diện nhau qua $O$.

::: figure fig:apl-crossing {fig=s12-apl-crossing width=0.85}
(a) Hai đường thẳng cắt nhau và tạo ra bốn góc. Các góc $a$ và $c$ đối đỉnh, và $b$ và $d$ cũng vậy. (b) Ý tưởng của chứng minh: $a$ và $b$ tạo thành một góc bẹt trên $l$, và $b$ và $c$ tạo thành một góc bẹt trên $m$.
:::

::: definition def:apl-vertically-opposite (Góc đối đỉnh)
Hai đường thẳng cắt nhau tại một điểm $O$ và tạo ra bốn góc tại $O$. Hai góc trong số này không có chung cạnh là hai **góc đối đỉnh**.
:::

Các cạnh của $c$ là các cạnh của $a$, kéo dài qua $O$. Chữ “đỉnh” trong tên gọi chỉ đỉnh của góc. Nó không có nghĩa là “trên và dưới”.

## Định lý và chứng minh

::: theorem thm:apl-vertically-opposite (Hai góc đối đỉnh thì bằng nhau)
Khi hai đường thẳng cắt nhau, các góc đối đỉnh bằng nhau.
:::

::: proof
Cho các đường thẳng $l$ và $m$ cắt nhau tại $O$ và tạo ra các góc $a$, $b$, $c$ và $d$, như trong @fig:apl-crossing. Ta chứng minh rằng $a = c$.

Các góc $a$ và $b$ nằm trên đường thẳng $l$ tại điểm $O$, nên $a + b = 180^\circ$. Các góc $b$ và $c$ nằm trên đường thẳng $m$ tại điểm $O$, nên $b + c = 180^\circ$. Khi đó
$$a = 180^\circ - b \quad \text{và} \quad c = 180^\circ - b,$$
nên $a = c$. Các bước tương tự với $b$, $c$ và $d$ cho $b = d$.
:::

Ở S7 bạn đã tìm ra cùng sự kiện này bằng thước đo góc (@prop:prot-opposite), chính xác đến độ và cho những giao điểm mà bạn đã đo. Chứng minh cho thấy các góc bằng nhau một cách chính xác với mọi cặp đường thẳng cắt nhau.

::: example ex:apl-opposite-equation (Một phương trình từ hai góc đối đỉnh)
Hai đường thẳng cắt nhau và tạo ra hai góc đối đỉnh $(3x + 10)^\circ$ và $(5x - 30)^\circ$. Tìm cả bốn góc.

Các góc đối đỉnh bằng nhau, nên $3x + 10 = 5x - 30$. Trừ $3x$ ở cả hai vế: $10 = 2x - 30$. Cộng $30$ vào cả hai vế: $40 = 2x$, nên $x = 20$. Hai góc là $3 \cdot 20 + 10 = 70$ độ và $5 \cdot 20 - 30 = 70$ độ. Mỗi góc trong hai góc còn lại là góc bù của $70^\circ$, nên nó bằng $110^\circ$.
:::

::: pitfall pit:apl-opposite-not-next (Đối đỉnh không phải là kề nhau)
Trong @fig:apl-crossing (a), các góc $a$ và $b$ có chung một cạnh. Chúng không đối đỉnh mà bù nhau, nên phương trình của chúng là $a + b = 180$, không phải $a = b$. Trước khi viết phương trình, hãy hỏi: hai góc có chung một cạnh không?
:::

## Góc vuông tại giao điểm

Hai đường thẳng vuông góc khi chúng cắt nhau tạo thành một góc vuông. Ở S7 bạn đã thấy rằng một góc vuông tại giao điểm cho ta bốn góc vuông (@prop:pla-one-right-four). Bây giờ định lý cho một chứng minh ngắn. Trong @fig:apl-perp (a), cho $a = 90^\circ$. Góc $c$ đối đỉnh với $a$, nên $c = 90^\circ$. Góc $b$ là góc bù của $a$, nên $b = 180^\circ - 90^\circ = 90^\circ$. Khi đó $d = b = 90^\circ$.

::: figure fig:apl-perp {fig=s12-apl-perp width=0.85}
(a) Một góc vuông tại giao điểm làm cả bốn góc đều là góc vuông. (b) Tại điểm $P$ của $l$, đường thẳng $m$ vuông góc với $l$. Đường thẳng $n$ tạo với $l$ một góc $70^\circ$, nên nó không vuông góc với $l$.
:::

Có bao nhiêu đường thẳng đi qua một điểm $P$ của đường thẳng $l$ và vuông góc với $l$? Để trả lời, ta cần một sự kiện về thước đo góc từ S7. Đặt tâm của thước đo góc tại $P$ và đường thẳng gốc của nó trên $l$. Khi đó mỗi số từ $0$ đến $180$ trên thước đo góc cho một tia xuất phát từ $P$ ở phía đó của $l$, và hai số khác nhau cho hai tia khác nhau. Ta gọi đây là sự kiện về thước đo góc, và ta dùng nó lại ở @sec:apl-parallel-test.

::: proposition prop:apl-one-perpendicular (Một đường vuông góc tại một điểm của một đường thẳng)
Cho $P$ là một điểm của đường thẳng $l$. Có đúng một đường thẳng đi qua $P$ và vuông góc với $l$.
:::

::: proof
Chọn một phía của $l$ và một tia của $l$ xuất phát từ $P$. Theo sự kiện về thước đo góc, có một tia xuất phát từ $P$ ở phía đó tạo với tia của $l$ một góc $90^\circ$. Đường thẳng chứa tia này cắt $l$ tạo thành một góc vuông, nên nó vuông góc với $l$.

Bây giờ cho $m$ và $n$ là hai đường thẳng đi qua $P$ và cùng vuông góc với $l$. Mỗi đường có một tia xuất phát từ $P$ ở phía đã chọn tạo với tia của $l$ một góc vuông. Theo sự kiện về thước đo góc, đó là cùng một tia, nên $m$ và $n$ có hai điểm chung. Chỉ có một đường thẳng đi qua hai điểm khác nhau, nên $m = n$.
:::

::: check chk:apl-crossing
1. Hai đường thẳng cắt nhau. Một trong bốn góc bằng $38^\circ$. Tìm ba góc còn lại.
2. Hai góc đối đỉnh là $(2x + 25)^\circ$ và $(4x - 15)^\circ$. Tìm $x$ và bốn góc.
3. Hai góc tại một giao điểm có chung một cạnh. Một góc là $(x + 40)^\circ$ và góc kia là $(2x + 20)^\circ$. Tìm cả hai góc.
:::
