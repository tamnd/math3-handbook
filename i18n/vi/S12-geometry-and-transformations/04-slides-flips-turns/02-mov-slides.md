---
title: Phép trượt
source: content/S12-geometry-and-transformations/04-slides-flips-turns/02-mov-slides.md
source_hash: "7e780cd5"
translator: agent
reviewed_by: ""
---

Một phép trượt dời cả trang giấy dọc theo một đường thẳng, không xoay. Mọi điểm di chuyển cùng một khoảng cách theo cùng một hướng. Trong @fig:mov-slide-arrows, các đỉnh $A$, $B$, $C$ của một lá cờ và một điểm $P$ nằm ngoài lá cờ di chuyển dọc theo bốn mũi tên. Bốn mũi tên này là các bản sao của một mũi tên: chúng có cùng độ dài, song song với nhau và chỉ cùng một hướng.

::: figure fig:mov-slide-arrows {fig=s12-mov-slide-arrows width=0.7}
Một phép trượt theo mũi tên $(3, 1)$. Các mũi tên từ $A$, $B$, $C$ và $P$ đến ảnh của chúng bằng nhau và song song. Lá cờ không xoay.
:::

## Quy tắc của một phép trượt

Trên mặt phẳng tọa độ, ta mô tả mũi tên bằng hai số: nó đi sang phải bao xa và đi lên trên bao xa.

::: definition def:mov-slide (Phép trượt, hay phép tịnh tiến)
Cho $a$ và $b$ là các số. Phép trượt theo $(a, b)$ là phép biến đổi
$$
(x, y) \mapsto (x + a, \; y + b).
$$
Mọi điểm di chuyển sang phải $a$ đơn vị và lên trên $b$ đơn vị. Một phép trượt cũng được gọi là một **phép tịnh tiến**.
:::

Một số âm dời theo chiều ngược lại: $a = -2$ dời sang trái 2 đơn vị, và $b = -3$ dời xuống dưới 3 đơn vị. Phép trượt theo $(0, 0)$ không dời điểm nào. Đó là phép biến đổi để mọi điểm ở nguyên chỗ.

::: example ex:mov-slide-triangle (Một tam giác trên lưới)
Trượt tam giác có các đỉnh $A(1, 2)$, $B(4, 2)$ và $C(1, 4)$ theo $(4, -3)$.

Bước 1. Cộng 4 vào mỗi tọa độ thứ nhất và cộng $-3$ vào mỗi tọa độ thứ hai.

Bước 2. $A' = (1 + 4, \; 2 - 3) = (5, -1)$.

Bước 3. $B' = (4 + 4, \; 2 - 3) = (8, -1)$ và $C' = (1 + 4, \; 4 - 3) = (5, 1)$.

@fig:mov-slide-grid cho thấy tam giác và ảnh của nó. Mũi tên từ $A$ đến $A'$ đi sang phải 4 và xuống dưới 3.
:::

::: figure fig:mov-slide-grid {fig=s12-mov-slide-grid width=0.75}
Phép trượt theo $(4, -3)$ biến tam giác $A(1, 2)$, $B(4, 2)$, $C(1, 4)$ thành $A'(5, -1)$, $B'(8, -1)$, $C'(5, 1)$. Ảnh có cùng hình dạng và kích thước, và nó chỉ cùng một hướng.
:::

Quy tắc này cũng dùng được theo chiều ngược lại. Nếu bạn biết một điểm và ảnh của nó, bạn có thể tìm ra phép trượt. Điểm $(2, 7)$ đi tới $(-1, 9)$ qua phép trượt theo $(-1 - 2, \; 9 - 7) = (-3, 2)$. Hãy lấy tọa độ của ảnh trừ đi tọa độ của điểm.

## Phép trượt giữ nguyên độ dài

Theo sự kiện cơ bản, một phép trượt là phép dời hình. Với tọa độ, ta cũng có thể thấy vì sao. Lấy hai điểm $P(x_1, y_1)$ và $Q(x_2, y_2)$. Để đi từ $P$ đến $Q$, bạn đi sang phải $x_2 - x_1$ và lên trên $y_2 - y_1$. Sau phép trượt theo $(a, b)$, để đi từ $P'$ đến $Q'$, bạn đi
$$
(x_2 + a) - (x_1 + a) = x_2 - x_1 \quad \text{to the right, and} \quad (y_2 + b) - (y_1 + b) = y_2 - y_1 \quad \text{up}.
$$
Đường đi từ $P'$ đến $Q'$ giống hệt đường đi từ $P$ đến $Q$. Chỉ có điểm xuất phát của nó là mới. Vậy đoạn thẳng $P'Q'$ có cùng độ dài và cùng hướng với $PQ$. Nói riêng, một phép trượt biến mỗi đường thẳng thành một đường thẳng song song, hoặc thành chính đường thẳng đó.

## Hai phép trượt

Điều gì xảy ra nếu bạn trượt theo $(4, 0)$ rồi theo $(-1, 3)$? Phép trượt thứ nhất biến $(x, y)$ thành $(x + 4, y)$. Phép trượt thứ hai biến điểm đó thành $(x + 4 - 1, \; y + 0 + 3) = (x + 3, y + 3)$. @fig:mov-two-slides cho thấy các mũi tên nối đuôi nhau.

::: figure fig:mov-two-slides {fig=s12-mov-two-slides width=0.65}
Một phép trượt theo $(4, 0)$ rồi một phép trượt theo $(-1, 3)$ đưa lá cờ tới cùng một chỗ như một phép trượt theo $(3, 3)$.
:::

::: proposition prop:mov-two-slides (Hai phép trượt tạo thành một phép trượt)
Phép trượt theo $(a, b)$ rồi phép trượt theo $(c, d)$ cho phép trượt theo $(a + c, \; b + d)$. Nói riêng, phép trượt theo $(-a, -b)$ hoàn tác phép trượt theo $(a, b)$.
:::

::: proof
Phép trượt thứ nhất biến $(x, y)$ thành $(x + a, y + b)$. Phép trượt thứ hai biến điểm này thành $\bigl((x + a) + c, \; (y + b) + d\bigr) = \bigl(x + (a + c), \; y + (b + d)\bigr)$. Đó là quy tắc của phép trượt theo $(a + c, b + d)$. Với $c = -a$ và $d = -b$, ta được phép trượt theo $(0, 0)$, phép biến đổi để mọi điểm ở nguyên chỗ.
:::

::: pitfall pit:mov-slide-order (Sang phải trước, rồi lên trên)
Một bạn học sinh trượt $(2, 5)$ theo $(3, -2)$ và viết $(0, 8)$. Bạn ấy đã cộng $3$ vào tọa độ thứ hai và $-2$ vào tọa độ thứ nhất. Số thứ nhất của phép trượt đi với $x$, theo chiều ngang, và số thứ hai đi với $y$, theo chiều lên xuống. Ảnh là $(2 + 3, \; 5 - 2) = (5, 3)$.
:::

::: check chk:mov-slides
1. Trượt điểm $(-3, 4)$ theo $(5, -6)$.
2. Một phép trượt biến $(1, 1)$ thành $(-2, 5)$. Đó là phép trượt nào? Nó biến $(0, 0)$ thành điểm nào?
3. Phép trượt nào hoàn tác phép trượt theo $(7, -2)$?
4. Sau một phép trượt theo $(2, 1)$ là một phép trượt theo $(-5, 3)$. Phép trượt đơn nào cho cùng kết quả?
:::
