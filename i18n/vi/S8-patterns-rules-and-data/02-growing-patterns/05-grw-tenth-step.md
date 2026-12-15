---
title: Bước thứ 10 mà không cần vẽ
source: content/S8-patterns-rules-and-data/02-growing-patterns/05-grw-tenth-step.md
source_hash: "c62549a5"
translator: agent
reviewed_by: ""
---

Bạn không cần vẽ bước 10 để biết nó. Một cái bảng giúp ích. @fig:grw-table cho thấy bảng của các hình vuông bằng que diêm của Ben.

::: figure fig:grw-table {fig=s8-grw-table width=1}
Bảng của các hình vuông bằng que diêm. Mỗi bước có nhiều hơn bước trước nó 3 que. Bước 10 có $1 + 3 \times 10 = 31$ que.
:::

Có hai cách để điền vào cột của bước 10. Bạn có thể tiếp tục cộng 3: 16, 19, 22, 25, 28, 31. Hoặc bạn có thể dùng cách bạn nhìn mẫu: một que, và 3 que cho mỗi hình vuông trong 10 hình vuông. Cách thứ hai nhanh hơn khi bước ở xa, như bước 50: $1 + 3 \times 50 = 151$.

::: example ex:grw-table-cross (Một bảng cho các hình chữ thập)
Lan lập một bảng cho các hình chữ thập của bạn ấy. Bước 1, 2, 3, 4, 5 có 5, 9, 13, 17, 21 viên gạch. Với bước 10, bạn ấy dùng viên gạch ở giữa và 4 nhánh: $1 + 4 \times 10 = 41$. Với bước 50: $1 + 4 \times 50 = 201$.
:::

Ben có một ý khác cho bước 10. “Bước 5 có 16 que. Bước 10 gấp hai lần bước 5, nên nó có $2 \times 16 = 32$ que.” Bảng nói là 31. @fig:grw-double cho thấy que thừa đến từ đâu.

::: figure fig:grw-double {fig=s8-grw-double width=1}
Hai hàng 5 hình vuông có $16 + 16 = 32$ que. Đặt chúng nối tiếp nhau, và que bên phải của hàng thứ nhất cũng là que bên trái của hàng thứ hai. Vậy một hàng 10 hình vuông có 31 que.
:::

::: pitfall pit:grw-double (Bước 10 không gấp hai lần bước 5)
Trong phần lớn các mẫu tăng dần, bước 10 không gấp đôi bước 5. Khi bạn nhân đôi 5 hình vuông, bạn cũng nhân đôi que ở bên trái. Nhưng một hàng 10 hình vuông chỉ có một que ở bên trái. Hãy dùng cách bạn nhìn mẫu, chứ đừng nhân đôi.
:::

::: example ex:grw-double-squares (Nhân đôi các hình vuông)
Số chính phương thứ 5 là 25. Số chính phương thứ 10 là $10 \times 10 = 100$, chứ không phải $2 \times 25 = 50$. Một hình vuông 10 hàng có số hàng gấp đôi một hình vuông 5 hàng, và mỗi hàng cũng dài gấp đôi.
:::

## Trò chơi: Xếp và đoán

Bạn cần các viên gạch vuông, hoặc thẻ đếm, và hai người chơi. Một người là người xếp, và người kia là người đoán.

1. Người xếp nghĩ ra một mẫu tăng dần, và bí mật xếp bước 1, 2 và 3 của nó.
2. Người xếp cho xem ba bước đó. Trong @fig:grw-game, Kim xếp một chữ L bằng gạch.
3. Người đoán nói bạn ấy nhìn mẫu như thế nào, và bước 10 có bao nhiêu viên gạch.
4. Người xếp xếp bước 10, và cả hai người cùng đếm số viên gạch. Một lần đoán đúng được 1 điểm. Nếu người đoán nói được mình nhìn mẫu như thế nào, bạn ấy được thêm 1 điểm.
5. Đổi vai, và chơi lại.

::: figure fig:grw-game {fig=s8-grw-game width=1}
Một lượt chơi “Xếp và đoán”. Kim xếp bước 1, 2 và 3 của một chữ L bằng gạch. Bước 10 có bao nhiêu viên gạch?
:::

::: check chk:grw-tenth-step
1. Trong trò chơi ở @fig:grw-game, bước 10 có bao nhiêu viên gạch? Bạn nhìn nó như thế nào?
2. Điền vào các chỗ trống của bảng các hình góc của Kim: bước 1, 2, 3, 10, 30 có 3, 5, $\square$, $\square$, $\square$ chấm.
3. Ben nói: “Bước 3 của các hình chữ thập có 13 viên gạch, nên bước 6 có 26 viên gạch.” Bạn ấy nói đúng không? Hãy giải thích.
:::
