---
title: Các hình vuông trên các cạnh
source: content/S12-geometry-and-transformations/09-pythagoras/01-pyth-squares.md
source_hash: "4fe90fc5"
translator: agent
reviewed_by: ""
---

Các cạnh của một tam giác vuông có tên gọi. @fig:pyth-names vẽ hai tam giác vuông, tam giác thứ hai ở một vị trí bị xoay.

::: figure fig:pyth-names {fig=s12-pyth-names width=0.85}
Hai tam giác vuông $ABC$ với góc vuông tại $C$. (a) Các cạnh góc vuông ở dưới và bên trái. (b) Tam giác bị xoay, và cạnh huyền ở dưới. Trong cả hai, cạnh huyền nằm đối diện góc vuông.
:::

::: definition def:pyth-names (Cạnh góc vuông và cạnh huyền)
Trong một tam giác vuông, hai cạnh tạo thành góc vuông là các **cạnh góc vuông**. Cạnh đối diện góc vuông là **cạnh huyền**.
:::

Cạnh huyền không phải lúc nào cũng là cạnh ở trên hay cạnh nằm xiên. Nó là cạnh không chạm vào góc vuông. Trong @fig:pyth-names (b), cạnh huyền là cạnh dưới $AB$. Từ đây ta dùng các chữ của hình: góc vuông tại $C$, các cạnh góc vuông là $a = BC$ và $b = AC$, và cạnh huyền là $c = AB$. Mỗi cạnh mang chữ cái thường của đỉnh đối diện với nó.

## Các hình vuông trên giấy kẻ ô vuông

Vẽ một tam giác vuông có các cạnh góc vuông 4 và 3 trên giấy kẻ ô vuông, với các đỉnh nằm trên các góc của ô. Sau đó vẽ một hình vuông trên mỗi cạnh, ở bên ngoài tam giác, như trong @fig:pyth-grid.

::: figure fig:pyth-grid {fig=s12-pyth-grid width=0.6}
Một tam giác vuông có các cạnh góc vuông 4 và 3, và một hình vuông trên mỗi cạnh. Các hình vuông trên các cạnh góc vuông có 16 và 9 ô. Hình vuông trên cạnh huyền nằm nghiêng, và hình vuông nét đứt cạnh 7 bao quanh nó cho diện tích của nó, 25.
:::

Các hình vuông trên các cạnh góc vuông dễ đếm: chúng có $4^2 = 16$ và $3^2 = 9$ ô. Hình vuông trên cạnh huyền nằm nghiêng, và nhiều ô của nó bị cắt. Để tìm diện tích của nó, đặt hình vuông nét đứt cạnh 7 bao quanh nó. Hình vuông nét đứt có diện tích $7^2 = 49$. Bên ngoài hình vuông nghiêng, nó chứa bốn tam giác vuông có các cạnh góc vuông 3 và 4, và mỗi tam giác có diện tích $\frac{1}{2} \cdot 3 \cdot 4 = 6$. Vậy hình vuông nghiêng có diện tích
$$
49 - 4 \cdot 6 = 25 .
$$
Bây giờ so sánh ba diện tích: $16 + 9 = 25$. Hai hình vuông trên các cạnh góc vuông gộp lại có cùng diện tích với hình vuông trên cạnh huyền.

::: example ex:pyth-tilted (Thêm hai hình vuông nằm nghiêng)
Tìm diện tích của hình vuông trên cạnh huyền của một tam giác vuông có các cạnh góc vuông 1 và 2, và của một tam giác vuông có các cạnh góc vuông 2 và 3.

Lời giải. @fig:pyth-tilted vẽ hai hình vuông nằm nghiêng. Với các cạnh góc vuông 1 và 2, hình vuông bao quanh có cạnh $1 + 2 = 3$, và bốn tam giác mỗi tam giác có diện tích $\frac{1}{2} \cdot 1 \cdot 2 = 1$. Vậy hình vuông nghiêng có diện tích $9 - 4 = 5$. Với các cạnh góc vuông 2 và 3, hình vuông bao quanh có cạnh 5, và bốn tam giác mỗi tam giác có diện tích 3. Vậy hình vuông nghiêng có diện tích $25 - 12 = 13$.
:::

::: figure fig:pyth-tilted {fig=s12-pyth-tilted width=0.75}
(a) Hình vuông nghiêng trong một hình vuông cạnh 3 có diện tích $9 - 4 = 5$. (b) Hình vuông nghiêng trong một hình vuông cạnh 5 có diện tích $25 - 12 = 13$.
:::

Ghi các kết quả vào một bảng.

| Cạnh góc vuông | Hình vuông trên các cạnh góc vuông | Hình vuông trên cạnh huyền |
| --- | --- | --- |
| 1 và 2 | $1 + 4 = 5$ | 5 |
| 2 và 3 | $4 + 9 = 13$ | 13 |
| 3 và 4 | $9 + 16 = 25$ | 25 |

Mỗi hàng cho cùng một quy luật. Nhưng ba hàng không phải là một chứng minh. Chương 8 đã chỉ ra rằng một cuộc tìm kiếm có thể tìm thấy nhiều trường hợp mà vẫn bỏ lỡ sự thật. Ta cần một lý do đúng với mọi tam giác vuông, với các cạnh góc vuông có độ dài bất kỳ, kể cả những độ dài không phải là số tự nhiên.

## Một tam giác không có góc vuông

Quy luật này có đúng với mọi tam giác không? @fig:pyth-not-right vẽ hai tam giác không có góc vuông, và các hình vuông trên các cạnh của chúng. Các hình vuông nằm trên các điểm nguyên của lưới, nên diện tích của chúng có thể tìm được như trong @fig:pyth-grid.

::: figure fig:pyth-not-right {fig=s12-pyth-not-right width=0.95}
(a) Góc tại $C$ là góc nhọn. Các hình vuông trên hai cạnh tại $C$ có diện tích 10 và 16, và hình vuông trên cạnh thứ ba có diện tích 18. (b) Góc tại $C$ là góc tù. Các diện tích là 5, 16 và 29.
:::

Trong (a), $10 + 16 = 26$, lớn hơn 18. Trong (b), $5 + 16 = 21$, nhỏ hơn 29. Vậy quy luật này không đúng với mọi tam giác. Nó cần góc vuông. @sec:pyth-converse sẽ quay lại hai tam giác này.

::: check chk:pyth-squares
1. Một tam giác vuông $PQR$ có góc vuông tại $Q$. Cạnh nào là cạnh huyền? Những cạnh nào là cạnh góc vuông?
2. Tìm diện tích của hình vuông trên cạnh huyền của một tam giác vuông có các cạnh góc vuông 1 và 3, với một hình vuông bao quanh như trong @fig:pyth-tilted.
3. Một tam giác vuông có các cạnh góc vuông 1 và 1. Hình vuông trên cạnh huyền của nó có diện tích bao nhiêu? So sánh với @prop:irr-diagonal.
:::
