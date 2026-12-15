---
title: Các mẫu trên bảng 100 số và trên tờ lịch
source: content/S8-patterns-rules-and-data/01-what-comes-next/05-nxt-hundred-square.md
source_hash: "6e0582f4"
translator: agent
reviewed_by: ""
---

Bảng 100 số có 10 số trong mỗi hàng. Vậy số nằm dưới một số thì lớn hơn 10, và số nằm bên phải nó thì lớn hơn 1. Lan tô màu dãy 2, 5, 8, 11, và cứ thế, trên bảng 100 số. Dãy tăng theo bước nhảy 3. @fig:nxt-square cho thấy kết quả.

::: figure fig:nxt-square {fig=s8-nxt-square width=0.62}
Dãy 2, 5, 8, 11, và cứ thế, được tô màu trên bảng 100 số. Các ô được tô màu tạo thành những đường chéo đi xuống về bên trái.
:::

Các ô được tô màu tạo thành những đường chéo. Vì sao? Hãy nhìn 5 và 14. Số 14 lớn hơn 5 là 9, và 9 là 3 bước nhảy 3. Trên bảng, lớn hơn 9 là xuống một hàng và sang trái một chỗ. Vậy các ô được tô màu đi xuống và sang trái.

Tờ lịch cũng như vậy, nhưng có 7 số trong mỗi hàng. @fig:nxt-calendar cho thấy các ngày của một tháng.

::: figure fig:nxt-calendar {fig=s8-nxt-calendar width=0.75}
Các ngày của một tháng trên tờ lịch, với một khung quanh bốn ngày: 9, 10, 16 và 17.
:::

::: proposition prop:nxt-calendar (Một tuần sau)
Trên tờ lịch, ngày nằm dưới một ngày thì lớn hơn 7. Ngày nằm bên phải nó thì lớn hơn 1.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng của tờ lịch là một tuần, và một tuần có 7 ngày. Ngày nằm dưới một ngày là cùng thứ đó của tuần sau, nên nó muộn hơn 7 ngày. Ngày nằm bên phải là ngày hôm sau.
:::

::: example ex:nxt-box-sums (Một khung bốn ngày)
Hãy nhìn khung trong @fig:nxt-calendar. Các ngày trên một đường chéo có tổng là $9 + 17 = 26$. Các ngày trên đường chéo kia cũng có tổng là $10 + 16 = 26$. Điều này đúng với mọi khung bốn ngày. Hãy gọi ngày ở góc trên bên trái là “ngày đầu”. Các ngày khác lớn hơn nó 1, 7 và 8. Một đường chéo có ngày đầu và số lớn hơn nó 8. Đường chéo kia có số lớn hơn 1 và số lớn hơn 7, và $1 + 7 = 8$. Vậy cả hai tổng đều là 2 lần ngày đầu và thêm 8.
:::

::: pitfall pit:nxt-ten-not-seven (Tờ lịch không phải là bảng 100 số)
Ben nói: “Ngày nằm dưới 12 là 22.” Điều đó đúng trên bảng 100 số, với 10 số trong mỗi hàng. Tờ lịch có 7 số trong mỗi hàng, nên ngày nằm dưới 12 là 19.
:::

::: check chk:nxt-hundred-square
1. Trên bảng 100 số ở @fig:nxt-square, số 50 có được tô màu không? Số 52 thì sao? Hãy giải thích bằng bước nhảy.
2. Trên tờ lịch ở @fig:nxt-calendar, ngày nào nằm dưới 20? Ngày nào nằm trên 25 hai hàng?
3. Vẽ một khung quanh 4, 5, 11 và 12. Kiểm tra rằng các tổng trên hai đường chéo bằng nhau.
:::
