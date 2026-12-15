---
title: "Số đối"
source: content/S10-integers-and-rational-numbers/02-opposites-absolute-value/01-opposites.md
source_hash: "c516a119"
translator: agent
reviewed_by: ""
---

Một thang máy đi lên 4 tầng, rồi đi xuống 4 tầng. Một thợ lặn lặn xuống 6 m, rồi ngoi lên 6 m. Một tài khoản ngân hàng nhận vào 50, rồi 50 bị rút ra. Trong mỗi trường hợp, lần di chuyển thứ hai triệt tiêu lần thứ nhất, và bạn quay lại chỗ bắt đầu. Những lần di chuyển như vậy là những cặp đi với nhau. Trên trục số, số nào đi với $4$ theo cách này?

## Ảnh qua gương qua 0

Ở Chương 1, ta đã dựng trục số đầy đủ bằng ảnh qua gương của nửa trục số qua 0. Ảnh của 4 là $-4$. Nó cách 0 cùng một khoảng, 4 đơn vị, nhưng ở phía bên kia. @fig:opp-pairs cho thấy ba cặp như vậy, mỗi cặp được nối bằng một vòng cung nét đứt bắc qua 0. Các vòng cung cho thấy hai số của một cặp đi với nhau.

::: figure fig:opp-pairs {fig=s10-opp-pairs width=1}
Ba cặp số đối: $1.5$ và $-1.5$, $4$ và $-4$, $6$ và $-6$. Điểm giữa của mỗi vòng cung là 0, nên hai số của một cặp cách 0 cùng một khoảng.
:::

::: definition def:opp-opposite (Số đối của một số) {lean="none: school language for negation as the mirror image in 0; Lean has Neg.neg"}
**Số đối** của một số là số cách 0 cùng một khoảng, ở phía bên kia của 0. Số đối của 0 là chính 0. Ta viết số đối của một số $a$ là $-a$, và ta đọc nó là “số đối của $a$”.
:::

Như vậy số đối của $4$ là $-4$, và số đối của $-4$ là $4$. Hai số này là số đối của nhau. Ta cũng nói rằng $4$ và $-4$ là hai số đối nhau.

::: example ex:opp-opposites (Số đối)
1. Số đối của $9$ là $-9$.
2. Số đối của $-2.5$ là $2.5$.
3. Số đối của $\tfrac{3}{4}$ là $-\tfrac{3}{4}$.
4. Số đối của $0$ là $0$, vì 0 cách chính nó một khoảng bằng 0 và không có phía bên kia.
:::

::: example ex:opp-not-opposite (Một phản ví dụ)
Leo nói: “Số đối của 4 là $\tfrac{1}{4}$, vì ta lật ngược nó.” Nhưng $\tfrac{1}{4}$ nằm cùng phía với 4 so với 0, và nó không cách 0 cùng một khoảng với 4. Vì vậy $\tfrac{1}{4}$ không phải số đối của 4. Nó là một bạn đồng hành khác của 4, gọi là số nghịch đảo, mà bạn đã gặp khi học phép chia phân số.
:::

## Số đối của số đối

Lấy số đối của 3: đó là $-3$. Bây giờ lấy số đối của $-3$. Đó là số cách 0 cùng một khoảng với $-3$, ở phía bên kia, tức là lại là $3$. @fig:opp-double cho thấy hai bước này. Bằng ký hiệu, $-(-3) = 3$.

::: figure fig:opp-double {fig=s10-opp-double width=1}
Số đối của số đối. Ở phía trên trục số, 3 đi tới ảnh qua gương của nó là $-3$. Ở phía dưới trục số, $-3$ quay về ảnh qua gương của nó là $3$. Vậy $-(-3) = 3$.
:::

::: proposition prop:opp-twice (Số đối của số đối)
Với mỗi số $a$, số đối của số đối của $a$ là $a$:
$$-(-a) = a.$$
:::

::: proof
Số đối $-a$ cách 0 cùng một khoảng với $a$, ở phía bên kia. Số đối của $-a$ lại cách 0 cùng một khoảng đó, ở phía bên kia so với $-a$. Đó là phía của $a$. Vậy nó là điểm ở phía của $a$ và cách 0 một khoảng bằng khoảng cách của $a$, tức là chính $a$. Khi $a$ là 0, cả hai số đối đều là 0.
:::

Ảnh qua gương của một ảnh qua gương cho lại hình ban đầu. Cũng như vậy, bước thứ hai triệt tiêu bước thứ nhất, giống như thang máy và thợ lặn ở đầu mục này.

## Ba vai trò của gạch ngang

Gạch ngang ngắn có ba vai trò trong cuốn sách này.

1. Trong $-4$, nó là dấu âm. Nó cho bạn biết số đó nằm bên trái 0 và cách 0 là 4 đơn vị.
2. Trong $-a$ và trong $-(-3)$, nó có nghĩa là “số đối của”. Nó bảo bạn lấy ảnh qua gương qua 0.
3. Trong $7 - 4$, nó có nghĩa là “trừ”. Nó đứng giữa hai số. Bạn gặp nó cùng với số âm ở Chương 4.

Hai vai trò đầu tiên thực ra là một. Số $-4$ nằm bên trái 0 và cách 0 là 4 đơn vị, và số đối của $4$ cũng nằm bên trái 0 và cách 0 là 4 đơn vị. Vì vậy “âm bốn” và “số đối của bốn” là hai tên gọi của cùng một số. Đây là lý do ta có thể đọc $-a$ là “số đối của $a$” với mọi $a$, kể cả khi bản thân $a$ là số âm. Nhiều máy tính bỏ túi có một nút riêng cho hai vai trò đầu tiên, thường được ghi là $(-)$, và một nút $-$ cho vai trò thứ ba.

::: example ex:opp-chains (Chuỗi số đối)
Tìm $-(-(-7))$.

Bước 1. Bắt đầu từ bên trong dấu ngoặc. Số đối của $-7$ là $7$, nên $-(-7) = 7$.

Bước 2. Lấy số đối tiếp theo. Số đối của $7$ là $-7$.

Bước 3. Viết đáp số. $-(-(-7)) = -7$.

Mỗi lần lấy số đối đưa số sang phía bên kia của 0. Một số chẵn gạch ngang đưa nó trở về phía ban đầu, và một số lẻ gạch ngang để nó ở phía bên kia.
:::

::: pitfall pit:opp-negative (Số đối của một số không nhất thiết là số âm)
Leo đọc $-a$ là “một số âm”. Điều này chỉ đúng khi $a$ là số dương. Nếu $a = -4$, thì $-a = -(-4) = 4$, là một số dương. Gạch ngang trong $-a$ có nghĩa là “phía bên kia của 0”, chứ không có nghĩa là “phía bên trái của 0”. Vì vậy $-a$ là số âm khi $a$ là số dương, là số dương khi $a$ là số âm, và là 0 khi $a$ là 0.
:::

::: check chk:opp-opposites
1. Viết số đối của mỗi số: $12$, $-0.4$, $-\tfrac{2}{3}$, $0$.
2. Tìm $-(-15)$ và $-(-(-2.5))$.
3. Với số $a$ nào thì $-a$ bằng $a$?
4. Trong $8 - (-3)$, bạn hãy nói vai trò của mỗi gạch ngang.
:::
